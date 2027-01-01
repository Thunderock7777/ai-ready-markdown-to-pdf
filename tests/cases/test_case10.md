```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 380" width="640" height="380">
  <defs>
    <clipPath id="mpl-plot-area">
      <rect x="75" y="45" width="480" height="260" />
    </clipPath>
  </defs>

  <!-- Figure background -->
  <rect x="0" y="0" width="640" height="380" fill="#ffffff" />

  <!-- Title -->
  <text x="315" y="28" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="14" font-weight="bold" fill="#111827">
    Matplotlib-Style Traveling Wave Animation
  </text>

  <!-- Plot background -->
  <rect x="75" y="45" width="480" height="260" fill="#ffffff" />

  <!-- Grid lines -->
  <g stroke="#d1d5db" stroke-width="0.8" stroke-dasharray="3,3">
    <!-- Horizontal grid -->
    <line x1="75" y1="85"  x2="555" y2="85" />
    <line x1="75" y1="130" x2="555" y2="130" />
    <line x1="75" y1="175" x2="555" y2="175" stroke="#9ca3af" stroke-dasharray="none" />
    <line x1="75" y1="220" x2="555" y2="220" />
    <line x1="75" y1="265" x2="555" y2="265" />
    <!-- Vertical grid -->
    <line x1="155" y1="45" x2="155" y2="305" />
    <line x1="235" y1="45" x2="235" y2="305" />
    <line x1="315" y1="45" x2="315" y2="305" />
    <line x1="395" y1="45" x2="395" y2="305" />
    <line x1="475" y1="45" x2="475" y2="305" />
  </g>

  <!-- Animated curves clipped strictly to the Matplotlib axes box -->
  <g clip-path="url(#mpl-plot-area)">
    <!-- Counter-propagating secondary wave: 0.5 sin(kx + wt), moving left -->
    <path
      d="M 75,175
         C 109,115 121,115 155,175 C 189,235 201,235 235,175
         C 269,115 281,115 315,175 C 349,235 361,235 395,175
         C 429,115 441,115 475,175 C 509,235 521,235 555,175
         C 589,115 601,115 635,175 C 669,235 681,235 715,175"
      fill="none" stroke="#ff7f0e" stroke-width="2" stroke-dasharray="6,4" opacity="0.85">
      <animateTransform
        attributeName="transform" type="translate"
        from="0 0" to="-160 0" dur="3s" repeatCount="indefinite" />
    </path>

    <!-- Primary wave: sin(kx - wt), moving right -->
    <path
      d="M -85,175
         C -51,55 -39,55 -5,175   C 29,295 41,295 75,175
         C 109,55 121,55 155,175  C 189,295 201,295 235,175
         C 269,55 281,55 315,175  C 349,295 361,295 395,175
         C 429,55 441,55 475,175  C 509,295 521,295 555,175"
      fill="none" stroke="#1f77b4" stroke-width="2.6" stroke-linejoin="round">
      <animateTransform
        attributeName="transform" type="translate"
        from="0 0" to="160 0" dur="3s" repeatCount="indefinite" />
    </path>

    <!-- Vertical oscillation stem + synchronized phase marker at x = 2π -->
    <line x1="235" y1="175" x2="235" y2="175" stroke="#d62728" stroke-width="1.6" stroke-dasharray="3,2">
      <animate
        attributeName="y2"
        values="175;265;175;85;175"
        keyTimes="0;0.25;0.5;0.75;1"
        calcMode="spline"
        keySplines="0.33 0.52 0.64 1; 0.36 0 0.67 0.48; 0.33 0.52 0.64 1; 0.36 0 0.67 0.48"
        dur="3s" repeatCount="indefinite" />
    </line>

    <circle cx="235" cy="175" r="5.5" fill="#d62728" stroke="#ffffff" stroke-width="1.5">
      <animate
        attributeName="cy"
        values="175;265;175;85;175"
        keyTimes="0;0.25;0.5;0.75;1"
        calcMode="spline"
        keySplines="0.33 0.52 0.64 1; 0.36 0 0.67 0.48; 0.33 0.52 0.64 1; 0.36 0 0.67 0.48"
        dur="3s" repeatCount="indefinite" />
    </circle>
  </g>

  <!-- Axes spines -->
  <rect x="75" y="45" width="480" height="260" fill="none" stroke="#111827" stroke-width="1.2" />

  <!-- Y-axis ticks & labels -->
  <g stroke="#111827" stroke-width="1">
    <line x1="70" y1="85"  x2="75" y2="85" />
    <line x1="70" y1="130" x2="75" y2="130" />
    <line x1="70" y1="175" x2="75" y2="175" />
    <line x1="70" y1="220" x2="75" y2="220" />
    <line x1="70" y1="265" x2="75" y2="265" />
  </g>
  <g font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#111827" text-anchor="end">
    <text x="65" y="89">1.0</text>
    <text x="65" y="134">0.5</text>
    <text x="65" y="179">0.0</text>
    <text x="65" y="224">-0.5</text>
    <text x="65" y="269">-1.0</text>
  </g>

  <!-- X-axis ticks & labels -->
  <g stroke="#111827" stroke-width="1">
    <line x1="75"  y1="305" x2="75"  y2="310" />
    <line x1="155" y1="305" x2="155" y2="310" />
    <line x1="235" y1="305" x2="235" y2="310" />
    <line x1="315" y1="305" x2="315" y2="310" />
    <line x1="395" y1="305" x2="395" y2="310" />
    <line x1="475" y1="305" x2="475" y2="310" />
    <line x1="555" y1="305" x2="555" y2="310" />
  </g>
  <g font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#111827" text-anchor="middle">
    <text x="75"  y="326">0</text>
    <text x="155" y="326">&#x03C0;</text>
    <text x="235" y="326">2&#x03C0;</text>
    <text x="315" y="326">3&#x03C0;</text>
    <text x="395" y="326">4&#x03C0;</text>
    <text x="475" y="326">5&#x03C0;</text>
    <text x="555" y="326">6&#x03C0;</text>
  </g>

  <!-- Axis titles -->
  <text x="315" y="356" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="12" fill="#111827">
    Position x (rad)
  </text>
  <text transform="translate(22,175) rotate(-90)" text-anchor="middle" font-family="DejaVu Sans, Arial, sans-serif" font-size="12" fill="#111827">
    Amplitude y(x, t)
  </text>

  <!-- Matplotlib-style legend box -->
  <g>
    <rect x="386" y="55" width="159" height="64" rx="4" fill="#ffffff" fill-opacity="0.92" stroke="#cccccc" stroke-width="1" />
    <line x1="396" y1="71" x2="420" y2="71" stroke="#1f77b4" stroke-width="2.5" />
    <text x="427" y="75" font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#111827">sin(kx &#x2212; &#x03C9;t)</text>

    <line x1="396" y1="89" x2="420" y2="89" stroke="#ff7f0e" stroke-width="2" stroke-dasharray="5,3" />
    <text x="427" y="93" font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#111827">0.5 sin(kx + &#x03C9;t)</text>

    <circle cx="408" cy="107" r="4" fill="#d62728" stroke="#ffffff" stroke-width="1" />
    <text x="427" y="111" font-family="DejaVu Sans, Arial, sans-serif" font-size="11" fill="#111827">Phase at x = 2&#x03C0;</text>
  </g>
</svg>
```

