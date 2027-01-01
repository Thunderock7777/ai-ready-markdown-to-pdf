"""Live matplotlib server for `compile.py --serve` (whiteboard_html layouts).

Every python fence in the built HTML carries a `div.md2pdf-live` marker whose
data-live-src is the base64-encoded fence source (emitted by code-fence-runner
under MD2PDF_LIVE=1, transformed by html-collapsible-boxes.lua). This server

  1. runs each fence source in-process under a capture hook set (same pattern
     as the compile-time fence runner: Animation.__init__ + widget __init__ +
     plt.show patches), keeping figure/widget/animation references;
  2. serves the whiteboard HTML with live.js injected, plus per-slot endpoints
     for figure PNGs, widget metadata and event dispatch.

INTERACTION MODEL -- "exactly like the matplotlib window": there is NO HTML
control deck. matplotlib draws its Slider/Button/RadioButtons/CheckButtons
*inside the figure* (the controller deck), so the served figure image already
shows the real widgets. The server computes each widget's hit geometry in
image pixels (PNG pixels == canvas display pixels, probe-verified 1:1; y is
flipped for HTML coords) and ships it in /live/meta. live.js routes clicks and
drags in image space to the real widget objects:

  - slider:  value = valmin + (valmax-valmin) * fraction-of-track, valstep
             snapped (click or drag anywhere on the slider row);
  - button:  CallbackRegistry.process('clicked') with a synthesized
             MouseEvent (mpl 3.10 draws the button as its own axes patch);
  - radio:   set_active(option)   -- check: set_active(option) toggles;
  - textbox: HTML input row (no in-image text entry); Enter -> set_val;
  - canvas:  clicks outside widgets go through as button_press_event with
             containing-axes xdata/ydata (mpl_connect handlers).

After every event the figure re-renders, so handle/button/radio states are
matplotlib's OWN drawing -- the recreated window looks and behaves like the
Python one. A server-side ticker advances FuncAnimations frame by frame.

Stdlib only. Trust model: identical to a normal compile -- the fences already
passed the code-trust confirmation at build time; --serve merely runs them
again, in this process, on the user's machine. An uncancellable infinite loop
in user code would hang that slot's worker thread (the server itself survives;
Ctrl+C exits).
"""
import argparse
import base64
import io
import json
import re
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

