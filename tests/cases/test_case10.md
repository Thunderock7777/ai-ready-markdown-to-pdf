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