* **In any browser / Whiteboard HTML (` ```html `):** Both waves loop seamlessly in opposite directions using pure SVG SMIL (`<animateTransform>` / `<animate>`), with the red marker synchronized to the exact sinusoidal phase at $x = 2\pi$ and zero JavaScript.
* **In static PDF (` ```svg ` via `svglib`):** Presentation attributes and `<clipPath>` render the $t = 0$ frame cleanly as a static Matplotlib-styled vector figure while ignoring the `<animate>` tags[cite: 15].

```python
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x = np.linspace(0, 6 * np.pi, 600)
x0 = 2 * np.pi

fig, ax = plt.subplots(figsize=(6.4, 3.8), dpi=100)
ax.set_xlim(0, 6 * np.pi)
ax.set_ylim(-1.3, 1.3)
ax.set_xticks([i * np.pi for i in range(7)])
ax.set_xticklabels(["0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$", r"$5\pi$", r"$6\pi$"])
ax.set_yticks([-1.0, -0.5, 0.0, 0.5, 1.0])
ax.grid(True, linestyle="--", linewidth=0.7, alpha=0.6)
ax.axhline(0, color="#9ca3af", linewidth=0.8)
ax.set_xlabel("Position x (rad)")
ax.set_ylabel("Amplitude y(x, t)")
ax.set_title("Matplotlib Traveling Wave Animation", fontweight="bold")

line_right, = ax.plot([], [], color="#1f77b4", lw=2.4, label=r"$\sin(kx - \omega t)$")
line_left,  = ax.plot([], [], color="#ff7f0e", lw=2.0, ls="--", alpha=0.85, label=r"$0.5\sin(kx + \omega t)$")
stem_line,  = ax.plot([], [], color="#d62728", lw=1.5, ls=":")
marker_pt,  = ax.plot([], [], "o", color="#d62728", ms=7, mec="white", mew=1.2, label=r"Phase at $x = 2\pi$")
ax.legend(loc="upper right", framealpha=0.92, fontsize=9)
fig.tight_layout()


def init():
    line_right.set_data([], [])
    line_left.set_data([], [])
    stem_line.set_data([], [])
    marker_pt.set_data([], [])
    return line_right, line_left, stem_line, marker_pt


def update(phase):
    y_right = np.sin(x - phase)
    y_left = 0.5 * np.sin(x + phase)
    y0 = np.sin(x0 - phase)

    line_right.set_data(x, y_right)
    line_left.set_data(x, y_left)
    stem_line.set_data([x0, x0], [0.0, y0])
    marker_pt.set_data([x0], [y0])
    return line_right, line_left, stem_line, marker_pt


# 60 frames over [0, 2*pi) at 20 fps (interval=50 ms) -> seamless 3-second loop
frames = np.linspace(0, 2 * np.pi, 60, endpoint=False)
ani = FuncAnimation(fig, update, frames=frames, init_func=init, interval=50, blit=True)

# Export options (no ffmpeg required):
# ani.save("traveling_wave.gif", writer="pillow", fps=20)
# ani.save("traveling_wave.webp", writer="pillow", fps=20)
# Path("traveling_wave.html").write_text(ani.to_jshtml(fps=20, default_mode="loop"), encoding="utf-8")

plt.show()
```