# ---------------------------------------------------------------------------
# client runtime (served at /live.js)
# ---------------------------------------------------------------------------
LIVE_JS = r"""(function () {
  var CSS = [
    '.md2pdf-live{border:1px solid #d0d7de;border-radius:8px;padding:10px;margin:1em 0;background:#fff}',
    '.md2pdf-live-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:6px auto;max-width:760px;font:inherit}',
    '.md2pdf-live-row label{min-width:9em;font-weight:600}',
    '.md2pdf-live-fig{cursor:crosshair;touch-action:none}',
    '.md2pdf-live-status{font-size:0.85em;color:#57606a;text-align:center;margin-top:4px}'
  ].join('\n');
  var st = document.createElement('style');
  st.textContent = CSS;
  document.head.appendChild(st);

  function post(n, ev, cb) {
    fetch('/live/' + n + '/event', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(ev)
    }).then(function (r) { return r.json(); })
      .then(function (j) { if (cb) cb(j); })
      .catch(function () {});
  }

  // No HTML control deck: the matplotlib widgets ARE part of the rendered
  // figure (the controller deck inside it -- exactly like the Python window),
  // so interaction happens in image space; the figure re-renders after every
  // event, so every state you see is matplotlib's own drawing.
  //
  // Rendering model (user feedback: "i cant click anything or click and hold
  // anything"): figures are drawn into a <canvas>, NOT an <img> whose src is
  // reassigned. The animation ticker refreshes ~10-40x/s; reassigning
  // img.src that often resets naturalWidth to 0 mid-load and aborts the load,
  // so pointer coordinate math kept returning null and clicks/drags died.
  // Canvas keeps a stable element + stable geometry, double-buffers each
  // frame (drawImage), and never races a reload.
  //
  // Feedback model (user: "interacting ... is so hard"): pointer capture
  // keeps drags alive outside the figure; a local overlay shows the track bar
  // + the value the server formula will produce while the figure catches up;
  // buttons flash on press; a dashed outline marks whatever widget is under
  // the cursor BEFORE you click; drag events are throttled (~25/s) and image
  // refreshes coalesced (last rev wins, >=80ms apart); canvas clicks need a
  // <6px tap so drag releases never misfire them.
  function buildPanel(el, slot, n) {
    el.hidden = false;
    el.innerHTML = '';
    var widgets = slot.widgets || [];
    var figs = [];            // {canvas, draw(rev)}
    var lastRev = -1;
    var pendingRev = -1;
    var knownRev = -1;         // newest rev seen (fetches may be suppressed)
    var suppressFetch = false; // true during slider drags (lag fix)
    var lastFetchAt = 0;       // rate-limit animation polls (leave room for clicks)
    var flushTimer = null;
    // GIL budget: 3 slots rendering continuously saturate the single Python
    // process, so clicks wait behind 200-300ms Agg draws (user: "the blue
    // area is clickable, but not properly responsive"). The server reports
    // each figure's measured savefig cost; animation-driven frames wait
    // ~3.5x that cost, leaving CPU headroom while USER events flush instantly.
    var animInterval = Math.max(140, 3.5 * Math.max.apply(null,
      (slot.render_ms && slot.render_ms.length ? slot.render_ms : [80]).concat([80])));

    var status = document.createElement('div');
    status.className = 'md2pdf-live-status';
    status.textContent = slot.status || '';

    function applyRev(s) {
      status.textContent = (s.status || '') + (s.error ? ' | ' + s.error : '');
      knownRev = s.rev;
      if (s.rev !== lastRev) schedulePng(s.rev, false);
    }
    function pollNow() {
      fetch('/live/' + n + '/rev').then(function (r) { return r.json(); })
        .then(applyRev).catch(function () {});
    }
    function flushPng() {
      if (suppressFetch || pendingRev <= lastRev) return;
      lastRev = pendingRev;
      lastFetchAt = Date.now();
      var rv = lastRev;
      figs.forEach(function (f) { f.draw(rv); });
    }
    // User-event responses render IMMEDIATELY (no 80ms coalesce wait);
    // ticker/poll frames are coalesced and capped to ~5.5/s so continuous
    // animation cannot saturate the renderer and delay button/slider clicks
    // (user: "the blue area is clickable, but not properly responsive").
    function schedulePng(rev, immediate) {
      if (rev > pendingRev) pendingRev = rev;
      if (suppressFetch) return;   // drag in progress: one fetch on release
      if (immediate) {
        if (flushTimer) { clearTimeout(flushTimer); flushTimer = null; }
        flushPng();
      } else if (!flushTimer) {
        var wait = Math.max(60, animInterval - (Date.now() - lastFetchAt));
        flushTimer = setTimeout(function () { flushTimer = null; flushPng(); }, wait);
      }
    }
    function applyResp(resp) {
      if (resp && typeof resp.rev === 'number') schedulePng(resp.rev, true);
    }

    function hitTest(p) {
      if (!p) return null;
      var i, j, w, b;
      for (i = 0; i < widgets.length; i++) {          // fine: radio/check rows
        w = widgets[i];
        if (w.boxes) {
          for (j = 0; j < w.boxes.length; j++) {
            b = w.boxes[j];
            if (p.x >= b[0] && p.x <= b[2] && p.y >= b[1] && p.y <= b[3]) {
              return { id: i, kind: w.kind, sub: j };
            }
          }
        }
      }
      for (i = 0; i < widgets.length; i++) {          // coarse: slider/button
        w = widgets[i];
        b = w.box;
        if (b && !w.boxes && p.x >= b[0] && p.x <= b[2] && p.y >= b[1] && p.y <= b[3]) {
          return { id: i, kind: w.kind, sub: null };
        }
      }
      return null;
    }

    // client-side twin of the server's _set_slider_from_x formula: the
    // overlay can show the value while the figure is still catching up
    function sliderValue(w, x_img) {
      var mp = w.map || {};
      var lo = mp.min, hi = mp.max;
      if (typeof lo !== 'number' || typeof hi !== 'number' || hi <= lo) return w.val;
      var frac = Math.min(1, Math.max(0, (x_img - lo) / (hi - lo)));
      var v = w.valmin + (w.valmax - w.valmin) * frac;
      if (w.valstep) v = w.valmin + Math.round((v - w.valmin) / w.valstep) * w.valstep;
      return Math.min(w.valmax, Math.max(w.valmin, v));
    }
    function fmtVal(v) {
      if (typeof v !== 'number') return '';
      return String(Math.round(v * 1000) / 1000);
    }

    (slot.figures || []).forEach(function (f, fi) {
      var wrap = document.createElement('div');
      wrap.style.cssText = 'position:relative;width:100%;margin:0.4em 0';
      var canvas = document.createElement('canvas');
      canvas.width = f.w || 640;
      canvas.height = f.h || 380;
      canvas.className = 'md2pdf-live-fig';
      canvas.draggable = false;
      canvas.style.cssText = 'width:100%;max-width:100%;height:auto;display:block;'
                           + 'cursor:crosshair;user-select:none;touch-action:none';
      var ctx = canvas.getContext('2d');
      var drawnRev = -1;
      function draw(rev) {
        if (rev === drawnRev) return;
        var l = new Image();
        l.onload = function () {
          drawnRev = rev;
          if (l.width !== canvas.width || l.height !== canvas.height) {
            canvas.width = l.width;
            canvas.height = l.height;
          }
          ctx.clearRect(0, 0, canvas.width, canvas.height);
          ctx.drawImage(l, 0, 0);
          // keep the blue press flash until the figure actually reflects it
          if (overlay && overlay.getAttribute('data-flash') === '1') hideOverlay();
        };
        l.onerror = function () {                     // transient: retry once/s
          setTimeout(function () { if (drawnRev !== rev) draw(rev); }, 1000);
        };
        l.src = '/live/' + n + '/fig.png?f=' + fi + '&r=' + rev;
      }
      wrap.appendChild(canvas);
      el.appendChild(wrap);
      figs.push({ canvas: canvas, draw: draw });
      draw(0);

      var dragId = null;
      var pendingCanvas = null;
      var downPt = null;
      var lastDragSend = 0;
      var overlay = null;
      var flashTimer = null;
      var hoverEl = null;
      var lastHoverKey = '';

      function pt(ev) {
        var r = canvas.getBoundingClientRect();
        if (r.width === 0 || r.height === 0 || !canvas.width || !canvas.height) return null;
        return {
          x: (ev.clientX - r.left) * (canvas.width / r.width),
          y: (ev.clientY - r.top) * (canvas.height / r.height)
        };
      }
      function imgScale() {
        var r = canvas.getBoundingClientRect();
        return r.width / (canvas.width || r.width);
      }
      function hideOverlay() {
        if (overlay && overlay.parentNode) overlay.parentNode.removeChild(overlay);
        overlay = null;
      }
      function hideHover() {
        if (hoverEl && hoverEl.parentNode) hoverEl.parentNode.removeChild(hoverEl);
        hoverEl = null;
        lastHoverKey = '';
      }
      function showSliderOverlay(w, x_img) {
        hideOverlay();
        var s = imgScale();
        overlay = document.createElement('div');
        overlay.style.cssText = 'position:absolute;pointer-events:none;';
        var x = x_img * s;
        var y0 = w.box[1] * s, y1 = w.box[3] * s;
        overlay.style.cssText += 'left:' + (x - 1) + 'px;top:' + y0 + 'px;'
          + 'width:2px;height:' + Math.max(4, y1 - y0) + 'px;'
          + 'background:rgba(37,99,235,0.55);border-radius:1px;';
        var lab = document.createElement('div');
        lab.textContent = fmtVal(sliderValue(w, x_img));
        lab.style.cssText = 'position:absolute;left:' + (x + 8) + 'px;top:'
          + Math.max(0, y0 - 20) + 'px;background:rgba(15,23,42,0.85);color:#fff;'
          + 'font-size:11px;padding:1px 6px;border-radius:3px;white-space:nowrap;';
        overlay.appendChild(lab);
        wrap.appendChild(overlay);
      }
      // blue highlight on widget press (buttons AND radio/check rows):
      // fades after 350ms so even a quick click is visible (user-reported
      // "the buttons have no blue highlight").
      function showButtonFlash(box) {
        hideOverlay();
        var s = imgScale();
        overlay = document.createElement('div');
        overlay.style.cssText = 'position:absolute;pointer-events:none;'
          + 'left:' + (box[0] * s) + 'px;top:' + (box[1] * s) + 'px;'
          + 'width:' + ((box[2] - box[0]) * s) + 'px;height:' + ((box[3] - box[1]) * s) + 'px;'
          + 'background:rgba(37,99,235,0.28);border:2px solid rgba(37,99,235,0.85);'
          + 'border-radius:4px;';
        wrap.appendChild(overlay);
        overlay.setAttribute('data-flash', '1');
        if (flashTimer) clearTimeout(flashTimer);
        flashTimer = setTimeout(function () {
          if (overlay && overlay.getAttribute('data-flash') === '1') hideOverlay();
        }, 1500);
      }
      // dashed outline on the widget under the cursor BEFORE the click
      function showHover(w, sub) {
        var box = (sub != null && w.boxes && w.boxes[sub]) || w.box;
        if (!box) return;
        var key = w.id + ':' + (sub == null ? '' : sub);
        if (key === lastHoverKey && hoverEl) return;
        if (hoverEl && hoverEl.parentNode) hoverEl.parentNode.removeChild(hoverEl);
        hoverEl = null;
        lastHoverKey = key;
        var s = imgScale();
        hoverEl = document.createElement('div');
        hoverEl.style.cssText = 'position:absolute;pointer-events:none;border-radius:3px;'
          + 'border:1px dashed rgba(37,99,235,0.55);background:rgba(37,99,235,0.07);'
          + 'left:' + (box[0] * s) + 'px;top:' + (box[1] * s) + 'px;'
          + 'width:' + ((box[2] - box[0]) * s) + 'px;height:' + ((box[3] - box[1]) * s) + 'px;';
        wrap.appendChild(hoverEl);
      }

      function sendDrag(id, p, force) {
        var now = Date.now();
        if (!force && now - lastDragSend < 40) return;   // ~25 events/s max
        lastDragSend = now;
        post(n, { kind: 'slider_drag', id: id, x: p.x, y: p.y }, applyResp);
      }

      canvas.addEventListener('pointerdown', function (ev) {
        ev.preventDefault();
        try { canvas.setPointerCapture(ev.pointerId); } catch (e) {}
        hideHover();
        var p = pt(ev);
        downPt = p;
        var h = hitTest(p);
        if (h && h.kind === 'slider') {
          dragId = h.id;
          // no heavy server re-renders mid-drag (user: "the whole thing is
          // lagging"): the local overlay carries the feedback until release
          suppressFetch = true;
          showSliderOverlay(widgets[h.id], p.x);
          sendDrag(h.id, p, true);
        } else if (h) {
          // flash the exact button / radio option / check row pressed
          var fbox = (h.sub != null && widgets[h.id].boxes && widgets[h.id].boxes[h.sub])
                  || widgets[h.id].box;
          if (fbox) showButtonFlash(fbox);
          post(n, { kind: 'hit', x: p.x, y: p.y }, applyResp);
        } else if (p) {
          var r = canvas.getBoundingClientRect();
          pendingCanvas = { fig: fi,
                            fx: (ev.clientX - r.left) / r.width,
                            fy: (ev.clientY - r.top) / r.height };
        }
      });
      canvas.addEventListener('pointermove', function (ev) {
        var p = pt(ev);
        if (dragId !== null && p) {
          showSliderOverlay(widgets[dragId], p.x);
          sendDrag(dragId, p, false);
          return;
        }
        var h = hitTest(p);
        canvas.style.cursor = h ? 'pointer' : 'crosshair';
        if (h) showHover(widgets[h.id], h.sub); else hideHover();
      });
      canvas.addEventListener('pointerup', function (ev) {
        var p = pt(ev);
        if (dragId !== null) {
          dragId = null;
          suppressFetch = false;
          hideOverlay();
          schedulePng(knownRev, true);   // exactly one render on release
          return;
        }
        // do NOT clear a widget flash here: let it fade for 350ms so a quick
        // click shows the blue highlight
        if (pendingCanvas && downPt && p) {
          var dx = p.x - downPt.x, dy = p.y - downPt.y;
          if (dx * dx + dy * dy < 36) {    // <6px image: a tap, not a drag
            post(n, { kind: 'canvas_click', fig: pendingCanvas.fig,
                      x: pendingCanvas.fx, y: pendingCanvas.fy }, applyResp);
          }
        }
        pendingCanvas = null;
      });
      canvas.addEventListener('pointerleave', hideHover);
      canvas.addEventListener('pointercancel', function () {
        dragId = null; pendingCanvas = null; hideOverlay(); hideHover();
        suppressFetch = false;
        schedulePng(knownRev, true);
      });
    });

    // Speed control for "the whole window": one row per slot, applied to
    // every animation in this figure (the server ticker advances them
    // together). Preset buttons + a custom multiplier input; the active
    // preset is highlighted and the server keeps the value across reloads.
    if ((slot.anims || 0) > 0) {
      var currentSpeed = slot.speed || 1;
      var srow = document.createElement('div');
      srow.className = 'md2pdf-live-row';
      srow.style.cssText = 'justify-content:center;align-items:center;gap:6px';
      var slab = document.createElement('label');
      slab.textContent = 'Speed';
      slab.style.cssText = 'min-width:auto;font-weight:600';
      srow.appendChild(slab);
      var speedBtns = [];
      function markSpeedActive() {
        speedBtns.forEach(function (b) {
          var on = Math.abs(parseFloat(b.getAttribute('data-v')) - currentSpeed) < 1e-9;
          b.style.background = on ? '#2563eb' : '#fff';
          b.style.color = on ? '#fff' : '';
          b.style.borderColor = on ? '#2563eb' : '#d0d7de';
        });
      }
      [0.5, 1, 2, 4, 8].forEach(function (v) {
        var b = document.createElement('button');
        b.type = 'button';
        b.textContent = v + '\u00d7';
        b.setAttribute('data-v', String(v));
        b.style.cssText = 'padding:0.15em 0.7em;cursor:pointer;border:1px solid #d0d7de;'
                        + 'border-radius:4px;background:#fff';
        b.addEventListener('click', function () {
          currentSpeed = v;
          markSpeedActive();
          post(n, { kind: 'speed', value: v }, null);
        });
        speedBtns.push(b);
        srow.appendChild(b);
      });
      var clab = document.createElement('span');
      clab.textContent = 'custom:';
      clab.style.cssText = 'font-size:0.85em;color:#57606a;margin-left:4px';
      srow.appendChild(clab);
      var cin = document.createElement('input');
      cin.type = 'number';
      cin.min = '0.1';
      cin.max = '16';
      cin.step = '0.1';
      cin.value = String(currentSpeed);
      cin.title = 'Custom speed multiplier (0.1-16)';
      cin.style.cssText = 'width:5em;padding:0.15em 0.3em';
      // Enter re-applies the box value EVEN WHEN UNCHANGED -- the change
      // event only fires after an edit, so (user-reported) pressing Enter on
      // an untouched "3.5" after clicking 8x used to do nothing.
      cin.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') {
          e.preventDefault();
          var v = parseFloat(cin.value);
          if (isFinite(v)) {
            currentSpeed = Math.min(16, Math.max(0.1, v));
            cin.value = String(currentSpeed);
            markSpeedActive();
            post(n, { kind: 'speed', value: currentSpeed }, null);
          }
        }
      });
      cin.addEventListener('change', function () {
        var v = parseFloat(cin.value);
        if (isFinite(v)) {
          currentSpeed = Math.min(16, Math.max(0.1, v));
          cin.value = String(currentSpeed);
          markSpeedActive();
          post(n, { kind: 'speed', value: currentSpeed }, null);
        }
      });
      srow.appendChild(cin);
      el.appendChild(srow);
      markSpeedActive();
    }

    // TextBox widgets have no in-image text entry: one HTML input per box.
    widgets.forEach(function (w) {
      if (w.kind !== 'textbox') return;
      var row = document.createElement('div');
      row.className = 'md2pdf-live-row';
      var lab = document.createElement('label');
      lab.textContent = w.label || 'Value';
      var inp = document.createElement('input');
      inp.type = 'text';
      inp.value = w.text || '';
      inp.style.cssText = 'flex:1 1 auto;min-width:120px';
      inp.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') {
          post(n, { kind: 'textbox', id: w.id, value: inp.value }, applyResp);
        }
      });
      row.appendChild(lab);
      row.appendChild(inp);
      el.appendChild(row);
    });

    el.appendChild(status);
    setInterval(pollNow, 300);
    // render_ms is 0 at hydration (no frame drawn yet): refresh the adaptive
    // animation interval once real savefig costs have been measured.
    setInterval(function () {
      fetch('/live/meta').then(function (r) { return r.json(); }).then(function (m) {
        var s = (m.slots || [])[n];
        if (s && s.render_ms && s.render_ms.length) {
          animInterval = Math.max(140, 3.5 * Math.max.apply(null, s.render_ms.concat([80])));
        }
      }).catch(function () {});
    }, 5000);
  }

  // Hydration gate (user feedback after a server restart: "i cant click
  // anything"): slots run their fence code at server start (up to ~20s);
  // building a panel from a "starting" meta captures zero figures and leaves
  // nothing to click, and the old code never rebuilt. Retry /live/meta until
  // every panel's slot is ready (or failed), then build exactly once.
  var hydrateRetry = 0;
  function hydrate() {
    fetch('/live/meta').then(function (r) { return r.json(); }).then(function (meta) {
      var slots = meta.slots || [];
      var els = document.querySelectorAll('.md2pdf-live');
      var pending = 0;
      for (var i = 0; i < els.length && i < slots.length; i++) {
        var s = slots[i];
        var ready = (s.figures || []).length > 0
                 || (s.status || '').indexOf('failed') !== -1;
        if (ready && !els[i].__md2pdfBuilt) {
          els[i].__md2pdfBuilt = true;
          buildPanel(els[i], s, i);
        } else if (!ready) {
          pending++;
        }
      }
      if (pending > 0 && hydrateRetry++ < 120) setTimeout(hydrate, 1000);
    }).catch(function () {
      if (hydrateRetry++ < 120) setTimeout(hydrate, 2000);
    });
  }
  hydrate();
})();"""

# ---------------------------------------------------------------------------
# slot runtime
# ---------------------------------------------------------------------------
_EXEC_LOCK = threading.Lock()          # matplotlib global state: one exec at a time
_WIDGET_CLASSES = ("Slider", "Button", "RadioButtons", "CheckButtons", "TextBox")
_WIDGET_KINDS = {"Slider": "slider", "Button": "button", "RadioButtons": "radio",
                 "CheckButtons": "check", "TextBox": "textbox"}


class LiveSlot:
    """One python fence: exec under hooks, then serve figure/widgets/events."""

    def __init__(self, idx: int, source: str):
        self.idx = idx
        self.source = source
        self.lock = threading.Lock()
        self.ready = threading.Event()
        self._stop = threading.Event()
        self.status = "starting"
        self.error = None
        self.rev = 0
        self.dirty = False
        self.playing = True
        self.speed = 1.0                # animation ticker multiplier (0.1-16)
        self.widgets = []               # metadata dicts for the client
        self._widget_objs = []          # (widget, kind) parallel to widgets
        self.figures = []
        self._png_cache = {}
        self._render_ms = {}            # smoothed savefig cost per figure
        self._globals = None
        self.anims = []                 # (ani, cycle_iter)
        self._tick_interval = 0.25
        self._threads = []

    # -- exec ---------------------------------------------------------------
    def start(self):
        t = threading.Thread(target=self._run, name=f"live-exec-{self.idx}", daemon=True)
        t.start()
        self._threads.append(t)
        # The ticker always starts: it waits for exec to finish (ready) and
        # exits if the fence turned out to have no animation.
        tk = threading.Thread(target=self._ticker, name=f"live-tick-{self.idx}", daemon=True)
        tk.start()
        self._threads.append(tk)

    def _run(self):
        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt
            import matplotlib.widgets as W
            from matplotlib.animation import Animation

            captured_widgets = []
            captured_anims = []

            hooks = []
            def _hook(cls, attr, fn):
                orig = getattr(cls, attr)
                setattr(cls, attr, fn)
                hooks.append((cls, attr, orig))

            try:
                with _EXEC_LOCK:
                    plt.close("all")
                    # widget capture
                    for cname in _WIDGET_CLASSES:
                        cls = getattr(W, cname, None)
                        if cls is None:
                            continue
                        orig_init = cls.__init__
                        kind = _WIDGET_KINDS[cname]
                        def _mk(orig_init, kind):
                            def _init(self, *a, **k):
                                r = orig_init(self, *a, **k)
                                captured_widgets.append((self, kind))
                                return r
                            return _init
                        _hook(cls, "__init__", _mk(orig_init, kind))
                    # animation capture (strong refs, same as the compile runner)
                    _ani_init = Animation.__init__
                    def _ani_hook(self, *a, **k):
                        r = _ani_init(self, *a, **k)
                        captured_anims.append(self)
                        return r
                    _hook(Animation, "__init__", _ani_hook)
                    # plt.show: keep figures alive, never open a GUI
                    def _show(*a, **k):
                        pass
                    _hook(plt, "show", _show)

                    g = {"__name__": f"__live_{self.idx}__"}
                    self._globals = g
                    exec(compile(self.source, f"<live-fence-{self.idx}>", "exec"), g)
                    # Collect figures INSIDE the exec lock: the next slot's
                    # exec does plt.close("all") under the same lock, which
                    # would otherwise wipe figures this slot has not taken yet.
                    figs = [plt.figure(n) for n in plt.get_fignums()]
                    plt.close("all")
            finally:
                for cls, attr, orig in hooks:
                    try:
                        setattr(cls, attr, orig)
                    except Exception:
                        pass

            self.figures = figs

            # widget metadata
            for w, kind in captured_widgets:
                meta = {"kind": kind, "id": len(self.widgets)}
                try:
                    if kind == "slider":
                        meta.update(label=w.label.get_text(), valmin=float(w.valmin),
                                    valmax=float(w.valmax), valinit=float(w.valinit),
                                    valstep=float(w.valstep) if w.valstep else None,
                                    val=float(w.val))
                    elif kind == "button":
                        meta.update(label=w.label.get_text())
                    elif kind == "radio":
                        meta.update(labels=[t.get_text() for t in w.labels],
                                    active=int(w.index_selected or 0))
                    elif kind == "check":
                        meta.update(labels=[t.get_text() for t in w.labels])
                        try:
                            meta["status"] = [bool(s) for s in w.get_status()]
                        except Exception:
                            meta["status"] = []
                    elif kind == "textbox":
                        lab = w.label
                        meta.update(label=lab.get_text() if hasattr(lab, "get_text") else str(lab),
                                    text=str(getattr(w, "text", "")))
                except Exception as exc:
                    meta["error"] = f"{type(exc).__name__}: {exc}"
                self.widgets.append(meta)
                self._widget_objs.append((w, kind))

            # ---- image-space hit geometry --------------------------------
            # live.js routes clicks/drags to the real widgets using these
            # boxes. PNG pixels == canvas display pixels (probe-verified
            # 1:1); matplotlib display y is bottom-up, HTML image y is
            # top-down, so every box is y-flipped here.
            try:
                for wi, (w, kind) in enumerate(self._widget_objs):
                    ax = getattr(w, "ax", None)
                    fig = getattr(ax, "figure", None)
                    if fig is None or not any(fig is f for f in self.figures):
                        continue
                    cw, ch = fig.canvas.get_width_height()
                    ren = fig.canvas.get_renderer()
                    meta = self.widgets[wi]
                    if kind == "slider":
                        bb = w.ax.get_window_extent(ren)
                        # pad the hit box (user: "the drag bar is so hard" --
                        # deck rows are ~10px apart in image px, so +-4 vertical
                        # stays clear of neighbours while doubling the target)
                        meta["box"] = [round(bb.x0) - 2, round(ch - bb.y1) - 4,
                                       round(bb.x1) + 2, round(ch - bb.y0) + 4]
                        tb = w.track.get_window_extent(ren)
                        if getattr(w, "orientation", "horizontal") == "vertical":
                            meta["map"] = {"axis": "y", "min": float(tb.y0),
                                           "max": float(tb.y1), "ch": float(ch)}
                        else:
                            meta["map"] = {"axis": "x", "min": float(tb.x0),
                                           "max": float(tb.x1)}
                    elif kind == "button":
                        bb = w.ax.get_window_extent(ren)
                        meta["box"] = [round(bb.x0) - 4, round(ch - bb.y1) - 4,
                                       round(bb.x1) + 4, round(ch - bb.y0) + 4]
                    elif kind in ("radio", "check"):
                        # one row band per option inside the widget axes:
                        # unambiguous and generous, like the GUI's hit areas.
                        # NOTE: the PathCollection offsets are AXES-FRACTION
                        # coords (transAxes), NOT data coords -- transforming
                        # them with transData produced boxes far outside the
                        # figure (probe: y -638..306 for a 720px figure), so
                        # visible rows never matched clicks (user-reported).
                        ab = w.ax.get_window_extent(ren)
                        coll = w._buttons if kind == "radio" else w._checks
                        offs = coll.get_offsets()
                        try:
                            pts = w.ax.transAxes.transform(offs)
                        except Exception:
                            pts = offs
                        boxes = []
                        n_opt = len(w.labels)
                        half = max(8.0, ab.height / max(1, n_opt) / 2.0)
                        for i in range(n_opt):
                            oy = (float(pts[i][1]) if i < len(pts)
                                  else ab.y0 + ab.height * (1 - (i + 0.5) / n_opt))
                            boxes.append([round(ab.x0), round(ch - (oy + half)),
                                          round(ab.x1), round(ch - (oy - half))])
                        meta["boxes"] = boxes
            except Exception:
                pass

            # animation frame sequences (ticker)
            tick_intervals = []
            for ani in captured_anims:
                try:
                    if getattr(ani, "_save_count", None) is None:
                        ani._save_count = 40
                    if hasattr(ani, "_save_seq"):
                        ani._save_seq = []
                    import itertools
                    seq = list(itertools.islice(ani.new_saved_frame_seq(), 60))
                    if seq:
                        self.anims.append((ani, itertools.cycle(seq)))
                        if ani.interval:
                            tick_intervals.append(ani.interval / 1000.0)
                except Exception:
                    pass
            if tick_intervals:
                self._tick_interval = max(0.05, min(1.0, min(tick_intervals)))

            self.status = f"live ({len(self.figures)} figure(s), {len(self.widgets)} widget(s))"
        except Exception as exc:
            self.error = f"{type(exc).__name__}: {exc}"
            self.status = "failed to start"
        finally:
            self.ready.set()

    # -- ticker ---------------------------------------------------------------
    def _ticker(self):
        # wait for exec to finish before touching figures
        self.ready.wait(timeout=120)
        if not self.anims:
            return
        while not self._stop.is_set():
            if self.playing and self.anims and not self.error:
                with self.lock:
                    for ani, cyc in self.anims:
                        try:
                            ani._draw_frame(next(cyc))
                        except Exception:
                            pass
                    self.dirty = True
                    self.rev += 1
                # speed multiplier: every animation in this figure advances
                # together ("speed up the whole window"); 10ms floor keeps a
                # high multiplier from melting the CPU.
                time.sleep(max(0.01, self._tick_interval / max(0.1, self.speed)))
            else:
                time.sleep(0.25)

    # -- rendering --------------------------------------------------------------
    def figure_png(self, fi: int) -> bytes:
        # Check/claim the dirty render under the lock, then RELEASE the lock
        # before savefig: a 200ms+ render must not block click/slider events
        # or the animation ticker (user: "not properly responsive"). Python's
        # GIL serializes Agg's C draw, so a ticker frame can only interleave
        # between draw calls -- no exceptions (stress probe: 15 concurrent
        # savefigs while ticking at ~20Hz -> 0 errors).
        with self.lock:
            if fi >= len(self.figures):
                return b""
            key = fi
            if not self.dirty and key in self._png_cache:
                return self._png_cache[key]
            fig = self.figures[fi]
            self.dirty = False          # claim this render; later events re-dirty
        # savefig draws the figure internally (print_figure); an explicit
        # canvas.draw() before it used to DOUBLE every render.
        t0 = time.perf_counter()
        buf = io.BytesIO()
        fig.savefig(buf, format="png")
        png = buf.getvalue()
        cost_ms = (time.perf_counter() - t0) * 1000.0
        with self.lock:
            self._png_cache[key] = png
            prev = self._render_ms.get(key, cost_ms)
            self._render_ms[key] = 0.5 * prev + 0.5 * cost_ms
        return png

    # -- widget interaction (image space) ---------------------------------------
    def _hit_widget(self, x_img: float, y_img: float):
        """(widget_index, kind, option_index_or_None) under an image point;
        fine-grained radio/check rows first, then slider/button boxes."""
        for wi, (w, kind) in enumerate(self._widget_objs):
            if kind not in ("radio", "check"):
                continue
            for i, b in enumerate(self.widgets[wi].get("boxes", [])):
                if b[0] <= x_img <= b[2] and b[1] <= y_img <= b[3]:
                    return wi, kind, i
        for wi, (w, kind) in enumerate(self._widget_objs):
            if kind not in ("slider", "button"):
                continue
            b = self.widgets[wi].get("box")
            if b and b[0] <= x_img <= b[2] and b[1] <= y_img <= b[3]:
                return wi, kind, None
        return None, None, None

    def _set_slider_from_x(self, w, meta, x_img: float, y_img: float):
        """Map an image-space position to the slider value the way the GUI
        drag does: fraction along the track extent, valstep-snapped, clamped;
        set_val fires the user's on_changed callbacks."""
        m = meta.get("map") or {}
        try:
            lo_t, hi_t = float(m.get("min")), float(m.get("max"))
        except (TypeError, ValueError):
            return
        if hi_t <= lo_t:
            return
        if m.get("axis") == "y":
            ch = float(m.get("ch", 0.0))
            pos = ch - float(y_img)          # display y is bottom-up
        else:
            pos = float(x_img)
        frac = (pos - lo_t) / (hi_t - lo_t)
        frac = min(1.0, max(0.0, frac))
        lo, hi = float(w.valmin), float(w.valmax)
        val = lo + (hi - lo) * frac
        step = float(w.valstep) if w.valstep else None
        if step and step > 0:
            val = lo + round((val - lo) / step) * step
        val = min(hi, max(lo, val))
        w.set_val(round(val, 10))

    def _fire_button(self, w):
        from matplotlib.backend_bases import MouseEvent, MouseButton
        e = None
        try:
            if w.ax.figure is not None:
                e = MouseEvent("button_pressed", w.ax.figure.canvas, 0, 0,
                               button=MouseButton.LEFT)
        except Exception:
            e = None                          # handlers here ignore the event
        w._observers.process("clicked", e)

    # -- events -----------------------------------------------------------------
    def handle_event(self, ev: dict):
        with self.lock:
            kind = ev.get("kind")
            try:
                if kind == "transport":
                    self.playing = bool(ev.get("playing"))
                elif kind == "speed":
                    try:
                        self.speed = min(16.0, max(0.1, float(ev.get("value", 1.0))))
                    except (TypeError, ValueError):
                        pass
                elif kind == "hit":
                    # click routed by live.js hit-testing; the server
                    # re-checks the geometry (authoritative dispatch)
                    wi, wk, sub = self._hit_widget(float(ev.get("x", 0)),
                                                   float(ev.get("y", 0)))
                    if wk == "slider":
                        self._set_slider_from_x(self._widget_objs[wi][0],
                                                self.widgets[wi],
                                                float(ev.get("x", 0)),
                                                float(ev.get("y", 0)))
                    elif wk == "button":
                        self._fire_button(self._widget_objs[wi][0])
                    elif wk == "radio":
                        self._widget_objs[wi][0].set_active(int(sub))
                    elif wk == "check":
                        self._widget_objs[wi][0].set_active(int(sub))  # toggle
                    self.status = "live (interactive)"
                elif kind == "slider_drag":
                    wi = int(ev.get("id", -1))
                    if 0 <= wi < len(self._widget_objs) and self._widget_objs[wi][1] == "slider":
                        self._set_slider_from_x(self._widget_objs[wi][0],
                                                self.widgets[wi],
                                                float(ev.get("x", 0)),
                                                float(ev.get("y", 0)))
                        self.status = "live (interactive)"
                elif kind == "canvas_click":
                    # FigureCanvasAgg has no button_press_event helper (mpl
                    # 3.10 probe): synthesize the MouseEvent, attach data
                    # coords from the containing axes, and process the
                    # callback signal directly -- same path the GUI backends
                    # use, so mpl_connect("button_press_event") handlers
                    # (case10's physics fence) receive a real event.
                    from matplotlib.backend_bases import MouseEvent, MouseButton
                    fig = self.figures[int(ev.get("fig", 0))]
                    cw, ch = fig.canvas.get_width_height()
                    fx = float(ev.get("x", 0.0))
                    fy = float(ev.get("y", 0.0))
                    x, y = fx * cw, (1.0 - fy) * ch
                    e = MouseEvent("button_press_event", fig.canvas, x, y,
                                   button=MouseButton.LEFT)
                    xd = yd = None
                    for a in reversed(fig.axes):
                        if a.contains_point((x, y)):
                            xd, yd = a.transData.inverted().transform((x, y))
                            break
                    e._xdata, e._ydata = xd, yd
                    fig.canvas.callbacks.process("button_press_event", e)
                else:
                    wid = int(ev.get("id", -1))
                    if 0 <= wid < len(self._widget_objs):
                        w, wkind = self._widget_objs[wid]
                        if wkind == "slider":
                            w.set_val(float(ev.get("value", w.val)))
                        elif wkind == "button":
                            self._fire_button(w)
                        elif wkind == "radio":
                            w.set_active(int(ev.get("index", 0)))
                        elif wkind == "check":
                            w.set_active(int(ev.get("index", 0)))
                        elif wkind == "textbox":
                            w.set_val(str(ev.get("value", "")))
                        self.status = "live (interactive)"
            except Exception as exc:
                self.error = f"event {kind} failed: {type(exc).__name__}: {exc}"
            self.dirty = True
            self.rev += 1
        return {"ok": True, "rev": self.rev}

    def meta(self):
        with self.lock:
            # slider values are read live (the client shows the current knob
            # position); boxes/map ride along for image-space hit-testing
            widgets = []
            for wm, (w, kind) in zip(self.widgets, self._widget_objs):
                m = dict(wm)
                try:
                    if kind == "slider":
                        m["val"] = float(w.val)
                    elif kind == "radio":
                        m["active"] = int(w.index_selected or 0)
                    elif kind == "check":
                        m["status"] = [bool(s) for s in w.get_status()]
                except Exception:
                    pass
                widgets.append(m)
            sizes = []
            for fig in self.figures:
                try:
                    fw, fh = fig.canvas.get_width_height()
                except Exception:
                    fw = fh = 0
                sizes.append({"w": fw, "h": fh})
            return {
                "idx": self.idx,
                "status": self.status,
                "error": self.error,
                "playing": self.playing,
                "speed": self.speed,
                "anims": len(self.anims),
                "widgets": widgets,
                "figures": sizes,
                "render_ms": [round(self._render_ms.get(i, 0)) for i in range(len(sizes))],
            }

    def stop(self):
        self._stop.set()