* **Seamless loop & blitting:** Using `endpoint=False` avoids duplicating the $0$ and $2\pi$ frames, `init_func` prevents double-drawing frame `0`, and wrapping single-point coordinates as `[x0]` and `[y0]` avoids Matplotlib's sequence-input error.
* **Keep the `ani` reference:** Assigning `FuncAnimation(...)` to `ani` prevents Python from garbage-collecting the timer before rendering or saving.
* **Zero-`ffmpeg` exports:** Uncomment `writer="pillow"` for inline `.gif`/`.webp` output or `ani.to_jshtml(...)` for a standalone HTML player with play/pause and speed controls (default size cap is 20 MB via `rcParams["animation.embed_limit"]`).

For a visual walkthrough of building and updating plots step by step with `FuncAnimation`, check out this [Matplotlib FuncAnimation Plot Animation Tutorial](https://www.youtube.com/watch?v=CZHtWocvQdc).


Not with two `flowchart` headers—Mermaid only allows one diagram declaration per block, and putting a second `flowchart` line inside the same fence triggers a syntax error. You can, however, render two independent flowcharts inside **one** Mermaid block using two `subgraph` blocks (or simply two unconnected groups of nodes).

### Two Independent Flowcharts in One Block

Using `subgraph` keeps them visually separated, gives each a title, and lets each use its own `direction`:

```mermaid
flowchart LR
    subgraph Flow1["Pipeline A (Top-Down)"]
        direction TB
        A1[Input] --> A2{Valid?}
        A2 -->|Yes| A3[Compile]
        A2 -->|No| A4[Error]
    end

    subgraph Flow2["Pipeline B (Left-Right)"]
        direction LR
        B1[Start] --> B2[Process] --> B3[Done]
    end
```

* **Without borders/titles:** Drop the `subgraph` wrappers and just define two sets of nodes with distinct IDs (`A1 --> A2` and `B1 --> B2`); Mermaid lays out disconnected graphs next to each other in the same canvas.
* **Caveat for your pipeline:** Your `mermaid_command` compiles each fence to a single `<prefix>_1.pdf` file[cite: 9]. The `subgraph` trick produces **one combined image** containing both flowcharts—if you want two separate figures with independent captions or page breaks, split them into two separate `mermaid` fences.
```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button

x = np.linspace(0, 6 * np.pi, 600)
x0 = 2 * np.pi
dt = 0.03  # seconds per frame (matches interval=30 ms)

# Initial parameters
init_amp = 1.0
init_k = 1.0
init_omega = 2.0
state = {"phase": 0.0, "running": True}

fig, ax = plt.subplots(figsize=(7.2, 5.0))
fig.subplots_adjust(left=0.12, right=0.95, top=0.90, bottom=0.28)

y_init = init_amp * np.sin(init_k * x)
y0_init = init_amp * np.sin(init_k * x0)
(line,) = ax.plot(x, y_init, color="#1f77b4", lw=2.4, label=r"$A\sin(kx - \phi)$")
(stem,) = ax.plot([x0, x0], [0.0, y0_init], color="#d62728", lw=1.5, ls=":")
(marker,) = ax.plot([x0], [y0_init], "o", color="#d62728", ms=7, mec="white", mew=1.2, label=r"Phase at $x = 2\pi$")

ax.set_xlim(0, 6 * np.pi)
ax.set_ylim(-2.2, 2.2)
ax.set_xticks([i * np.pi for i in range(7)])
ax.set_xticklabels(["0", r"$\pi$", r"$2\pi$", r"$3\pi$", r"$4\pi$", r"$5\pi$", r"$6\pi$"])
ax.grid(True, linestyle="--", alpha=0.5)
ax.axhline(0, color="#9ca3af", lw=0.8)
ax.set_xlabel("Position x (rad)")
ax.set_ylabel("Amplitude y(x, t)")
ax.set_title("Interactive Traveling Wave Animation", fontweight="bold")
ax.legend(loc="upper right")

# Sliders and Play/Pause button
ax_amp = fig.add_axes([0.16, 0.16, 0.62, 0.03])
ax_k   = fig.add_axes([0.16, 0.11, 0.62, 0.03])
ax_w   = fig.add_axes([0.16, 0.06, 0.62, 0.03])
ax_btn = fig.add_axes([0.82, 0.06, 0.13, 0.13])

s_amp = Slider(ax_amp, "Amplitude A", 0.1, 2.0, valinit=init_amp)
s_k   = Slider(ax_k,   "Wavenumber k", 0.25, 3.0, valinit=init_k)
s_w   = Slider(ax_w,   "Speed ω", -6.0, 6.0, valinit=init_omega)
btn   = Button(ax_btn, "Pause")


def redraw():
    A = s_amp.val
    k = s_k.val
    phi = state["phase"]
    y = A * np.sin(k * x - phi)
    y0 = A * np.sin(k * x0 - phi)
    line.set_ydata(y)
    stem.set_data([x0, x0], [0.0, y0])
    marker.set_data([x0], [y0])


def update(_frame):
    if state["running"]:
        state["phase"] = (state["phase"] + s_w.val * dt) % (2 * np.pi)
        redraw()
    return (line, stem, marker)


def on_slider(_val):
    redraw()
    fig.canvas.draw_idle()


def toggle_play(_event):
    state["running"] = not state["running"]
    btn.label.set_text("Pause" if state["running"] else "Play")
    fig.canvas.draw_idle()


s_amp.on_changed(on_slider)
s_k.on_changed(on_slider)
s_w.on_changed(on_slider)
btn.on_clicked(toggle_play)

# blit=False prevents slider/button redraw glitches across desktop backends
ani = FuncAnimation(fig, update, interval=int(dt * 1000), blit=False, cache_frame_data=False)

plt.show()
```

A **Driven, Damped Nonlinear Pendulum** control lab ($\ddot{\theta} + \gamma\dot{\theta} + \omega_0^2 \sin\theta = F\cos\phi_d$) using an RK4 integrator, live phase-space portrait, stroboscopic Poincaré section, and clickable initial conditions:

```python
from collections import deque
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Slider, Button, RadioButtons, CheckButtons

# --- Presets: (F, omega_d, gamma, omega0_sq, theta0, omega0) ---
PRESETS = {
    "Harmonic": (0.00, 0.667, 0.00, 1.00, 1.20, 0.00),
    "Damped":   (0.00, 0.667, 0.25, 1.00, 2.50, 0.00),
    "Period-2": (1.07, 0.667, 0.50, 1.00, 0.20, 0.00),
    "Chaos":    (1.15, 0.667, 0.50, 1.00, 0.20, 0.00),
}

DT_SUB = 0.02      # fixed RK4 substep (s)
SUBSTEPS_BASE = 3  # substeps per frame at 1.0x speed
TWO_PI = 2.0 * np.pi

state = {
    "t": 0.0,
    "theta": 0.20,
    "omega": 0.00,
    "phi_d": 0.00,        # integrated drive phase (no jumps when dragging omega_d)
    "running": True,
    "plot_mode": "angle", # "angle" or "energy"
    "preset": "Chaos",
    "show_vectors": True,
    "show_trail": True,
    "show_poincare": True,
    "wrap_theta": True,
}

# Rolling buffers (bounded memory for long runs)
bob_trail_x = deque(maxlen=140)
bob_trail_y = deque(maxlen=140)
phase_th    = deque(maxlen=2000)
phase_om    = deque(maxlen=2000)
poinc_th    = deque(maxlen=500)
poinc_om    = deque(maxlen=500)
ts_t        = deque(maxlen=600)
ts_th       = deque(maxlen=600)
ts_om       = deque(maxlen=600)
ts_K        = deque(maxlen=600)
ts_U        = deque(maxlen=600)
ts_E        = deque(maxlen=600)


def wrap_angle(th):
    return (th + np.pi) % TWO_PI - np.pi


def break_wraps(th_seq, om_seq):
    """Insert NaN at +-pi branch cuts so phase trajectories don't draw horizontal slashes."""
    if len(th_seq) < 2:
        return np.asarray(th_seq, dtype=float), np.asarray(om_seq, dtype=float)
    th = np.asarray(th_seq, dtype=float)
    om = np.asarray(om_seq, dtype=float)
    jumps = np.where(np.abs(np.diff(th)) > np.pi)[0] + 1
    if len(jumps) == 0:
        return th, om
    return np.insert(th, jumps, np.nan), np.insert(om, jumps, np.nan)


def deriv(th, om, phi, F, gam, w0_sq):
    return om, -gam * om - w0_sq * np.sin(th) + F * np.cos(phi)


def rk4_step(h, F, wd, gam, w0_sq):
    th, om, phi = state["theta"], state["omega"], state["phi_d"]
    k1_th, k1_om = deriv(th, om, phi, F, gam, w0_sq)
    k2_th, k2_om = deriv(th + 0.5 * h * k1_th, om + 0.5 * h * k1_om, phi + 0.5 * h * wd, F, gam, w0_sq)
    k3_th, k3_om = deriv(th + 0.5 * h * k2_th, om + 0.5 * h * k2_om, phi + 0.5 * h * wd, F, gam, w0_sq)
    k4_th, k4_om = deriv(th + h * k3_th, om + h * k3_om, phi + h * wd, F, gam, w0_sq)

    th_new = th + (h / 6.0) * (k1_th + 2.0 * k2_th + 2.0 * k3_th + k4_th)
    om_new = om + (h / 6.0) * (k1_om + 2.0 * k2_om + 2.0 * k3_om + k4_om)
    phi_new = phi + h * wd

    # Stroboscopic Poincare sampling at exact drive-period crossings (phi_d = 2*pi*n)
    if F > 1e-6 and wd > 1e-6:
        n_old = int(np.floor(phi / TWO_PI))
        n_new = int(np.floor(phi_new / TWO_PI))
        if n_new > n_old:
            alpha = (n_new * TWO_PI - phi) / (phi_new - phi)
            poinc_th.append(th + alpha * (th_new - th))
            poinc_om.append(om + alpha * (om_new - om))

    state["t"] += h
    state["theta"] = th_new
    state["omega"] = om_new
    state["phi_d"] = phi_new


def record_sample(w0_sq):
    th, om, t = state["theta"], state["omega"], state["t"]
    bob_trail_x.append(np.sin(th))
    bob_trail_y.append(-np.cos(th))
    phase_th.append(th)
    phase_om.append(om)
    ts_t.append(t)
    ts_th.append(wrap_angle(th))
    ts_om.append(om)
    K = 0.5 * om * om
    U = w0_sq * (1.0 - np.cos(th))
    ts_K.append(K)
    ts_U.append(U)
    ts_E.append(K + U)


def clear_traces():
    for buf in (bob_trail_x, bob_trail_y, phase_th, phase_om, poinc_th, poinc_om,
                ts_t, ts_th, ts_om, ts_K, ts_U, ts_E):
        buf.clear()
    record_sample(s_w0.val)


# --- Figure and 3-Panel Dashboard ---
fig = plt.figure(figsize=(12.6, 7.2))
fig.suptitle("Driven Damped Nonlinear Pendulum — Phase Space & Chaos Lab",
             fontsize=13, fontweight="bold", y=0.97)

ax_pend  = fig.add_axes([0.04, 0.41, 0.27, 0.49])
ax_phase = fig.add_axes([0.37, 0.41, 0.30, 0.49])
ax_time  = fig.add_axes([0.73, 0.41, 0.24, 0.49])

# Panel 1: Real-space pendulum
ax_pend.set_xlim(-1.55, 1.55)
ax_pend.set_ylim(-1.55, 1.55)
ax_pend.set_aspect("equal")
ax_pend.grid(True, ls="--", alpha=0.4)
ax_pend.set_title("Real Space (Bob, Trail & Vectors)")
circle_guide = plt.Circle((0, 0), 1.0, fill=False, ls=":", color="#9ca3af", lw=1.0)
ax_pend.add_patch(circle_guide)
(trail_line,) = ax_pend.plot([], [], color="#93c5fd", lw=1.4, alpha=0.75)
(rod_line,)   = ax_pend.plot([], [], color="#111827", lw=2.6)
(pivot_pt,)   = ax_pend.plot([0], [0], "o", color="#374151", ms=6, zorder=5)
(bob_pt,)     = ax_pend.plot([], [], "o", color="#1d4ed8", ms=12, mec="white", mew=1.5, zorder=6)

q_vel = ax_pend.quiver([0], [0], [0], [0], angles="xy", scale_units="xy", scale=1.0,
                       color="#059669", width=0.014, label="Velocity", zorder=7)
q_acc = ax_pend.quiver([0], [0], [0], [0], angles="xy", scale_units="xy", scale=1.0,
                       color="#dc2626", width=0.014, label="Tangential accel.", zorder=7)
readout_txt = ax_pend.text(0.03, 0.96, "", transform=ax_pend.transAxes,
                           va="top", fontsize=8.5, family="monospace",
                           bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#d1d5db", alpha=0.9))
ax_pend.legend(loc="lower right", fontsize=8, framealpha=0.85)

# Panel 2: Phase Space (clickable to set initial conditions)
ax_phase.set_xlim(-np.pi - 0.15, np.pi + 0.15)
ax_phase.set_ylim(-3.6, 3.6)
ax_phase.set_xticks([-np.pi, -np.pi / 2, 0, np.pi / 2, np.pi])
ax_phase.set_xticklabels([r"$-\pi$", r"$-\pi/2$", "0", r"$\pi/2$", r"$\pi$"])
ax_phase.set_xlabel(r"Angle $\theta$ (rad)")
ax_phase.set_ylabel(r"Angular velocity $\omega$ (rad/s)")
ax_phase.set_title("Phase Space (Click to Drop State)")
ax_phase.grid(True, ls="--", alpha=0.45)
(phase_line,) = ax_phase.plot([], [], color="#2563eb", lw=1.1, alpha=0.75, label="Trajectory")
(poinc_pts,)  = ax_phase.plot([], [], ".", color="#dc2626", ms=5.5, alpha=0.9, label="Poincaré")
(phase_now,)  = ax_phase.plot([], [], "o", color="#111827", ms=6.5, mec="white", mew=1.0, zorder=6)
ax_phase.legend(loc="upper right", fontsize=8, framealpha=0.85)

# Panel 3: Time Series / Energy
ax_time.set_xlabel("Time t (s)")
ax_time.set_ylabel("Value")
ax_time.set_title(r"Time Series: $\theta(t), \omega(t)$")
ax_time.grid(True, ls="--", alpha=0.45)
(line_ts1,) = ax_time.plot([], [], color="#2563eb", lw=1.5, label=r"$\theta$")
(line_ts2,) = ax_time.plot([], [], color="#ea580c", lw=1.3, label=r"$\omega$")
(line_ts3,) = ax_time.plot([], [], color="#111827", lw=1.6, ls="--", label="E")
line_ts3.set_visible(False)
leg_time = ax_time.legend(loc="upper right", fontsize=8, framealpha=0.85)

# --- Bottom Control Deck ---
F0, wd0, gam0, w0_0, th0, om0 = PRESETS[state["preset"]]
state["theta"], state["omega"] = th0, om0

s_F   = Slider(fig.add_axes([0.11, 0.27, 0.34, 0.03]), "Drive F",     0.0,  2.5, valinit=F0,   valstep=0.01)
s_wd  = Slider(fig.add_axes([0.11, 0.22, 0.34, 0.03]), "Drive ω_d",   0.1,  2.5, valinit=wd0,  valstep=0.005)
s_gam = Slider(fig.add_axes([0.11, 0.17, 0.34, 0.03]), "Damping γ",   0.0,  1.5, valinit=gam0, valstep=0.01)
s_w0  = Slider(fig.add_axes([0.11, 0.12, 0.34, 0.03]), "Gravity ω₀²", 0.2,  3.0, valinit=w0_0, valstep=0.05)
s_spd = Slider(fig.add_axes([0.11, 0.07, 0.34, 0.03]), "Sim Speed",   0.25, 4.0, valinit=1.0,  valstep=0.25)

ax_radio = fig.add_axes([0.49, 0.07, 0.13, 0.23])
ax_radio.set_title("Regime Presets", fontsize=9)
radio = RadioButtons(ax_radio, list(PRESETS.keys()), active=list(PRESETS.keys()).index(state["preset"]))

ax_check = fig.add_axes([0.64, 0.07, 0.14, 0.23])
ax_check.set_title("Overlays", fontsize=9)
checks = CheckButtons(
    ax_check,
    ["Vectors", "Trail", "Poincaré", "Wrap θ"],
    [state["show_vectors"], state["show_trail"], state["show_poincare"], state["wrap_theta"]],
)

btn_play  = Button(fig.add_axes([0.80, 0.24, 0.08, 0.06]), "Pause")
btn_step  = Button(fig.add_axes([0.89, 0.24, 0.08, 0.06]), "Step")
btn_kick  = Button(fig.add_axes([0.80, 0.16, 0.08, 0.06]), "Kick +ω")
btn_clear = Button(fig.add_axes([0.89, 0.16, 0.08, 0.06]), "Clear")
btn_reset = Button(fig.add_axes([0.80, 0.08, 0.08, 0.06]), "Reset")
btn_mode  = Button(fig.add_axes([0.89, 0.08, 0.08, 0.06]), "Show E(t)")


def sync_artists():
    th, om, t = state["theta"], state["omega"], state["t"]
    F, gam, w0_sq = s_F.val, s_gam.val, s_w0.val
    x, y = np.sin(th), -np.cos(th)
    _, alpha_t = deriv(th, om, state["phi_d"], F, gam, w0_sq)

    # Real-space pendulum & vectors
    rod_line.set_data([0.0, x], [0.0, y])
    bob_pt.set_data([x], [y])
    trail_line.set_visible(state["show_trail"])
    if state["show_trail"]:
        trail_line.set_data(bob_trail_x, bob_trail_y)

    q_vel.set_visible(state["show_vectors"])
    q_acc.set_visible(state["show_vectors"])
    if state["show_vectors"]:
        ex, ey = np.cos(th), np.sin(th)
        v_scale, a_scale = 0.28, 0.28
        q_vel.set_offsets(np.array([[x, y]]))
        q_vel.set_UVC([v_scale * om * ex], [v_scale * om * ey])
        q_acc.set_offsets(np.array([[x, y]]))
        q_acc.set_UVC([a_scale * alpha_t * ex], [a_scale * alpha_t * ey])

    E = 0.5 * om * om + w0_sq * (1.0 - np.cos(th))
    readout_txt.set_text(
        f"t = {t:6.2f} s\n"
        f"θ = {wrap_angle(th):+6.3f} rad\n"
        f"ω = {om:+6.3f} rad/s\n"
        f"E = {E:6.3f} J"
    )

    # Phase space
    if state["wrap_theta"]:
        px, py = break_wraps([wrap_angle(v) for v in phase_th], phase_om)
        ax_phase.set_xlim(-np.pi - 0.15, np.pi + 0.15)
        now_x = wrap_angle(th)
        pc_x = [wrap_angle(v) for v in poinc_th]
    else:
        px, py = np.asarray(phase_th, dtype=float), np.asarray(phase_om, dtype=float)
        ax_phase.set_xlim(th - 4.0 * np.pi, th + 4.0 * np.pi)
        now_x = th
        pc_x = list(poinc_th)

    phase_line.set_data(px, py)
    phase_now.set_data([now_x], [om])
    poinc_pts.set_visible(state["show_poincare"])
    if state["show_poincare"]:
        poinc_pts.set_data(pc_x, poinc_om)

    y_peak = max(3.6, (max(abs(v) for v in phase_om) + 0.5) if phase_om else 3.6)
    ax_phase.set_ylim(-y_peak, y_peak)

    # Time series / energy panel
    if ts_t:
        t_hi = max(12.0, ts_t[-1])
        ax_time.set_xlim(max(0.0, t_hi - 18.0), t_hi + 0.5)
        if state["plot_mode"] == "angle":
            line_ts1.set_data(ts_t, ts_th)
            line_ts2.set_data(ts_t, ts_om)
            line_ts3.set_visible(False)
            lim = max(3.5, max(abs(v) for v in ts_om) + 0.4)
            ax_time.set_ylim(-lim, lim)
        else:
            line_ts1.set_data(ts_t, ts_K)
            line_ts2.set_data(ts_t, ts_U)
            line_ts3.set_data(ts_t, ts_E)
            line_ts3.set_visible(True)
            emax = max(2.5, max(ts_E) * 1.15)
            ax_time.set_ylim(-0.1, emax)


def apply_preset(label):
    state["preset"] = label
    F, wd, gam, w0_sq, th_init, om_init = PRESETS[label]
    s_F.set_val(F)
    s_wd.set_val(wd)
    s_gam.set_val(gam)
    s_w0.set_val(w0_sq)
    state["t"] = 0.0
    state["phi_d"] = 0.0
    state["theta"] = th_init
    state["omega"] = om_init
    clear_traces()
    sync_artists()
    fig.canvas.draw_idle()


def on_check(label):
    mapping = {
        "Vectors":  "show_vectors",
        "Trail":    "show_trail",
        "Poincaré": "show_poincare",
        "Wrap θ":   "wrap_theta",
    }
    key = mapping[label]
    state[key] = not state[key]
    sync_artists()
    fig.canvas.draw_idle()


def on_play(_event):
    state["running"] = not state["running"]
    btn_play.label.set_text("Pause" if state["running"] else "Play")
    fig.canvas.draw_idle()


def on_step(_event):
    state["running"] = False
    btn_play.label.set_text("Play")
    for _ in range(SUBSTEPS_BASE):
        rk4_step(DT_SUB, s_F.val, s_wd.val, s_gam.val, s_w0.val)
    record_sample(s_w0.val)
    sync_artists()
    fig.canvas.draw_idle()


def on_kick(_event):
    state["omega"] += 1.2
    record_sample(s_w0.val)
    sync_artists()
    fig.canvas.draw_idle()


def on_clear(_event):
    clear_traces()
    sync_artists()
    fig.canvas.draw_idle()


def on_reset(_event):
    apply_preset(state["preset"])


def on_toggle_mode(_event):
    global leg_time
    if state["plot_mode"] == "angle":
        state["plot_mode"] = "energy"
        btn_mode.label.set_text("Show θ/ω")
        ax_time.set_title("Mechanical Energy: K, U, E")
        line_ts1.set_label("K (kinetic)")
        line_ts2.set_label("U (potential)")
        line_ts3.set_label("E = K + U")
        line_ts3.set_visible(True)
    else:
        state["plot_mode"] = "angle"
        btn_mode.label.set_text("Show E(t)")
        ax_time.set_title(r"Time Series: $\theta(t), \omega(t)$")
        line_ts1.set_label(r"$\theta$")
        line_ts2.set_label(r"$\omega$")
        line_ts3.set_visible(False)
    leg_time.remove()
    leg_time = ax_time.legend(loc="upper right", fontsize=8, framealpha=0.85)
    sync_artists()
    fig.canvas.draw_idle()


def on_canvas_click(event):
    if event.inaxes is ax_phase and event.xdata is not None and event.ydata is not None:
        state["theta"] = float(event.xdata)
        state["omega"] = float(event.ydata)
        state["t"] = 0.0
        state["phi_d"] = 0.0
        clear_traces()
        sync_artists()
        fig.canvas.draw_idle()


def update(_frame):
    if state["running"]:
        n_sub = max(1, int(round(SUBSTEPS_BASE * s_spd.val)))
        for _ in range(n_sub):
            rk4_step(DT_SUB, s_F.val, s_wd.val, s_gam.val, s_w0.val)
        record_sample(s_w0.val)
        sync_artists()
    return ()


radio.on_clicked(apply_preset)
checks.on_clicked(on_check)
btn_play.on_clicked(on_play)
btn_step.on_clicked(on_step)
btn_kick.on_clicked(on_kick)
btn_clear.on_clicked(on_clear)
btn_reset.on_clicked(on_reset)
btn_mode.on_clicked(on_toggle_mode)
fig.canvas.mpl_connect("button_press_event", on_canvas_click)

# Initial sample & draw
record_sample(s_w0.val)
sync_artists()

ani = FuncAnimation(fig, update, interval=25, blit=False, cache_frame_data=False)
plt.show()
```

* **Physics controls:** Five live sliders adjust drive amplitude $F$, drive frequency $\omega_d$, damping $\gamma$, natural frequency squared $\omega_0^2 = g/L$, and simulation speed without resetting or causing drive-phase discontinuities.
* **Regime presets (`RadioButtons`):** Jump straight between energy-conserving **Harmonic**, decaying **Damped**, **Period-2** subharmonic doubling, and the **Chaos** strange attractor ($F = 1.15, \gamma = 0.5, \omega_d = 0.667$).
* **Interactive state injection:** Click anywhere inside the **Phase Space** plot to drop the pendulum at that exact $(\theta_0, \omega_0)$ coordinate, or hit **Kick +$\omega$** mid-run to push it over the top into continuous rotation.
* **Live analysis toggles:** Switch the right panel between $\theta(t)/\omega(t)$ and mechanical energy ($K, U, E$), step frame-by-frame while paused, and toggle velocity/tangential-acceleration vectors, fading bob trail, stroboscopic **Poincaré** dots (interpolated at exact $2\pi n$ drive crossings), and $\theta \in [-\pi, \pi]$ branch-cut wrapping.