# ---------------------------------------------------------------------------
# HTTP layer
# ---------------------------------------------------------------------------
class _Server:
    def __init__(self, html_path: Path, slots):
        self.html_path = html_path
        self.slots = slots
        self._html_cache = None

    def page(self) -> bytes:
        if self._html_cache is None:
            text = self.html_path.read_text(encoding="utf-8", errors="replace")
            inject = '<script src="/live.js"></script>\n'
            # rfind, NOT replace(..., 1): the FIRST "</body>" can sit inside a
            # script string literal (wb-viewer.js builds a new-tab document
            # containing '</body></html>'). Injecting there splices a
            # "</script>" into that script element, terminates it early and
            # leaks the rest of wb-viewer.js as visible code at the end of the
            # page (user-reported). The LAST occurrence is the real tag.
            idx = text.rfind("</body>")
            if idx >= 0:
                text = text[:idx] + inject + text[idx:]
            else:
                text += inject
            self._html_cache = text.encode("utf-8")
        return self._html_cache


def _discover_slots(html_path: Path):
    text = html_path.read_text(encoding="utf-8", errors="replace")
    sources = re.findall(r'data-live-src="([^"]+)"', text)
    slots = []
    for i, b64 in enumerate(sources):
        try:
            src = base64.b64decode(b64).decode("utf-8")
        except Exception:
            continue
        slots.append(LiveSlot(i, src))
    return slots


def _make_handler(server: _Server):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *a):          # quiet: this is a dev tool
            pass

        def _send(self, code, body, ctype="application/octet-stream"):
            if isinstance(body, str):
                body = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            try:
                self.wfile.write(body)
            except (BrokenPipeError, ConnectionResetError):
                pass

        def do_GET(self):
            path = self.path.split("?", 1)[0]
            if path in ("/", "/index.html"):
                return self._send(200, server.page(), "text/html; charset=utf-8")
            if path == "/live.js":
                return self._send(200, LIVE_JS, "text/javascript; charset=utf-8")
            if path == "/live/meta":
                # global slot list (live.js hydrates the panels from this)
                for s in server.slots:
                    s.ready.wait(timeout=0.2)
                out = {"slots": [s.meta() for s in server.slots]}
                return self._send(200, json.dumps(out), "application/json")
            m = re.match(r"^/live/(\d+)/(meta|rev|fig\.png)$", path)
            if m:
                idx, what = int(m.group(1)), m.group(2)
                if idx >= len(server.slots):
                    return self._send(404, "no such slot", "text/plain")
                slot = server.slots[idx]
                if what == "meta":
                    # wait briefly for exec so first paint has widgets
                    slot.ready.wait(timeout=0.2)
                    return self._send(200, json.dumps(slot.meta()), "application/json")
                if what == "rev":
                    return self._send(200, json.dumps({
                        "rev": slot.rev, "playing": slot.playing,
                        "status": slot.status, "error": slot.error,
                    }), "application/json")
                # fig.png
                qs = self.path.split("?", 1)[1] if "?" in self.path else ""
                params = dict(p.split("=", 1) for p in qs.split("&") if "=" in p)
                fi = int(params.get("f", "0"))
                png = slot.figure_png(fi)
                if not png:
                    return self._send(404, "no figure", "text/plain")
                return self._send(200, png, "image/png")
            return self._send(404, "not found", "text/plain")

        def do_POST(self):
            m = re.match(r"^/live/(\d+)/event$", self.path.split("?", 1)[0])
            if not m:
                return self._send(404, "not found", "text/plain")
            idx = int(m.group(1))
            if idx >= len(server.slots):
                return self._send(404, "no such slot", "text/plain")
            try:
                length = int(self.headers.get("Content-Length", "0"))
                ev = json.loads(self.rfile.read(length).decode("utf-8")) if length else {}
            except Exception:
                ev = {}
            result = server.slots[idx].handle_event(ev)
            return self._send(200, json.dumps(result), "application/json")

    return Handler


def serve(html_path: Path, port: int = 8765, auto_open: bool = True):
    """Build slots from the HTML, start the server, block until Ctrl+C."""
    slots = _discover_slots(html_path)
    if not slots:
        print("[serve_live] no live fences found -- was the HTML built with "
              "MD2PDF_LIVE=1 (compile.py --serve does this)?", file=sys.stderr)
        return 1
    server = _Server(html_path, slots)
    httpd = None
    for p in range(port, port + 10):
        try:
            httpd = ThreadingHTTPServer(("127.0.0.1", p), _make_handler(server))
            port = p
            break
        except OSError:
            continue
    if httpd is None:
        print(f"[serve_live] no free port in {port}..{port + 9}", file=sys.stderr)
        return 1
    httpd.daemon_threads = True

    url = f"http://127.0.0.1:{port}/"
    print(f"[serve_live] {len(slots)} live fence(s) running -- {url}")
    print("[serve_live] Ctrl+C to stop.")
    for s in slots:
        s.start()
    if auto_open:
        try:
            webbrowser.open(url)
        except Exception:
            pass
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[serve_live] stopping.")
    finally:
        for s in slots:
            s.stop()
        httpd.shutdown()
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Serve a whiteboard HTML build with live matplotlib fences.")
    ap.add_argument("html", help="path to the built whiteboard .html")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true", help="do not open a browser")
    a = ap.parse_args()
    try:
        sys.exit(serve(Path(a.html), a.port, auto_open=not a.no_open))
    except KeyboardInterrupt:
        sys.exit(130)