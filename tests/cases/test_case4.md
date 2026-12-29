```yaml
title: "Quantum Mechanics"
author: "GATE_NOTES"
date: ""
toc: true
fontsize: 10pt
```

```latex_unv
\pagestyle{plain}
```
# GATE 2027 Physics — Section 3: Quantum Mechanics

## Part 01: Basic Ideas of Quantum Mechanics & Uncertainty Principle
**Syllabus Keywords Covered:** Wave–particle duality (de Broglie hypothesis, phase vs. group velocity packets, double-slit interference with matter waves, probability amplitude and Born statistical interpretation ($\psi^*\psi = |\psi|^2$), normalization, probability current density); Observables and expectation values (Hermitian operators representing physical observables, expectation values $\langle \hat{A} \rangle$, time evolution of expectation values / Ehrenfest's theorem); Uncertainty principle (position–momentum $\Delta x\,\Delta p \ge \hbar/2$ and energy–time $\Delta E\,\Delta t \ge \hbar/2$, generalized Robertson–Schrödinger uncertainty relation, minimum-uncertainty Gaussian wave packets).

> **Opening Question (From Previous Part):** Why does classical physics fail at the atomic scale, and how do we mathematically describe matter when particles behave like waves?

---

### 01.1 Wave–Particle Duality, Wave Packets & Born Interpretation

**Guiding Question:** If a particle like an electron has a wavelength, what exactly is "waving," how fast does a localized particle move, and how is probability conserved?

**Plain-Language Idea:**
At microscopic scales, matter behaves like both a particle and a wave. A single pure wave spreads across all of space, so to represent a localized particle we superpose many waves with slightly different wavelengths to form a localized "wave packet." The square of the wave's height at any point tells us the probability of finding the particle there, and probability flows smoothly like a fluid without ever being created or destroyed.

**Core Math, Conditions & Limits:**
- **de Broglie Hypothesis:** A particle of momentum $p$ and energy $E$ has an associated wavelength $\lambda$ and angular frequency $\omega$:

  $$
  p = \frac{h}{\lambda} = \hbar k, \qquad E = h\nu = \hbar\omega
  $$

  where $h$ is Planck's constant, $\hbar = h/(2\pi)$, $k = 2\pi/\lambda$ is the wavenumber, and $\nu$ is frequency.
- **Phase vs. Group Velocity (Wave Packets):** A localized wave packet $\psi(x,t) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty} \phi(k) e^{i(kx - \omega(k)t)}\,dk$ has two distinct speeds:

  $$
  v_p = \frac{\omega}{k}, \qquad v_g = \left.\frac{d\omega}{dk}\right|_{k_0} = \left.\frac{dE}{dp}\right|_{p_0}
  $$

  where $\phi(k)$ is the momentum-space amplitude peaked around $k_0$. For a non-relativistic free particle ($E = p^2/2m = \hbar^2 k^2/2m$), $v_p = \frac{E}{p} = \frac{\hbar k}{2m} = \frac{v}{2}$, while $v_g = \frac{\hbar k}{m} = v$ (the actual particle velocity).

  - **Momentum-Space vs. Position-Space:** $\phi(k)$ and $\psi(x,t)$ are two representations of the same state. In momentum space, $\phi(k)$ is the spectral weight (ingredient list) across wavenumbers $k = p/\hbar$; in position space, those plane waves interfere constructively at $x_0$ and destructively elsewhere to form the localized packet moving at $v_g = d\omega/dk|_{k_0}$. A single $k_0$ gives an unlocalized plane wave, whereas a narrow nonzero spread $\Delta k > 0$ localizes the particle without rapid dispersion, with normalization $\int |\phi(k)|^2\,dk = 1$ locking peak height to width ($|\phi(k_0)| \approx 1/\sqrt{\Delta k}$).

| Property | Momentum-Space ($\phi(k)$) | Position-Space ($\psi(x,t)$) |
| :--- | :--- | :--- |
| **Axis & Meaning** | Wavenumber $k$ ($p = \hbar k$); spectral weights | Position $x$; localized probability amplitude |
| **Interference** | None (lists component amplitudes) | Constructive at packet center, destructive in tails |

- **Double-Slit Matter-Wave Interference:** When a particle passes through two slits, total probability amplitude is $\psi = \psi_1 + \psi_2$. The detected intensity is:

  $$
  |\psi|^2 = |\psi_1|^2 + |\psi_2|^2 + 2\,\text{Re}(\psi_1^*\psi_2)
  $$

  The cross term $2\,\text{Re}(\psi_1^*\psi_2)$ produces interference fringes; measuring which slit the particle enters destroys coherence and removes the cross term.
- **Born Statistical Interpretation & Normalization:** $|\psi(\mathbf{r},t)|^2\,d^3r = \psi^*\psi\,d^3r$ is the probability of finding the particle in volume $d^3r$ at time $t$. A physical bound state must be normalizable:

  $$
  \int_{-\infty}^{\infty} |\psi(\mathbf{r},t)|^2\,d^3r = 1
  $$

  - **Physical Bound State vs. Plane Wave:** A **bound state** has $E < V(\pm\infty)$, so the particle is spatially confined with exponential decay outside the binding region, zero net probability current, and a discrete energy spectrum; normalization $\int |\psi|^2\,d^3r = 1$ requires $\psi$ to be finite, single-valued, and continuous everywhere.
  - **Free Particle (Plane Wave vs. Wave Packet):** An idealized monochromatic plane wave $\Psi_k(x,t) = A e^{i(kx - \omega t)}$ has uniform density $|A|^2$, so $\int_{-\infty}^{\infty} |\Psi_k|^2\,dx = \infty$ (non-normalizable, $\Delta p = 0 \implies \Delta x = \infty$). A physically realizable free particle is a localized wave packet $\Psi(x,t) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty} \phi(k)e^{i(kx - \frac{\hbar k^2}{2m}t)}\,dk$, which decays at $\pm\infty$ and normalizes to $1$.
- **Probability Current Density & Continuity Equation:** From the time-dependent Schrödinger equation $i\hbar\frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi + V\psi$ and its complex conjugate (for real $V$), subtracting gives local probability conservation:

  $$
  \frac{\partial \rho}{\partial t} + \nabla\cdot\mathbf{j} = 0, \qquad \rho = |\psi|^2, \qquad \mathbf{j} = \frac{\hbar}{2mi}\left(\psi^*\nabla\psi - \psi\nabla\psi^*\right) = \frac{\hbar}{m}\,\text{Im}(\psi^*\nabla\psi)
  $$

- **Validity & Limits:** For a real wavefunction $\psi(x)$ (such as any 1D bound stationary state), $\psi^*\nabla\psi$ is real, so $\mathbf{j} = \mathbf{0}$. For a plane wave $Ae^{ikx}$, $j = \frac{\hbar k}{m}|A|^2 = v|A|^2$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-8.0, 12.0, 1200)
sigma = 1.6
k0 = 3.5

# Snapshot at t = 0 and shifted snapshot at t = t1 (v_g = 2 * v_p)
env0 = np.exp(-x**2 / (4.0 * sigma**2))
psi0 = env0 * np.cos(k0 * x)

x_g = 4.5
x_p = 2.25
env1 = np.exp(-(x - x_g)**2 / (4.0 * sigma**2))
psi1 = env1 * np.cos(k0 * (x - x_p))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.5, 4.8), sharex=True)

ax1.plot(x, psi0, color='black', linestyle='-', lw=1.2, label=r'$\mathrm{Re}\,\psi(x,0)$')
ax1.plot(x, env0, color='#555555', linestyle='--', lw=1.4, label=r'Envelope $\pm|\psi(x,0)|$')
ax1.plot(x, -env0, color='#555555', linestyle='--', lw=1.4)
ax1.axvline(0.0, color='#777777', linestyle=':', lw=1.0)
ax1.annotate(r'Peak at $x=0$', xy=(0.0, 1.0), xytext=(12, -4),
             textcoords='offset points', fontsize=8.5)
ax1.set_ylabel(r'$\psi(x,0)$')
ax1.set_title(r'Gaussian Wave Packet: Group Velocity $v_g$ vs. Phase Velocity $v_p = v_g/2$')
ax1.legend(loc='upper right', fontsize=8)
ax1.set_ylim(-1.35, 1.45)
ax1.grid(True, linestyle=':', alpha=0.6)

ax2.plot(x, psi1, color='black', linestyle='-', lw=1.2, label=r'$\mathrm{Re}\,\psi(x,t_1)$')
ax2.plot(x, env1, color='#555555', linestyle='--', lw=1.4, label=r'Envelope ($v_g t_1$)')
ax2.plot(x, -env1, color='#555555', linestyle='--', lw=1.4)
ax2.axvline(x_g, color='black', linestyle='-.', lw=1.1)
ax2.axvline(x_p, color='#666666', linestyle=':', lw=1.2)
ax2.annotate(r'Envelope peak ($v_g t_1$)', xy=(x_g, 1.02), xytext=(10, 6),
             textcoords='offset points', fontsize=8,
             arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax2.annotate(r'Carrier crest ($v_p t_1$)', xy=(x_p, 0.25), xytext=(-85, 18),
             textcoords='offset points', fontsize=8,
             arrowprops=dict(arrowstyle='->', color='#555555', lw=0.8))
ax2.set_xlabel(r'Position $x$')
ax2.set_ylabel(r'$\psi(x,t_1)$')
ax2.set_xlim(-8.0, 12.0)
ax2.set_ylim(-1.35, 1.55)
ax2.legend(loc='upper left', fontsize=8)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

*Wave-packet snapshots showing that the Gaussian envelope advances at the group velocity $v_g$, moving twice as fast as the internal carrier crests ($v_p = v_g/2$) for a non-relativistic free particle.*

**GATE Exam Focus & Traps:**
- **Phase vs. Group Velocity Trap:** For a non-relativistic free particle, $v_p = v_g/2$; for a relativistic particle ($E = \sqrt{p^2c^2 + m^2c^4}$), $v_p = E/p > c$ while $v_g = pc^2/E = v < c$, and $v_p v_g = c^2$.
- **Zero-Current Trap:** Any bound stationary state with a real spatial wavefunction (or overall constant phase $e^{i\theta}$) always carries zero probability current ($\mathbf{j} = \mathbf{0}$).

#### Solved GATE PYQs

**PYQ 2012 — Q.48 (MCQ)**

> **Question:** The wavefunction of a particle moving in free space is given by, $\psi = e^{ikx} + 2e^{-ikx}$. The energy of the particle is

- **(A)** $\frac{5\hbar^2 k^2}{2m}$
- **(B)** $\frac{3\hbar^2 k^2}{4m}$
- **(C)** $\frac{\hbar^2 k^2}{2m}$
- **(D)** $\frac{\hbar^2 k^2}{m}$

* **Formulae & Principles Used:**
  - Free-particle Hamiltonian $\hat{H} = -\frac{\hbar^2}{2m}\frac{d^2}{dx^2}$ and eigenvalue equation $\hat{H}\psi = E\psi$.
* **Detailed Step-by-Step Solution:**
  1. Differentiate $\psi(x) = e^{ikx} + 2e^{-ikx}$ twice:

     $$
     \frac{d^2\psi}{dx^2} = (ik)^2 e^{ikx} + 2(-ik)^2 e^{-ikx} = -k^2\left(e^{ikx} + 2e^{-ikx}\right) = -k^2\psi
     $$

  2. Apply the free-particle Hamiltonian:

     $$
     \hat{H}\psi = -\frac{\hbar^2}{2m}\left(-k^2\psi\right) = \frac{\hbar^2 k^2}{2m}\psi
     $$

  3. Since both $e^{ikx}$ and $e^{-ikx}$ are degenerate eigenstates with the same kinetic energy $\frac{\hbar^2 k^2}{2m}$, their superposition $\psi$ is an exact energy eigenstate with $E = \frac{\hbar^2 k^2}{2m}$.
* **Final Answer:** **(C) $\frac{\hbar^2 k^2}{2m}$**
* **Exam Shortcut / Trap Check:** Never add the energies of $+k$ and $-k$ components; both plane waves have the same $k^2$, so the superposition has definite energy $\frac{\hbar^2 k^2}{2m}$.

**PYQ 2012 — Q.49 (MCQ)**

> **Question:** For the wavefunction $\psi = e^{ikx} + 2e^{-ikx}$ (common data with Q.48), the probability current density for the real part of the wavefunction is

- **(A)** $1$
- **(B)** $\frac{\hbar k}{m}$
- **(C)** $\frac{\hbar k}{2m}$
- **(D)** $0$

* **Formulae & Principles Used:**
  - 1D probability current density: $j = \frac{\hbar}{2mi}\left(\psi^*\frac{d\psi}{dx} - \psi\frac{d\psi^*}{dx}\right) = \frac{\hbar}{m}\,\text{Im}\left(\psi^*\frac{d\psi}{dx}\right)$.
* **Detailed Step-by-Step Solution:**
  1. Extract the real part of $\psi(x) = e^{ikx} + 2e^{-ikx} = 3\cos(kx) - i\sin(kx)$:

     $$
     \psi_{\text{real}}(x) = \text{Re}(\psi) = 3\cos(kx)
     $$

  2. Since $\psi_{\text{real}}^* = \psi_{\text{real}}$, the product $\psi_{\text{real}}^*\frac{d\psi_{\text{real}}}{dx}$ is purely real, so its imaginary part is identically zero:

     $$
     j = \frac{\hbar}{m}\,\text{Im}\left(3\cos(kx)\cdot[-3k\sin(kx)]\right) = 0
     $$

* **Final Answer:** **(D) $0$**
* **Exam Shortcut / Trap Check:** Any purely real wavefunction (up to a global constant phase) carries **zero** probability current density ($j = 0$).

**PYQ 2013 — Q.46 (NAT)**

> **Question:** Consider the wave function $A e^{ikr}(r_0/r)$, where $A$ is the normalization constant. For $r = 2r_0$, the magnitude of probability current density up to two decimal places, in units of $(A^2\hbar k/m)$, is _______.

* **Formulae & Principles Used:**
  - Radial probability current density: $\mathbf{j} = \frac{\hbar}{m}\,\text{Im}(\psi^*\nabla\psi) = \frac{\hbar}{m}\,\text{Im}\left(\psi^*\frac{\partial\psi}{\partial r}\right)\hat{\mathbf{r}}$.
* **Detailed Step-by-Step Solution:**
  1. Compute $\frac{\partial\psi}{\partial r}$ for $\psi(r) = A r_0 \frac{e^{ikr}}{r}$:

     $$
     \frac{\partial\psi}{\partial r} = A r_0 e^{ikr}\left(\frac{ik}{r} - \frac{1}{r^2}\right)
     $$

  2. Multiply by $\psi^* = A r_0 \frac{e^{-ikr}}{r}$ (assuming real $A$ without loss of generality, or $|A|^2$):

     $$
     \psi^*\frac{\partial\psi}{\partial r} = |A|^2 r_0^2\left(\frac{ik}{r^2} - \frac{1}{r^3}\right)
     $$

  3. Take the imaginary part:

     $$
     j_r(r) = \frac{\hbar}{m}\,\text{Im}\left(\psi^*\frac{\partial\psi}{\partial r}\right) = \frac{|A|^2\hbar k}{m}\left(\frac{r_0}{r}\right)^2
     $$

  4. Evaluate at $r = 2r_0$:

     $$
     j_r(2r_0) = \frac{A^2\hbar k}{m}\left(\frac{r_0}{2r_0}\right)^2 = 0.25\left(\frac{A^2\hbar k}{m}\right)
     $$

* **Final Answer:** **0.25**
* **Exam Shortcut / Trap Check:** The $-1/r^3$ term from differentiating $1/r$ is real and drops out of $\text{Im}(\psi^*\nabla\psi)$, leaving the exact inverse-square flux $j \propto 1/r^2$ required by radial probability conservation.

**PYQ 2016 — Q.53 (NAT)**

> **Question:** The state of a system is given by $\psi = \phi_1 + 2\phi_2 + 3\phi_3$ where $\phi_1, \phi_2$ and $\phi_3$ form an orthonormal set. The probability of finding the system in the state $\phi_2$ is __________. (Give your answer upto two decimal places)

* **Formulae & Principles Used:**
  - Born probability rule for an unnormalized state $|\psi\rangle = \sum_n c_n |\phi_n\rangle$: $P(\phi_k) = \frac{|\langle\phi_k|\psi\rangle|^2}{\langle\psi|\psi\rangle} = \frac{|c_k|^2}{\sum_n |c_n|^2}$.
* **Detailed Step-by-Step Solution:**
  1. Compute the squared norm $\langle\psi|\psi\rangle$ using orthonormality $\langle\phi_i|\phi_j\rangle = \delta_{ij}$:

     $$
     \langle\psi|\psi\rangle = 1^2 + 2^2 + 3^2 = 1 + 4 + 9 = 14
     $$

  2. Compute the probability of measuring $\phi_2$:

     $$
     P(\phi_2) = \frac{|2|^2}{14} = \frac{4}{14} = \frac{2}{7} \approx 0.2857 \approx 0.29
     $$

* **Final Answer:** **0.29**
* **Exam Shortcut / Trap Check:** Always normalize the state vector first by dividing by $\sum |c_n|^2$; forgetting normalization gives $4$, which exceeds $1$.

**PYQ 2023 — Q.50 (MCQ)**

> **Question:** The wavefunction of a particle in one dimension is given by:
>
>
> $$
> \psi(x) = \begin{cases} M ; & -a < x < a \\ 0; & \text{otherwise} \end{cases}
> $$
>
> Here $M$ and $a$ are positive constants. If $\phi(p)$ is the corresponding momentum space wavefunction, which one of the following plots best represents $|\phi(p)|^2$ ?

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2))
p = np.linspace(-4, 4, 500)
pa = np.exp(-1.2 * p**2)
pb = np.where(np.abs(p) <= 2.0, 0.5, 0.0)
pc = (np.sinc(p * 1.1))**2
pd = np.exp(-1.2 * np.abs(p))

for ax, y, lbl in zip(axes.flat, [pa, pb, pc, pd], ['(a)', '(b)', '(c)', '(d)']):
    ax.plot(p, y, color='black', linewidth=1.6)
    ax.axvline(0, color='black', linewidth=0.8)
    ax.axhline(0, color='black', linewidth=0.8)
    ax.set_xlabel(r'$p$')
    ax.set_ylabel(r'$|\phi(p)|^2$')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_ylim(0, 1.2)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.set_title(lbl, loc='left', fontsize=10, fontweight='bold')

plt.tight_layout()
```

*Four candidate momentum-space probability density plots for options (A)–(D).*

* **Formulae & Principles Used:**
  - Fourier transform to momentum space: $\phi(p) = \frac{1}{\sqrt{2\pi\hbar}}\int_{-\infty}^{\infty}\psi(x)e^{-ipx/\hbar}\,dx$.
* **Detailed Step-by-Step Solution:**
  1. Compute the Fourier transform of the boxcar function $\psi(x) = M$ on $[-a, a]$:

     $$
     \phi(p) = \frac{M}{\sqrt{2\pi\hbar}}\int_{-a}^{a} e^{-ipx/\hbar}\,dx = \frac{M}{\sqrt{2\pi\hbar}}\left[\frac{e^{-ipa/\hbar} - e^{ipa/\hbar}}{-ip/\hbar}\right] = \frac{2Ma}{\sqrt{2\pi\hbar}}\,\frac{\sin(pa/\hbar)}{pa/\hbar}
     $$

  2. Square the modulus to obtain the momentum probability density:

     $$
     |\phi(p)|^2 = \frac{2M^2 a^2}{\pi\hbar}\left[\frac{\sin(pa/\hbar)}{pa/\hbar}\right]^2 = \frac{2M^2 a^2}{\pi\hbar}\,\text{sinc}^2\left(\frac{pa}{\pi\hbar}\right)
     $$

  3. Match the curve shape: $|\phi(p)|^2$ has a central maximum at $p = 0$, vanishes at $p = \pm n\pi\hbar/a$ ($n = 1, 2, \dots$), and shows decaying secondary lobes—matching plot **(c)** (`(np.sinc(p * 1.1))**2`). Plot (a) is a Gaussian (Fourier dual of a Gaussian), (b) is a top-hat, and (d) is a cusp exponential.
* **Final Answer:** **(C)**
* **Exam Shortcut / Trap Check:** The Fourier transform of a rectangular top-hat is always a $\text{sinc}$ function, so its squared modulus $|\phi(p)|^2$ is a $\text{sinc}^2$ diffraction-like pattern with zeros.

**Logical Bridge:** Now that $\psi(\mathbf{r},t)$ encodes all probabilities, how do we extract measurable quantities like position, momentum, and energy from it, and how do their averages evolve in time?

---

### 01.2 Observables, Expectation Values & Ehrenfest's Theorem

**Guiding Question:** How are physical measurements represented mathematically, and how does Newton's classical second law emerge from quantum averages?

**Plain-Language Idea:**
Every measurable quantity (an observable) is represented by a special linear operator whose measurement outcomes are guaranteed to be real numbers. The average value you get over many identical experiments is the expectation value. Even though individual measurements are random, the average position and average momentum of a wave packet obey Newton's laws of motion.

**Core Math, Conditions & Limits:**
- **Hermitian Operators:** Physical observables are represented by Hermitian operators satisfying $\hat{A}^\dagger = \hat{A}$, defined by $\int \phi^* (\hat{A}\psi)\,d^3r = \int (\hat{A}\phi)^*\psi\,d^3r$. In position space:

  $$
  \hat{\mathbf{r}} = \mathbf{r}, \qquad \hat{\mathbf{p}} = -i\hbar\nabla, \qquad \hat{H} = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r}, t)
  $$

- **Expectation Value:** For a normalized state $\psi(\mathbf{r},t)$, the average outcome of measuring $\hat{A}$ is:

  $$
  \langle \hat{A} \rangle = \langle \psi | \hat{A} | \psi \rangle = \int \psi^*(\mathbf{r},t)\,\hat{A}\,\psi(\mathbf{r},t)\,d^3r
  $$

- **Time Evolution & Ehrenfest's Theorem:** Differentiating $\langle \hat{A} \rangle$ with respect to $t$ using $i\hbar\frac{\partial \psi}{\partial t} = \hat{H}\psi$ and $\hat{H}^\dagger = \hat{H}$ gives:

  $$
  \frac{d\langle \hat{A} \rangle}{dt} = \frac{1}{i\hbar}\langle [\hat{A}, \hat{H}] \rangle + \left\langle \frac{\partial \hat{A}}{\partial t} \right\rangle
  $$

  Applying this to $\hat{\mathbf{r}}$ and $\hat{\mathbf{p}}$ with $\hat{H} = \frac{\hat{p}^2}{2m} + V(\mathbf{r})$ using $[\hat{\mathbf{r}}, \hat{p}^2] = 2i\hbar\hat{\mathbf{p}}$ and $[\hat{\mathbf{p}}, V(\mathbf{r})] = -i\hbar\nabla V(\mathbf{r})$ yields **Ehrenfest's Theorem**:

  $$
  \frac{d\langle \mathbf{r} \rangle}{dt} = \frac{1}{i\hbar}\left\langle \frac{i\hbar\hat{\mathbf{p}}}{m} \right\rangle = \frac{\langle \mathbf{p} \rangle}{m}, \qquad \frac{d\langle \mathbf{p} \rangle}{dt} = \frac{1}{i\hbar}\left\langle -i\hbar\nabla V(\mathbf{r}) \right\rangle = -\langle \nabla V(\mathbf{r}) \rangle
  $$

- **Validity & Limits:** An observable $\hat{A}$ is a constant of the motion ($\frac{d\langle \hat{A} \rangle}{dt} = 0$ for all states) if $[\hat{A}, \hat{H}] = 0$ and $\frac{\partial \hat{A}}{\partial t} = 0$. Classical motion $\frac{d\langle \mathbf{p}\rangle}{dt} = -\nabla V(\langle \mathbf{r} \rangle)$ is recovered exactly only when $\langle \nabla V(\mathbf{r}) \rangle \approx \nabla V(\langle \mathbf{r} \rangle)$ (valid for narrow wave packets or potentials that are at most quadratic in $\mathbf{r}$, such as free particle, uniform field, or harmonic oscillator).

- **Stationary States:** For a time-independent potential $V(\mathbf{r})$, separation of variables yields $\Psi(\mathbf{r},t) = \psi(\mathbf{r})e^{-iEt/\hbar}$ where $\hat{H}\psi = E\psi$. Although $\Psi$ carries an oscillating phase, $|\Psi(\mathbf{r},t)|^2 = |\psi(\mathbf{r})|^2$ and all expectation values $\langle\hat{Q}\rangle$ of time-independent observables are constant in time (in 1D, $\langle p\rangle = 0$), and energy has zero spread ($\sigma_H = 0$). By contrast, a superposition $\sum_n c_n\psi_n(\mathbf{r})e^{-iE_n t/\hbar}$ of distinct energies has oscillating cross-terms and is non-stationary.

**GATE Exam Focus & Traps:**
- **Ehrenfest Approximation Trap:** $\langle -\nabla V(x) \rangle$ equals $-\nabla V(\langle x \rangle)$ **exactly** for linear and harmonic potentials, but **not** for anharmonic potentials ($V \propto x^3, x^4, 1/r$) unless the wave packet is narrow.
- **Stationary State Rule:** In any eigenstate of $\hat{H}$ ($\hat{H}\psi = E\psi$), $\langle [\hat{A}, \hat{H}] \rangle = 0$ for any time-independent $\hat{A}$, so all expectation values are constant in time.

**Logical Bridge:** If observables are operators that do not always commute, what limits exist on knowing two observables simultaneously with sharp precision?

---

### 01.3 Uncertainty Principle & Minimum-Uncertainty Wave Packets

**Guiding Question:** Why can we not measure position and momentum simultaneously to arbitrary accuracy, and which wavefunction minimizes this unavoidable spread?

**Plain-Language Idea:**
Squeezing a wave packet into a tiny region of space requires superposing a very wide range of wavelengths (and therefore momenta). Conversely, a sharp momentum requires a very broad wave in space. The generalized uncertainty relation quantifies this trade-off for any pair of non-commuting operators, and a Gaussian bell-curve wave packet hits the exact lower bound.

**Core Math, Conditions & Limits:**
- **Standard Deviation (Uncertainty):** $(\Delta A)^2 = \langle (\hat{A} - \langle \hat{A} \rangle)^2 \rangle = \langle \hat{A}^2 \rangle - \langle \hat{A} \rangle^2$.
- **Generalized Robertson–Schrödinger Uncertainty Relation:** For any two Hermitian operators $\hat{A}$ and $\hat{B}$, define $\Delta\hat{A} \equiv \hat{A} - \langle\hat{A}\rangle$, $\Delta\hat{B} \equiv \hat{B} - \langle\hat{B}\rangle$, and the anticommutator $\{\Delta\hat{A}, \Delta\hat{B}\} = \Delta\hat{A}\Delta\hat{B} + \Delta\hat{B}\Delta\hat{A}$. Applying the Cauchy–Schwarz inequality to $|\alpha\rangle = \Delta\hat{A}|\psi\rangle$ and $|\beta\rangle = \Delta\hat{B}|\psi\rangle$ gives the **Schrödinger** form:

  $$
  (\Delta A)^2 (\Delta B)^2 \ge \left|\frac{1}{2i}\langle [\hat{A}, \hat{B}] \rangle\right|^2 + \left|\frac{1}{2}\langle \{\Delta \hat{A}, \Delta \hat{B}\} \rangle\right|^2
  $$

  Dropping the non-negative anticommutator covariance term yields the **Robertson** inequality:

  $$
  \Delta A \, \Delta B \ge \frac{1}{2}\left|\langle [\hat{A}, \hat{B}] \rangle\right|
  $$

  - *Derivation (Cauchy–Schwarz):* Applying $\langle\alpha|\alpha\rangle\langle\beta|\beta\rangle \ge |\langle\alpha|\beta\rangle|^2$ to Hermitian $\Delta\hat{A}|\psi\rangle$ and $\Delta\hat{B}|\psi\rangle$ gives $(\Delta A)^2(\Delta B)^2 \ge |\langle\Delta\hat{A}\Delta\hat{B}\rangle|^2$. Decomposing $\Delta\hat{A}\Delta\hat{B} = \frac{1}{2}[\hat{A},\hat{B}] + \frac{1}{2}\{\Delta\hat{A},\Delta\hat{B}\}$ separates the expectation value into a purely imaginary anti-Hermitian commutator term and a purely real Hermitian anticommutator term, yielding the sum of their squared magnitudes.
- **Position–Momentum & Energy–Time Relations:**
  - Setting $\hat{A} = \hat{x}$, $\hat{B} = \hat{p}$ with $[\hat{x}, \hat{p}] = i\hbar$ gives **Heisenberg's uncertainty principle**:

    $$
    \Delta x \, \Delta p_x \ge \frac{\hbar}{2}
    $$

  - For any observable $\hat{Q}$ with $\frac{\partial \hat{Q}}{\partial t} = 0$, setting $\hat{A} = \hat{H}$ and $\hat{B} = \hat{Q}$ gives $\Delta E \, \Delta Q \ge \frac{\hbar}{2}\left|\frac{d\langle \hat{Q} \rangle}{dt}\right|$. Defining the characteristic time $\Delta t \equiv \frac{\Delta Q}{|d\langle \hat{Q} \rangle/dt|}$ (time for $\langle \hat{Q} \rangle$ to shift by one standard deviation $\Delta Q$) yields the **energy–time uncertainty relation**:

    $$
    \Delta E \, \Delta t \ge \frac{\hbar}{2}
    $$

- **Minimum-Uncertainty (Gaussian) Wave Packet:** Equality $\Delta x\,\Delta p = \frac{\hbar}{2}$ holds if and only if $(\Delta\hat{p} - i\gamma\Delta\hat{x})|\psi\rangle = 0$ ($\gamma \in \mathbb{R}$), whose solution is a Gaussian wave packet:

  $$
  \psi(x) = \left(\frac{1}{2\pi \sigma_x^2}\right)^{1/4}\exp\left[-\frac{(x - x_0)^2}{4\sigma_x^2} + \frac{i p_0 x}{\hbar}\right]
  $$

  where $x_0 = \langle x\rangle$ is the mean position, $p_0 = \langle p\rangle$ is the mean momentum, $\Delta x = \sigma_x$, $\Delta p = \frac{\hbar}{2\sigma_x}$, and $\Delta x\,\Delta p = \frac{\hbar}{2}$.
- **Validity & Limits:** Note that $t$ is a parameter, not a Hermitian operator in standard QM; $\Delta t$ in $\Delta E\,\Delta t \ge \hbar/2$ is a decay lifetime or state-evolution timescale, never a measurement duration uncertainty.
  - **Why Time $t$ Is Not an Operator & Equality Condition:** Since $t$ is a parameter rather than a dynamical operator, $\Delta E\,\Delta t \ge \hbar/2$ follows from applying Robertson's inequality to $(\hat{H}, \hat{Q})$ and Ehrenfest's theorem $\frac{d\langle\hat{Q}\rangle}{dt} = \frac{i}{\hbar}\langle[\hat{H},\hat{Q}]\rangle$, defining $\Delta t \equiv \frac{\Delta Q}{|d\langle\hat{Q}\rangle/dt|}$ as the timescale for $\langle\hat{Q}\rangle$ to shift by one standard deviation. For $\Delta x\,\Delta p$ to saturate the lower bound $\hbar/2$, both Cauchy–Schwarz and dropping $\text{Re}\langle\Delta\hat{x}\Delta\hat{p}\rangle$ must hit equality: $(\Delta\hat{p} - i\gamma\Delta\hat{x})|\psi\rangle = 0$ ($\gamma \in \mathbb{R}$), a first-order ODE whose solution is the Gaussian wave packet.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-4.0, 4.0, 600)
p = np.linspace(-4.0, 4.0, 600)

# Units hbar = 1: narrow sigma_x = 0.4 -> wide sigma_p = 1/(2*0.4) = 1.25
sx_narrow = 0.4
sp_wide = 0.5 / sx_narrow
px_narrow = np.exp(-x**2 / (2.0 * sx_narrow**2)) / (np.sqrt(2.0 * np.pi) * sx_narrow)
pp_wide = np.exp(-p**2 / (2.0 * sp_wide**2)) / (np.sqrt(2.0 * np.pi) * sp_wide)

# Broad sigma_x = 1.25 -> narrow sigma_p = 0.4
sx_broad = 1.25
sp_narrow = 0.5 / sx_broad
px_broad = np.exp(-x**2 / (2.0 * sx_broad**2)) / (np.sqrt(2.0 * np.pi) * sx_broad)
pp_narrow = np.exp(-p**2 / (2.0 * sp_narrow**2)) / (np.sqrt(2.0 * np.pi) * sp_narrow)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.6))

ax1.plot(x, px_narrow, color='black', linestyle='-', lw=1.6, label=r'Narrow ($\Delta x = 0.4$)')
ax1.plot(x, px_broad, color='#555555', linestyle='--', lw=1.6, label=r'Broad ($\Delta x = 1.25$)')
ax1.set_xlabel(r'Position $x$')
ax1.set_ylabel(r'$|\psi(x)|^2$')
ax1.set_title(r'Position Space ($\hbar = 1$)')
ax1.set_xlim(-4.0, 4.0)
ax1.set_ylim(0.0, 1.25)
ax1.legend(loc='upper right', fontsize=8)
ax1.grid(True, linestyle=':', alpha=0.6)

ax2.plot(p, pp_wide, color='black', linestyle='-', lw=1.6, label=r'Wide ($\Delta p = 1.25$)')
ax2.plot(p, pp_narrow, color='#555555', linestyle='--', lw=1.6, label=r'Narrow ($\Delta p = 0.4$)')
ax2.annotate(r'$\Delta x\,\Delta p = \hbar/2$', xy=(0.0, 0.997), xytext=(12, -10),
             textcoords='offset points', fontsize=8.5,
             bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='#666666'))
ax2.set_xlabel(r'Momentum $p$')
ax2.set_ylabel(r'$|\phi(p)|^2$')
ax2.set_title(r'Momentum Space (Fourier Dual)')
ax2.set_xlim(-4.0, 4.0)
ax2.set_ylim(0.0, 1.25)
ax2.legend(loc='upper right', fontsize=8)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

*Fourier-dual Gaussian distributions illustrating that narrowing the spatial width $\Delta x$ proportionally broadens the momentum spread $\Delta p$ while preserving the minimum uncertainty product $\Delta x\,\Delta p = \hbar/2$.*

**GATE Exam Focus & Traps:**
- **Factor-of-2 Trap:** For a Gaussian $|\psi(x)|^2 \propto e^{-x^2/(2\sigma^2)}$, $\Delta x = \sigma$; if written as $e^{-a x^2}$, then $2a = \frac{1}{2\sigma^2} \implies \Delta x = \frac{1}{2\sqrt{a}}$.
- **Order-of-Magnitude vs. Exact Bound:** Always use $\Delta x\,\Delta p \ge \frac{\hbar}{2}$ (not $\hbar$ or $h$) when comparing against exact inequalities.

  - *Gaussian Width & Momentum Verification:* For $\psi(x) = \left(\frac{2a}{\pi}\right)^{1/4} e^{-ax^2}$, squaring gives $|\psi(x)|^2 \propto e^{-2ax^2}$; matching to $e^{-x^2/(2\sigma^2)}$ (or evaluating $\langle x^2\rangle = \frac{1}{4a}$) yields $2a = \frac{1}{2\sigma^2} \implies \Delta x = \frac{1}{2\sqrt{a}}$. Its Fourier transform $\phi(p) = \frac{1}{\sqrt{2\pi\hbar}}\int e^{-ipx/\hbar}\psi(x)\,dx = \left(\frac{1}{2\pi a\hbar^2}\right)^{1/4} e^{-p^2/(4a\hbar^2)}$ has $|\phi(p)|^2 \propto e^{-p^2/(2a\hbar^2)}$, giving $\Delta p = \hbar\sqrt{a}$ and $\Delta x\,\Delta p = \frac{\hbar}{2}$ independent of $a$.

#### Solved GATE PYQs

**PYQ 2017 — Q.47 (MCQ)**

> **Question:** Consider a one-dimensional potential well of width $3\text{ nm}$. Using the uncertainty principle $(\Delta x \Delta p \ge \hbar/2)$, an estimate of the minimum depth of the well such that it has at least one bound state for an electron is $(m_e = 9.31 \times 10^{-31}\text{ kg}, h = 6.626 \times 10^{-34}\text{ J s}, e = 1.602 \times 10^{-19}\text{ C})$ :

- **(A)** $1\text{ }\mu\text{eV}$
- **(B)** $1\text{ meV}$
- **(C)** $1\text{ eV}$
- **(D)** $1\text{ MeV}$

* **Formulae & Principles Used:**
  - Heisenberg uncertainty estimate: $\Delta x\,\Delta p \ge \frac{\hbar}{2}$ and zero-point kinetic energy $E_{\min} \sim \frac{(\Delta p)^2}{2m_e}$.
* **Detailed Step-by-Step Solution:**
  1. Take the characteristic position spread inside a well of width $L = 3\text{ nm} = 3 \times 10^{-9}\text{ m}$ as $\Delta x \approx L/2 = 1.5 \times 10^{-9}\text{ m}$ (or $\Delta x \approx L$).
  2. From $\Delta p \approx \frac{\hbar}{2\Delta x} = \frac{\hbar}{L}$ (using $\Delta x = L/2$):

     $$
     \Delta p = \frac{1.0546 \times 10^{-34}}{3 \times 10^{-9}} \approx 3.515 \times 10^{-26}\text{ kg m s}^{-1}
     $$

  3. Estimate the minimum kinetic energy required for confinement:

     $$
     V_0 \sim E_{\min} = \frac{(\Delta p)^2}{2m_e} = \frac{(3.515 \times 10^{-26})^2}{2(9.31 \times 10^{-31})} \approx 6.63 \times 10^{-22}\text{ J} = \frac{6.63 \times 10^{-22}}{1.602 \times 10^{-19}}\text{ eV} \approx 4.1\text{ meV}
     $$

     (Using $\Delta x = L$ gives $\approx 1.04\text{ meV}$.) Both order-of-magnitude estimates fall squarely at the **meV** scale.
* **Final Answer:** **(B) $1\text{ meV}$**
* **Exam Shortcut / Trap Check:** Keep SI units consistent ($3\text{ nm} = 3\times 10^{-9}\text{ m}$) and divide by $e = 1.602\times 10^{-19}\text{ J/eV}$ at the end.

  - **Bound-State Depth Thresholds & Calculator Shortcut:** In a 1D symmetric finite well of width $L$, $1$ even bound state exists for any $0 < V_0 \le \frac{\pi^2\hbar^2}{2mL^2}$, and at least $N$ bound states exist for $V_0 > (N-1)^2\frac{\pi^2\hbar^2}{2mL^2}$ (e.g., $N\ge 2$ at $L = 3\text{ nm}$ requires $V_0 > 40.9\text{ meV}$). By contrast, a 3D spherical well (or 1D half-well with a rigid wall at $x=0$) requires $V_0 > \frac{\pi^2\hbar^2}{8ma^2}$ for its first bound state. For fast numerical estimates in $\text{eV}$ and $\text{nm}$, use $\frac{\hbar^2}{2m_e L^2} = \frac{(\hbar c)^2}{2(m_e c^2)L^2}$ with $\hbar c \approx 197.3\text{ eV}\cdot\text{nm}$ and $m_e c^2 \approx 511{,}000\text{ eV}$ (or cancel powers of $10$ by hand before using the calculator).

**PYQ 2019 — Q.31 (MCQ)**

> **Question:** Consider the motion of a particle along the $x$-axis in a potential $V(x) = F|x|$. Its ground state energy $E_0$ is estimated using the uncertainty principle. Then $E_0$ is proportional to

- **(A)** $F^{1/3}$
- **(B)** $F^{1/2}$
- **(C)** $F^{2/5}$
- **(D)** $F^{2/3}$

* **Formulae & Principles Used:**
  - Uncertainty estimate: $p \sim \frac{\hbar}{x}$ (taking $\Delta x \sim x$, $\Delta p \sim p$) and total energy $E(x) = \frac{p^2}{2m} + V(x)$.

  - *Why $p \sim \hbar/x$ vs. $\hbar/(2x)$:* Scaling estimates drop order-unity factors like $2$ because $\Delta x \sim x$ already approximates the spatial spread (e.g., across $[-x, x]$ of width $2x$); use $p \sim \hbar/x$ for power-law scaling and $\Delta x\,\Delta p \ge \hbar/2$ for numerical bounds.
* **Detailed Step-by-Step Solution:**
  1. Write the total energy as a function of the characteristic width $x$:

     $$
     E(x) \approx \frac{\hbar^2}{2mx^2} + Fx
     $$

  2. Minimize $E(x)$ with respect to $x$ by setting $\frac{dE}{dx} = 0$:

     $$
     -\frac{\hbar^2}{m x_0^3} + F = 0 \implies x_0 = \left(\frac{\hbar^2}{mF}\right)^{1/3} \propto F^{-1/3}
     $$

  3. Substitute $x_0$ back into $E(x)$:

     $$
     E_0 \sim F x_0 \propto F \cdot F^{-1/3} = F^{2/3}
     $$

* **Final Answer:** **(D) $F^{2/3}$**
* **Exam Shortcut / Trap Check:** By dimensional analysis alone, $[F] = \text{M L T}^{-2}$ and $[\hbar^2/m] = \text{M L}^4 \text{T}^{-2}$, so the only combination with dimensions of energy is $(\hbar^2 F^2 / m)^{1/3} \propto F^{2/3}$.

**PYQ 2022 — Q.33 (NAT)**

> **Question:** An electromagnetic pulse has a pulse width of $10^{-3}\text{ s}$. The uncertainty in the momentum of the corresponding photon is of the order of $10^{-N}\text{ kg m s}^{-1}$, where $N$ is an integer. The value of $N$ is ________. [Speed of light $= 3 \times 10^8\text{ m s}^{-1}$, $h = 6.6 \times 10^{-34}\text{ J s}$]

* **Formulae & Principles Used:**
  - Energy–time uncertainty $\Delta E\,\Delta t \sim \frac{\hbar}{2}$ (or $\sim h$) and photon energy–momentum relation $E = pc \implies \Delta p = \frac{\Delta E}{c}$.
* **Detailed Step-by-Step Solution:**
  1. Estimate $\Delta E$ from $\Delta t = 10^{-3}\text{ s}$:

     $$
     \Delta E \sim \frac{\hbar}{2\Delta t} = \frac{6.6\times 10^{-34}}{4\pi \times 10^{-3}} \approx 5.25 \times 10^{-32}\text{ J}
     $$

  2. Convert to photon momentum uncertainty $\Delta p = \frac{\Delta E}{c}$:

     $$
     \Delta p \sim \frac{5.25 \times 10^{-32}}{3 \times 10^8} \approx 1.75 \times 10^{-40}\text{ kg m s}^{-1}
     $$

     (Note: Even using $\Delta x = c\,\Delta t = 3\times 10^5\text{ m}$ with $\Delta p \sim \frac{\hbar}{2\Delta x}$ gives the exact same value $1.75\times 10^{-40}$, which is order $10^{-40}$.)
* **Final Answer:** **40**
* **Exam Shortcut / Trap Check:** Equivalently, pulse length $\Delta x = c\,\Delta t = 3\times 10^5\text{ m}$ immediately gives $\Delta p \sim \hbar/(2\Delta x) \approx 1.8\times 10^{-40}\text{ kg m s}^{-1}$, so $N = 40$.

**Logical Bridge:** To handle both continuous wavefunctions and discrete spin states in one unified language, we now translate wave mechanics into the abstract geometry of Hilbert space.

---

## Part 01 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Wave–Particle & Current | $\mathbf{j} = \frac{\hbar}{m}\text{Im}(\psi^*\nabla\psi)$, $v_g = \frac{d\omega}{dk}$ | Real $\psi(x) \implies j = 0$ | Confusing $v_p = v/2$ with $v_g = v$ |
| Observables & Ehrenfest | $\frac{d\langle \hat{A}\rangle}{dt} = \frac{1}{i\hbar}\langle[\hat{A},\hat{H}]\rangle + \langle\frac{\partial \hat{A}}{\partial t}\rangle$ | Exact classical force only for $V \le x^2$ | Assuming $\langle V'(x)\rangle = V'(\langle x\rangle)$ always |
| Uncertainty & Gaussians | $\Delta A\,\Delta B \ge \frac{1}{2}\lvert \langle[\hat{A},\hat{B}]\rangle\rvert$, $\Delta x\,\Delta p = \frac{\hbar}{2}$ | Minimum uncertainty = Gaussian | Missing factor of $1/2$ in $\hbar/2$ |

> **Next Question (Leads to Part 02):** How do we generalize wavefunctions and differential operators into abstract vectors and matrices in Hilbert space so we can solve both continuous and discrete quantum systems?

---

## Part 02: Linear Vector Spaces & Operators in Hilbert Space
**Syllabus Keywords Covered:** Hilbert space formalism (ket/bra vectors $|\psi\rangle, \langle\phi|$, inner products, Cauchy–Schwarz inequality, norm, orthonormal bases, completeness/closure relation $\sum_n |n\rangle\langle n| = \hat{I}$, projection operators); Operators and representations (linear, Hermitian/self-adjoint, unitary, parity operators; matrix representation of vectors and operators; eigenvalues and eigenvectors of Hermitian operators); Commutators and compatibility ($[\hat{x}, \hat{p}] = i\hbar$, $[\hat{J}_i, \hat{J}_j] = i\hbar\epsilon_{ijk}\hat{J}_k$, simultaneous eigenstates of commuting observables, Complete Set of Commuting Observables / CSCO); Time-dependent vs. time-independent Schrödinger equation (evolution operator $\hat{U}(t, t_0)$, stationary states, separation of variables leading to $\hat{H}\psi = E\psi$); Identical particles and exchange symmetry (bosons vs. fermions, symmetric vs. antisymmetric wavefunctions, Slater determinant, Pauli exclusion principle, spin–space factoring).

> **Opening Question (From Previous Part):** How do we generalize wavefunctions and differential operators into abstract vectors and matrices in Hilbert space so we can solve both continuous and discrete quantum systems?

---

### 02.1 Hilbert Space Formalism & Completeness

**Guiding Question:** What are the exact rules of Dirac bra-ket notation, and how does the completeness relation turn any quantum state into a sum over basis states?

**Plain-Language Idea:**
A quantum state is an abstract vector (a "ket") in a complex vector space called Hilbert space, just like an arrow in 3D space. Its mirror image (a "bra") lets us take dot products to measure overlaps and probabilities. Any complete orthonormal basis lets us slice a state into components and reconstruct it using projection operators.

**Core Math, Conditions & Limits:**
- **Kets, Bras & Inner Product:** A state is a ket $|\psi\rangle$, and its dual vector is the bra $\langle\phi|$. The inner product $\langle\phi|\psi\rangle$ satisfies:

  $$
  \langle\phi|\psi\rangle = \langle\psi|\phi\rangle^*, \qquad \langle\phi|(\alpha|\psi_1\rangle + \beta|\psi_2\rangle) = \alpha\langle\phi|\psi_1\rangle + \beta\langle\phi|\psi_2\rangle
  $$

- **Norm & Cauchy–Schwarz Inequality:** The norm is $\|\psi\| = \sqrt{\langle\psi|\psi\rangle} \ge 0$ (zero iff $|\psi\rangle = 0$). For any two kets $|\alpha\rangle, |\beta\rangle$:

  $$
  \langle\alpha|\alpha\rangle\langle\beta|\beta\rangle \ge |\langle\alpha|\beta\rangle|^2
  $$

- **Orthonormal Basis & Completeness (Closure):** A discrete basis $\{|n\rangle\}$ satisfies $\langle m|n\rangle = \delta_{mn}$ and resolves the identity:

  $$
  \sum_n |n\rangle\langle n| = \hat{I} \quad \text{(discrete)}, \qquad \int |x\rangle\langle x|\,dx = \hat{I} \quad \text{(continuous, } \langle x'|x\rangle = \delta(x'-x)\text{)}
  $$

  Expanding $|\psi\rangle = \hat{I}|\psi\rangle = \sum_n c_n |n\rangle$ gives $c_n = \langle n|\psi\rangle$, with probability $|c_n|^2$ and $\sum_n |c_n|^2 = 1$ (if normalized).
- **Projection Operators:** For a normalized state $|n\rangle$, $\hat{P}_n = |n\rangle\langle n|$ is a projection operator satisfying Hermiticity ($\hat{P}_n^\dagger = \hat{P}_n$) and idempotence ($\hat{P}_n^2 = \hat{P}_n$). Two projectors are orthogonal if $\hat{P}_m\hat{P}_n = 0$ ($m \neq n$).
- **Validity & Limits:** Continuous eigenkets like $|x\rangle$ and $|p\rangle$ have Dirac-delta normalization and lie outside square-integrable Hilbert space $L^2$, though physical wave packets built from them lie inside $L^2$.

**GATE Exam Focus & Traps:**
- **Antilinearity Trap:** $\langle c\phi | \psi \rangle = c^* \langle\phi|\psi\rangle$ (complex conjugate on the bra coefficient), whereas $\langle\phi|c\psi\rangle = c\langle\phi|\psi\rangle$.
- **Unnormalized Projector Trap:** $|\alpha\rangle\langle\alpha|$ is a valid projector ($\hat{P}^2 = \hat{P}$) **only** if $\langle\alpha|\alpha\rangle = 1$; otherwise $\hat{P}_\alpha = \frac{|\alpha\rangle\langle\alpha|}{\langle\alpha|\alpha\rangle}$.

#### Solved GATE PYQs

**PYQ 2019 — Q.24 (NAT)**

> **Question:** Let $|\psi_1\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, |\psi_2\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$ represent two possible states of a two-level quantum system. The state obtained by the incoherent superposition of $|\psi_1\rangle$ and $|\psi_2\rangle$ is given by a density matrix that is defined as $\rho \equiv c_1|\psi_1\rangle\langle\psi_1| + c_2|\psi_2\rangle\langle\psi_2|$. If $c_1 = 0.4$ and $c_2 = 0.6$, the matrix element $\rho_{22}$ (rounded off to one decimal place) is _______________

* **Formulae & Principles Used:**
  - Outer-product representation of the density operator $\hat{\rho} = \sum_i c_i |\psi_i\rangle\langle\psi_i|$ and matrix element $\rho_{ij} = \langle\psi_i|\hat{\rho}|\psi_j\rangle$.
* **Detailed Step-by-Step Solution:**
  1. Form the outer products:

     $$
     |\psi_1\rangle\langle\psi_1| = \begin{pmatrix} 1 \\ 0 \end{pmatrix}\begin{pmatrix} 1 & 0 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \qquad |\psi_2\rangle\langle\psi_2| = \begin{pmatrix} 0 \\ 1 \end{pmatrix}\begin{pmatrix} 0 & 1 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}
     $$

  2. Assemble the density matrix $\rho$:

     $$
     \rho = 0.4\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} + 0.6\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 0.4 & 0 \\ 0 & 0.6 \end{pmatrix}
     $$

  3. Read off the $(2,2)$ matrix element: $\rho_{22} = 0.6$.
* **Final Answer:** **0.6**
* **Exam Shortcut / Trap Check:** Diagonal elements $\rho_{nn}$ of a density matrix give the classical probability of occupying basis state $|n\rangle$ ($\text{Tr}(\rho) = 0.4 + 0.6 = 1$).

**Logical Bridge:** Now that states live in Hilbert space as vectors, how do linear, Hermitian, unitary, and parity operators act on them and look as matrices?

---

### 02.2 Operators, Matrix Representations & Spectral Properties

**Guiding Question:** Why do Hermitian operators guarantee real measurement outcomes and orthogonal states, while unitary and parity operators represent symmetries?

**Plain-Language Idea:**
Operators transform one ket into another, and in a chosen basis they become ordinary matrices. Hermitian operators are the quantum version of real numbers—their eigenvalues are always real and distinct eigenstates sit at right angles. Unitary operators preserve lengths and angles (like rotations and time evolution), while parity flips all spatial coordinates through the origin.

**Core Math, Conditions & Limits:**
- **Linear & Adjoint Rules:** A linear operator satisfies $\hat{A}(\alpha|\psi\rangle + \beta|\phi\rangle) = \alpha\hat{A}|\psi\rangle + \beta\hat{A}|\phi\rangle$. The Hermitian adjoint $\hat{A}^\dagger$ satisfies $\langle\phi|\hat{A}\psi\rangle = \langle\hat{A}^\dagger\phi|\psi\rangle$, with $(c\hat{A})^\dagger = c^*\hat{A}^\dagger$ and $(\hat{A}\hat{B})^\dagger = \hat{B}^\dagger\hat{A}^\dagger$.
- **Matrix Representation:** In an orthonormal basis $\{|e_i\rangle\}$, a ket is a column vector with $i$-th entry $\langle e_i|\psi\rangle$, a bra is a conjugate-transpose row vector, and an operator $\hat{A}$ has matrix elements:

  $$
  A_{ij} = \langle e_i | \hat{A} | e_j \rangle, \qquad (\hat{A}^\dagger)_{ij} = A_{ji}^*
  $$

- **Hermitian Operators ($\hat{A}^\dagger = \hat{A}$):**
  1. All eigenvalues $a_n$ of $\hat{A}|n\rangle = a_n|n\rangle$ are **real** ($a_n^* = a_n$), because $\langle n|\hat{A}|n\rangle = a_n\langle n|n\rangle = a_n^*\langle n|n\rangle$.
  2. Eigenstates belonging to distinct eigenvalues ($a_m \neq a_n$) are **orthogonal** ($\langle m|n\rangle = 0$), because $(a_m - a_n)\langle m|n\rangle = 0$. Degenerate eigenstates can always be orthogonalized via Gram–Schmidt.

  - **Degenerate Eigenstates & Symmetry Origin:** An eigenvalue $a'$ is $n$-fold degenerate when $n$ linearly independent orthonormal eigenstates $|a'^{(i)}\rangle$ share it. Because any linear combination inside the degenerate subspace has the same eigenvalue, the basis is non-unique and must be resolved using commuting observables (CSCO). Physically, degeneracy arises from symmetry: if $[\hat{H}, \hat{S}] = 0$, then $\hat{H}(\hat{S}|n\rangle) = E_n(\hat{S}|n\rangle)$ (e.g., 3D cubic box permutation symmetry, 3D isotropic HO degeneracy $g_n = \frac{1}{2}(n+1)(n+2)$, or $(2j+1)$-fold rotational degeneracy, which external fields lift). For a degenerate energy $E$, measurement probability sums over all orthonormal states sharing $E$ ($P(E) = \sum_{i\in\mathcal{D}} |\langle \psi_i|\psi_0\rangle|^2$), and perturbation theory requires diagonalizing $H'$ inside the degenerate subspace.
- **Unitary Operators ($\hat{U}^\dagger = \hat{U}^{-1}$, i.e., $\hat{U}^\dagger\hat{U} = \hat{U}\hat{U}^\dagger = \hat{I}$):** Preserve inner products ($\langle \hat{U}\phi|\hat{U}\psi\rangle = \langle\phi|\psi\rangle$) and have eigenvalues of modulus $1$ ($e^{i\theta}$). If $\hat{G}$ is Hermitian, $\hat{U} = e^{i\hat{G}}$ is unitary.
- **Parity Operator ($\hat{\Pi}$ or $\hat{P}$):** Defined by $\hat{\Pi}|\mathbf{r}\rangle = |-\mathbf{r}\rangle$ (or $\hat{\Pi}\psi(\mathbf{r}) = \psi(-\mathbf{r})$). It is **both Hermitian and unitary** ($\hat{\Pi}^\dagger = \hat{\Pi}^{-1} = \hat{\Pi}$, $\hat{\Pi}^2 = \hat{I}$), with eigenvalues $\pm 1$. Polar vectors anticommute with parity ($\hat{\Pi}\hat{\mathbf{r}}\hat{\Pi} = -\hat{\mathbf{r}}$, $\hat{\Pi}\hat{\mathbf{p}}\hat{\Pi} = -\hat{\mathbf{p}}$), while axial vectors commute ($\hat{\Pi}\hat{\mathbf{L}}\hat{\Pi} = +\hat{\mathbf{L}}$).

  - **Polar vs. Axial Vectors Under Parity:** Both transform identically under rotations, but have opposite signs under space inversion $\hat{\Pi}$ ($\mathbf{x} \to -\mathbf{x}$):
    - **Polar (true) vectors** are parity-odd: $\hat{\Pi}^\dagger \mathbf{V}_{\text{polar}} \hat{\Pi} = -\mathbf{V}_{\text{polar}}$ (e.g., $\mathbf{x}, \mathbf{p}$).
    - **Axial vectors (pseudovectors)** are parity-even: $\hat{\Pi}^\dagger \mathbf{V}_{\text{axial}} \hat{\Pi} = +\mathbf{V}_{\text{axial}}$ (e.g., $\mathbf{L} = \mathbf{x}\times\mathbf{p}, \mathbf{S}, \mathbf{J}$).
    - Dot products: $\text{Axial}\cdot\text{Axial}$ (e.g., $\mathbf{L}\cdot\mathbf{S}$) is a true scalar (even), whereas $\text{Axial}\cdot\text{Polar}$ (e.g., $\mathbf{S}\cdot\mathbf{x}$) is a pseudoscalar (odd).
- **Validity & Limits:** A Hermitian operator $\hat{A}$ is an observable only if its eigenstates form a complete basis. The product $\hat{A}\hat{B}$ of two Hermitian operators is Hermitian **if and only if** $[\hat{A}, \hat{B}] = 0$.

**GATE Exam Focus & Traps:**
- **Product Hermiticity Trap:** $\hat{x}\hat{p}$ is **not** Hermitian because $(\hat{x}\hat{p})^\dagger = \hat{p}\hat{x} \neq \hat{x}\hat{p}$; use $\frac{1}{2}(\hat{x}\hat{p} + \hat{p}\hat{x})$ or $i(\hat{x}\hat{p} - \hat{p}\hat{x})$ instead.
- **Exponential Unitarity Trap:** For Hermitian $\hat{A}$, $e^{i\hat{A}}$ is unitary while $e^{\hat{A}}$ is Hermitian; for anti-Hermitian $\hat{B}$ ($\hat{B}^\dagger = -\hat{B}$), $e^{\hat{B}}$ is unitary.

#### Solved GATE PYQs

**PYQ 2013 — Q.50 (MCQ)**

> **Question:** To the given unperturbed Hamiltonian
>
>
> $$
> H_0 = \begin{bmatrix} 5 & 2 & 0 \\ 2 & 5 & 0 \\ 0 & 0 & 2 \end{bmatrix}
> $$
>
> (common data for Q.50 and Q.51), the ground state eigenvector of the unperturbed Hamiltonian is

- **(A)** $(1/\sqrt{2}, 1/\sqrt{2}, 0)$
- **(B)** $(1/\sqrt{2}, -1/\sqrt{2}, 0)$
- **(C)** $(0, 0, 1)$
- **(D)** $(1, 0, 0)$

* **Formulae & Principles Used:**
  - Block-diagonal matrix eigenvalue equation $H_0 \mathbf{v} = E \mathbf{v}$.
* **Detailed Step-by-Step Solution:**
  1. Because $H_0$ is block-diagonal, the $1\times 1$ bottom-right block immediately gives eigenvalue $E = 2$ with normalized eigenvector $(0, 0, 1)^T$.
  2. For the upper-left $2\times 2$ block $\begin{bmatrix} 5 & 2 \\ 2 & 5 \end{bmatrix}$, $\det\begin{pmatrix} 5-E & 2 \\ 2 & 5-E \end{pmatrix} = (5-E)^2 - 4 = 0 \implies E = 3, 7$.
  3. The lowest eigenvalue (ground state) is $E_0 = 2$, corresponding to eigenvector $(0, 0, 1)$.
* **Final Answer:** **(C) $(0, 0, 1)$**
* **Exam Shortcut / Trap Check:** Always inspect for block-diagonal structure first—the decoupled $1\times 1$ entry $2$ is immediately an eigenvalue.

  - *Why Block-Diagonal Decouples:* Partitioning $H_0$ along the 3rd row/column isolates the upper-left $2\times 2$ block $A = \begin{bmatrix}5 & 2\\2 & 5\end{bmatrix}$ from the lower-right $1\times 1$ block $B = [2]$ because all off-block entries are $0$. Thus $H_0\mathbf{v} = E\mathbf{v}$ splits into independent equations ($5v_1 + 2v_2 = Ev_1,\; 2v_1 + 5v_2 = Ev_2$ and $2v_3 = Ev_3$), and $\det(H_0 - EI) = (2-E)\det(A - EI) = 0$ yields $E = 2$ with $\mathbf{v} = (0,0,1)^T$, plus $E = 3, 7$ with $v_3 = 0$ and $\frac{1}{\sqrt{2}}(1, \mp 1, 0)^T$.

**PYQ 2016 — Q.16 (MCQ)**

> **Question:** Which of the following operators is Hermitian?

- **(A)** $\frac{d}{dx}$
- **(B)** $\frac{d^2}{dx^2}$
- **(C)** $i\frac{d^2}{dx^2}$
- **(D)** $\frac{d^3}{dx^3}$

* **Formulae & Principles Used:**
  - Hermiticity condition $\hat{A}^\dagger = \hat{A}$, where $(\frac{d}{dx})^\dagger = -\frac{d}{dx}$ (from integration by parts with vanishing boundary terms) and $(c\hat{A})^\dagger = c^*\hat{A}^\dagger$.
* **Detailed Step-by-Step Solution:**
  1. Use $(\frac{d}{dx})^\dagger = -\frac{d}{dx}$ and $(\hat{A}^n)^\dagger = (\hat{A}^\dagger)^n$:
     - **(A)** $\left(\frac{d}{dx}\right)^\dagger = -\frac{d}{dx}$ (anti-Hermitian).
     - **(B)** $\left(\frac{d^2}{dx^2}\right)^\dagger = \left(-\frac{d}{dx}\right)^2 = +\frac{d^2}{dx^2}$ (Hermitian!).
     - **(C)** $\left(i\frac{d^2}{dx^2}\right)^\dagger = -i\frac{d^2}{dx^2}$ (anti-Hermitian).
     - **(D)** $\left(\frac{d^3}{dx^3}\right)^\dagger = -\frac{d^3}{dx^3}$ (anti-Hermitian).
* **Final Answer:** **(B) $\frac{d^2}{dx^2}$**
* **Exam Shortcut / Trap Check:** Remember $\hat{p} = -i\hbar\frac{d}{dx}$ is Hermitian, so $\hat{p}^2 = -\hbar^2\frac{d^2}{dx^2}$ is Hermitian $\implies \frac{d^2}{dx^2}$ is Hermitian!

**PYQ 2016 — Q.51 (MCQ)**

> **Question:** For the parity operator $P$, which of the following statements is NOT true?

- **(A)** $P^\dagger = P$
- **(B)** $P^2 = -P$
- **(C)** $P^2 = I$
- **(D)** $P^{-1} = P^\dagger$

* **Formulae & Principles Used:**
  - Parity operator action $\hat{P}\psi(\mathbf{r}) = \psi(-\mathbf{r})$, Hermiticity ($\hat{P}^\dagger = \hat{P}$), unitarity ($\hat{P}^{-1} = \hat{P}^\dagger$), and involution ($\hat{P}^2 = \hat{I}$).
* **Detailed Step-by-Step Solution:**
  1. Applying parity twice returns the original function: $\hat{P}^2\psi(\mathbf{r}) = \psi(\mathbf{r}) \implies P^2 = I$ (so **(C)** is true, and $P^{-1} = P$).
  2. Parity preserves inner products and has real eigenvalues $\pm 1$, so it is both Hermitian ($P^\dagger = P$, **(A)** true) and unitary ($P^{-1} = P^\dagger$, **(D)** true).
  3. Statement **(B)** $P^2 = -P$ would imply $I = -P \implies P = -I$, which is false since $P$ has both $+1$ and $-1$ eigenvalues.
* **Final Answer:** **(B) $P^2 = -P$**
* **Exam Shortcut / Trap Check:** Parity is simultaneously Hermitian, unitary, and self-inverse ($P = P^\dagger = P^{-1}$ and $P^2 = I$).

**PYQ 2017 — Q.54 (MCQ)**

> **Question:** Which one of the following operators is Hermitian?

- **(A)** $\frac{(p_x x^2 - x^2 p_x)}{2}$
- **(B)** $i\frac{(p_x x^2 + x^2 p_x)}{2}$
- **(C)** $e^{ip_x a}$
- **(D)** $e^{-ip_x a}$

* **Formulae & Principles Used:**
  - Hermiticity of $x$ and $p_x$: $x^\dagger = x$, $p_x^\dagger = p_x$, $(\hat{A}\hat{B})^\dagger = \hat{B}^\dagger\hat{A}^\dagger$, and $[p_x, x^2] = -2i\hbar x$.
* **Detailed Step-by-Step Solution:**
  1. Test each option explicitly:
     - **(A)** $\left(\frac{p_x x^2 - x^2 p_x}{2}\right)^\dagger = \frac{x^2 p_x - p_x x^2}{2} = -\frac{p_x x^2 - x^2 p_x}{2}$ (anti-Hermitian; in fact $\frac{1}{2}[p_x, x^2] = -i\hbar x$).
     - **(B)** $\left(i\frac{p_x x^2 + x^2 p_x}{2}\right)^\dagger = -i\frac{x^2 p_x + p_x x^2}{2} = -i\frac{p_x x^2 + x^2 p_x}{2}$ (anti-Hermitian).
     - **(C)** $(e^{ip_x a})^\dagger = e^{-ip_x a} \neq e^{ip_x a}$ (unitary, not Hermitian).
     - **(D)** $(e^{-ip_x a})^\dagger = e^{ip_x a} \neq e^{-ip_x a}$ (unitary, not Hermitian).
  2. *Exam-Paper Note:* Strictly speaking, none of the four printed expressions is Hermitian (both $\frac{1}{2}(p_x x^2 + x^2 p_x)$ without $i$, and $\frac{i}{2}(p_x x^2 - x^2 p_x) = \hbar x$, would be Hermitian—this GATE 2017 question contained a known sign/factor-$i$ misprint in the official paper, where the intended Hermitian form was $\frac{i}{2}(p_x x^2 - x^2 p_x)$ or $\frac{1}{2}(p_x x^2 + x^2 p_x)$).
* **Final Answer:** **All four printed options fail $\hat{A}^\dagger = \hat{A}$ (known GATE 2017 misprint; intended Hermitian forms are $\frac{1}{2}(p_x x^2 + x^2 p_x)$ or $\frac{i}{2}(p_x x^2 - x^2 p_x) = \hbar x$)**
* **Exam Shortcut / Trap Check:** To make any non-Hermitian product $\hat{A}\hat{B}$ Hermitian, take the symmetric combination $\frac{1}{2}(\hat{A}\hat{B} + \hat{B}\hat{A})$ or multiply the commutator by $i$: $\frac{i}{2}(\hat{A}\hat{B} - \hat{B}\hat{A})$.

**Logical Bridge:** Knowing when two Hermitian operators can be simultaneously diagonalized depends entirely on their commutator—leading us to compatibility and Complete Sets of Commuting Observables.

---

### 02.3 Commutators, Compatibility & CSCO

**Guiding Question:** When can two or more physical quantities have definite values at the exact same time, and how many labels are needed to uniquely specify a quantum state?

**Plain-Language Idea:**
Measuring one observable can disturb another unless their operators commute. Commuting observables are "compatible"—they share a common set of eigenstates and can be measured simultaneously in any order. When a single observable has degenerate eigenvalues, we add more commuting observables until every state in the basis gets a unique list of eigenvalues, forming a Complete Set of Commuting Observables (CSCO).

**Core Math, Conditions & Limits:**
- **Commutator & Algebraic Identities:** $[\hat{A}, \hat{B}] = \hat{A}\hat{B} - \hat{B}\hat{A}$. Key identities:

  $$
  [\hat{A}, \hat{B}] = -[\hat{B}, \hat{A}], \qquad [\hat{A}, \hat{B}\hat{C}] = \hat{B}[\hat{A}, \hat{C}] + [\hat{A}, \hat{B}]\hat{C}, \qquad [\hat{A}\hat{B}, \hat{C}] = \hat{A}[\hat{B}, \hat{C}] + [\hat{A}, \hat{C}]\hat{B}
  $$

- **Fundamental Commutation Relations:**
  - Canonical position–momentum: $[\hat{x}_j, \hat{p}_k] = i\hbar\delta_{jk}$, $[\hat{x}_j, \hat{x}_k] = [\hat{p}_j, \hat{p}_k] = 0$, and $[\hat{x}, \hat{p}^n] = i\hbar n\hat{p}^{n-1}$, $[\hat{x}^n, \hat{p}] = i\hbar n\hat{x}^{n-1}$.
  - Angular momentum: $[\hat{J}_i, \hat{J}_j] = i\hbar\epsilon_{ijk}\hat{J}_k$ (note: in dimensionless units $\hbar = 1$, $[\hat{J}_i, \hat{J}_j] = i\epsilon_{ijk}\hat{J}_k$).
- **Compatibility Theorem:** Two Hermitian operators $\hat{A}$ and $\hat{B}$ share a complete set of simultaneous eigenstates (are simultaneously diagonalizable) **if and only if** $[\hat{A}, \hat{B}] = 0$.
- **CSCO:** A maximal set of mutually commuting observables $\{\hat{A}, \hat{B}, \hat{C}, \dots\}$ whose simultaneous eigenvalues $(a, b, c, \dots)$ uniquely specify every basis ket $|a, b, c, \dots\rangle$ with zero remaining degeneracy (e.g., $\{\hat{H}, \hat{L}^2, \hat{L}_z\}$ for spinless central potentials).
  - *CSCO Examples:* For a spinless central potential, $\hat{H}$ alone leaves angular states degenerate, and $\{\hat{L}^2, \hat{L}_z\}$ alone leaves radial quantum number $n$ unspecified; together, $\{\hat{H}, \hat{L}^2, \hat{L}_z\}$ uniquely labels every state $|n, l, m\rangle$. Similarly, if a matrix $A$ has a doubly degenerate eigenvalue $a_2 = a_3 = 2$, adding a commuting operator $B$ that assigns $b_1 \neq b_3$ to those two states makes $\{A, B\}$ a CSCO.
- **Validity & Limits:** Any non-degenerate Hermitian operator is a CSCO by itself. If $[\hat{A}, \hat{B}] \neq 0$, measuring $\hat{A}$ then $\hat{B}$ yields a different joint probability than measuring $\hat{B}$ then $\hat{A}$.

**GATE Exam Focus & Traps:**
- **Degeneracy Trap:** If $[\hat{A}, \hat{B}] = 0$ and $\hat{A}$ has degenerate eigenstates, not every eigenstate of $\hat{A}$ is automatically an eigenstate of $\hat{B}$, though a simultaneous eigenbasis always exists.
- **Units Trap:** Always check whether a problem sets $\hbar = 1$ (giving $i\epsilon_{ijk}\hat{J}_k$) or keeps SI units ($i\hbar\epsilon_{ijk}\hat{J}_k$).

#### Solved GATE PYQs

**PYQ 2015 — Q.4 (MCQ)**

> **Question:** Let $\vec{L}$ and $\vec{p}$ be the angular and linear momentum operators, respectively, for a particle. The commutator $[L_x, p_y]$ gives

- **(A)** $-i\hbar p_z$
- **(B)** $0$
- **(C)** $i\hbar p_x$
- **(D)** $i\hbar p_z$

* **Formulae & Principles Used:**
  - $L_x = y p_z - z p_y$ and canonical commutators $[r_i, p_j] = i\hbar\delta_{ij}$, $[p_i, p_j] = 0$.
* **Detailed Step-by-Step Solution:**
  1. Substitute $L_x = y p_z - z p_y$:

     $$
     [L_x, p_y] = [y p_z - z p_y, p_y] = [y, p_y]p_z + y[p_z, p_y] - [z, p_y]p_y - z[p_y, p_y]
     $$

  2. Since $[y, p_y] = i\hbar$ and all other commutators vanish:

     $$
     [L_x, p_y] = i\hbar p_z
     $$

* **Final Answer:** **(D) $i\hbar p_z$**
* **Exam Shortcut / Trap Check:** Under rotations generated by $\vec{L}$, any vector operator $\vec{V}$ obeys $[L_i, V_j] = i\hbar\epsilon_{ijk}V_k$, so $[L_x, p_y] = i\hbar p_z$ immediately by cyclic order $x \to y \to z$.

**PYQ 2016 — Q.48 (MCQ)**

> **Question:** If $x$ and $p$ are the $x$ components of the position and the momentum operators of a particle respectively, the commutator $[x^2, p^2]$ is

- **(A)** $i\hbar(xp - px)$
- **(B)** $2i\hbar(xp - px)$
- **(C)** $i\hbar(xp + px)$
- **(D)** $2i\hbar(xp + px)$

* **Formulae & Principles Used:**
  - Product rule $[A, BC] = [A, B]C + B[A, C]$ and $[x^n, p] = i\hbar n x^{n-1}$.
* **Detailed Step-by-Step Solution:**
  1. Expand $[x^2, p^2] = [x^2, p]p + p[x^2, p]$.
  2. Evaluate $[x^2, p] = x[x, p] + [x, p]x = 2i\hbar x$.
  3. Substitute back:

     $$
     [x^2, p^2] = (2i\hbar x)p + p(2i\hbar x) = 2i\hbar(xp + px)
     $$

* **Final Answer:** **(D) $2i\hbar(xp + px)$**
* **Exam Shortcut / Trap Check:** Always keep operator ordering intact ($xp \neq px$), and verify Hermiticity: $(2i\hbar(xp+px))^\dagger = -2i\hbar(px+xp) = -[x^2, p^2]$ as required for the commutator of two Hermitian operators.

**PYQ 2018 — Q.40 (MCQ)**

> **Question:** If $H$ is the Hamiltonian for a free particle with mass $m$, the commutator $[x, [x, H]]$ is

- **(A)** $\frac{\hbar^2}{m}$
- **(B)** $-\frac{\hbar^2}{m}$
- **(C)** $-\frac{\hbar^2}{(2m)}$
- **(D)** $\frac{\hbar^2}{(2m)}$

* **Formulae & Principles Used:**
  - Free-particle Hamiltonian $H = \frac{p_x^2}{2m}$ and $[x, p_x^2] = 2i\hbar p_x$.
* **Detailed Step-by-Step Solution:**
  1. Compute the inner commutator:

     $$
     [x, H] = \frac{1}{2m}[x, p_x^2] = \frac{2i\hbar p_x}{2m} = \frac{i\hbar}{m}p_x
     $$

  2. Compute the outer commutator:

     $$
     [x, [x, H]] = \frac{i\hbar}{m}[x, p_x] = \frac{i\hbar}{m}(i\hbar) = -\frac{\hbar^2}{m}
     $$

* **Final Answer:** **(B) $-\frac{\hbar^2}{m}$**
* **Exam Shortcut / Trap Check:** Remember $[x, [x, H]] = -\frac{\hbar^2}{m}$ (negative sign from $i^2 = -1$); this is the key step in proving the Thomas–Reiche–Kuhn oscillator sum rule.

**PYQ 2024 — Q.48 (MSQ)**

> **Question:** The non-relativistic Hamiltonian for a single electron atom is $H_0 = \frac{p^2}{2m} + V(r)$ where $V(r)$ is the Coulomb potential and $m$ is the mass of the electron. Considering the spin-orbit interaction term $H' = \frac{1}{2m^2c^2}\frac{1}{r}\frac{dV}{dr}\vec{L} \cdot \vec{S}$ added to $H_0$, which of the following statement is/are true?

- **(A)** $H'$ commutes with $L^2$
- **(B)** $H'$ commutes with $L_z$ and $S_z$
- **(C)** For a given value of principal quantum number $n$ and orbital angular momentum quantum number $l$, there are $2(2l+1)$ degenerate eigenstates of $H_0$
- **(D)** $H_0, L^2, S^2, L_z$ and $S_z$ have a set of simultaneous eigenstates

* **Formulae & Principles Used:**
  - $\vec{L}\cdot\vec{S} = \frac{1}{2}(J^2 - L^2 - S^2) = L_x S_x + L_y S_y + L_z S_z$; $[L^2, L_i] = 0$, $[S^2, S_i] = 0$, while $[L_z, L_x] = i\hbar L_y \neq 0$.
* **Detailed Step-by-Step Solution:**
  1. **Check (A):** $H'$ depends radially on $r$ (which commutes with $\vec{L}$) and spin-orbitally on $\vec{L}\cdot\vec{S}$. Since $[L^2, L_i] = 0$ for $i = x, y, z$, $[H', L^2] = 0$. Thus **(A) is TRUE**.
  2. **Check (B):** $[L_z, \vec{L}\cdot\vec{S}] = [L_z, L_x]S_x + [L_z, L_y]S_y = i\hbar(L_y S_x - L_x S_y) \neq 0$. Thus $H'$ does **not** commute with $L_z$ or $S_z$ individually (only with $J_z = L_z + S_z$). **(B) is FALSE**.
  3. **Check (C):** For $H_0$ (which has no spin dependence), each $(n, l)$ has $(2l+1)$ orbital states $m_l$ times $2$ spin states $m_s = \pm 1/2$, giving $2(2l+1)$ degenerate eigenstates of $H_0$. **(C) is TRUE**.
  4. **Check (D):** $H_0$ commutes with $L^2, S^2, L_z, S_z$, and all four angular-momentum operators mutually commute. Thus they share a complete set of simultaneous eigenstates $|n, l, s, m_l, m_s\rangle$. **(D) is TRUE**.
  - *Detailed Option Check:* Writing $H' = f(r)(\vec{L}\cdot\vec{S})$ with $f(r) = \frac{1}{2m^2c^2}\frac{1}{r}\frac{dV}{dr}$, note $[f(r), L_i] = [f(r), S_i] = [L_i, S_j] = 0$.
    - **(A) True:** $[\vec{L}\cdot\vec{S}, L^2] = \sum_i [L_i, L^2]S_i = 0$ (or via $\vec{L}\cdot\vec{S} = \frac{1}{2}(J^2 - L^2 - S^2)$).
    - **(B) False:** $[\vec{L}\cdot\vec{S}, L_z] = i\hbar(L_x S_y - L_y S_x) \neq 0$ and $[\vec{L}\cdot\vec{S}, S_z] = i\hbar(L_y S_x - L_x S_y) \neq 0$; only their sum $J_z = L_z + S_z$ commutes with $H'$.
    - **(C) True:** $H_0$ is spin-independent, so each $(n, l)$ has $(2l+1)$ values of $m_l$ times $2$ spin states ($m_s = \pm 1/2$), giving $2(2l+1)$ degenerate eigenstates.
    - **(D) True:** Every pair in $\{H_0, L^2, S^2, L_z, S_z\}$ commutes, sharing simultaneous eigenstates $|n, l, s, m_l, m_s\rangle$.

* **Final Answer:** **(A), (C), (D)**
* **Exam Shortcut / Trap Check:** Spin–orbit coupling $\vec{L}\cdot\vec{S}$ commutes with $L^2, S^2, J^2, J_z$, **not** with $L_z$ or $S_z$ separately.

**Logical Bridge:** With our operator algebra and CSCOs in place, how does a state vector evolve in time under a Hamiltonian $\hat{H}$, and when does it simplify to an eigenvalue problem?

---

### 02.4 Time-Dependent vs. Time-Independent Schrödinger Equation

**Guiding Question:** How does the unitary time-evolution operator move a state forward in time, and when does the full time-dependent equation reduce to $\hat{H}\psi = E\psi$?

**Plain-Language Idea:**
The time-dependent Schrödinger equation is the master rule of motion in quantum mechanics, and its solution is a unitary rotation in Hilbert space that preserves total probability. When the Hamiltonian does not depend on time, we can separate time from space: energy eigenstates stay structurally frozen (stationary), changing only their overall phase at a rate set by their energy.

**Core Math, Conditions & Limits:**
- **Time-Dependent Schrödinger Equation (TDSE) & Evolution Operator:**

  $$
  i\hbar\frac{\partial}{\partial t}|\psi(t)\rangle = \hat{H}(t)|\psi(t)\rangle, \qquad |\psi(t)\rangle = \hat{U}(t, t_0)|\psi(t_0)\rangle
  $$

  where $\hat{U}(t, t_0)$ is unitary ($\hat{U}^\dagger\hat{U} = \hat{I}$), obeys $\hat{U}(t_2, t_0) = \hat{U}(t_2, t_1)\hat{U}(t_1, t_0)$, and satisfies $i\hbar\frac{\partial \hat{U}}{\partial t} = \hat{H}(t)\hat{U}$.
- **Time-Independent $\hat{H}$ & Separation of Variables:** When $\hat{H}$ has no explicit time dependence:

  $$
  \hat{U}(t, t_0) = \exp\left[-\frac{i\hat{H}(t - t_0)}{\hbar}\right]
  $$

  - **Operator $\hat{H}$ vs. Scalar $E_n$:** Use the operator $\hat{H}$ in $\hat{U}(t,t_0) = e^{-i\hat{H}(t-t_0)/\hbar}$ *before* acting on an eigenbasis. Once the initial state is expanded in energy eigenkets $|\alpha, t_0\rangle = \sum_n c_n |n\rangle$ (where $\hat{H}|n\rangle = E_n|n\rangle$), Taylor-expanding the exponential replaces $\hat{H}^k|n\rangle \to E_n^k|n\rangle$, turning the operator into the scalar phase $e^{-iE_n(t-t_0)/\hbar}$ for each term.

  Writing $\Psi(\mathbf{r}, t) = \psi(\mathbf{r})f(t)$ in $i\hbar\frac{\partial\Psi}{\partial t} = \hat{H}\Psi$ separates variables with separation constant $E$:

  $$
  f(t) = e^{-iEt/\hbar}, \qquad \hat{H}\psi(\mathbf{r}) = E\psi(\mathbf{r}) \quad \text{(Time-Independent Schrödinger Equation, TISE)}
  $$

- **Stationary States & Superpositions:** For a stationary state $\Psi_n(\mathbf{r}, t) = \psi_n(\mathbf{r})e^{-iE_n t/\hbar}$, $|\Psi_n(\mathbf{r},t)|^2 = |\psi_n(\mathbf{r})|^2$ is time-independent. A general solution is a linear superposition:

  $$
  |\psi(t)\rangle = \sum_n c_n e^{-iE_n t/\hbar}|n\rangle, \qquad c_n = \langle n|\psi(0)\rangle
  $$

  whose survival probability $|\langle \psi(0)|\psi(t)\rangle|^2$ oscillates at Bohr frequencies $\omega_{mn} = (E_m - E_n)/\hbar$. For a two-level superposition $|\psi(0)\rangle = c_1|1\rangle + c_2|2\rangle$, $P(t) = |c_1|^4 + |c_2|^4 + 2|c_1|^2|c_2|^2\cos\left(\frac{E_2 - E_1}{\hbar}t\right)$.
- **Validity & Limits:** If $\hat{H}(t)$ depends on time and $[\hat{H}(t_1), \hat{H}(t_2)] \neq 0$, the simple exponential $e^{-\frac{i}{\hbar}\int \hat{H}dt}$ is invalid (time-ordering is required).

**GATE Exam Focus & Traps:**
- **Relative Phase Trap:** Stationary states never evolve in probability, but a superposition of *two or more* different energy eigenstates always has time-varying $|\psi(x,t)|^2$ oscillating at $(E_2 - E_1)/\hbar$ (not $(E_2 - E_1)/2\hbar$).
- **$h$ vs. $\hbar$ Trap:** In phase $e^{-iEt/\hbar}$, always convert any time given in terms of $h$ using $h = 2\pi\hbar$.

#### Solved GATE PYQs

**PYQ 2018 — Q.47 (NAT)**

> **Question:** A two-state quantum system has energy eigenvalues $\pm\epsilon$ corresponding to the normalized states $\psi_\pm$. At time $t = 0$, the system is in quantum state $\frac{1}{\sqrt{2}}[\psi_+ + \psi_-]$. The probability that the system will be in the same state at $t = (6h/\epsilon)$ is ________ (up to two decimal places).

* **Formulae & Principles Used:**
  - Time evolution of stationary-state superposition: $|\psi(t)\rangle = \sum_n c_n e^{-iE_n t/\hbar}|\psi_n\rangle$; survival probability $P(t) = |\langle\psi(0)|\psi(t)\rangle|^2$.
* **Detailed Step-by-Step Solution:**
  1. Evolve $|\psi(0)\rangle = \frac{1}{\sqrt{2}}(\psi_+ + \psi_-)$ with $E_+ = +\epsilon$ and $E_- = -\epsilon$:

     $$
     |\psi(t)\rangle = \frac{1}{\sqrt{2}}\left(e^{-i\epsilon t/\hbar}\psi_+ + e^{+i\epsilon t/\hbar}\psi_-\right)
     $$

  2. Compute the overlap $\langle\psi(0)|\psi(t)\rangle$:

     $$
     \langle\psi(0)|\psi(t)\rangle = \frac{1}{2}\left(e^{-i\epsilon t/\hbar} + e^{+i\epsilon t/\hbar}\right) = \cos\left(\frac{\epsilon t}{\hbar}\right)
     $$

  3. At $t = \frac{6h}{\epsilon} = \frac{12\pi\hbar}{\epsilon}$, the phase is $\frac{\epsilon t}{\hbar} = 12\pi$, so:

     $$
     P(t) = \cos^2(12\pi) = 1.00
     $$

* **Final Answer:** **1.00**
* **Exam Shortcut / Trap Check:** Watch $h$ vs. $\hbar$: $h/\epsilon = 2\pi\hbar/\epsilon$, so $t = 6h/\epsilon$ corresponds to $6$ full cycles ($12\pi$ radians), returning the state to $P = 1$.

**PYQ 2019 — Q.43 (MCQ)**

> **Question:** The Hamiltonian operator for a two-level quantum system is $H = \begin{pmatrix} E_1 & 0 \\ 0 & E_2 \end{pmatrix}$. If the state of the system at $t = 0$ is given by $|\psi(0)\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}$ then $|\langle\psi(0)|\psi(t)\rangle|^2$ at a later time $t$ is

- **(A)** $\frac{1}{2}\left(1 + e^{-(E_1 - E_2)t/\hbar}\right)$
- **(B)** $\frac{1}{2}\left(1 - e^{-(E_1 - E_2)t/\hbar}\right)$
- **(C)** $\frac{1}{2}\left(1 + \cos[(E_1 - E_2)t/\hbar]\right)$
- **(D)** $\frac{1}{2}\left(1 - \cos[(E_1 - E_2)t/\hbar]\right)$

* **Formulae & Principles Used:**
  - Unitary time evolution $|\psi(t)\rangle = e^{-iHt/\hbar}|\psi(0)\rangle$.
* **Detailed Step-by-Step Solution:**
  1. Since $H$ is diagonal, $|\psi(t)\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} e^{-iE_1 t/\hbar} \\ e^{-iE_2 t/\hbar} \end{pmatrix}$.
  2. Take the inner product with $|\psi(0)\rangle$:

     $$
     \langle\psi(0)|\psi(t)\rangle = \frac{1}{2}\left(e^{-iE_1 t/\hbar} + e^{-iE_2 t/\hbar}\right)
     $$

  - *Why Diagonal $H$ Exponentiates Directly:* Since $H = \mathrm{diag}(E_1, E_2)$, $H^k = \mathrm{diag}(E_1^k, E_2^k)$, so the Taylor series gives $e^{-iHt/\hbar} = \mathrm{diag}(e^{-iE_1 t/\hbar}, e^{-iE_2 t/\hbar})$ directly (the standard basis vectors are already energy eigenstates).
  3. Square the modulus:

     $$
     |\langle\psi(0)|\psi(t)\rangle|^2 = \frac{1}{4}\left(2 + e^{i(E_1-E_2)t/\hbar} + e^{-i(E_1-E_2)t/\hbar}\right) = \frac{1}{2}\left(1 + \cos\left[\frac{(E_1 - E_2)t}{\hbar}\right]\right)
     $$

* **Final Answer:** **(C) $\frac{1}{2}\left(1 + \cos[(E_1 - E_2)t/\hbar]\right)$**
* **Exam Shortcut / Trap Check:** Check $t = 0$: $|\langle\psi(0)|\psi(0)\rangle|^2 = 1$, which immediately eliminates (B) and (D); real oscillating probability eliminates decaying exponentials (A) and (B).
- **Non-Diagonal Hamiltonians & Degenerate Gram–Schmidt Orthonormalization:**
  1. **General Procedure:** When $H$ has off-diagonal entries, first diagonalize $H$ by solving $\det(H - EI) = 0$ and $(H - E_n I)|E_n\rangle = 0$; expand $|\psi(0)\rangle = \sum_n c_n|E_n\rangle$ ($c_n = \langle E_n|\psi(0)\rangle$); then evolve as $|\psi(t)\rangle = \sum_n c_n e^{-iE_n t/\hbar}|E_n\rangle$ (equivalently $e^{-iHt/\hbar} = S\,\mathrm{diag}(e^{-iE_n t/\hbar})\,S^\dagger$).
  2. **Worked $2\times 2$ Off-Diagonal Example:** For $H = \begin{pmatrix} 0 & \Delta \\ \Delta & 0 \end{pmatrix}$ and $|\psi(0)\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$, solving $\det(H - EI) = E^2 - \Delta^2 = 0$ gives $E_\pm = \pm\Delta$ with normalized eigenvectors $|E_\pm\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ \pm 1 \end{pmatrix}$. Expanding $|\psi(0)\rangle = \frac{1}{\sqrt{2}}(|E_+\rangle + |E_-\rangle)$ gives $|\psi(t)\rangle = \begin{pmatrix} \cos(\Delta t/\hbar) \\ -i\sin(\Delta t/\hbar) \end{pmatrix}$, so off-diagonal coupling drives transitions with probability $\sin^2(\Delta t/\hbar)$.
  3. **Gram–Schmidt Within a Degenerate Subspace:** Eigenvectors for distinct eigenvalues of a Hermitian operator are automatically orthogonal, but degenerate eigenvectors need not be. Within a degenerate eigenspace, apply Gram–Schmidt ($|\tilde{e}_k\rangle = |v_k\rangle - \sum_{j=1}^{k-1}\langle e_j|v_k\rangle|e_j\rangle$, $|e_k\rangle = |\tilde{e}_k\rangle/\|\tilde{e}_k\|$), which preserves the eigenvalue. For example, $A = \begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix}$ has $\lambda_1 = 3$ ($|\mathbf{e}_3\rangle = \frac{1}{\sqrt{3}}(1,1,1)^T$) and doubly degenerate $\lambda = 0$ ($v_1 + v_2 + v_3 = 0$). Choosing non-orthogonal $\mathbf{v}_1 = (1,-1,0)^T$ and $\mathbf{v}_2 = (1,0,-1)^T$ ($\langle\mathbf{v}_1|\mathbf{v}_2\rangle = 1$), Gram–Schmidt yields orthonormal $|\mathbf{e}_1\rangle = \frac{1}{\sqrt{2}}(1,-1,0)^T$ and $|\mathbf{e}_2\rangle = \frac{1}{\sqrt{6}}(1,1,-2)^T$.

**Logical Bridge:** Before solving concrete 1D potentials, what happens when two or more *identical* quantum particles share the same Hilbert space—how does exchange symmetry restrict their allowed states?

---

### 02.5 Identical Particles, Exchange Symmetry & Pauli Exclusion

**Guiding Question:** When two or more identical quantum particles occupy the same system, why can we not track which particle is which, and how does exchange symmetry split them into bosons and fermions?

**Plain-Language Idea:**
Unlike classical billiard balls, two identical electrons or photons cannot be painted with labels and tracked separately. Swapping any two identical particles leaves all physical probabilities unchanged, which forces the total wavefunction to be either **completely symmetric** (**bosons**, integer spin) or **completely antisymmetric** (**fermions**, half-integer spin). For fermions, antisymmetry forbids any two identical particles with the same spin from sharing the exact same spatial orbital—creating the **Pauli exclusion principle** that builds the periodic table and sets ground-state filling in quantum wells.

**Core Math, Conditions & Limits:**
- **Exchange Operator $\hat{P}_{12}$ & Symmetrization Postulate:** Defining $\hat{P}_{12}\Psi(1, 2) = \Psi(2, 1)$ gives $\hat{P}_{12}^2 = \hat{I}$ with eigenvalues $\pm 1$:
  - **Identical Bosons ($s = 0, 1, 2, \dots$):** Total wavefunction is **symmetric** ($\hat{P}_{12}\Psi_S = +\Psi_S$):

    $$
    \Psi_S(1, 2) = \frac{1}{\sqrt{2}}\left[\psi_a(1)\psi_b(2) + \psi_b(1)\psi_a(2)\right] \quad (a \neq b), \qquad \Psi_S(1, 2) = \psi_a(1)\psi_a(2) \quad (a = b)
    $$

  - **Identical Fermions ($s = \frac{1}{2}, \frac{3}{2}, \dots$):** Total wavefunction is **antisymmetric** ($\hat{P}_{12}\Psi_A = -\Psi_A$), written for $N$ fermions as a **Slater determinant**:

    $$
    \Psi_A(1, 2) = \frac{1}{\sqrt{2}}\left[\psi_a(1)\psi_b(2) - \psi_b(1)\psi_a(2)\right]
    $$

    If $a = b$ (same spatial *and* spin state), $\Psi_A \equiv 0$ (**Pauli exclusion principle**).
- **Factoring Space $\times$ Spin for Two Spin-$1/2$ Fermions:** $\Psi_{\text{tot}}(1,2) = \psi_{\text{space}}(\mathbf{r}_1, \mathbf{r}_2)\,\chi_{\text{spin}}(s_1, s_2)$ must be overall **antisymmetric**:
  - **Symmetric space $\times$ Antisymmetric spin singlet ($S = 0$):** $\chi_A = \frac{1}{\sqrt{2}}(\alpha\beta - \beta\alpha)$.
  - **Antisymmetric space $\times$ Symmetric spin triplet ($S = 1$):** $\chi_S \in \{\alpha\alpha,\; \frac{1}{\sqrt{2}}(\alpha\beta + \beta\alpha),\; \beta\beta\}$.
- **Counting Two-Particle Configurations in $g$ Non-Degenerate States:**
  - **Distinguishable:** $g^2$ microstates.
  - **Identical Bosons:** $\frac{g(g+1)}{2}$ symmetric states.
  - **Identical Spinless Fermions:** $\frac{g(g-1)}{2}$ antisymmetric states.
- **Spin Degeneracy in Orbital Filling:** For identical fermions of spin $s$, each spatial orbital holds at most $g_s = 2s + 1$ particles (e.g., $2$ for spin-$1/2$ electrons; $4$ for spin-$3/2$ particles).
- **Validity & Limits:** Exchange symmetry applies strictly to **identical** particles; distinguishable particles (e.g., electron + proton, or $\uparrow$ electron + $\downarrow$ electron treated as spin-labeled) have no exchange restriction on their spatial wavefunction alone.

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta,positioning}
\begin{tikzpicture}[scale=0.86, transform shape, >=Stealth]
  \node[font=\small\bfseries] at (6.7, 3.35) {Two-Particle Exchange Symmetry: Bosons vs. Fermions};

  % Panel 1: Distinguishable (center x = 1.7)
  \node[font=\footnotesize\bfseries] at (1.7, 2.75) {Distinguishable};
  \draw[black, thick] (0.5, 1.05) -- (2.7, 1.05) node[right, font=\scriptsize] {$E_1$};
  \draw[black, thick] (0.5, 2.10) -- (2.7, 2.10) node[right, font=\scriptsize] {$E_2$};
  \fill[black] (1.1, 1.05) circle (2.8pt) node[above=3pt, font=\scriptsize] {$A$};
  \draw[black, thick, fill=white] (2.1, 2.10) circle (2.8pt) node[above=3pt, font=\scriptsize] {$B$};
  \node[font=\scriptsize, align=center] at (1.7, 0.35) {$\psi_1(1)\psi_2(2) \neq \psi_1(2)\psi_2(1)$\\(4 two-state configs)};

  % Divider 1
  \draw[black!35, dashed] (3.95, 0.05) -- (3.95, 2.95);

  % Panel 2: Identical Bosons (center x = 6.65)
  \node[font=\footnotesize\bfseries] at (6.65, 2.75) {Identical Bosons ($P_{12} = +1$)};
  \draw[black, thick] (5.4, 1.05) -- (7.7, 1.05) node[right, font=\scriptsize] {$E_1$};
  \draw[black, thick] (5.4, 2.10) -- (7.7, 2.10) node[right, font=\scriptsize] {$E_2$};
  \fill[black] (6.15, 1.05) circle (2.8pt);
  \fill[black] (6.95, 1.05) circle (2.8pt);
  \node[font=\scriptsize] at (6.55, 1.42) {Can bunch in $E_1$};
  \node[font=\scriptsize, align=center] at (6.65, 0.35) {$\Psi_S = \frac{1}{\sqrt{2}}[\psi_1(1)\psi_2(2)+\psi_2(1)\psi_1(2)]$\\(3 symmetric configs)};

  % Divider 2
  \draw[black!35, dashed] (9.35, 0.05) -- (9.35, 2.95);

  % Panel 3: Identical Fermions (center x = 12.05)
  \node[font=\footnotesize\bfseries] at (12.05, 2.75) {Identical Fermions ($P_{12} = -1$)};
  \draw[black, thick] (10.8, 1.05) -- (13.1, 1.05) node[right, font=\scriptsize] {$E_1$};
  \draw[black, thick] (10.8, 2.10) -- (13.1, 2.10) node[right, font=\scriptsize] {$E_2$};
  \draw[->, black, thick] (11.7, 0.80) -- (11.7, 1.32);
  \draw[->, black, thick] (12.2, 1.32) -- (12.2, 0.80);
  \node[font=\scriptsize] at (11.95, 1.55) {Pauli: $\uparrow\downarrow$ singlet};
  \node[font=\scriptsize, align=center] at (12.05, 0.35) {$\Psi_A = \frac{1}{\sqrt{2}}[\psi_1(1)\psi_2(2)-\psi_2(1)\psi_1(2)]$\\($\uparrow\uparrow$ forces $E_1 + E_2$)};
\end{tikzpicture}
```

*Two-particle state occupancy contrasting distinguishable particles (4 states) with identical bosons (3 symmetric states allowing bunching) and identical fermions (antisymmetric Pauli exclusion).*

**GATE Exam Focus & Traps:**
- **Total vs. Spatial Antisymmetry Trap:** Fermions require the **total** (space $\times$ spin) wavefunction to be antisymmetric—if the spin state is symmetric (triplet $\alpha\alpha$), space must be antisymmetric; if the spatial state is symmetric, spin must be the antisymmetric singlet $\frac{1}{\sqrt{2}}(\alpha\beta - \beta\alpha)$.
- **Boson Counting Trap:** Two identical bosons in two levels have **3** states ($|1,1\rangle, |2,2\rangle, \frac{1}{\sqrt{2}}(|1,2\rangle + |2,1\rangle)$), not 4.

#### Solved GATE PYQs

**PYQ 2012 — Q.18 (MCQ)**

> **Question:** Consider the wavefunction $\psi = \psi(\vec{r}_1, \vec{r}_2)\chi_s$ for a fermionic system consisting of two spin-half particles. The spatial part of the wavefunction is given by
>
>
> $$
> \psi(\vec{r}_1, \vec{r}_2) = \frac{1}{\sqrt{2}}\left[\phi_1(\vec{r}_1)\phi_2(\vec{r}_2) + \phi_2(\vec{r}_1)\phi_1(\vec{r}_2)\right]
> $$
>
> Where $\phi_1$ and $\phi_2$ are single particle states. The spin part $\chi_s$ of the wavefunction with spin states $\alpha\begin{pmatrix}1\\0\end{pmatrix}$ and $\beta\begin{pmatrix}0\\1\end{pmatrix}$ should be

- **(A)** $\frac{1}{\sqrt{2}}(\alpha\beta + \beta\alpha)$
- **(B)** $\frac{1}{\sqrt{2}}(\alpha\beta - \beta\alpha)$
- **(C)** $\alpha\alpha$
- **(D)** $\beta\beta$

* **Formulae & Principles Used:**
  - Fermionic exchange antisymmetry: $\Psi_{\text{tot}}(1,2) = \psi(\vec{r}_1,\vec{r}_2)\chi_s(1,2) = -\Psi_{\text{tot}}(2,1)$.
* **Detailed Step-by-Step Solution:**
  1. Inspect $\psi(\vec{r}_1, \vec{r}_2)$ under $\vec{r}_1 \leftrightarrow \vec{r}_2$: the $+$ sign makes $\psi(\vec{r}_1, \vec{r}_2)$ **symmetric**.
  2. For the total wavefunction of two spin-1/2 fermions to be **antisymmetric**, the spin part $\chi_s$ must be **antisymmetric** under particle exchange.
  3. Among the four spin-1/2 two-particle states, only the singlet state $\frac{1}{\sqrt{2}}(\alpha\beta - \beta\alpha)$ is antisymmetric.
* **Final Answer:** **(B) $\frac{1}{\sqrt{2}}(\alpha\beta - \beta\alpha)$**
* **Exam Shortcut / Trap Check:** Symmetric space $\implies$ antisymmetric spin singlet ($\alpha\beta - \beta\alpha$); symmetric triplet states (A, C, D) require an antisymmetric spatial part.

**PYQ 2014 — Q.13 (MCQ)**
**Related Sub-Topics:** Sub-Topic 03.4

> **Question:** The ground state and the first excited state wave functions of a one dimensional infinite potential well are $\psi_1$ and $\psi_2$, respectively. When two spin-up electrons are placed in this potential, which one of the following, with $x_1$ and $x_2$ denoting the position of the two electrons, correctly represents the space part of the ground state wave function of the system?

- **(A)** $\frac{1}{\sqrt{2}}\left[\psi_1(x_1)\psi_2(x_2) - \psi_1(x_2)\psi_2(x_1)\right]$
- **(B)** $\frac{1}{\sqrt{2}}\left[\psi_1(x_1)\psi_2(x_2) + \psi_2(x_1)\psi_1(x_2)\right]$
- **(C)** $\frac{1}{\sqrt{2}}\left[\psi_1(x_1)\psi_2(x_2) + \psi_1(x_2)\psi_2(x_1)\right]$
- **(D)** $\frac{1}{\sqrt{2}}\left[\psi_1(x_1)\psi_2(x_2) - \psi_2(x_1)\psi_1(x_2)\right]$

* **Formulae & Principles Used:**
  - Total antisymmetry for two identical fermions: $\Psi_{\text{tot}}(1, 2) = \psi_{\text{space}}(x_1, x_2)\,\chi_{\text{spin}}(1, 2)$.
* **Detailed Step-by-Step Solution:**
  1. Both electrons are "spin-up", so the spin wavefunction is $\chi_{\text{spin}} = \alpha(1)\alpha(2)$, which is **symmetric** under $1 \leftrightarrow 2$.
  2. Therefore, the spatial wavefunction $\psi_{\text{space}}(x_1, x_2)$ must be **antisymmetric**: $\psi_{\text{space}}(x_2, x_1) = -\psi_{\text{space}}(x_1, x_2)$.
  3. Notice $\psi_1(x_1)\psi_2(x_2) - \psi_1(x_2)\psi_2(x_1)$ and $\psi_1(x_1)\psi_2(x_2) - \psi_2(x_1)\psi_1(x_2)$ are algebraically identical (both (A) and (D) represent the exact Slater determinant $\frac{1}{\sqrt{2}}\det\begin{pmatrix}\psi_1(x_1)&\psi_1(x_2)\\\psi_2(x_1)&\psi_2(x_2)\end{pmatrix}$).
* **Final Answer:** **(A) and (D) (identical antisymmetric spatial wavefunction $\frac{1}{\sqrt{2}}[\psi_1(x_1)\psi_2(x_2) - \psi_1(x_2)\psi_2(x_1)]$)**
* **Exam Shortcut / Trap Check:** Identical spin-up fermions cannot share $\psi_1(x_1)\psi_1(x_2)$, so they occupy $\psi_1$ and $\psi_2$ with a minus sign (Pauli exclusion).

**PYQ 2017 — Q.39 (MCQ)**

> **Question:** Consider two particles and two non-degenerate quantum levels 1 and 2. Level 1 always contains a particle. Hence, what is the probability that level 2 also contains a particle for each of the two cases: (i) when the two particles are distinguishable and (ii) when the two particles are bosons?

- **(A)** (i) 1/2 and (ii) 1/3
- **(B)** (i) 1/2 and (ii) 1/2
- **(C)** (i) 2/3 and (ii) 1/2
- **(D)** (i) 1 and (ii) 0

* **Formulae & Principles Used:**
  - Conditional probability $P(\text{level 2 occupied} \mid \text{level 1 occupied})$ across microstates for distinguishable particles vs. identical bosons.
* **Detailed Step-by-Step Solution:**
  1. **(i) Distinguishable particles ($A, B$):** Total microstates = $2^2 = 4$: $(1,1)$, $(1,2)$, $(2,1)$, $(2,2)$.
     - States where level 1 contains at least one particle: $(1,1)$, $(1,2)$, $(2,1)$ ($3$ states).
     - Among those $3$, states where level 2 *also* contains a particle: $(1,2)$, $(2,1)$ ($2$ states).
     - Probability = $\frac{2}{3}$.
  2. **(ii) Identical bosons:** Total symmetric microstates = $\frac{2(2+1)}{2} = 3$: $|2, 0\rangle$, $|1, 1\rangle$, $|0, 2\rangle$ (occupation numbers $(n_1, n_2)$).
     - States where level 1 contains a particle ($n_1 \ge 1$): $|2, 0\rangle$, $|1, 1\rangle$ ($2$ states).
     - Among those $2$, states where level 2 *also* contains a particle ($n_2 \ge 1$): $|1, 1\rangle$ ($1$ state).
     - Probability = $\frac{1}{2}$.
* **Final Answer:** **(C) (i) 2/3 and (ii) 1/2**
  - *Occupation-Number Intuition:* For indistinguishable particles, swapping particles does not create a new state, so states are counted solely by occupation numbers $|n_1, n_2\rangle$ ($n_1 + n_2 = 2$). Conditioning on "level 1 is occupied" eliminates $(2,2)$ for distinguishable particles (leaving $2$ of $3$ states with level 2 occupied $\implies 2/3$) and eliminates $|0,2\rangle$ for identical bosons (leaving $|1,1\rangle$ out of $\{|2,0\rangle, |1,1\rangle\} \implies 1/2$), reflecting bosonic bunching.
* **Exam Shortcut / Trap Check:** This is a **conditional** probability given "level 1 always contains a particle"—never divide by the full 4 or 3 states; exclude the $(2,2)$ / $|0,2\rangle$ state first!

**Logical Bridge:** With Hilbert-space states, operators, time evolution, and exchange symmetry in place, how do we actually solve the time-independent Schrödinger equation for concrete 1D potentials like steps, wells, barriers, and delta spikes?

---

## Part 02 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Hilbert Space & Projectors | $\sum_n \lvert n\rangle\langle n\rvert = \hat{I}$, $\hat{P}_n = \lvert n\rangle\langle n\rvert$ | $\hat{P}^2 = \hat{P}$ requires $\langle n\lvert n\rangle = 1$ | Forgetting $c^*$ on bra coefficients |
| Operators & Parity | $\hat{A}^\dagger = \hat{A}$, $\hat{U}^\dagger = \hat{U}^{-1}$, $\hat{\Pi}^2 = \hat{I}$ | $(\hat{A}\hat{B})^\dagger = \hat{B}^\dagger\hat{A}^\dagger$ | Treating $\hat{x}\hat{p}$ or $e^{\hat{A}}$ ($\hat{A}^\dagger=\hat{A}$) as Hermitian/unitary |
| Commutators & CSCO | $[\hat{x}, \hat{p}] = i\hbar$, $[\hat{A}, \hat{B}] = 0 \iff$ joint basis | CSCO removes all degeneracy | Assuming degenerate eigenstates of $\hat{A}$ are eigenstates of $\hat{B}$ |
| Time Evolution | $\hat{U}(t,t_0) = e^{-i\hat{H}(t-t_0)/\hbar}$ | Valid when $\frac{\partial \hat{H}}{\partial t} = 0$ | Using single-state phase for superpositions |
| Identical Particles | $\hat{P}_{12}\Psi = \pm\Psi$ ($+$ bosons, $-$ fermions) | Fermions: total (space $\times$ spin) antisymmetric | Forgetting spin singlet/triplet when checking spatial symmetry |

> **Next Question (Leads to Part 03):** What happens when a quantum particle encounters potential steps, wells, barriers, or sharp delta spikes in one dimension?

---

## Part 03: One-Dimensional Potentials & Bound / Scattering States
**Syllabus Keywords Covered:** Step potential ($E < V_0$ total reflection with evanescent tail, $E > V_0$ partial reflection and transmission); Finite rectangular well (bound states, transcendental equations, even/odd parity solutions, number of bound states depending on well depth/width, above-barrier scattering resonances); Potential barrier tunnelling (transmission probability through a finite rectangular barrier, high-barrier/low-energy approximation, tunnelling applications such as alpha decay insight and STM concepts); Particle in 1D, 2D, and 3D boxes (infinite square well boundary conditions, quantized energy levels, normalized wavefunctions, nodal structure, degeneracy in 2D/3D boxes including accidental degeneracy); Single and double Dirac delta-function potentials (bound-state energy and wavefunction cusp condition / discontinuity in first derivative for attractive delta potentials, scattering across a delta barrier, symmetric/antisymmetric states in a double-delta potential).

> **Opening Question (From Previous Part):** What happens when a quantum particle encounters potential steps, wells, barriers, or sharp delta spikes in one dimension?

---

### 03.1 Step Potential ($E < V_0$ and $E > V_0$)

**Guiding Question:** When a particle hits a sudden potential step, why does it partially bounce back even when it has enough energy to climb over, and penetrate inside even when it does not?

**Plain-Language Idea:**
Unlike a classical ball that either climbs a hill 100% or bounces back 100% at the edge, a quantum wave must stay smooth (continuous in value and slope) across a finite step. When $E > V_0$, the change in wavelength at the step forces a reflected wave. When $E < V_0$, all particles eventually reflect back, yet the wavefunction leaks exponentially into the classically forbidden region.

**Core Math, Conditions & Limits:**
- **Setup:** $V(x) = 0$ for $x < 0$ and $V(x) = V_0 > 0$ for $x > 0$. Incident wave from left: $e^{ik_1 x}$ with $k_1 = \frac{\sqrt{2mE}}{\hbar}$.
- **Case 1: $E > V_0$ (Partial Reflection & Transmission):**
  For $x < 0$: $\psi_1(x) = A e^{ik_1 x} + B e^{-ik_1 x}$. For $x > 0$: $\psi_2(x) = C e^{ik_2 x}$ where $k_2 = \frac{\sqrt{2m(E - V_0)}}{\hbar}$.
  Matching $\psi_1(0) = \psi_2(0)$ and $\psi_1'(0) = \psi_2'(0)$ gives $A+B=C$ and $k_1(A-B)=k_2 C$, so:

  $$
  R = \frac{|j_{\text{ref}}|}{|j_{\text{inc}}|} = \left|\frac{B}{A}\right|^2 = \left(\frac{k_1 - k_2}{k_1 + k_2}\right)^2, \qquad T = \frac{|j_{\text{trans}}|}{|j_{\text{inc}}|} = \frac{k_2}{k_1}\left|\frac{C}{A}\right|^2 = \frac{4k_1 k_2}{(k_1 + k_2)^2}
  $$

  with $R + T = 1$.
- **Boundary Continuity Rules ($\psi$ vs. $\psi'$):** $\psi(x)$ must always be finite, single-valued, and continuous everywhere (since $|\psi|^2$ cannot jump). Integrating $-\frac{\hbar^2}{2m}\psi'' + V\psi = E\psi$ across $[x_0 - \epsilon, x_0 + \epsilon]$ gives $\Delta\psi'(x_0) = \frac{2m}{\hbar^2}\lim_{\epsilon\to 0}\int_{x_0-\epsilon}^{x_0+\epsilon} V(x)\psi(x)\,dx$, so $\psi'(x)$ is continuous at any **finite** potential step (including finite wells/barriers) and breaks only where $V(x) \to \infty$ (e.g., Dirac delta kink $\Delta\psi' = -\frac{2m\alpha}{\hbar^2}\psi(0)$ or rigid infinite-well walls).
- **Case 2: $E < V_0$ (Total Reflection with Evanescent Tail):**
  For $x > 0$, $k_2 \to i\kappa$ where $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$. Normalizability as $x \to +\infty$ leaves $\psi_2(x) = C e^{-\kappa x}$.
  Matching at $x=0$ gives $\frac{B}{A} = \frac{k_1 - i\kappa}{k_1 + i\kappa}$, so $R = |B/A|^2 = 1$ and $T = 0$ (zero transmitted current since $\psi_2$ is real up to a constant phase).
- **Validity & Limits:** As $E \to V_0^+$, $k_2 \to 0 \implies R \to 1, T \to 0$. As $E \gg V_0$, $k_2 \to k_1 \implies R \to 0, T \to 1$. In the $E < V_0$ regime, $|\psi_2(x)|^2 \propto e^{-2\kappa x}$ decays with probability $1/e$-length $1/(2\kappa)$, whereas amplitude $1/e$-length is $1/\kappa$.
  - *Detailed Mechanism ($E < V_0$):* For $x > 0$, $k_2 = \frac{\sqrt{2m(E-V_0)}}{\hbar} = i\kappa$ with $\kappa = \frac{\sqrt{2m(V_0-E)}}{\hbar} > 0$, so $\psi_2(x) = Ce^{-\kappa x} + De^{+\kappa x}$; normalizability forces $D = 0$. Matching $\psi_1(0) = \psi_2(0)$ ($A+B=C$) and $\psi_1'(0) = \psi_2'(0)$ ($ik_1(A-B) = -\kappa C$) yields $\frac{B}{A} = \frac{k_1 - i\kappa}{k_1 + i\kappa}$ and $\frac{C}{A} = \frac{2k_1}{k_1 + i\kappa}$. Thus $R = |B/A|^2 = 1$, while $\psi_2^*\psi_2' = -\kappa|C|^2 e^{-2\kappa x}$ is purely real, giving zero transmitted probability current ($j_{\text{trans}} = \frac{\hbar}{m}\text{Im}(\psi_2^*\psi_2') = 0 \implies T = 0$) even though $|\psi_2(x)|^2 = |C|^2 e^{-2\kappa x} \neq 0$. Note that the **amplitude** $1/e$-penetration depth is $1/\kappa$ ($\psi_2(1/\kappa) = C/e$), whereas the **probability density** $1/e$-penetration depth is $1/(2\kappa)$ ($|\psi_2(1/(2\kappa))|^2 = |C|^2/e$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

x_left = np.linspace(-6.0, 0.0, 400)
x_right = np.linspace(0.0, 6.0, 400)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.8), sharey=True)

# Case 1: E > V0 (k1 = 3.0, k2 = 1.5 -> R = 1/9, T = 8/9)
k1, k2 = 3.0, 1.5
A = 1.0
B = (k1 - k2) / (k1 + k2) * A
C = 2.0 * k1 / (k1 + k2) * A
psi1_L = np.real(A * np.exp(1j * k1 * x_left) + B * np.exp(-1j * k1 * x_left))
psi1_R = np.real(C * np.exp(1j * k2 * x_right))

ax1.step([-6.0, 0.0, 6.0], [0.0, 0.0, 1.2], where='pre', color='#666666', linestyle='--', lw=1.4, label=r'$V(x)$')
ax1.axhline(1.6, color='#444444', linestyle=':', lw=1.1, label=r'Energy $E > V_0$')
ax1.plot(x_left, 1.6 + 0.45 * psi1_L, color='black', linestyle='-', lw=1.4, label=r'$\mathrm{Re}\,\psi(x)$')
ax1.plot(x_right, 1.6 + 0.45 * psi1_R, color='black', linestyle='-', lw=1.4)
ax1.axvline(0.0, color='#888888', linestyle=':', lw=1.0)
ax1.set_title(r'Case 1: $E > V_0$ (Partial Reflection)')
ax1.set_xlabel(r'$x$')
ax1.set_ylabel(r'Energy / $\mathrm{Re}\,\psi(x)$')
ax1.set_xlim(-6.0, 6.0)
ax1.set_ylim(-0.2, 2.7)
ax1.legend(loc='lower right', fontsize=7.5)
ax1.grid(True, linestyle=':', alpha=0.6)

# Case 2: E < V0 (k1 = 2.5, kappa = 1.2 -> R = 1, T = 0)
k1_2, kappa = 2.5, 1.2
B2 = (k1_2 - 1j * kappa) / (k1_2 + 1j * kappa)
C2 = 2.0 * k1_2 / (k1_2 + 1j * kappa)
psi2_L = np.real(np.exp(1j * k1_2 * x_left) + B2 * np.exp(-1j * k1_2 * x_left))
psi2_R = np.real(C2 * np.exp(-kappa * x_right))

ax2.step([-6.0, 0.0, 6.0], [0.0, 0.0, 1.8], where='pre', color='#666666', linestyle='--', lw=1.4, label=r'$V(x)$')
ax2.axhline(1.0, color='#444444', linestyle=':', lw=1.1, label=r'Energy $E < V_0$')
ax2.plot(x_left, 1.0 + 0.35 * psi2_L, color='black', linestyle='-', lw=1.4, label=r'$\mathrm{Re}\,\psi(x)$')
ax2.plot(x_right, 1.0 + 0.35 * psi2_R, color='black', linestyle='-', lw=1.4)
ax2.axvline(0.0, color='#888888', linestyle=':', lw=1.0)
ax2.annotate(r'Evanescent $e^{-\kappa x}$', xy=(1.2, 1.0 + 0.35 * np.real(C2 * np.exp(-kappa * 1.2))),
             xytext=(12, 22), textcoords='offset points', fontsize=8,
             arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax2.set_title(r'Case 2: $E < V_0$ (Total Reflection)')
ax2.set_xlabel(r'$x$')
ax2.set_xlim(-6.0, 6.0)
ax2.legend(loc='upper left', fontsize=7.5)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

*Step-potential scattering regimes comparing partial reflection and transmission for $E > V_0$ against total reflection ($R = 1, T = 0$) with an exponentially decaying evanescent tail for $E < V_0$.*

**GATE Exam Focus & Traps:**
- **Flux Factor Trap:** For $E > V_0$, $T$ is **not** $|C/A|^2$; you must multiply by the velocity ratio $\frac{v_2}{v_1} = \frac{k_2}{k_1}$ so that $R + T = 1$.
- **Factor-of-2 Decay Length Trap:** Amplitude drops to $1/e$ at $x = 1/\kappa$, while probability density $|\psi|^2$ drops to $1/e$ at $x = 1/(2\kappa)$.

#### Solved GATE PYQs

**PYQ 2016 — Q.55 (MCQ)**

> **Question:** A particle of mass $m$ and energy $E$, moving in the positive $x$ direction, is incident on a step potential at $x = 0$, as indicated in the figure.

```python show=false trusted=true
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot([-1.0, 0.0, 0.0, 1.2], [0.0, 0.0, 0.8, 0.8], color='black', linewidth=1.8)
ax.plot([0.0, 1.2], [0.0, 0.0], color='black', linewidth=1.0, linestyle='--')
ax.annotate('', xy=(-0.35, 0.35), xytext=(-0.85, 0.35),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.4))
ax.annotate(r'$E$', xy=(-0.6, 0.35), xytext=(0, 8), textcoords='offset points', ha='center', fontsize=11)
ax.annotate(r'$V_0$', xy=(0.6, 0.8), xytext=(0, 6), textcoords='offset points', ha='center', fontsize=11)
ax.annotate(r'$x = 0$', xy=(0.0, 0.0), xytext=(0, -15), textcoords='offset points', ha='center', fontsize=10)
ax.plot(0.65, 0.0, marker='|', color='black', markersize=8)
ax.annotate(r'$x = x_0$', xy=(0.65, 0.0), xytext=(0, -15), textcoords='offset points', ha='center', fontsize=10)
ax.set_xlim(-1.1, 1.3)
ax.set_ylim(-0.2, 1.1)
ax.axis('off')
plt.tight_layout()
```

*Potential step profile $V(x)$ of height $V_0$ at $x = x_0$ given in the question.*

> The height of the potential is $V_0$, where $V_0 > E$. At $x = x_0$, where $x_0 > 0$, the probability of finding the electron is $1/e$ times the probability of finding it at $x = 0$. If $\alpha = \sqrt{\frac{2m(V_0 - E)}{\hbar^2}}$, the value of $x_0$ is

- **(A)** $\frac{2}{\alpha}$
- **(B)** $\frac{1}{\alpha}$
- **(C)** $\frac{1}{2\alpha}$
- **(D)** $\frac{1}{4\alpha}$

* **Formulae & Principles Used:**
  - Evanescent wavefunction inside a step barrier ($E < V_0$, $x > 0$): $\psi(x) = C e^{-\alpha x}$ where $\alpha = \sqrt{\frac{2m(V_0 - E)}{\hbar^2}}$, and probability density $P(x) = |\psi(x)|^2$.
* **Detailed Step-by-Step Solution:**
  1. For $x \ge 0$, the decaying solution is $\psi(x) = \psi(0) e^{-\alpha x}$.
  2. The probability density at $x = x_0$ is:

     $$
     P(x_0) = |\psi(x_0)|^2 = |\psi(0)|^2 e^{-2\alpha x_0} = P(0)\,e^{-2\alpha x_0}
     $$

  3. Set $\frac{P(x_0)}{P(0)} = \frac{1}{e} = e^{-1}$:

     $$
     e^{-2\alpha x_0} = e^{-1} \implies 2\alpha x_0 = 1 \implies x_0 = \frac{1}{2\alpha}
     $$

* **Final Answer:** **(C) $\frac{1}{2\alpha}$**
* **Exam Shortcut / Trap Check:** Probability density $|\psi|^2 \propto e^{-2\alpha x}$ decays **twice as fast** as the amplitude $\psi \propto e^{-\alpha x}$—forgetting to square $\psi$ gives the trap answer $1/\alpha$ (B).

**PYQ 2017 — Q.37 (NAT)**

> **Question:** A free electron of energy 1 eV is incident upon a one-dimensional finite potential step of height 0.75 eV. The probability of its reflection from the barrier is _______ (up to two decimal places).

* **Formulae & Principles Used:**
  - Step potential reflection coefficient for $E > V_0$: $R = \left(\frac{k_1 - k_2}{k_1 + k_2}\right)^2$, where $k_1 = \frac{\sqrt{2mE}}{\hbar}$ and $k_2 = \frac{\sqrt{2m(E - V_0)}}{\hbar}$.
* **Detailed Step-by-Step Solution:**
  1. Compute the ratio $k_2 / k_1$:

     $$
     \frac{k_2}{k_1} = \sqrt{\frac{E - V_0}{E}} = \sqrt{\frac{1.00 - 0.75}{1.00}} = \sqrt{0.25} = 0.5
     $$

  2. Substitute into the reflection formula:

     $$
     R = \left(\frac{1 - k_2/k_1}{1 + k_2/k_1}\right)^2 = \left(\frac{1 - 0.5}{1 + 0.5}\right)^2 = \left(\frac{0.5}{1.5}\right)^2 = \left(\frac{1}{3}\right)^2 = \frac{1}{9} \approx 0.1111 \approx 0.11
     $$

* **Final Answer:** **0.11**
* **Exam Shortcut / Trap Check:** Even when $E > V_0$, quantum mechanics gives non-zero reflection ($R = 1/9$ here), whereas a classical particle would transmit with $100\%$ probability.

**PYQ 2024 — Q.29 (MCQ)**

> **Question:** The wavefunction for particle is given by the form $e^{i(\alpha x - \beta t)}$, where $\alpha$ and $\beta$ real constants. In which one of the following potentials $V(x)$, the particle is moving?

- **(A)** $V(x) \propto \alpha^2 x^2$
- **(B)** $V(x) \propto e^{-\alpha x}$
- **(C)** $V(x) = 0$
- **(D)** $V(x) \propto \sin(\alpha x)$

* **Formulae & Principles Used:**
  - Time-dependent Schrödinger equation: $i\hbar\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2\psi}{\partial x^2} + V(x)\psi$.
* **Detailed Step-by-Step Solution:**
  1. Substitute $\psi(x, t) = e^{i(\alpha x - \beta t)}$ into both sides of the TDSE:

     $$
     i\hbar(-i\beta)\psi = -\frac{\hbar^2}{2m}(i\alpha)^2\psi + V(x)\psi \implies \hbar\beta = \frac{\hbar^2\alpha^2}{2m} + V(x)
     $$

  2. Since $\alpha$ and $\beta$ are constants, $V(x) = \hbar\beta - \frac{\hbar^2\alpha^2}{2m}$ is a constant (zero up to an energy reference), which matches **(C)** $V(x) = 0$ (free particle plane wave).
* **Final Answer:** **(C) $V(x) = 0$**
* **Exam Shortcut / Trap Check:** A pure plane wave $e^{i(kx - \omega t)}$ is an eigenstate of momentum $\hat{p}$ and can only solve the Schrödinger equation when $V(x)$ is spatially constant ($V(x) = 0$).

**Logical Bridge:** What happens if the potential drops back down after a finite distance $2a$, trapping waves inside a finite rectangular well?

---

### 03.2 Finite Rectangular Well (Bound States & Resonances)

**Guiding Question:** How many discrete bound states can a finite potential well hold, and why can an unbound particle pass through it with 100% transmission at special energies?

**Plain-Language Idea:**
A finite well traps particles with negative energy ($-V_0 < E < 0$), but unlike an infinite box, the wavefunction leaks slightly into the walls. Because the well is symmetric, solutions split into even and odd parities, and there is always at least one bound state no matter how shallow the well is. Above the well ($E > 0$), waves reflecting off the front and back edges can interfere destructively in reflection, giving perfect transmission resonances.

**Core Math, Conditions & Limits:**
- **Bound States ($-V_0 < E < 0$):** For $V(x) = -V_0$ ($|x| < a$) and $0$ ($|x| > a$), define $l = \frac{\sqrt{2m(E+V_0)}}{\hbar}$ and $\kappa = \frac{\sqrt{-2mE}}{\hbar}$. Let $z = la$, $z_0 = \frac{a\sqrt{2mV_0}}{\hbar}$, so $\kappa a = \sqrt{z_0^2 - z^2}$.
  Matching $\psi$ and $\psi'$ at $x = a$ yields two transcendental equations:
  - **Even parity** ($\psi(-x) = +\psi(x)$, $\cos(lx)$ inside): $\kappa = l\tan(la) \implies \tan z = \frac{\sqrt{z_0^2 - z^2}}{z}$
  - **Odd parity** ($\psi(-x) = -\psi(x)$, $\sin(lx)$ inside): $\kappa = -l\cot(la) \implies -\cot z = \frac{\sqrt{z_0^2 - z^2}}{z}$
- **Number of Bound States:** Even-state intersections occur at $z_0 > 0, \pi, 2\pi, \dots$; odd-state intersections occur at $z_0 > \frac{\pi}{2}, \frac{3\pi}{2}, \dots$. Thus:
  - There is **always at least 1 even bound state** for any $V_0 > 0$.
  - Total number of bound states is $N = \text{ceil}\left(\frac{2 z_0}{\pi}\right)$ (or $n$ bound states when $\frac{(n-1)\pi}{2} < z_0 \le \frac{n\pi}{2}$).
- **Above-Barrier Scattering ($E > 0$):** For $V(x) = -V_0$ on $[0, 2a]$ (width $L = 2a$), the transmission coefficient is:

  $$
  T = \left[1 + \frac{V_0^2}{4E(E + V_0)}\sin^2(l L)\right]^{-1}, \qquad l = \frac{\sqrt{2m(E + V_0)}}{\hbar}
  $$

  **Transmission resonances ($T = 1$)** occur whenever $l L = n\pi$ ($n = 1, 2, 3, \dots$), i.e., $E_n + V_0 = \frac{n^2\pi^2\hbar^2}{2m L^2}$ (Ramsauer–Townsend effect).
- **Validity & Limits:** As $V_0 \to \infty$ ($z_0 \to \infty$), $\tan z \to \infty$ and $\cot z \to 0$ recover the infinite well eigenvalues $l a = \frac{n\pi}{2}$. For a **half-finite well** ($V = \infty$ for $x < 0$, $-V_0$ for $0 < x < a$, $0$ for $x > a$), only the **odd** solutions survive, so a bound state exists only if $z_0 > \frac{\pi}{2}$.
  - *Detailed Derivation & Physical Picture:* Inside $|x|<a$ ($E > -V_0$), $\psi'' = -l^2\psi$ oscillates ($\cos(lx)$ even, $\sin(lx)$ odd); outside $|x|>a$ ($E < 0$), $\psi'' = \kappa^2\psi$ decays as $Fe^{-\kappa|x|}$. Since $l^2 + \kappa^2 = \frac{2mV_0}{\hbar^2}$, multiplying by $a^2$ yields $(la)^2 + (\kappa a)^2 = z_0^2 \implies \kappa a = \sqrt{z_0^2 - z^2}$. Dividing the $\psi'(a)$ and $\psi(a)$ matching equations eliminates the amplitudes to give $\tan z = \frac{\sqrt{z_0^2 - z^2}}{z}$ (even) and $-\cot z = \frac{\sqrt{z_0^2 - z^2}}{z}$ (odd). Because $f(z) = \frac{\sqrt{z_0^2 - z^2}}{z}$ falls monotonically from $+\infty$ at $z\to 0^+$ to $0$ at $z = z_0$, it always crosses the first $\tan z$ branch in $(0, \pi/2)$, guaranteeing at least one even bound state for any $V_0 > 0$, with a new state added every time $z_0$ crosses a multiple of $\pi/2$ (alternating even, odd, even, ...). For $E > 0$, when $lL = n\pi$ an integer number of half-wavelengths fits inside $L = 2a$, causing destructive interference between front-edge and back-edge reflections ($T = 1$, Ramsauer–Townsend effect).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

z = np.linspace(0.05, 5.5, 1500)
z0 = 4.2

tan_z = np.tan(z)
tan_z = np.where(np.abs(np.cos(z)) < 0.08, np.nan, tan_z)
tan_z = np.where(tan_z < 0.0, np.nan, tan_z)

mcot_z = -1.0 / np.tan(z)
mcot_z = np.where(np.abs(np.sin(z)) < 0.08, np.nan, mcot_z)
mcot_z = np.where(mcot_z < 0.0, np.nan, mcot_z)

z_rad = np.linspace(0.05, z0 - 1e-4, 600)
rhs = np.sqrt(np.maximum(z0**2 - z_rad**2, 0.0)) / z_rad

fig, ax = plt.subplots(figsize=(6.2, 4.2))
ax.plot(z, tan_z, color='black', linestyle='-', lw=1.5, label=r'$\tan z$ (Even parity)')
ax.plot(z, mcot_z, color='#555555', linestyle='--', lw=1.5, label=r'$-\cot z$ (Odd parity)')
ax.plot(z_rad, rhs, color='#222222', linestyle='-.', lw=1.8, label=r'$\sqrt{z_0^2 - z^2}/z$ ($z_0=4.2$)')

from scipy.optimize import brentq
# Exact bound state intersections for z0 = 4.2 (3 bound states: even, odd, even)
f_even = lambda zval: np.tan(zval) - np.sqrt(z0**2 - zval**2) / zval
f_odd = lambda zval: -1.0 / np.tan(zval) - np.sqrt(z0**2 - zval**2) / zval
roots_even = [brentq(f_even, 0.2, 1.55), brentq(f_even, 3.16, 4.19)]
roots_odd = [brentq(f_odd, 1.60, 3.10)]
ax.plot(roots_even, np.tan(roots_even), 'ko', ms=6, label=r'Even bound states')
ax.plot(roots_odd, -1.0 / np.tan(roots_odd), 'ks', ms=6, mfc='white', mew=1.5, label=r'Odd bound state')

ax.axvline(np.pi / 2.0, color='#777777', linestyle=':', lw=1.1)
ax.annotate(r'Odd threshold $\pi/2$', xy=(np.pi / 2.0, 4.8), xytext=(6, -4),
            textcoords='offset points', fontsize=8)

ax.set_xlim(0.0, 5.2)
ax.set_ylim(0.0, 6.0)
ax.set_xlabel(r'$z = la$')
ax.set_ylabel(r'Dimensionless RHS / LHS')
ax.set_title(r'Finite Square Well Bound States ($z_0 = 4.2 \Rightarrow 3$ Bound States)')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

*Graphical intersection of the even ($\tan z$) and odd ($-\cot z$) transcendental curves with $\sqrt{z_0^2 - z^2}/z$ for $z_0 = 4.2$, yielding three bound states in alternating even–odd–even parity.*

**GATE Exam Focus & Traps:**
- **Half-Well Threshold Trap:** A symmetric 1D finite well *always* has $\ge 1$ bound state, whereas an asymmetric/half-well (infinite wall at $x=0$) requires $V_0 a^2 > \frac{\pi^2\hbar^2}{8m}$ to hold even one bound state.
- **Resonance Condition Trap:** $T = 1$ occurs when an integer number of half-wavelengths fit inside the well ($k_{\text{in}} L = n\pi$), matching the energy levels of an infinite well of the same width $L$.

**Logical Bridge:** Now flip the sign of the potential from a well ($-V_0$) to a positive barrier ($+V_0$): how does a particle with $E < V_0$ cross a region it classically cannot enter?

---

### 03.3 Potential Barrier Tunnelling

**Guiding Question:** How does a quantum particle tunnel through a barrier higher than its own energy, and what controls how strongly the transmission drops?

**Plain-Language Idea:**
Inside a barrier where $E < V_0$, the wavefunction does not oscillate—it decays exponentially. If the barrier is finite in width, the decaying wave has not dropped to zero by the far side, so a small oscillating wave emerges on the right. Because the decay sits inside an exponential, small changes in barrier width, barrier height, or particle mass cause huge changes in tunneling probability.

**Core Math, Conditions & Limits:**
- **Finite Rectangular Barrier:** $V(x) = V_0 > 0$ for $0 \le x \le a$, and $0$ elsewhere. For $0 < E < V_0$, define $k = \frac{\sqrt{2mE}}{\hbar}$ and $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar}$.
  Matching $\psi$ and $\psi'$ at $x = 0$ and $x = a$ gives the exact transmission probability:

  $$
  T = \left[1 + \frac{V_0^2}{4E(V_0 - E)}\sinh^2(\kappa a)\right]^{-1}
  $$

- **High/Wide Barrier Approximation ($\kappa a \gg 1$):** Since $\sinh(\kappa a) \approx \frac{1}{2}e^{\kappa a} \gg 1$:

  $$
  T \approx \frac{16 E(V_0 - E)}{V_0^2} e^{-2\kappa a} = T_0\,e^{-2\kappa a}, \qquad 2\kappa a = \frac{2a\sqrt{2m(V_0 - E)}}{\hbar}
  $$

- **Tunnelling Applications:**
  - **Alpha decay (Gamow model):** An $\alpha$-particle tunnels through the Coulomb barrier $V(r) = \frac{2Ze^2}{4\pi\varepsilon_0 r}$ from nuclear radius $R$ to classical turning point $r_0$, giving $T \sim \exp\left(-2\int_R^{r_0}\frac{\sqrt{2m(V(r)-E)}}{\hbar}\,dr\right)$ (Geiger–Nuttall law).
  - **Scanning Tunnelling Microscope (STM):** Vacuum gap of width $d$ and work function $\phi \approx V_0 - E$ gives tunneling current $I \propto e^{-2\kappa d}$, making STM exponentially sensitive to atomic-scale surface height changes $\Delta d$.
- **Validity & Limits:** For $E > V_0$, replace $\kappa \to i k_2$ so $\sinh(\kappa a) \to i\sin(k_2 a)$ and $\sinh^2(\kappa a)/(V_0-E) \to \sin^2(k_2 a)/(E-V_0)$, giving barrier resonances $T = 1$ at $k_2 a = n\pi$. At $E = V_0$, taking the limit gives $T = \left[1 + \frac{m V_0 a^2}{2\hbar^2}\right]^{-1}$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

a = 2.0
x1 = np.linspace(-5.0, 0.0, 400)
x2 = np.linspace(0.0, a, 250)
x3 = np.linspace(a, 7.0, 400)

# Illustrative E < V0 parameters (hbar=1, 2m=1 -> k=2.2, kappa=1.1)
k, kappa = 2.2, 1.1
# Exact transfer matrix amplitudes for normalized transmitted wave e^{ik(x-a)}
T_amp = 1.0 / (np.cosh(kappa * a) - 1j * (k**2 - kappa**2) / (2.0 * k * kappa) * np.sinh(kappa * a))
psi3 = 0.35 * np.real(T_amp * np.exp(1j * k * (x3 - a)))

# Match inside and left purely for clean continuous visualization
C_plus = 0.5 * (1.0 + 1j * k / kappa) * T_amp
C_minus = 0.5 * (1.0 - 1j * k / kappa) * T_amp
psi2 = 0.35 * np.real(C_plus * np.exp(kappa * (x2 - a)) + C_minus * np.exp(-kappa * (x2 - a)))
A_inc = 0.5 * ((1.0 + kappa / (1j * k)) * C_plus * np.exp(-kappa * a) + (1.0 - kappa / (1j * k)) * C_minus * np.exp(kappa * a))
B_ref = 0.5 * ((1.0 - kappa / (1j * k)) * C_plus * np.exp(-kappa * a) + (1.0 + kappa / (1j * k)) * C_minus * np.exp(kappa * a))
psi1 = 0.35 * np.real(A_inc * np.exp(1j * k * x1) + B_ref * np.exp(-1j * k * x1))

fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.step([-5.0, 0.0, a, 7.0], [0.0, 0.0, 2.0, 0.0], where='post', color='#555555', linestyle='--', lw=1.6, label=r'Barrier $V(x)$')
ax.axhline(1.2, color='#777777', linestyle=':', lw=1.2, label=r'Energy $E < V_0$')

ax.plot(x1, 1.2 + psi1, color='black', linestyle='-', lw=1.4, label=r'$\mathrm{Re}\,\psi(x)$')
ax.plot(x2, 1.2 + psi2, color='black', linestyle='-', lw=1.4)
ax.plot(x3, 1.2 + psi3, color='black', linestyle='-', lw=1.4)

ax.annotate(r'Exponential decay ($\sim e^{-\kappa x}$)', xy=(0.9, 1.2 + psi2[110]), xytext=(14, 24),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Transmitted ($T \propto e^{-2\kappa a}$)', xy=(4.5, 1.2 + psi3[200]), xytext=(-25, -35),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(-5.0, 7.0)
ax.set_ylim(-0.2, 2.55)
ax.set_xlabel(r'Position $x$')
ax.set_ylabel(r'Energy / Wavefunction')
ax.set_title(r'Quantum Tunnelling Through a Rectangular Potential Barrier ($E < V_0$)')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

*Wavefunction amplitude and probability density across a rectangular barrier ($E < V_0$), showing oscillatory incidence, exponential attenuation inside the barrier, and reduced-amplitude transmission.*

**GATE Exam Focus & Traps:**
- **Exponent Factor-of-2 Trap:** Tunnelling probability scales as $e^{-2\kappa a}$ (from $|\psi|^2$), **not** $e^{-\kappa a}$ (which is only the wavefunction amplitude).
- **Mass & Width Sensitivity:** Heavier particles (like protons vs. electrons) tunnel dramatically less because $\kappa \propto \sqrt{m}$.

**Logical Bridge:** What happens when the barrier walls become infinitely high, trapping the particle completely inside 1D, 2D, or 3D boxes?

---

### 03.4 Particle in 1D, 2D, and 3D Boxes

**Guiding Question:** How do rigid walls quantize energy and create degenerate energy levels when we move from 1D to 2D and 3D boxes?

**Plain-Language Idea:**
Infinitely high walls force the wavefunction to be strictly zero at the boundaries, just like a guitar string tied at both ends. Only integer numbers of half-wavelengths fit inside, quantizing energy. In 2D and 3D symmetric (square or cubic) boxes, swapping quantum numbers along equal axes produces different wavefunctions with the exact same energy—a phenomenon called degeneracy.

**Core Math, Conditions & Limits:**
- **1D Infinite Well ($0 \le x \le L$):** $\psi(0) = \psi(L) = 0$ gives:

  $$
  \psi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{n^2 \pi^2 \hbar^2}{2m L^2}, \qquad n = 1, 2, 3, \dots
  $$

  - **Shifted Box ($-a/2 \le x \le a/2$, width $a$):** $\psi_n(x) = \sqrt{\frac{2}{a}}\cos\left(\frac{n\pi x}{a}\right)$ for odd $n = 1, 3, \dots$ (even parity) and $\sqrt{\frac{2}{a}}\sin\left(\frac{n\pi x}{a}\right)$ for even $n = 2, 4, \dots$ (odd parity).
  - **Nodal Structure:** $\psi_n$ has $n - 1$ interior nodes (zeros inside $(0, L)$).
- **2D Square Box ($0 \le x, y \le L$):**

  $$
  \psi_{n_x,n_y}(x,y) = \frac{2}{L}\sin\left(\frac{n_x\pi x}{L}\right)\sin\left(\frac{n_y\pi y}{L}\right), \qquad E_{n_x,n_y} = \frac{\pi^2\hbar^2}{2mL^2}\left(n_x^2 + n_y^2\right)
  $$

  First few levels (in units of $E_1 = \frac{\pi^2\hbar^2}{2mL^2}$): $(1,1)\to 2$ ($g=1$); $(1,2),(2,1)\to 5$ ($g=2$); $(2,2)\to 8$ ($g=1$); $(1,3),(3,1)\to 10$ ($g=2$).
- **3D Cubic Box ($0 \le x, y, z \le L$):**

  $$
  \psi_{n_x,n_y,n_z} = \sqrt{\frac{8}{L^3}}\sin\left(\frac{n_x\pi x}{L}\right)\sin\left(\frac{n_y\pi y}{L}\right)\sin\left(\frac{n_z\pi z}{L}\right), \qquad E_{n_x,n_y,n_z} = \frac{\pi^2\hbar^2}{2mL^2}\left(n_x^2 + n_y^2 + n_z^2\right)
  $$

  Level ladder in units of $E_1$: $(1,1,1)\to 3$ ($g=1$); $(2,1,1)\to 6$ ($g=3$); $(2,2,1)\to 9$ ($g=3$); $(3,1,1)\to 11$ ($g=3$); $(2,2,2)\to 12$ ($g=1$); $(3,2,1)\to 14$ ($g=6$).
- **Accidental Degeneracy:** Occurs when *different* unordered triplets yield the same sum of squares—for example, $3^2+3^2+3^2 = 27 = 5^2+1^2+1^2$ ($g = 1 + 3 = 4$) or in 2D, $5^2+5^2 = 50 = 7^2+1^2$ ($g = 1 + 2 = 3$).
- **Validity & Limits:** At an infinite wall, $\psi$ is continuous ($\psi = 0$), while $\psi'$ is **discontinuous**. Useful 1D box expectation values on $[0, L]$: $\langle x \rangle_n = \frac{L}{2}$, $\langle x^2 \rangle_n = L^2\left(\frac{1}{3} - \frac{1}{2n^2\pi^2}\right)$, $\langle p \rangle_n = 0$, $\langle p^2 \rangle_n = 2mE_n$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.0, 1.0, 400)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 4.0), sharex=True)

styles = ['-', '--', '-.']
colors = ['black', '#444444', '#777777']
energies = [1.0, 4.0, 9.0]

for idx, n in enumerate([1, 2, 3]):
    psi = np.sqrt(2.0) * np.sin(n * np.pi * x)
    ax1.axhline(energies[idx], color='#bbbbbb', linestyle=':', lw=0.9)
    ax1.plot(x, energies[idx] + 0.55 * psi, color=colors[idx], linestyle=styles[idx], lw=1.5,
             label=rf'$n={n}$ ($E_{n}={n**2}E_1$, nodes$={n-1}$)')
    ax2.plot(x, psi**2, color=colors[idx], linestyle=styles[idx], lw=1.5,
             label=rf'$|\psi_{n}(x)|^2$')

ax1.axvline(0.0, color='black', lw=2.0)
ax1.axvline(1.0, color='black', lw=2.0)
ax1.set_xlabel(r'$x / L$')
ax1.set_ylabel(r'Energy ($E / E_1$) & $\psi_n(x)$')
ax1.set_title(r'1D Infinite Well: $E_n \propto n^2$')
ax1.set_xlim(-0.05, 1.05)
ax1.set_ylim(0.0, 13.4)
ax1.legend(loc='upper left', fontsize=7.5)
ax1.grid(True, linestyle=':', alpha=0.6)

ax2.set_xlabel(r'$x / L$')
ax2.set_ylabel(r'Probability Density $|\psi_n(x)|^2$')
ax2.set_title(r'Probability Density & Nodes')
ax2.set_xlim(-0.05, 1.05)
ax2.set_ylim(0.0, 2.55)
ax2.legend(loc='upper right', fontsize=8)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

*Energy-level spacing ($E_n \propto n^2$) and probability densities $|\psi_n(x)|^2$ for the lowest 1D infinite-well states, illustrating $n - 1$ interior nodes and vanishing amplitudes at the walls.*

**GATE Exam Focus & Traps:**
- **Zero-Index Trap:** Box quantum numbers start at $n = 1$ (never $0$).
- **Symmetry-to-Accidental Degeneracy Trap:** Never assume degeneracy is only $3!$ or $3$; always check if another integer partition gives the same $n_x^2 + n_y^2 + n_z^2$ (e.g., $27 = 3^2+3^2+3^2 = 5^2+1^2+1^2$).

#### Solved GATE PYQs

**PYQ 2012 — Q.5 (MCQ)**

> **Question:** A particle of mass $m$ is confined in a two dimensional square well potential of dimension $a$. This potential $V(x, y)$ is given by
>
>
> $$
> V(x, y) = 0 \text{ for } -a < x < a \text{ and } -a < y < a
> $$
>
>
> $$
> = \infty \text{ elsewhere}
> $$
>
> The energy of the first excited state for this particle is given by,

- **(A)** $\frac{\pi^2\hbar^2}{2ma^2}$
- **(B)** $\frac{2\pi^2\hbar^2}{ma^2}$
- **(C)** $\frac{5\pi^2\hbar^2}{2ma^2}$
- **(D)** $\frac{4\pi^2\hbar^2}{ma^2}$

* **Formulae & Principles Used:**
  - 2D square infinite well energy levels (side length $L$): $E_{n_x, n_y} = \frac{\pi^2\hbar^2}{2mL^2}\left(n_x^2 + n_y^2\right)$ ($n_x, n_y = 1, 2, 3, \dots$).
* **Detailed Step-by-Step Solution:**
  1. For a 2D square box of side length $L$, the ground state is $(n_x, n_y) = (1, 1)$ with $n_x^2 + n_y^2 = 2$, and the first excited state is $(1, 2)$ or $(2, 1)$ with $n_x^2 + n_y^2 = 1 + 4 = 5$.
  2. Taking the stated phrase "square well potential of dimension $a$" ($L = a$) gives:

     $$
     E_{1,2} = \frac{5\pi^2\hbar^2}{2ma^2}
     $$

     which matches option **(C)**.
  3. *Exam-Paper Note:* Literally, $-a < x < a$ has total width $L = 2a$, which would give $\frac{5\pi^2\hbar^2}{8ma^2}$ (not listed among the options); the official GATE 2012 question intended $L = a$ ("dimension $a$"), yielding **(C)**.
* **Final Answer:** **(C) $\frac{5\pi^2\hbar^2}{2ma^2}$**
* **Exam Shortcut / Trap Check:** Always check whether a symmetric well $[-a, a]$ has width $L = 2a$ or $L = a$; here $n_x^2 + n_y^2 = 5$ immediately points to **(C)**.

**PYQ 2015 — Q.49 (NAT)**
**Related Sub-Topics:** Sub-Topic 02.5

> **Question:** Consider a system of eight non-interacting, identical quantum particles of spin-$\frac{3}{2}$ in a one dimensional box of length $L$. The minimum excitation energy of the system, in units of $\frac{\pi^2\hbar^2}{2mL^2}$ is _______

* **Formulae & Principles Used:**
  - Spin degeneracy for fermions of spin $s$: $g_s = 2s + 1$; 1D box levels $E_n = n^2 E_1$ ($E_1 = \frac{\pi^2\hbar^2}{2mL^2}$).
* **Detailed Step-by-Step Solution:**
  1. For $s = 3/2$, each spatial level $n$ holds $g_s = 2\left(\frac{3}{2}\right) + 1 = 4$ identical fermions.
  2. Fill $8$ particles from the bottom:
     - $n = 1$ ($E_1 = 1$): $4$ particles.
     - $n = 2$ ($E_2 = 4$): $4$ particles (full!).
  3. The lowest-energy excitation promotes $1$ particle from the highest occupied level ($n = 2$) to the lowest empty level ($n = 3$, $E_3 = 9$):

     $$
     \Delta E_{\min} = E_3 - E_2 = (3^2 - 2^2)\frac{\pi^2\hbar^2}{2mL^2} = (9 - 4)\frac{\pi^2\hbar^2}{2mL^2} = 5\left(\frac{\pi^2\hbar^2}{2mL^2}\right)
     $$

* **Final Answer:** **5**
* **Exam Shortcut / Trap Check:** Spin-$3/2$ fermions have $2s+1 = 4$ states per level, not $2$ (electrons).

**PYQ 2016 — Q.30 (NAT)**
**Related Sub-Topics:** Sub-Topic 02.5

> **Question:** A two-dimensional square rigid box of side $L$ contains six non-interacting electrons at $T = 0\text{ K}$. The mass of the electron is $m$. The ground state energy of the system of electrons, in units of $\frac{\pi^2\hbar^2}{2mL^2}$ is _______

* **Formulae & Principles Used:**
  - 2D square box energies $E_{n_x,n_y} = (n_x^2 + n_y^2)\frac{\pi^2\hbar^2}{2mL^2}$; electron spin degeneracy $g_s = 2$.
* **Detailed Step-by-Step Solution:**
  1. List the lowest 2D spatial states and their capacities ($2$ electrons each):
     - $(1, 1)$: $n_x^2 + n_y^2 = 2$, holds $2$ electrons $\implies 2 \times 2 = 4$ units.
     - $(1, 2)$ and $(2, 1)$: $n_x^2 + n_y^2 = 5$, $2$ degenerate orbitals hold $4$ electrons $\implies 4 \times 5 = 20$ units.
  2. Total electrons placed = $2 + 4 = 6$. Total ground-state energy:

     $$
     E_{\text{tot}} = 4 + 20 = 24\left(\frac{\pi^2\hbar^2}{2mL^2}\right)
     $$

* **Final Answer:** **24**
* **Exam Shortcut / Trap Check:** Don't forget the factor of $2$ for $(1,2)$ and $(2,1)$ orbital degeneracy *plus* $2$ for spin—4 electrons sit at $n_x^2+n_y^2 = 5$.

**PYQ 2020 — Q.21 (MCQ)**

> **Question:** A quantum particle is subjected to the potential
>
>
> $$
> V(x) = \begin{cases} \infty, & x \le -\frac{a}{2} \\ 0, & -\frac{a}{2} < x < \frac{a}{2} \\ \infty, & x \ge \frac{a}{2} \end{cases}
> $$
>
> The ground state wave function of the particle is proportional to

- **(A)** $\cos\left(\frac{\pi x}{2a}\right)$
- **(B)** $\cos\left(\frac{\pi x}{a}\right)$
- **(C)** $\sin\left(\frac{\pi x}{a}\right)$
- **(D)** $\sin\left(\frac{\pi x}{2a}\right)$

* **Formulae & Principles Used:**
  - Symmetric infinite square well on $[-L/2, L/2]$ with $L = a$: odd-$n$ states are $\cos\left(\frac{n\pi x}{L}\right)$.
* **Detailed Step-by-Step Solution:**
  1. The well spans $-a/2 < x < a/2$, so total width is $L = a$.
  2. The ground state ($n = 1$) must be nodeless inside the well, symmetric around $x = 0$, and vanish at $x = \pm a/2$:

     $$
     \psi_1(x) \propto \cos\left(\frac{\pi x}{a}\right)
     $$

     Check boundary values: $\cos(\pm\pi/2) = 0$.
* **Final Answer:** **(B) $\cos\left(\frac{\pi x}{a}\right)$**
* **Exam Shortcut / Trap Check:** Plug in the wall coordinate $x = a/2$: only $\cos(\pi x/a)$ vanishes at $x = a/2$ and stays nonzero at $x = 0$.

**PYQ 2020 — Q.32 (NAT)**

> **Question:** A free particle of mass $M$ is located in a three-dimensional cubic potential well with impenetrable walls. The degeneracy of the 5th excited state of the particle is ________.

* **Formulae & Principles Used:**
  - 3D cubic box energy $E_{n_x,n_y,n_z} \propto S \equiv n_x^2 + n_y^2 + n_z^2$ with positive integers $n_x, n_y, n_z \ge 1$.
* **Detailed Step-by-Step Solution:**
  1. Enumerate distinct energy levels $S = n_x^2 + n_y^2 + n_z^2$ in increasing order:
     - **Ground state:** $(1,1,1) \implies S = 3$ (degeneracy $1$).
     - **1st excited:** permutations of $(1,1,2) \implies S = 6$ (degeneracy $3$).
     - **2nd excited:** permutations of $(1,2,2) \implies S = 9$ (degeneracy $3$).
     - **3rd excited:** permutations of $(1,1,3) \implies S = 11$ (degeneracy $3$).
     - **4th excited:** $(2,2,2) \implies S = 12$ (degeneracy $1$).
     - **5th excited:** permutations of $(1,2,3) \implies S = 1 + 4 + 9 = 14$ (degeneracy $3! = 6$).
* **Final Answer:** **6**
* **Exam Shortcut / Trap Check:** Never skip $(2,2,2) \to S = 12$ when counting 3D cubic box levels—skipping it shifts $(1,2,3)$ from 5th excited to 4th excited!

**PYQ 2022 — Q.34 (NAT)**

> **Question:** The wavefunction of a particle in a one-dimensional infinite well of size $2a$ at a certain time is
>
>
> $$
> \psi(x) = \frac{1}{\sqrt{6}}\left[\sqrt{2}\sin\left(\frac{\pi x}{a}\right) + \sqrt{3}\cos\left(\frac{\pi x}{2a}\right) + \cos\left(\frac{3\pi x}{2a}\right)\right]
> $$
>
> Probability of finding the particle in $n = 2$ state at that time is ________ %. (Round off to the nearest integer)

* **Formulae & Principles Used:**
  - Symmetric 1D infinite well $[-a, a]$ of width $L = 2a$: normalized eigenstates are $\phi_n(x) = \frac{1}{\sqrt{a}}\cos\left(\frac{n\pi x}{2a}\right)$ for odd $n$ ($1, 3, \dots$) and $\frac{1}{\sqrt{a}}\sin\left(\frac{n\pi x}{2a}\right)$ for even $n$ ($2, 4, \dots$).
* **Detailed Step-by-Step Solution:**
  1. Identify the quantum number $n$ of each term in $\psi(x)$:
     - $\cos\left(\frac{\pi x}{2a}\right) \to n = 1$ (coefficient $\sqrt{3/6}$).
     - $\sin\left(\frac{\pi x}{a}\right) = \sin\left(\frac{2\pi x}{2a}\right) \to n = 2$ (coefficient $\sqrt{2/6}$).
     - $\cos\left(\frac{3\pi x}{2a}\right) \to n = 3$ (coefficient $1/\sqrt{6}$).
  2. Verify normalization: $\frac{3 + 2 + 1}{6} = 1$.
  3. Probability of finding the particle in $n = 2$:

     $$
     P(n = 2) = \left(\frac{\sqrt{2}}{\sqrt{6}}\right)^2 = \frac{2}{6} = \frac{1}{3} \approx 33.33\% \approx 33\%
     $$

* **Final Answer:** **33**
* **Exam Shortcut / Trap Check:** Since $\sin(\pi x/a) = \sin(2\pi x / L)$ for $L = 2a$, it is the $n = 2$ eigenstate; check normalization $\sum |c_n|^2 = 1$ immediately.

**PYQ 2023 — Q.51 (MCQ)**

> **Question:** Consider a particle in a two dimensional infinite square well potential of side $L$, with $0 \le x \le L$ and $0 \le y \le L$. The wavefunction of the particle is zero only along the line $(y = L/2)$, apart from the boundaries of the well. If the energy of the particle in this state is $E$, what is the energy of the ground state?

- **(A)** $\frac{1}{4}E$
- **(B)** $\frac{2}{5}E$
- **(C)** $\frac{3}{8}E$
- **(D)** $\frac{1}{2}E$

* **Formulae & Principles Used:**
  - 2D square well eigenstates $\psi_{n_x,n_y}(x,y) = \frac{2}{L}\sin\left(\frac{n_x\pi x}{L}\right)\sin\left(\frac{n_y\pi y}{L}\right)$ and energies $E_{n_x,n_y} = \left(n_x^2 + n_y^2\right)E_1$.
* **Detailed Step-by-Step Solution:**
  1. The wavefunction vanishes *only* along $y = L/2$ inside the box, which means $n_x = 1$ (no interior $x$-nodes) and $n_y = 2$ (one interior node at $y = L/2$).
  2. Thus $E = E_{1,2} = (1^2 + 2^2)E_1 = 5E_1$.
  3. The ground state is $(1, 1)$ with $E_0 = (1^2 + 1^2)E_1 = 2E_1$:

     $$
     E_0 = \frac{2}{5}E
     $$

* **Final Answer:** **(B) $\frac{2}{5}E$**
* **Exam Shortcut / Trap Check:** Count interior nodal lines: $0$ in $x \implies n_x = 1$; $1$ in $y \implies n_y = 2$; ground state is always $(1^2+1^2)/(1^2+2^2) = 2/5$ of $(1,2)$ energy.

**PYQ 2025 — Q.63 (NAT)**
**Related Sub-Topics:** Sub-Topic 02.5

> **Question:** A system of five identical, non-interacting particles with mass $m$ and spin $\frac{3}{2}$ is confined to a one-dimensional potential well of length $L$. If the lowest energy of the system is $N\frac{\pi^2\hbar^2}{2mL^2}$, the value of $N$ (in integer) is _____

* **Formulae & Principles Used:**
  - Spin degeneracy $g_s = 2s + 1 = 4$ for $s = 3/2$; 1D box levels $E_n = n^2\frac{\pi^2\hbar^2}{2mL^2}$.
* **Detailed Step-by-Step Solution:**
  1. Level $n = 1$ ($E_1 = 1$ unit) holds $4$ spin-$3/2$ fermions.
  2. The 5th fermion must go to level $n = 2$ ($E_2 = 4$ units).
  3. Total ground-state energy:

     $$
     E_{\text{tot}} = (4 \times 1^2 + 1 \times 2^2)\frac{\pi^2\hbar^2}{2mL^2} = (4 + 4)\frac{\pi^2\hbar^2}{2mL^2} = 8\frac{\pi^2\hbar^2}{2mL^2}
     $$

     Hence $N = 8$.
* **Final Answer:** **8**
* **Exam Shortcut / Trap Check:** Multiply $n^2$ by the number of particles in level $n$; for $5$ spin-$3/2$ fermions, occupation is $(4, 1)$, giving $4(1) + 1(4) = 8$.

**Logical Bridge:** What happens if a potential well or barrier becomes infinitely thin and infinitely deep/tall—a Dirac delta function?

---

### 03.5 Single and Double Dirac Delta-Function Potentials

**Guiding Question:** How does a zero-width Dirac delta spike create a kink in the wavefunction's slope, and how does a double delta well model molecular bonding?

**Plain-Language Idea:**
A Dirac delta potential is an infinitely sharp spike at a single point. The wavefunction itself stays continuous across the spike, but its slope jumps abruptly—creating a sharp "cusp." An attractive single delta well holds exactly one bound state, while two attractive delta wells split that single state into a lower-energy symmetric (bonding) state and a higher-energy antisymmetric (antibonding) state.

**Core Math, Conditions & Limits:**
- **Cusp Condition (Derivative Discontinuity):** Integrating $-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} + \lambda\delta(x - x_0)\psi(x) = E\psi(x)$ across $[x_0 - \epsilon, x_0 + \epsilon]$ as $\epsilon \to 0^+$ gives:

  $$
  \psi'(x_0^+) - \psi'(x_0^-) = \frac{2m\lambda}{\hbar^2}\psi(x_0)
  $$

  while $\psi(x)$ remains continuous at $x_0$.
- **Single Attractive Delta Well ($V(x) = -\alpha\delta(x)$, $\alpha > 0$):**
  For $E < 0$, $\psi(x) = A e^{-\kappa|x|}$ with $\kappa = \frac{\sqrt{-2mE}}{\hbar}$. The cusp condition gives $-2\kappa A = -\frac{2m\alpha}{\hbar^2}A \implies \kappa = \frac{m\alpha}{\hbar^2}$.
  Thus there is **exactly one bound state** with:

  $$
  E_0 = -\frac{m\alpha^2}{2\hbar^2}, \qquad \psi_0(x) = \frac{\sqrt{m\alpha}}{\hbar}e^{-m\alpha|x|/\hbar^2}
  $$

- **Scattering Across a Delta Potential ($V(x) = \pm\alpha\delta(x)$, $E > 0$):**
  With $k = \frac{\sqrt{2mE}}{\hbar}$ and $\beta \equiv \frac{m\alpha}{\hbar^2 k}$, matching $\psi$ and the cusp condition gives:

  $$
  T = \frac{1}{1 + \beta^2} = \frac{1}{1 + \frac{m\alpha^2}{2\hbar^2 E}}, \qquad R = \frac{\beta^2}{1 + \beta^2}
  $$

  Notice $T$ is identical for both a delta barrier ($+\alpha$) and a delta well ($-\alpha$).
- **Double Delta-Function Potential ($V(x) = -\alpha[\delta(x+a) + \delta(x-a)]$, $\alpha > 0$):**
  By parity symmetry, bound states ($E = -\frac{\hbar^2\kappa^2}{2m} < 0$) decay as $e^{-\kappa|x|}$ for $|x| > a$ and take $\cosh(\kappa x)$ (even) or $\sinh(\kappa x)$ (odd) inside $|x| < a$. Matching $\psi$ and the cusp condition at $x = a$ gives:
  - **Even (symmetric, nodeless, lower energy):** $\kappa = \frac{m\alpha}{\hbar^2}(1 + e^{-2\kappa a})$ — **always** has 1 bound state for any $\alpha, a > 0$.
  - **Odd (antisymmetric, node at $x=0$, higher energy):** $\kappa = \frac{m\alpha}{\hbar^2}(1 - e^{-2\kappa a})$ — has a bound state **only if** $\frac{2m\alpha a}{\hbar^2} > 1$ (slope at $\kappa=0$ of RHS $> 1$).
- **Validity & Limits:** In the double-delta well as $a \to 0$, $e^{-2\kappa a} \to 1$, so the even state gives $\kappa \to \frac{2m\alpha}{\hbar^2}$ (a single delta well of strength $2\alpha$) and the odd state disappears. As $a \to \infty$, both approach $\kappa = \frac{m\alpha}{\hbar^2}$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-4.0, 4.0, 600)
kappa = 1.0

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.8))

# Left: Single delta well cusp
psi_single = np.sqrt(kappa) * np.exp(-kappa * np.abs(x))
ax1.plot(x, psi_single, color='black', linestyle='-', lw=1.7, label=r'$\psi_0(x) = \sqrt{\kappa}\,e^{-\kappa|x|}$')
ax1.axvline(0.0, color='#777777', linestyle=':', lw=1.1)
ax1.annotate(r'Cusp: $\Delta\psi^{\prime}(0) = -\frac{2m\alpha}{\hbar^2}\psi(0)$',
             xy=(0.0, np.sqrt(kappa)), xytext=(0.55, 0.80),
             fontsize=7.5,
             arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax1.set_xlabel(r'$x$')
ax1.set_ylabel(r'$\psi(x)$')
ax1.set_title(r'Single Attractive Delta Well')
ax1.set_xlim(-4.0, 4.0)
ax1.set_ylim(0.0, 1.25)
ax1.legend(loc='upper left', fontsize=8)
ax1.grid(True, linestyle=':', alpha=0.6)

# Right: Double delta well at x = +/- a (a = 1.0)
a = 1.0
ke, ko = 1.15, 0.75
psi_even = np.where(np.abs(x) <= a, np.cosh(ke * x), np.cosh(ke * a) * np.exp(-ke * (np.abs(x) - a)))
psi_even /= np.sqrt(np.trapezoid(psi_even**2, x))
psi_odd = np.where(np.abs(x) <= a, np.sinh(ko * x), np.sign(x) * np.sinh(ko * a) * np.exp(-ko * (np.abs(x) - a)))
psi_odd /= np.sqrt(np.trapezoid(psi_odd**2, x))

ax2.plot(x, psi_even, color='black', linestyle='-', lw=1.6, label=r'Even (bonding, lower $E$)')
ax2.plot(x, psi_odd, color='#555555', linestyle='--', lw=1.6, label=r'Odd (antibonding, node at $0$)')
ax2.axvline(-a, color='#888888', linestyle=':', lw=1.0)
ax2.axvline(a, color='#888888', linestyle=':', lw=1.0)
ax2.axhline(0.0, color='#999999', lw=0.8)
ax2.set_xlabel(r'$x / a$')
ax2.set_ylabel(r'$\psi(x)$')
ax2.set_title(r'Double Delta Well ($x = \pm a$)')
ax2.set_xlim(-4.0, 4.0)
ax2.set_ylim(-0.95, 1.15)
ax2.legend(loc='upper right', fontsize=7.5)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

*Bound-state wavefunctions for a single attractive delta well (derivative cusp at $x = 0$) and a double delta well (symmetric ground state versus antisymmetric excited state with a central node).*

**GATE Exam Focus & Traps:**
- **Dimensions of $\alpha$ Trap:** $\delta(x)$ has dimensions of $1/\text{length}$, so $\alpha$ in $V(x) = -\alpha\delta(x)$ has dimensions of $\text{Energy}\times\text{Length}$.
- **Even vs. Odd Bound Count:** A double attractive delta well has **1** bound state if $\frac{2m\alpha a}{\hbar^2} \le 1$, and **2** bound states if $\frac{2m\alpha a}{\hbar^2} > 1$.

**Logical Bridge:** Sharp walls and delta spikes have discontinuous potentials; what happens when the confining potential is a smooth, symmetric parabola—the quantum harmonic oscillator?

---

## Part 03 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Step Potential | $R = \left(\frac{k_1-k_2}{k_1+k_2}\right)^2$, $T = \frac{4k_1 k_2}{(k_1+k_2)^2}$ ($E>V_0$) | $E < V_0 \implies R=1, T=0$ | Dropping $k_2/k_1$ in $T$; missing $2$ in $1/(2\kappa)$ |
| Finite Square Well | $\tan z = \frac{\sqrt{z_0^2-z^2}}{z}$ (even), $-\cot z = \frac{\sqrt{z_0^2-z^2}}{z}$ (odd) | $T=1$ resonances at $l L = n\pi$ | Forgetting half-well requires $z_0 > \pi/2$ |
| Barrier Tunnelling | $T \approx \frac{16E(V_0-E)}{V_0^2}e^{-2\kappa a}$ ($\kappa a \gg 1$) | $\kappa = \frac{\sqrt{2m(V_0-E)}}{\hbar}$ | Using $e^{-\kappa a}$ instead of $e^{-2\kappa a}$ |
| 1D, 2D, 3D Boxes | $E = \frac{\pi^2\hbar^2}{2mL^2}(n_x^2+n_y^2+n_z^2)$ | $n_i \ge 1$; $n-1$ interior nodes | Starting $n$ at $0$; missing accidental degeneracy |
| Dirac Delta Potentials | $\Delta\psi'(x_0) = \frac{2m\lambda}{\hbar^2}\psi(x_0)$, $E_0 = -\frac{m\alpha^2}{2\hbar^2}$ | Double delta odd state needs $\frac{2m\alpha a}{\hbar^2}>1$ | Assuming $\psi'(x_0)$ is continuous at $\delta(x-x_0)$ |

> **Next Question (Leads to Part 04):** How do we solve the smooth parabolic harmonic oscillator potential algebraically without heavy differential equations, and how do its levels scale in 2D and 3D?

---

## Part 04: Harmonic Oscillator (1D, 2D, and 3D)
**Syllabus Keywords Covered:** 1D harmonic oscillator (algebraic ladder/creation and annihilation operators $\hat{a}^\dagger, \hat{a}$, number operator $\hat{N} = \hat{a}^\dagger\hat{a}$, analytic/differential approaches, zero-point energy $\frac{1}{2}\hbar\omega$, equally spaced energy levels $E_n = (n + \frac{1}{2})\hbar\omega$, Hermite-polynomial wavefunctions); 2D and 3D harmonic oscillators (isotropic oscillator energy spectrum $E_N = (N + \frac{d}{2})\hbar\omega$ in dimension $d$, degeneracy formulas in 2D $g_N = N+1$ and 3D $g_N = \frac{1}{2}(N+1)(N+2)$, connection between Cartesian and spherical/cylindrical eigenstates).

> **Opening Question (From Previous Part):** How do we solve the smooth parabolic harmonic oscillator potential algebraically without heavy differential equations, and how do its levels scale in 2D and 3D?

---

### 04.1 1D Harmonic Oscillator: Algebraic & Analytic Approaches

**Guiding Question:** How do ladder operators step cleanly between harmonic oscillator energy levels, and why can the ground-state energy never be zero?

**Plain-Language Idea:**
Near any stable equilibrium, a smooth potential looks like a parabola $V(x) = \frac{1}{2}m\omega^2 x^2$. Instead of solving a second-order differential equation from scratch, we factor the Hamiltonian into two "ladder" operators that climb up or down the energy rungs by exactly one quantum $\hbar\omega$ at a time. Because you cannot localize a particle at the bottom of the parabola without giving it huge momentum uncertainty, the lowest rung sits above zero at $\frac{1}{2}\hbar\omega$.

**Core Math, Conditions & Limits:**
- **Algebraic (Ladder Operator) Method:** Define dimensionless annihilation ($\hat{a}$) and creation ($\hat{a}^\dagger$) operators:

  $$
  \hat{a} = \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} + \frac{i\hat{p}}{m\omega}\right), \qquad \hat{a}^\dagger = \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} - \frac{i\hat{p}}{m\omega}\right), \qquad [\hat{a}, \hat{a}^\dagger] = 1
  $$

  Inverting gives $\hat{x} = x_0(\hat{a} + \hat{a}^\dagger)/\sqrt{2}$ and $\hat{p} = i\sqrt{\frac{m\omega\hbar}{2}}(\hat{a}^\dagger - \hat{a})$, where $x_0 = \sqrt{\frac{\hbar}{m\omega}}$.
  With number operator $\hat{N} = \hat{a}^\dagger\hat{a}$ ($\hat{N}|n\rangle = n|n\rangle$), the Hamiltonian and spectrum are:

  $$
  \hat{H} = \hbar\omega\left(\hat{a}^\dagger\hat{a} + \frac{1}{2}\right) = \hbar\omega\left(\hat{N} + \frac{1}{2}\right), \qquad E_n = \left(n + \frac{1}{2}\right)\hbar\omega, \qquad n = 0, 1, 2, \dots
  $$

  Ladder actions: $\hat{a}|n\rangle = \sqrt{n}|n-1\rangle$, $\hat{a}^\dagger|n\rangle = \sqrt{n+1}|n+1\rangle$, and $\hat{a}|0\rangle = 0$ (zero-point energy $E_0 = \frac{1}{2}\hbar\omega$).
- **Analytic (Differential) Method:** Solving $-\frac{\hbar^2}{2m}\psi'' + \frac{1}{2}m\omega^2 x^2\psi = E\psi$ in $\xi = x/x_0$ factors out the asymptotic Gaussian $e^{-\xi^2/2}$ and requires polynomial termination (for normalizability), yielding Hermite-polynomial eigenstates:

  $$
  \psi_n(x) = \frac{1}{\sqrt{2^n n!}}\left(\frac{m\omega}{\pi\hbar}\right)^{1/4} H_n\left(\frac{x}{x_0}\right)e^{-x^2/(2x_0^2)}, \qquad H_n(\xi) = (-1)^n e^{\xi^2}\frac{d^n}{d\xi^n}e^{-\xi^2}
  $$

  First few Hermite polynomials: $H_0(\xi)=1$, $H_1(\xi)=2\xi$, $H_2(\xi)=4\xi^2-2$, $H_3(\xi)=8\xi^3-12\xi$.
- **Validity & Limits:** Eigenstates have definite parity $\psi_n(-x) = (-1)^n\psi_n(x)$ and $n$ interior nodes. By the virial theorem, $\langle T \rangle_n = \langle V \rangle_n = \frac{1}{2}E_n$, so $\langle x^2 \rangle_n = \left(n + \frac{1}{2}\right)\frac{\hbar}{m\omega}$ and $\langle p^2 \rangle_n = \left(n + \frac{1}{2}\right)m\hbar\omega$. Notice $\Delta x\,\Delta p = \left(n + \frac{1}{2}\right)\hbar$, attaining the minimum $\frac{\hbar}{2}$ at $n = 0$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

xi = np.linspace(-3.5, 3.5, 500)
V = 0.5 * xi**2

# Hermite functions (units x0 = 1, hbar*omega = 1)
psi0 = (np.pi**-0.25) * np.exp(-0.5 * xi**2)
psi1 = (np.pi**-0.25) / np.sqrt(2.0) * (2.0 * xi) * np.exp(-0.5 * xi**2)
psi2 = (np.pi**-0.25) / np.sqrt(8.0) * (4.0 * xi**2 - 2.0) * np.exp(-0.5 * xi**2)

fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.plot(xi, V, color='black', linestyle='-', lw=1.8, label=r'$V(x) = \frac{1}{2}m\omega^2 x^2$')

levels = [(0.5, psi0, '-', 'black', r'$n=0$ ($E_0 = \frac{1}{2}\hbar\omega$, even)'),
          (1.5, psi1, '--', '#333333', r'$n=1$ ($E_1 = \frac{3}{2}\hbar\omega$, odd)'),
          (2.5, psi2, '-.', '#666666', r'$n=2$ ($E_2 = \frac{5}{2}\hbar\omega$, even)')]

for E, psi, ls, col, lbl in levels:
    x_tp = np.sqrt(2.0 * E)
    ax.plot([-x_tp, x_tp], [E, E], color='#888888', linestyle=':', lw=1.1)
    ax.plot(xi, E + 0.55 * psi, color=col, linestyle=ls, lw=1.5, label=lbl)

ax.annotate(r'Classical turning points', xy=(np.sqrt(5.0), 2.5), xytext=(0.45, 2.02),
            fontsize=8,
            arrowprops=dict(arrowstyle='->', color='#555555', lw=0.8))

ax.set_xlim(-3.3, 3.3)
ax.set_ylim(0.0, 4.2)
ax.set_xlabel(r'$x / x_0$ ($x_0 = \sqrt{\hbar / m\omega}$)')
ax.set_ylabel(r'Energy ($E / \hbar\omega$) & $\psi_n$')
ax.set_title(r'1D Harmonic Oscillator: Equal Spacing $\hbar\omega$ & Alternating Parity')
ax.legend(loc='upper right', fontsize=7.5)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

*Equally spaced 1D harmonic oscillator energy levels ($\Delta E = \hbar\omega$) and stationary probability densities $|\psi_n(x)|^2$ with alternating parity and classical turning-point peaks.*

**GATE Exam Focus & Traps:**
- **Ground-State Index Trap:** Harmonic oscillator quantum numbers start at **$n = 0$** (zero-point energy $\frac{1}{2}\hbar\omega$), unlike box quantum numbers which start at $n = 1$.
- **Selection Rule Trap:** $\langle m|\hat{x}|n\rangle \neq 0$ only for $m = n \pm 1$; $\langle m|\hat{x}^2|n\rangle$ and $\langle m|\hat{x}\hat{p}|n\rangle$ are non-zero for $m = n$ and $m = n \pm 2$ (remember $[\hat{a}, \hat{a}^\dagger] = 1$ gives a diagonal $I$ term!).

#### Solved GATE PYQs

**PYQ 2014 — Q.50 (NAT)**

> **Question:** A one dimensional harmonic oscillator is in the superposition of number states, $|n\rangle$, given by
>
>
> $$
> |\psi\rangle = \frac{1}{2}|2\rangle + \frac{\sqrt{3}}{2}|3\rangle
> $$
>
> The average energy of the oscillator in the given state is _____________ $\hbar\omega$.

* **Formulae & Principles Used:**
  - 1D SHO eigenvalues $E_n = \left(n + \frac{1}{2}\right)\hbar\omega$ and expectation value $\langle H \rangle = \sum_n |c_n|^2 E_n$.
* **Detailed Step-by-Step Solution:**
  1. Verify normalization: $\left(\frac{1}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2 = \frac{1}{4} + \frac{3}{4} = 1$.
  2. Compute $E_2 = \frac{5}{2}\hbar\omega$ and $E_3 = \frac{7}{2}\hbar\omega$.
  3. Take the weighted average:

     $$
     \langle H \rangle = \frac{1}{4}\left(\frac{5}{2}\hbar\omega\right) + \frac{3}{4}\left(\frac{7}{2}\hbar\omega\right) = \frac{5 + 21}{8}\hbar\omega = \frac{26}{8}\hbar\omega = 3.25\,\hbar\omega
     $$

* **Final Answer:** **3.25**
* **Exam Shortcut / Trap Check:** Do not forget the zero-point energy $+\frac{1}{2}\hbar\omega$ in each $E_n$.

**PYQ 2020 — Q.9 (MCQ)**

> **Question:** Let $\hat{a}$ and $\hat{a}^\dagger$, respectively denote the lowering and raising operators of a one-dimensional simple harmonic oscillator. Let $|n\rangle$ be the energy eigenstate of the simple harmonic oscillator. Given that $|n\rangle$ is also an eigenstate of $\hat{a}^\dagger\hat{a}^\dagger\hat{a}\hat{a}$, the corresponding eigenvalue is

- **(A)** $n(n+1)$
- **(B)** $n^2$
- **(C)** $n(n-1)$
- **(D)** $(n+1)^2$

* **Formulae & Principles Used:**
  - Ladder actions $\hat{a}|n\rangle = \sqrt{n}|n-1\rangle$ and $\hat{a}^\dagger|n\rangle = \sqrt{n+1}|n+1\rangle$ (or $\hat{a}\hat{a}^\dagger = \hat{N} + 1$).
* **Detailed Step-by-Step Solution:**
  1. Apply the operators sequentially from right to left on $|n\rangle$:

     $$
     \hat{a}|n\rangle = \sqrt{n}|n-1\rangle \implies \hat{a}\hat{a}|n\rangle = \sqrt{n(n-1)}|n-2\rangle
     $$

  2. Now apply $\hat{a}^\dagger$ twice:

     $$
     \hat{a}^\dagger\hat{a}^\dagger\left(\sqrt{n(n-1)}|n-2\rangle\right) = \sqrt{n(n-1)}\cdot\sqrt{n-1}\cdot\sqrt{n}|n\rangle = n(n-1)|n\rangle
     $$

* **Final Answer:** **(C) $n(n-1)$**
* **Exam Shortcut / Trap Check:** Equivalently, $\hat{a}^\dagger(\hat{a}^\dagger\hat{a})\hat{a} = \hat{a}^\dagger \hat{N}\hat{a} = \hat{N}(\hat{N} - 1)$ using $[\hat{N}, \hat{a}] = -\hat{a}$, giving $n(n-1)$ immediately.

**PYQ 2021 — Q.23 (MCQ)**

> **Question:** Consider a state described by $\psi(x, t) = \psi_2(x, t) + \psi_4(x, t)$, where $\psi_2(x, t)$ and $\psi_4(x, t)$ are respectively the second and fourth normalized harmonic oscillator wave functions and $\omega$ is the angular frequency of the harmonic oscillator. The wave function $\psi(x, t = 0)$ will be orthogonal to $\psi(x, t)$ at time $t$ equal to

- **(A)** $\frac{\pi}{2\omega}$
- **(B)** $\frac{\pi}{4\omega}$
- **(C)** $\frac{\pi}{6\omega}$
- **(D)** $\frac{\pi}{\omega}$

* **Formulae & Principles Used:**
  - Time evolution $\psi_n(x, t) = \psi_n(x, 0)e^{-iE_n t/\hbar}$ with $E_n = (n + \frac{1}{2})\hbar\omega$.
* **Detailed Step-by-Step Solution:**
  1. Write the inner product $\langle\psi(0)|\psi(t)\rangle$ using orthonormality of $\psi_2, \psi_4$:

     $$
     \langle\psi(0)|\psi(t)\rangle = e^{-iE_2 t/\hbar} + e^{-iE_4 t/\hbar} = e^{-iE_2 t/\hbar}\left(1 + e^{-i(E_4 - E_2)t/\hbar}\right)
     $$

  2. Here $E_4 - E_2 = (4 - 2)\hbar\omega = 2\hbar\omega$.
  3. Orthogonality requires $1 + e^{-i(2\omega t)} = 0 \implies 2\omega t = \pi, 3\pi, \dots$, so the minimum time is:

     $$
     t = \frac{\pi}{2\omega}
     $$

* **Final Answer:** **(A) $\frac{\pi}{2\omega}$**
* **Exam Shortcut / Trap Check:** Orthogonality depends only on the energy gap $\Delta E = 2\hbar\omega$, giving $t_{\min} = \frac{\pi\hbar}{\Delta E} = \frac{\pi}{2\omega}$.

**PYQ 2022 — Q.45 (MCQ)**

> **Question:** For a one-dimensional harmonic oscillator, the creation operator ($a^\dagger$) acting on the $n$-th state $|\psi_n\rangle$, where $n = 0, 1, 2, \dots$, gives $a^\dagger|\psi_n\rangle = \sqrt{n+1}|\psi_{n+1}\rangle$. The matrix representation of the position operator $x = \sqrt{\frac{\hbar}{2m\omega}}(a + a^\dagger)$ for the first three rows and columns is

- **(A)** $\sqrt{\frac{\hbar}{2m\omega}}\begin{pmatrix} 1 & 0 & 0 \\ 0 & \sqrt{2} & 0 \\ 0 & 0 & \sqrt{3} \end{pmatrix}$
- **(B)** $\sqrt{\frac{\hbar}{2m\omega}}\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}$
- **(C)** $\sqrt{\frac{\hbar}{2m\omega}}\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & \sqrt{2} \\ 0 & \sqrt{2} & 0 \end{pmatrix}$
- **(D)** $\sqrt{\frac{\hbar}{2m\omega}}\begin{pmatrix} 1 & 0 & \sqrt{3} \\ 0 & 0 & 0 \\ \sqrt{3} & 0 & 1 \end{pmatrix}$

* **Formulae & Principles Used:**
  - $\langle m | (a + a^\dagger) | n \rangle = \sqrt{n}\,\delta_{m, n-1} + \sqrt{n+1}\,\delta_{m, n+1}$.
* **Detailed Step-by-Step Solution:**
  1. Diagonal entries ($m = n$) are all $0$ because $a$ and $a^\dagger$ change $n$ by $\pm 1$.
  2. Off-diagonal entries for $m, n \in \{0, 1, 2\}$:
     - $(0, 1)$ and $(1, 0)$: $\langle 0 | a | 1 \rangle = \sqrt{1} = 1$.
     - $(1, 2)$ and $(2, 1)$: $\langle 1 | a | 2 \rangle = \sqrt{2}$.
  3. Thus the $3\times 3$ block is $\sqrt{\frac{\hbar}{2m\omega}}\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & \sqrt{2} \\ 0 & \sqrt{2} & 0 \end{pmatrix}$.
* **Final Answer:** **(C)**
* **Exam Shortcut / Trap Check:** Because $\hat{x}$ is odd under parity, all diagonal elements $\langle n|\hat{x}|n\rangle = 0$, immediately ruling out (A) and (D).

**PYQ 2025 — Q.13 (MCQ)**

> **Question:** A particle of mass $m$ is in a potential $V(x) = \frac{1}{2}m\omega^2x^2$ for $x > 0$ and $V(x) = \infty$ for $x \le 0$, where $\omega$ is the angular frequency. The ratio of the energies corresponding to the lowest energy level to the next higher level is

- **(A)** $\frac{3}{7}$
- **(B)** $\frac{1}{2}$
- **(C)** $\frac{1}{3}$
- **(D)** $\frac{3}{5}$

* **Formulae & Principles Used:**
  - Half-harmonic oscillator boundary condition $\psi(0) = 0$ selects **only odd-$n$** eigenstates ($n = 1, 3, 5, \dots$) of the full 1D SHO.
* **Detailed Step-by-Step Solution:**
  1. Even-$n$ SHO wavefunctions ($n = 0, 2, 4, \dots$) are non-zero at $x = 0$ and therefore fail the infinite wall condition $\psi(0) = 0$.
  2. Only odd-$n$ states survive:
     - Lowest energy level ($n = 1$): $E_{\text{ground}} = \left(1 + \frac{1}{2}\right)\hbar\omega = \frac{3}{2}\hbar\omega$.
     - Next higher level ($n = 3$): $E_{\text{1st exc}} = \left(3 + \frac{1}{2}\right)\hbar\omega = \frac{7}{2}\hbar\omega$.
  3. Ratio: $\frac{E_{\text{ground}}}{E_{\text{1st exc}}} = \frac{3/2}{7/2} = \frac{3}{7}$.
* **Final Answer:** **(A) $\frac{3}{7}$**
* **Exam Shortcut / Trap Check:** A hard wall at $x = 0$ kills all even-parity SHO states ($n = 0, 2, 4, \dots$), leaving $E_k = \left(2k + \frac{3}{2}\right)\hbar\omega$ ($k=0,1,\dots$).

**PYQ 2025 — Q.43 (MCQ)**

> **Question:** Let $|m\rangle$ and $|n\rangle$ denote the energy eigenstates of a one-dimensional simple harmonic oscillator. The position and momentum operators are $\hat{X}$ and $\hat{P}$, respectively. The matrix element $\langle m|\hat{P}\hat{X}|n\rangle$ is non-zero when

- **(A)** $m = n \pm 2$ only
- **(B)** $m = n$ or $m = n \pm 2$
- **(C)** $m = n \pm 3$ only
- **(D)** $m = n \pm 1$ only

* **Formulae & Principles Used:**
  - $\hat{X} \propto (\hat{a} + \hat{a}^\dagger)$ and $\hat{P} \propto i(\hat{a}^\dagger - \hat{a})$.
* **Detailed Step-by-Step Solution:**
  1. Expand $\hat{P}\hat{X} \propto i(\hat{a}^\dagger - \hat{a})(\hat{a} + \hat{a}^\dagger) = i\left[(\hat{a}^\dagger)^2 - \hat{a}^2 + \hat{a}^\dagger\hat{a} - \hat{a}\hat{a}^\dagger\right] = i\left[(\hat{a}^\dagger)^2 - \hat{a}^2 - 1\right]$.
  2. Applying this to $|n\rangle$ produces a linear combination of $|n+2\rangle$, $|n-2\rangle$, and $|n\rangle$ (from the $-1$ commutator term!).
  3. Hence $\langle m|\hat{P}\hat{X}|n\rangle \neq 0$ for $m = n$ and $m = n \pm 2$.
* **Final Answer:** **(B) $m = n$ or $m = n \pm 2$**
* **Exam Shortcut / Trap Check:** Never assume $\hat{a}^\dagger\hat{a} - \hat{a}\hat{a}^\dagger = 0$; $[\hat{a}, \hat{a}^\dagger] = 1$ leaves a non-zero diagonal $m = n$ term!

**Logical Bridge:** What happens when the harmonic potential acts isotropically in two or three dimensions, and how do Cartesian states map onto angular momentum eigenstates?

---

### 04.2 2D and 3D Isotropic Harmonic Oscillators

**Guiding Question:** How do energy levels and degeneracies behave in 2D and 3D harmonic oscillators, and how do Cartesian quantum numbers connect to radial and angular quantum numbers?

**Plain-Language Idea:**
An isotropic harmonic oscillator in $d$ dimensions is just $d$ independent 1D oscillators sharing the same frequency $\omega$. Each dimension adds $\frac{1}{2}\hbar\omega$ to the zero-point energy, so the ground state sits at $\frac{d}{2}\hbar\omega$. Because only the total number of quanta $N$ sets the energy, different ways of splitting $N$ quanta among the axes produce degenerate states—which can also be regrouped into states of definite angular momentum.

**Core Math, Conditions & Limits:**
- **Energy Spectrum in $d$ Dimensions:** Separating $H = \sum_{i=1}^d \left(\frac{p_i^2}{2m} + \frac{1}{2}m\omega^2 x_i^2\right)$ gives:

  $$
  E_N = \left(N + \frac{d}{2}\right)\hbar\omega, \qquad N = \sum_{i=1}^d n_i \in \{0, 1, 2, \dots\}
  $$

  - **2D ($d=2$):** $E_N = (N + 1)\hbar\omega$, with degeneracy $g_N = N + 1$ (since $n_x \in \{0, 1, \dots, N\}$ fixes $n_y = N - n_x$).
  - **3D ($d=3$):** $E_N = \left(N + \frac{3}{2}\right)\hbar\omega$, with degeneracy (stars-and-bars count):

    $$
    g_N = \binom{N+2}{2} = \frac{(N + 1)(N + 2)}{2}
    $$

- **Cartesian vs. Spherical/Cylindrical Eigenstates:**
  - **2D (Cylindrical/Polar):** In $(r, \phi)$, states $|N, m_l\rangle$ have $L_z = m_l\hbar$ where $m_l = -N, -N+2, \dots, N-2, N$ ($N+1$ values, matching $g_N = N+1$), with parity $(-1)^{m_l} = (-1)^N$.
  - **3D (Spherical):** In $(r, \theta, \phi)$, states $|N, l, m_l\rangle$ satisfy $N = 2n_r + l$ ($n_r = 0, 1, 2, \dots$ radial nodes), so $l$ takes values $l = N, N-2, \dots, 1\text{ or }0$ (all sharing the same parity $(-1)^N$). Checking state counts: $\sum_{l} (2l+1) = \frac{(N+1)(N+2)}{2} = g_N$.
- **Validity & Limits:** For an **anisotropic** oscillator ($\omega_x \neq \omega_y \neq \omega_z$), degeneracy is generally lifted: $E_{n_x,n_y,n_z} = (n_x + \frac{1}{2})\hbar\omega_x + (n_y + \frac{1}{2})\hbar\omega_y + (n_z + \frac{1}{2})\hbar\omega_z$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6.4, 4.2))
levels = [
    (0, 1.5, 1, r'$1s$'),
    (1, 2.5, 3, r'$1p$'),
    (2, 3.5, 6, r'$1d,\; 2s$'),
    (3, 4.5, 10, r'$1f,\; 2p$')
]

for N, E, g, subshells in levels:
    ax.plot([0.8, 2.8], [E, E], color='black', lw=2.2)
    ax.text(0.65, E, rf'$N={N}$', va='center', ha='right', fontsize=9)
    ax.text(2.95, E, rf'$E_{N} = \frac{{{2*N+3}}}{{2}}\hbar\omega$,  $g_{N}={g}$  ({subshells})',
            va='center', ha='left', fontsize=8.5)

ax.annotate('', xy=(1.8, 2.5), xytext=(1.8, 1.5),
            arrowprops=dict(arrowstyle='<->', color='#555555', lw=1.2))
ax.text(1.88, 2.0, r'$\Delta E = \hbar\omega$', va='center', fontsize=8.5)

ax.set_xlim(0.0, 6.2)
ax.set_ylim(0.8, 5.2)
ax.set_xticks([])
ax.set_ylabel(r'Energy $E_N$ (units of $\hbar\omega$)')
ax.set_title(r'3D Isotropic Harmonic Oscillator: Energy Ladder & Spherical Subshells', fontsize=11)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['bottom'].set_visible(False)
ax.grid(True, axis='y', linestyle=':', alpha=0.6)
plt.tight_layout()
```

*Energy ladder and degeneracy growth $g_N = \frac{1}{2}(N+1)(N+2)$ for the 3D isotropic harmonic oscillator, grouped by alternating-parity spherical subshells.*

**GATE Exam Focus & Traps:**
- **Zero-Point & Indexing Trap:** For 3D SHO, ground state is $N = 0$ ($E_0 = \frac{3}{2}\hbar\omega, g_0 = 1$); 1st excited is $N = 1$ ($E_1 = \frac{5}{2}\hbar\omega, g_1 = 3$); 2nd excited is $N = 2$ ($E_2 = \frac{7}{2}\hbar\omega, g_2 = 6$); 3rd excited is $N = 3$ ($E_3 = \frac{9}{2}\hbar\omega, g_3 = 10$).
- **Allowed $l$ Trap:** In 3D SHO, $N=2$ contains **$l = 2$ ($d$-state, 5 states) AND $l = 0$ ($s$-state, 1 state)**, totaling $5 + 1 = 6$ states—never $l=1$!

#### Solved GATE PYQs

**PYQ 2017 — Q.24 (MCQ)**

> **Question:** The degeneracy of the third energy level of a 3-dimensional isotropic quantum harmonic oscillator is

- **(A)** $6$
- **(B)** $12$
- **(C)** $8$
- **(D)** $10$

* **Formulae & Principles Used:**
  - 3D isotropic SHO energies $E_N = \left(N + \frac{3}{2}\right)\hbar\omega$ with $N = n_x + n_y + n_z$ ($N = 0, 1, 2, \dots$) and degeneracy $g_N = \frac{(N + 1)(N + 2)}{2}$.
* **Detailed Step-by-Step Solution:**
  1. Enumerate the energy levels:
     - 1st level (ground state): $N = 0$, $g_0 = 1$.
     - 2nd level (1st excited): $N = 1$, $g_1 = 3$.
     - 3rd level (2nd excited): $N = 2$.
  2. Compute the degeneracy for $N = 2$:

     $$
     g_2 = \frac{(2 + 1)(2 + 2)}{2} = \frac{3 \times 4}{2} = 6
     $$

* **Final Answer:** **(A) $6$**
* **Exam Shortcut / Trap Check:** "Third energy level" means $N = 2$ (counting $N = 0$ as the 1st level); plugging $N = 3$ gives the trap answer $10$ (D).

**PYQ 2019 — Q.5 (NAT)**

> **Question:** The Hamiltonian for a quantum harmonic oscillator of mass $m$ in three dimensions is
>
>
> $$
> H = \frac{p^2}{2m} + \frac{1}{2}m\omega^2 r^2
> $$
>
> where $\omega$ is the angular frequency. The expectation value of $r^2$ in the first excited state of the oscillator in units of $\frac{\hbar}{m\omega}$ (rounded off to one decimal place) is ________.

* **Formulae & Principles Used:**
  - 3D isotropic SHO energy $E_N = \left(N + \frac{3}{2}\right)\hbar\omega$ and Quantum Virial Theorem $\langle T \rangle = \langle V \rangle = \frac{E_N}{2}$.
* **Detailed Step-by-Step Solution:**
  1. For the first excited state ($N = 1$), $E_1 = \left(1 + \frac{3}{2}\right)\hbar\omega = \frac{5}{2}\hbar\omega$.
  2. By the virial theorem for a quadratic potential $V \propto r^2$:

     $$
     \langle V \rangle = \frac{1}{2}m\omega^2\langle r^2 \rangle = \frac{1}{2}E_1 = \frac{5}{4}\hbar\omega
     $$

  3. Solve for $\langle r^2 \rangle$:

     $$
     \langle r^2 \rangle = \frac{5\hbar}{2m\omega} = 2.5\left(\frac{\hbar}{m\omega}\right)
     $$

* **Final Answer:** **2.5**
* **Exam Shortcut / Trap Check:** Using $\frac{1}{2}m\omega^2\langle r^2\rangle = \frac{E_N}{2}$ gives $\langle r^2\rangle = \left(N + \frac{3}{2}\right)\frac{\hbar}{m\omega}$ in one line for any $N$!

**Logical Bridge:** In the 3D harmonic oscillator, spherical symmetry grouped degenerate states by angular momentum $l$; now let us generalize that radial–angular separation to *any* central potential $V(r)$, especially the Coulomb potential of hydrogen.

---

## Part 04 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| 1D Harmonic Oscillator | $E_n = (n + \frac{1}{2})\hbar\omega$, $\hat{a}\lvert n\rangle = \sqrt{n}\lvert n-1\rangle$ | $n = 0, 1, 2, \dots$; $\langle T\rangle = \langle V\rangle = \frac{E_n}{2}$ | Starting $n$ at $1$; dropping $I$ in $\hat{x}\hat{p}$ |
| 2D & 3D Isotropic SHO | $E_N = (N + \frac{d}{2})\hbar\omega$, $g_N^{\text{2D}} = N+1$, $g_N^{\text{3D}} = \frac{(N+1)(N+2)}{2}$ | $N = 2n_r + l$ in 3D (same parity $(-1)^N$) | Mixing $N$-th excited state with $N$ |

> **Next Question (Leads to Part 05):** How does separating radial and angular motion in spherical coordinates reduce any central potential $V(r)$—and specifically the hydrogen atom—to an effective 1D problem?

---

## Part 05: Central Potentials & Hydrogen-Like Atoms
**Syllabus Keywords Covered:** Central potentials $V(r)$ (separation of radial and angular parts in spherical coordinates, centrifugal barrier $\frac{\hbar^2 l(l+1)}{2mr^2}$, effective 1D radial equation, bound vs. unbound motion); Hydrogen-like atoms / Coulomb potential (reduced mass $\mu$, principal quantum number $n$, orbital quantum number $l$, magnetic quantum number $m_l$, energy eigenvalues $E_n = -\frac{\mu e^4}{32\pi^2 \varepsilon_0^2 \hbar^2 n^2}$ in SI, radial wavefunctions $R_{nl}(r)$ / Laguerre polynomials, spherical harmonics $Y_l^m(\theta,\phi)$, expectation values of $r$ and $1/r$ via Kramers' relation / virial theorem, $n^2$ spatial degeneracy).

> **Opening Question (From Previous Part):** How does separating radial and angular motion in spherical coordinates reduce any central potential $V(r)$—and specifically the hydrogen atom—to an effective 1D problem?

---

### 05.1 Central Potentials & Effective 1D Radial Equation

**Guiding Question:** Why does a spherically symmetric potential allow us to split 3D motion into universal angular shapes and a 1D radial equation with a repulsive centrifugal barrier?

**Plain-Language Idea:**
When the force on a particle points purely toward or away from a center ($V$ depends only on distance $r$), the Hamiltonian is rotationally symmetric and angular momentum is conserved. That symmetry fixes the angular part of every wavefunction to the exact same spherical harmonics, regardless of the shape of $V(r)$. Only the radial distance $r$ feels the specific potential—plus an outward "centrifugal barrier" whenever the particle has non-zero orbital angular momentum ($l > 0$).

**Core Math, Conditions & Limits:**
- **Separation of Variables in Spherical Coordinates:** Writing $\psi(r,\theta,\phi) = R_{El}(r) Y_l^m(\theta,\phi)$ in $\hat{H} = -\frac{\hbar^2}{2m}\nabla^2 + V(r)$ with $\nabla^2 = \frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial}{\partial r}\right) - \frac{\hat{L}^2}{\hbar^2 r^2}$ and $\hat{L}^2 Y_l^m = l(l+1)\hbar^2 Y_l^m$ gives the radial equation:

  $$
  -\frac{\hbar^2}{2m r^2}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) + \left[V(r) + \frac{\hbar^2 l(l+1)}{2mr^2}\right]R(r) = E R(r)
  $$

- **Effective 1D Radial Equation:** Substituting $u(r) \equiv r R(r)$ (with normalization $\int_0^\infty |u(r)|^2\,dr = \int_0^\infty r^2 |R(r)|^2\,dr = 1$) removes the first derivative:

  $$
  -\frac{\hbar^2}{2m}\frac{d^2 u}{dr^2} + V_{\text{eff}}(r) u(r) = E u(r), \qquad V_{\text{eff}}(r) = V(r) + \frac{\hbar^2 l(l+1)}{2mr^2}
  $$

  where $\frac{\hbar^2 l(l+1)}{2mr^2}$ is the **centrifugal barrier**.
- **Boundary Conditions & Behavior Near Origin:** Since $r \ge 0$ and $R(0)$ must be finite, $u(0) = 0$. For potentials less singular than $1/r^2$ as $r \to 0$, $u(r) \propto r^{l+1}$, so $R(r) \propto r^l$ (forcing $R(0) = 0$ for all $l \ge 1$).
- **Bound vs. Unbound Motion:** Assuming $V(r) \to 0$ as $r \to \infty$:
  - **Bound states ($E < 0$):** Discrete energy levels, normalizable ($u(r) \sim e^{-\kappa r}$ as $r \to \infty$). Every central level is at least $(2l+1)$-fold degenerate in $m_l \in \{-l, \dots, +l\}$.
  - **Unbound / Scattering states ($E > 0$):** Continuous spectrum, oscillatory as $r \to \infty$.
- **Validity & Limits:** Separation holds strictly for central potentials $V(\mathbf{r}) = V(r)$. For $l \ge 1$, the centrifugal barrier forces $R(r) \propto r^l \to 0$ at $r = 0$, whereas only $l = 0$ ($s$-states) can have non-zero probability density $|\psi(0)|^2$ at the origin.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.22, 6.0, 600)
V_coul = -1.0 / r
V_eff_1 = -1.0 / r + 1.0 * 2.0 / (2.0 * r**2)
V_eff_2 = -1.0 / r + 2.0 * 3.0 / (2.0 * r**2)

fig, ax = plt.subplots(figsize=(6.4, 4.0))
ax.plot(r, V_coul, color='black', linestyle='--', lw=1.6, label=r'$l=0$: $V(r) = -1/r$ (no barrier)')
ax.plot(r, V_eff_1, color='#222222', linestyle='-', lw=1.6, label=r'$l=1$: $V_{\mathrm{eff}}(r)$')
ax.plot(r, V_eff_2, color='#666666', linestyle='-.', lw=1.6, label=r'$l=2$: $V_{\mathrm{eff}}(r)$')

ax.axhline(0.0, color='#888888', linestyle=':', lw=1.0)
ax.axhline(-0.25, color='black', linestyle=':', lw=1.1)
ax.annotate(r'Bound ($E < 0$)', xy=(4.6, -0.25), xytext=(3.6, -0.72),
            fontsize=8, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.text(4.4, 0.12, r'Unbound ($E > 0$)', fontsize=8)
ax.annotate(r'Centrifugal barrier $\propto \frac{l(l+1)}{r^2}$', xy=(0.58, 1.25), xytext=(18, 10),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(0.2, 6.0)
ax.set_ylim(-1.6, 2.2)
ax.set_xlabel(r'Radial distance $r$ (dimensionless)')
ax.set_ylabel(r'Effective Potential $V_{\mathrm{eff}}(r)$')
ax.set_title(r'Effective Radial Potential with Centrifugal Barrier')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

*Effective radial potential $V_{\text{eff}}(r) = V(r) + \frac{l(l+1)\hbar^2}{2mr^2}$ showing how the centrifugal barrier pushes $l > 0$ wavefunctions away from $r = 0$.*

**GATE Exam Focus & Traps:**
- **Origin Behavior Trap:** Only $s$-states ($l = 0$) have non-zero probability density $|\psi(0)|^2 \neq 0$ at the origin; for $l \ge 1$, the centrifugal barrier pushes $R(r) \propto r^l \to 0$ at $r = 0$.
- **Radial Volume Element Trap:** Always use $P(r)\,dr = |u(r)|^2\,dr = r^2 |R(r)|^2\,dr$ (not $|R(r)|^2$) when finding radial probabilities or most probable radii.

#### Solved GATE PYQs

**PYQ 2020 — Q.40 (NAT)**

> **Question:** The radial wave function of a particle in a central potential is given by $R(r) = A\frac{r}{a}\exp\left(-\frac{r}{2a}\right)$, where $A$ is the normalization constant and $a$ is positive constant of suitable dimensions. If $\gamma a$ is the most probable distance of the particle from the force center, the value of $\gamma$ is ________.

* **Formulae & Principles Used:**
  - Radial probability density $P(r) = r^2 |R(r)|^2$ and maximization condition $\frac{dP}{dr} = 0$.
* **Detailed Step-by-Step Solution:**
  1. Form the radial probability density:

     $$
     P(r) = r^2 |R(r)|^2 = \frac{A^2}{a^2}\, r^4 e^{-r/a}
     $$

  2. Differentiate and set to zero for $r > 0$:

     $$
     \frac{dP}{dr} = \frac{A^2}{a^2}\left(4r^3 - \frac{r^4}{a}\right)e^{-r/a} = 0 \implies 4 - \frac{r}{a} = 0 \implies r_{\text{mp}} = 4a
     $$

  3. Comparing with $\gamma a$ gives $\gamma = 4$.
* **Final Answer:** **4**
* **Exam Shortcut / Trap Check:** Always multiply $|R(r)|^2$ by the spherical Jacobian **$r^2$** before differentiating—maximizing $|R(r)|^2$ alone gives $2a$ instead of $4a$!

**PYQ 2021 — Q.48 (MSQ)**

> **Question:** A particle of mass $m$ is moving inside a hollow spherical shell of radius $a$ so that the potential is
>
>
> $$
> V(r) = \begin{cases} 0 & \text{for } r < a \\ \infty & \text{for } r \ge a \end{cases}
> $$
>
> The ground state energy and wavefunction of the particle are $E_0$ and $R(r)$, respectively. Then which of the following options are correct?

- **(A)** $E_0 = \frac{\pi^2\hbar^2}{2ma^2}$
- **(B)** $-\frac{\hbar^2}{2mr^2}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) = E_0 R$ ($r < a$)
- **(C)** $-\frac{\hbar^2}{2m}\frac{d^2 R}{dr^2} = E_0 R$ ($r < a$)
- **(D)** $R(r) = \frac{1}{r}\sin\left(\frac{\pi r}{a}\right)$ ($r < a$)

* **Formulae & Principles Used:**
  - Radial Schrödinger equation for $l = 0$ ($s$-wave ground state): $-\frac{\hbar^2}{2mr^2}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right) = E R$, which transforms via $u(r) = r R(r)$ into $-\frac{\hbar^2}{2m}\frac{d^2 u}{dr^2} = E u$ with $u(0) = u(a) = 0$.
* **Detailed Step-by-Step Solution:**
  1. **Check (B) & (C):** In spherical coordinates with $l = 0$, the radial Laplacian is $\frac{1}{r^2}\frac{d}{dr}\left(r^2\frac{dR}{dr}\right)$, so **(B) is TRUE** and **(C) is FALSE** (it is $u = rR$, not $R$, that satisfies $-\frac{\hbar^2}{2m}u'' = E_0 u$).
  2. **Check (A) & (D):** Solving $u'' + k^2 u = 0$ ($k = \sqrt{2mE}/\hbar$) with $u(0) = 0$ and $u(a) = 0$ gives $u_n(r) \propto \sin\left(\frac{n\pi r}{a}\right)$. For the ground state ($n = 1$):

     $$
     E_0 = \frac{\pi^2\hbar^2}{2ma^2}, \qquad R(r) = \frac{u_1(r)}{r} \propto \frac{1}{r}\sin\left(\frac{\pi r}{a}\right)
     $$

     Both **(A)** and **(D)** are **TRUE** (up to normalization constant).
* **Final Answer:** **(A), (B), (D)**
* **Exam Shortcut / Trap Check:** Never confuse $R(r)$ with the reduced radial function $u(r) = rR(r)$: $u$ satisfies the 1D box equation, while $R$ satisfies the full $r^{-2}\frac{d}{dr}(r^2\frac{dR}{dr})$ equation.

**Logical Bridge:** Now let us plug the attractive Coulomb potential $V(r) = -\frac{Ze^2}{4\pi\varepsilon_0 r}$ into this effective 1D radial equation to solve hydrogen-like atoms completely.

---

### 05.2 Hydrogen-Like Atoms (Coulomb Potential)

**Guiding Question:** How does the $1/r$ Coulomb potential quantize atomic energy levels, shape the $R_{nl}(r)$ orbitals, and produce an extra $n^2$ degeneracy?

**Plain-Language Idea:**
In a hydrogen-like atom (one electron orbiting a nucleus of charge $+Ze$), both particles orbit their shared center of mass, so we replace the electron mass with the two-body reduced mass $\mu$. Solving the Coulomb radial equation gives discrete negative energies that depend *only* on the principal quantum number $n$, not on $l$ or $m_l$. That extra "accidental" independence from $l$ makes every $n$-shell $n^2$-fold degenerate in space.

**Core Math, Conditions & Limits:**
- **Reduced Mass & Bohr Radius:** For electron mass $m_e$ and nuclear mass $M$:

  $$
  \mu = \frac{m_e M}{m_e + M}, \qquad a_0 = \frac{4\pi\varepsilon_0 \hbar^2}{\mu e^2} \approx 0.529\text{ \AA} \quad (\text{for } \mu \approx m_e)
  $$

- **Energy Eigenvalues & Quantum Numbers:**

  $$
  E_n = -\frac{\mu Z^2 e^4}{32\pi^2 \varepsilon_0^2 \hbar^2 n^2} = -\frac{13.6\,Z^2}{n^2}\text{ eV} \quad (\text{for } \mu \approx m_e)
  $$

  Quantum numbers: $n \in \{1, 2, 3, \dots\}$ (principal), $l \in \{0, 1, \dots, n-1\}$ (orbital), $m_l \in \{-l, \dots, +l\}$ (magnetic).
- **Spatial Degeneracy:** For a given $n$, summing $(2l+1)$ over $l = 0, 1, \dots, n-1$ gives:

  $$
  g_n^{\text{spatial}} = \sum_{l=0}^{n-1} (2l + 1) = n^2 \qquad (\text{with electron spin } s = 1/2: \; 2n^2)
  $$

- **Radial Wavefunctions $R_{nl}(r)$ & Spherical Harmonics $Y_l^m(\theta,\phi)$:**
  In terms of $\rho = \frac{2Zr}{n a_0}$ and associated Laguerre polynomials $L_{n-l-1}^{2l+1}(\rho)$:

  $$
  R_{nl}(r) = N_{nl}\,e^{-\rho/2}\,\rho^l\,L_{n-l-1}^{2l+1}(\rho), \qquad N_{\text{radial nodes}} = n - l - 1
  $$

  Key radial functions ($Z=1$):

  $$
  R_{10}(r) = \frac{2}{a_0^{3/2}}e^{-r/a_0}, \qquad R_{20}(r) = \frac{1}{\sqrt{2}a_0^{3/2}}\left(1 - \frac{r}{2a_0}\right)e^{-r/(2a_0)}, \qquad R_{21}(r) = \frac{1}{\sqrt{24}a_0^{3/2}}\frac{r}{a_0}e^{-r/(2a_0)}
  $$

  Key spherical harmonics: $Y_0^0 = \frac{1}{\sqrt{4\pi}}$, $Y_1^0 = \sqrt{\frac{3}{4\pi}}\cos\theta$, $Y_1^{\pm 1} = \mp\sqrt{\frac{3}{8\pi}}\sin\theta\,e^{\pm i\phi}$.
- **Expectation Values (Virial Theorem & Kramers' Relation):**
  - Virial theorem for $V(r) \propto r^{-1}$ gives $\langle T \rangle = -\frac{1}{2}\langle V \rangle = -E_n$ and $\langle V \rangle = 2E_n$, immediately yielding:

    $$
    \left\langle \frac{1}{r} \right\rangle_{nl} = \frac{Z}{n^2 a_0}
    $$

  - **Kramers' Recurrence Relation** connects expectation values $\langle r^s \rangle$ across consecutive powers:

    $$
    \frac{s+1}{n^2}\langle r^s \rangle - (2s+1)\frac{a_0}{Z}\langle r^{s-1} \rangle + \frac{s}{4}\left[(2l+1)^2 - s^2\right]\left(\frac{a_0}{Z}\right)^2 \langle r^{s-2} \rangle = 0
    $$

    Setting $s = 1, 2, -1$ yields the key GATE expectation values (for general $Z$):

    $$
    \langle r \rangle_{nl} = \frac{1}{2}\left[3n^2 - l(l+1)\right]\frac{a_0}{Z}, \qquad \langle r^2 \rangle_{nl} = \frac{1}{2}n^2\left[5n^2 + 1 - 3l(l+1)\right]\frac{a_0^2}{Z^2}, \qquad \left\langle \frac{1}{r^2} \right\rangle_{nl} = \frac{Z^2}{n^3\left(l + \frac{1}{2}\right)a_0^2}, \qquad \left\langle \frac{1}{r^3} \right\rangle_{nl} = \frac{Z^3}{n^3 l\left(l + \frac{1}{2}\right)(l+1)a_0^3} \; (l \ge 1)
    $$

- **Validity & Limits:** For nodeless circular states ($l = n-1$), $P_{n, n-1}(r) = r^2|R_{n,n-1}|^2$ peaks at $r_{\max} = \frac{n^2 a_0}{Z}$. As $n \to \infty$, $E_n \to 0$ (ionization threshold).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.0, 14.0, 700)  # r in units of a_0

R10 = 2.0 * np.exp(-r)
R20 = (1.0 / np.sqrt(2.0)) * (1.0 - 0.5 * r) * np.exp(-0.5 * r)
R21 = (1.0 / np.sqrt(24.0)) * r * np.exp(-0.5 * r)

P10 = (r**2) * (R10**2)
P20 = (r**2) * (R20**2)
P21 = (r**2) * (R21**2)

fig, ax = plt.subplots(figsize=(6.4, 4.1))
ax.plot(r, P10, color='black', linestyle='-', lw=1.7, label=r'$1s$ ($n=1, l=0$; 0 nodes)')
ax.plot(r, P20, color='#444444', linestyle='--', lw=1.6, label=r'$2s$ ($n=2, l=0$; 1 node)')
ax.plot(r, P21, color='#777777', linestyle='-.', lw=1.6, label=r'$2p$ ($n=2, l=1$; 0 nodes)')

ax.annotate(r'Peak $r=a_0$', xy=(1.0, np.max(P10)), xytext=(12, -4),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Node $r=2a_0$', xy=(2.0, 0.0), xytext=(2.45, 0.03),
            fontsize=8,
            arrowprops=dict(arrowstyle='->', color='#444444', lw=0.8))
ax.annotate(r'Peak $r=4a_0$', xy=(4.0, np.max(P21)), xytext=(12, 8),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='#777777', lw=0.8))

ax.set_xlim(0.0, 14.0)
ax.set_ylim(0.0, 0.62)
ax.set_xlabel(r'Radius $r / a_0$')
ax.set_ylabel(r'Radial Probability Density $a_0 P_{nl}(r)$')
ax.set_title(r'Hydrogen Atom Radial Probability Densities ($N_{\mathrm{nodes}} = n - l - 1$)')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

*Hydrogen atom radial probability densities $P_{nl}(r) = r^2|R_{nl}(r)|^2$ illustrating the $n - l - 1$ radial nodes and the outward shift of the most probable radius with increasing $n$.*

**GATE Exam Focus & Traps:**
- **Reduced-Mass Scaling Trap:** In positronium ($e^- e^+$, $\mu = m_e/2$), $E_n \propto \mu$ (half the binding energy: $-6.8/n^2\text{ eV}$) while $a_{\text{Bohr}} \propto 1/\mu$ (twice the Bohr radius: $1.06\text{ \AA}$).
- **Most Probable vs. Mean Radius Trap:** For $1s$, $r_{\max} = a_0$ while $\langle r \rangle_{10} = 1.5\,a_0$ (never equate $r_{\max}$ with $\langle r \rangle$).

#### Solved GATE PYQs

**PYQ 2012 — Q.40 (MCQ)**

> **Question:** The ground state wavefunction for the hydrogen atom is given by $\psi_{100} = \frac{1}{\sqrt{\pi}}\left(\frac{1}{a_0}\right)^{3/2}e^{-r/a_0}$, where $a_0$ is the Bohr radius. The plot of the radial probability density, $P(r)$ for the hydrogen atom in the ground state is

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2))
r = np.linspace(0, 6, 400)

ya = (1 - 0.55 * r)**2 * np.exp(-0.3 * r) + 0.04 * np.maximum(0, r - 3.5)**1.5
yb = np.exp(-1.1 * r)
yc = np.exp(-2.8 * r**2)
yd = 4 * (r**2) * np.exp(-2 * r)

for ax, y, lbl in zip(axes.flat, [ya, yb, yc, yd], ['(a)', '(b)', '(c)', '(d)']):
    ax.plot(r, y, color='black', linewidth=1.6)
    ax.set_xlabel(r'$r/a_0$')
    ax.set_ylabel(r'$P(r)$')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.set_xlim(0, 6)
    ax.set_ylim(0, max(y) * 1.15)
    ax.set_title(lbl, loc='left', fontsize=10, fontweight='bold')

plt.tight_layout()
```

*Four candidate radial probability density plots $P(r)$ for options (A)–(D).*

* **Formulae & Principles Used:**
  - Radial probability density $P(r) = 4\pi r^2 |\psi_{100}(r)|^2 = \frac{4r^2}{a_0^3}e^{-2r/a_0}$.
* **Detailed Step-by-Step Solution:**
  1. At $r = 0$, the $r^2$ spherical volume factor forces $P(0) = 0$ (eliminating (a), (b), and (c), all of which start non-zero at $r = 0$).
  2. For $r > 0$, $P(r) \propto (r/a_0)^2 e^{-2r/a_0}$ rises quadratically from $0$, reaches a single maximum at $r = a_0$ (no radial nodes since $n - l - 1 = 0$), and decays exponentially to $0$ as $r \to \infty$—matching **(d)** (`4 * r**2 * exp(-2*r)`).
* **Final Answer:** **(D)**
* **Exam Shortcut / Trap Check:** Radial probability density $P(r) = r^2|R_{nl}(r)|^2$ **always** starts at $0$ at $r = 0$, whereas $|\psi_{100}(r)|^2$ alone peaks at $r = 0$.

**PYQ 2014 — Q.27 (MCQ)**

> **Question:** An electron in the ground state of the hydrogen atom has the wave function
>
>
> $$
> \Psi(\vec{r}) = \frac{1}{\sqrt{\pi a_0^3}}e^{-(r/a_0)}
> $$
>
> where $a_0$ is constant. The expectation value of the operator $\hat{Q} = z^2 - r^2$, where $z = r\cos\theta$ is: (Hint: $\int_0^\infty r^n e^{-\alpha r} dr = \frac{\Gamma(n+1)}{\alpha^{n+1}} = \frac{n!}{\alpha^{n+1}}$)

- **(A)** $-a_0^2/2$
- **(B)** $-a_0^2$
- **(C)** $-3a_0^2/2$
- **(D)** $-2a_0^2$

* **Formulae & Principles Used:**
  - Spherical symmetry of $1s$ state: $\langle x^2 \rangle = \langle y^2 \rangle = \langle z^2 \rangle = \frac{1}{3}\langle r^2 \rangle$, and $\langle r^2 \rangle_{100} = 3a_0^2$.
* **Detailed Step-by-Step Solution:**
  1. Compute $\langle r^2 \rangle$ using $P(r) = \frac{4r^2}{a_0^3}e^{-2r/a_0}$:

     $$
     \langle r^2 \rangle = \frac{4}{a_0^3}\int_0^\infty r^4 e^{-2r/a_0}\,dr = \frac{4}{a_0^3}\frac{4!}{(2/a_0)^5} = \frac{4 \times 24}{32}a_0^2 = 3a_0^2
     $$

  2. By spherical symmetry of $Y_0^0$, $\langle z^2 \rangle = \frac{1}{3}\langle r^2 \rangle = a_0^2$ (directly: $\frac{1}{2}\int_0^\pi \cos^2\theta\sin\theta\,d\theta = \frac{1}{3}$).
  3. Subtract:

     $$
     \langle z^2 - r^2 \rangle = a_0^2 - 3a_0^2 = -2a_0^2
     $$

* **Final Answer:** **(D) $-2a_0^2$**
* **Exam Shortcut / Trap Check:** Use spherical symmetry $\langle z^2 \rangle = \frac{1}{3}\langle r^2 \rangle$ to get $\langle z^2 - r^2 \rangle = -\frac{2}{3}\langle r^2 \rangle = -2a_0^2$ instantly!

**PYQ 2017 — Q.55 (NAT)**

> **Question:** Positronium is an atom made of an electron and a positron. Given that the Bohr radius for the ground state of the Hydrogen atom to be 0.53 Angstroms, the Bohr radius for the ground state of positronium is ______ Angstroms. (up to two decimal places).

* **Formulae & Principles Used:**
  - Reduced mass $\mu = \frac{m_1 m_2}{m_1 + m_2}$ and Bohr radius scaling $a_\mu = \frac{m_e}{\mu}a_0$.
* **Detailed Step-by-Step Solution:**
  1. For hydrogen ($m_p \gg m_e$), $\mu_{\text{H}} \approx m_e$, giving $a_0 = 0.53\text{ \AA}$.
  2. For positronium ($m_1 = m_2 = m_e$), the reduced mass is $\mu_{\text{pos}} = \frac{m_e \cdot m_e}{2m_e} = \frac{m_e}{2}$.
  3. Since $a_\mu \propto 1/\mu$, the positronium Bohr radius doubles:

     $$
     a_{\text{pos}} = 2\,a_0 = 2 \times 0.53 = 1.06\text{ \AA}
     $$

* **Final Answer:** **1.06**
* **Exam Shortcut / Trap Check:** Halving the reduced mass doubles the Bohr radius ($a \propto 1/\mu$) and halves all energy levels ($E \propto \mu$).

**PYQ 2018 — Q.13 (MCQ)**

> **Question:** Which one of the following represents the $3p$ radial wave function of hydrogen atom ? ($a_0$ is the Bohr radius)

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2))
r = np.linspace(0, 12, 400)
ya = (1 - 0.9 * r + 0.12 * r**2) * np.exp(-0.35 * r)
yb = r * (1 - 0.3 * r) * np.exp(-0.35 * r)
yc = (1 - 0.6 * r) * np.exp(-0.35 * r)
yd = r * np.exp(-0.55 * r)

for ax, y, lbl in zip(axes.flat, [ya, yb, yc, yd], ['(a)', '(b)', '(c)', '(d)']):
    ax.plot(r, y, color='black', linewidth=1.6)
    ax.axhline(0, color='black', linewidth=0.8)
    ax.axvline(0, color='black', linewidth=0.8)
    ax.annotate(r'$0$', xy=(0, 0), xytext=(-10, -10), textcoords='offset points', fontsize=9)
    ax.set_xlabel(r'$r/a_0$')
    ax.set_ylabel(r'$R(r)$')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.set_title(lbl, loc='left', fontsize=10, fontweight='bold')

plt.tight_layout()
```

*Four candidate $3p$ radial wavefunction plots $R_{31}(r)$ for options (A)–(D).*

* **Formulae & Principles Used:**
  - Hydrogenic radial behavior: $R_{nl}(r) \propto r^l$ as $r \to 0$, and number of radial nodes $= n - l - 1$.
* **Detailed Step-by-Step Solution:**
  1. For the $3p$ state ($n = 3, l = 1$):
     - **Origin behavior:** Since $l = 1 > 0$, $R_{31}(0) = 0$ (eliminating (a) and (c), which are non-zero at $r = 0$).
     - **Radial nodes:** $n - l - 1 = 3 - 1 - 1 = 1$ finite radial node where $R_{31}(r)$ crosses zero (eliminating (d), which has $0$ nodes and corresponds to $2p$).
  2. Plot **(b)** starts at $0$ at $r = 0$ and crosses the $r$-axis exactly once (`r * (1 - 0.3*r) * exp(-0.35*r)`).
* **Final Answer:** **(B)**
* **Exam Shortcut / Trap Check:** Always check two things on radial plots: (1) $R(0) = 0$ iff $l \ge 1$, and (2) finite zero crossings $= n - l - 1$.

**PYQ 2021 — Q.16 (NAT)**

> **Question:** The normalized radial wave function of the second excited state of Hydrogen atom is
>
>
> $$
> R(r) = \frac{1}{\sqrt{24}}a^{-3/2}\left(\frac{r}{a}\right)e^{-r/2a}
> $$
>
> where $a$ is the Bohr radius and $r$ is the distance from the centre of the atom. The distance at which the electron is most likely to be found is $y \times a$. The value of $y$ (in integer) is ________.

* **Formulae & Principles Used:**
  - Radial probability density $P(r) = r^2 |R(r)|^2$ and $\frac{dP}{dr} = 0$.
* **Detailed Step-by-Step Solution:**
  1. Compute $P(r) = r^2 |R(r)|^2 = \frac{1}{24 a^5} r^4 e^{-r/a}$.
  2. Maximize $P(r)$:

     $$
     \frac{dP}{dr} = \frac{1}{24 a^5}\left(4r^3 - \frac{r^4}{a}\right)e^{-r/a} = 0 \implies r_{\text{mp}} = 4a
     $$

  3. Thus $y = 4$. (Consistent with $r_{\text{mp}} = n^2 a$ for circular $l = n-1$ states: here $n=2, l=1 \implies 2^2 a = 4a$.)
* **Final Answer:** **4**
* **Exam Shortcut / Trap Check:** For any $l = n - 1$ nodeless state ($1s, 2p, 3d, \dots$), the most probable radius is always $n^2 a_0$.

**PYQ 2024 — Q.64 (NAT)**

> **Question:** An electron in the Coulomb field of a proton is in the following state of coherent superposition of orthonormal states $\psi_{nlm}$
>
>
> $$
> \psi = \frac{1}{3}\psi_{100} + \frac{1}{\sqrt{3}}\psi_{210} - \sqrt{\frac{5}{33}}\psi_{320}
> $$
>
> Let $E_1, E_2$, and $E_3$ represent the first three energy levels of the system. A sequence of measurements is done on the same system at different times. Energy is measured first at time $t_1$ and the outcome is $E_2$. Then total angular momentum is measured at time $t_2 > t_1$ and finally energy is measured again at $t_3 > t_2$. The probability of finding the system in a state with energy $E_2$ after the final measurement is $\frac{P}{9}$. The value of $P$ is _____ (in integer).

* **Formulae & Principles Used:**
  - Quantum measurement collapse postulate and compatibility $[\hat{H}, \hat{L}^2] = 0$.
* **Detailed Step-by-Step Solution:**
  1. At $t_1$, measuring energy yields $E_2$, collapsing the state onto the $n = 2$ component present in $\psi$, which is purely $\psi_{210}$.
  2. Since $\psi_{210}$ is *already* an exact eigenstate of $\hat{L}^2$ (with $l = 1$, eigenvalue $2\hbar^2$) and $[\hat{H}, \hat{L}^2] = 0$, measuring $\hat{L}^2$ at $t_2$ leaves the state unchanged in $\psi_{210}$ with probability $1$.
  3. Measuring energy at $t_3$ therefore yields $E_2$ with probability $1 = \frac{9}{9}$, so $P = 9$.
* **Final Answer:** **9**
* **Exam Shortcut / Trap Check:** After the first measurement collapses the state to $\psi_{210}$, the initial coefficient $\frac{1}{\sqrt{3}}$ is irrelevant for subsequent compatible measurements ($[\hat{H}, \hat{L}^2] = 0$)!

**PYQ 2025 — Q.24 (MSQ)**

> **Question:** Which of the following option(s) is/are correct for the ground state of a hydrogen atom?

- **(A)** Linear Stark effect is zero
- **(B)** It has definite parity
- **(C)** Spin-orbit coupling is zero
- **(D)** Hyperfine splitting is zero

* **Formulae & Principles Used:**
  - Hydrogen ground state $1\,^2S_{1/2}$ ($n=1, l=0, s=1/2, j=1/2$, proton $I=1/2$).
* **Detailed Step-by-Step Solution:**
  1. **Check (A):** $1s$ is non-degenerate and has definite parity, so $\langle 100|z|100\rangle = 0$ and the linear Stark shift is zero (only quadratic Stark shift exists). **(A) is TRUE**.
  2. **Check (B):** Parity is $(-1)^l = (-1)^0 = +1$ (definite even parity). **(B) is TRUE**.
  3. **Check (C):** Since $l = 0$, $\hat{\mathbf{L}} = \mathbf{0}$, so $\hat{H}_{\text{SO}} \propto \hat{\mathbf{L}}\cdot\hat{\mathbf{S}} = 0$. **(C) is TRUE**.
  4. **Check (D):** Proton spin $I = 1/2$ and electron spin $S = 1/2$ couple via the Fermi contact term into $F = 1$ and $F = 0$ ($21\text{ cm}$ line), so hyperfine splitting is non-zero! **(D) is FALSE**.
* **Final Answer:** **(A), (B), (C)**
* **Exam Shortcut / Trap Check:** For $l = 0$ ($1s$), spin–orbit is zero, but hyperfine splitting is **non-zero** because $|\psi_{1s}(0)|^2 \neq 0$ drives the Fermi contact interaction!

**Logical Bridge:** Spherical harmonics $Y_l^m(\theta,\phi)$ and the quantum numbers $(l, m_l)$ come directly from the algebra of angular momentum—let us now master orbital angular momentum, intrinsic spin, and how two angular momenta add together.

---

## Part 05 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Central Potentials | $V_{\text{eff}}(r) = V(r) + \frac{\hbar^2 l(l+1)}{2mr^2}$, $u = rR$ | $u(0)=0$; $R(r) \propto r^l$ near $r=0$ | Using $\lvert R\rvert^2$ instead of $r^2\lvert R\rvert^2$ for $P(r)$ |
| Hydrogen-Like Atoms | $E_n = -\frac{\mu Z^2 e^4}{32\pi^2\varepsilon_0^2\hbar^2 n^2}$, $\langle\frac{1}{r}\rangle = \frac{Z}{n^2 a_0}$ | $N_{\text{rad}} = n-l-1$; $g_n = n^2$ (spatial) | Forgetting $\mu$ scaling in positronium/muonic atoms |

> **Next Question (Leads to Part 06):** What are the general algebraic rules for orbital and spin angular momentum, and how do we combine two angular momenta into a total angular momentum $\mathbf{J} = \mathbf{J}_1 + \mathbf{J}_2$?

---

## Part 06: Orbital and Spin Angular Momenta & Addition of Angular Momenta
**Syllabus Keywords Covered:** Orbital angular momentum $\hat{\mathbf{L}}$ ($\hat{L}_x, \hat{L}_y, \hat{L}_z$, raising and lowering operators $\hat{L}_\pm$, eigenvalues of $\hat{L}^2$ ($\hbar^2 l(l+1)$) and $\hat{L}_z$ ($m_l\hbar$), parity $(-1)^l$ of spherical harmonics); Spin angular momentum $\hat{\mathbf{S}}$ (intrinsic spin, spin-$1/2$ formalism, Pauli spin matrices $\sigma_x, \sigma_y, \sigma_z$, spinors, eigenvalues, spin precession in a magnetic field); Addition of angular momenta (coupling two angular momenta $\mathbf{J} = \mathbf{J}_1 + \mathbf{J}_2$, allowed total quantum numbers $|j_1 - j_2| \le j \le j_1 + j_2$, multiplicity check, Clebsch–Gordan coefficients, constructing coupled states from uncoupled product states).

> **Opening Question (From Previous Part):** What are the general algebraic rules for orbital and spin angular momentum, and how do we combine two angular momenta into a total angular momentum $\mathbf{J} = \mathbf{J}_1 + \mathbf{J}_2$?

---

### 06.1 Orbital Angular Momentum ($\hat{\mathbf{L}}$)

**Guiding Question:** How do ladder operators fix the discrete spectrum of $\hat{L}^2$ and $\hat{L}_z$, and why must orbital quantum numbers $l$ always be integers?

**Plain-Language Idea:**
Orbital angular momentum $\hat{\mathbf{L}} = \hat{\mathbf{r}} \times \hat{\mathbf{p}}$ generates rotations in 3D space. Because rotations around different axes do not commute, we can only know the total squared length $\hat{L}^2$ and one component (by convention $\hat{L}_z$) at the same time. Using raising and lowering operators $\hat{L}_\pm$, we step between $m_l$ values until the ladder terminates at $\pm l$, and single-valuedness in azimuth $\phi \to \phi + 2\pi$ forces $l$ to be an integer.

**Core Math, Conditions & Limits:**
- **Operators & Commutation Relations:** $\hat{\mathbf{L}} = \hat{\mathbf{r}} \times \hat{\mathbf{p}} = -i\hbar(\mathbf{r}\times\nabla)$, with components:

  $$
  [\hat{L}_x, \hat{L}_y] = i\hbar\hat{L}_z, \quad [\hat{L}_y, \hat{L}_z] = i\hbar\hat{L}_x, \quad [\hat{L}_z, \hat{L}_x] = i\hbar\hat{L}_y, \qquad [\hat{L}^2, \hat{L}_i] = 0
  $$

  In spherical coordinates, $\hat{L}_z = -i\hbar\frac{\partial}{\partial\phi}$ and $\hat{L}_\pm = \hat{L}_x \pm i\hat{L}_y = \hbar e^{\pm i\phi}\left(\pm\frac{\partial}{\partial\theta} + i\cot\theta\frac{\partial}{\partial\phi}\right)$.
- **Eigenvalue Equations & Ladder Actions:** On orthonormal eigenstates $|l, m_l\rangle$ (spherical harmonics $Y_l^{m_l}(\theta,\phi)$):

  $$
  \hat{L}^2 |l, m_l\rangle = l(l+1)\hbar^2 |l, m_l\rangle, \qquad \hat{L}_z |l, m_l\rangle = m_l\hbar |l, m_l\rangle
  $$

  $$
  \hat{L}_\pm |l, m_l\rangle = \hbar\sqrt{l(l+1) - m_l(m_l \pm 1)}\,|l, m_l \pm 1\rangle = \hbar\sqrt{(l \mp m_l)(l \pm m_l + 1)}\,|l, m_l \pm 1\rangle
  $$

  where $l \in \{0, 1, 2, \dots\}$ (must be integer for single-valued $e^{im_l\phi}$) and $m_l \in \{-l, -l+1, \dots, +l\}$. Notice $\hat{L}_+|l, l\rangle = 0$ and $\hat{L}_-|l, -l\rangle = 0$.
- **Parity of Spherical Harmonics:** Under spatial inversion $\mathbf{r} \to -\mathbf{r}$ ($\theta \to \pi - \theta$, $\phi \to \phi + \pi$):

  $$
  \hat{\Pi}\,Y_l^{m_l}(\theta, \phi) = Y_l^{m_l}(\pi - \theta, \phi + \pi) = (-1)^l Y_l^{m_l}(\theta, \phi)
  $$

  So $s, d, g$ ($l$ even) are **even** parity, and $p, f$ ($l$ odd) are **odd** parity.
- **Validity & Limits:** $\langle \hat{L}_x \rangle = \langle \hat{L}_y \rangle = 0$ in any $|l, m_l\rangle$ state, while $\langle \hat{L}_x^2 \rangle = \langle \hat{L}_y^2 \rangle = \frac{1}{2}[l(l+1) - m_l^2]\hbar^2$.

**GATE Exam Focus & Traps:**
- **Cartesian-to-$Y_l^m$ Trap:** $z/r \propto Y_1^0$ ($m_l=0$ eigenstate of $\hat{L}_z$), whereas $x/r \propto Y_1^1 - Y_1^{-1}$ is an eigenstate of $\hat{L}^2$ ($l=1$) but **not** an eigenstate of $\hat{L}_z$.
- **Parity-of-$l$ Trap:** Parity of $Y_l^{m_l}$ is $(-1)^l$—it depends **only** on $l$, never on $m_l$.

#### Solved GATE PYQs

**PYQ 2014 — Q.32 (NAT)**

> **Question:**
>
>
> $$
> \Psi = \frac{8}{\sqrt{21}}\psi_{200} - \frac{3}{\sqrt{21}}\psi_{310} + \frac{4}{\sqrt{21}}\psi_{321}
> $$
>
> where $\psi_{nlm}$ denote the principal, orbital and magnetic quantum numbers, respectively. If $\vec{L}$ is the angular momentum operator, the average value of $L^2$ is ______________ $\hbar^2$.

* **Formulae & Principles Used:**
  - $\hat{L}^2 \psi_{nlm} = l(l+1)\hbar^2 \psi_{nlm}$ and generalized expectation value $\langle L^2 \rangle = \frac{\langle\Psi|\hat{L}^2|\Psi\rangle}{\langle\Psi|\Psi\rangle}$.
* **Detailed Step-by-Step Solution:**
  1. Read $l$ for each orthonormal term: $l = 0$ ($\psi_{200}$), $l = 1$ ($\psi_{310}$), $l = 2$ ($\psi_{321}$).
  2. Notice $\Psi$ as printed is unnormalized: $\langle\Psi|\Psi\rangle = \frac{8^2 + (-3)^2 + 4^2}{21} = \frac{64 + 9 + 16}{21} = \frac{89}{21}$.
  3. Compute $\langle\Psi|\hat{L}^2|\Psi\rangle$:

     $$
     \langle\Psi|\hat{L}^2|\Psi\rangle = \frac{64(0) + 9(1\cdot 2) + 16(2\cdot 3)}{21}\hbar^2 = \frac{18 + 96}{21}\hbar^2 = \frac{114}{21}\hbar^2
     $$

  4. Divide by $\langle\Psi|\Psi\rangle$:

     $$
     \langle L^2 \rangle = \frac{114}{89}\hbar^2 \approx 1.28\,\hbar^2
     $$

     *(Note: If the coefficient $\frac{8}{\sqrt{21}}$ was an exam misprint for $\frac{2}{\sqrt{21}}$—since $4+9+16=29$, or $\sqrt{8/21}$—always check $\sum |c_i|^2 = 1$ first; dividing by $\langle\Psi|\Psi\rangle$ is always exact.)*
* **Final Answer:** **1.28** (exact fraction $\frac{114}{89}\hbar^2$)
* **Exam Shortcut / Trap Check:** Never assume a given superposition is normalized without checking $\sum |c_i|^2 = 1$ first!

**PYQ 2016 — Q.50 (MCQ)**

> **Question:** Let $|l, m\rangle$ be the simultaneous eigenstates of $L^2$ and $L_z$. Here $\vec{L}$ is the angular momentum operator with Cartesian components $(L_x, L_y, L_z)$, $l$ is the angular momentum quantum number and $m$ is the azimuthal quantum number. The value of $\langle 1, 0 | (L_x + iL_y) | 1, -1 \rangle$ is

- **(A)** $0$
- **(B)** $\hbar$
- **(C)** $\sqrt{2}\hbar$
- **(D)** $\sqrt{3}\hbar$

* **Formulae & Principles Used:**
  - Raising operator $L_+ = L_x + iL_y$ and $L_+|l, m\rangle = \hbar\sqrt{l(l+1) - m(m+1)}|l, m+1\rangle$.
* **Detailed Step-by-Step Solution:**
  1. Apply $L_+ = L_x + iL_y$ to $|1, -1\rangle$ ($l = 1, m = -1$):

     $$
     L_+|1, -1\rangle = \hbar\sqrt{1(2) - (-1)(0)}|1, 0\rangle = \sqrt{2}\hbar|1, 0\rangle
     $$

  2. Take the inner product with $\langle 1, 0|$:

     $$
     \langle 1, 0 | L_+ | 1, -1 \rangle = \sqrt{2}\hbar\langle 1, 0 | 1, 0 \rangle = \sqrt{2}\hbar
     $$

* **Final Answer:** **(C) $\sqrt{2}\hbar$**
* **Exam Shortcut / Trap Check:** $L_+$ raises $m \to m+1$ (matching $\langle 1, 0|$), with coefficient $\sqrt{l(l+1) - m(m+1)}\hbar$.

**PYQ 2023 — Q.49 (MCQ)**

> **Question:** A particle has wavefunction $\psi(x, y, z) = Nze^{-\alpha(x^2+y^2+z^2)}$, where $N$ is a normalization constant and $\alpha$ is a positive constant. In this state, which one of the following options represents the eigenvalues of $L^2$ and $L_z$ respectively. Some values of $Y_l^m$ are: $Y_0^0 = \sqrt{\frac{1}{4\pi}}, Y_1^0 = \sqrt{\frac{3}{4\pi}}\cos\theta, Y_1^{\pm 1} = \mp\sqrt{\frac{3}{8\pi}}\sin\theta e^{\pm i\phi}$

- **(A)** $0$ and $0$
- **(B)** $2\hbar^2$ and $-\hbar$
- **(C)** $2\hbar^2$ and $0$
- **(D)** $2\hbar^2$ and $\hbar$

* **Formulae & Principles Used:**
  - Spherical coordinates $z = r\cos\theta$, $x^2 + y^2 + z^2 = r^2$, $\hat{L}^2 Y_l^m = l(l+1)\hbar^2 Y_l^m$, and $\hat{L}_z Y_l^m = m\hbar Y_l^m$.
* **Detailed Step-by-Step Solution:**
  1. Rewrite $\psi(x, y, z)$ in spherical coordinates:

     $$
     \psi(r, \theta, \phi) = N r\cos\theta\,e^{-\alpha r^2} = \left(N\sqrt{\frac{4\pi}{3}}\,r e^{-\alpha r^2}\right) Y_1^0(\theta, \phi)
     $$

  2. Read off $(l, m) = (1, 0)$ directly from $Y_1^0$:
     - Eigenvalue of $L^2$: $l(l+1)\hbar^2 = 1(2)\hbar^2 = 2\hbar^2$.
     - Eigenvalue of $L_z$: $m\hbar = 0$.
* **Final Answer:** **(C) $2\hbar^2$ and $0$**
* **Exam Shortcut / Trap Check:** Any wavefunction of the form $z f(r)$ is a pure $Y_1^0$ state ($l = 1, m = 0$), while $(x \pm iy)f(r) \propto Y_1^{\pm 1}$ ($l = 1, m = \pm 1$).

**Logical Bridge:** Unlike orbital motion, electrons also carry an intrinsic angular momentum that can take half-integer values like $s = 1/2$—how do we describe spin-$1/2$ with $2\times 2$ matrices, and how does it precess in a magnetic field?

---

### 06.2 Spin Angular Momentum ($\hat{\mathbf{S}}$) & Spin Precession

**Guiding Question:** How do Pauli matrices represent a spin-$1/2$ particle, and how does a spin vector precess in time inside a magnetic field?

**Plain-Language Idea:**
Intrinsic spin is a built-in quantum angular momentum that does not come from a particle spinning in space—it is an internal degree of freedom. For spin-$1/2$, there are only two basis states (spin-up and spin-down along $z$), so states become two-entry column spinors and operators become $2\times 2$ Pauli matrices. Placed in a magnetic field, a spin precesses around the field direction at the Larmor frequency.

**Core Math, Conditions & Limits:**
- **Spin-$1/2$ Formalism & Pauli Matrices:** $\hat{\mathbf{S}} = \frac{\hbar}{2}\boldsymbol{\sigma}$, with eigenvalues $\hat{S}^2 \to s(s+1)\hbar^2 = \frac{3}{4}\hbar^2$ ($s=1/2$) and $\hat{S}_i \to \pm\frac{\hbar}{2}$:

  $$
  \sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \qquad \sigma_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \qquad \sigma_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}
  $$

  Pauli identities: $\sigma_j \sigma_k = \delta_{jk} I + i\sum_l \epsilon_{jkl}\sigma_l$, $\{\sigma_j, \sigma_k\} = 2\delta_{jk}I$, $\sigma_x\sigma_y\sigma_z = iI$, and $(\boldsymbol{\sigma}\cdot\mathbf{a})(\boldsymbol{\sigma}\cdot\mathbf{b}) = (\mathbf{a}\cdot\mathbf{b})I + i\boldsymbol{\sigma}\cdot(\mathbf{a}\times\mathbf{b})$.
- **Spinors & Basis Eigenstates:** In the $S_z$ basis, $|\chi_+\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ and $|\chi_-\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$. Eigenkets of $\hat{S}_x$ and $\hat{S}_y$ are:

  $$
  |\chi_{\pm, x}\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ \pm 1 \end{pmatrix}, \qquad |\chi_{\pm, y}\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ \pm i \end{pmatrix}
  $$

- **Spin Precession in a Magnetic Field ($\mathbf{B} = B_0\hat{n}$):** With magnetic moment $\hat{\boldsymbol{\mu}} = \gamma\hat{\mathbf{S}}$, the Zeeman Hamiltonian is $\hat{H} = -\hat{\boldsymbol{\mu}}\cdot\mathbf{B} = -\gamma B_0 (\hat{\mathbf{S}}\cdot\hat{n}) = \frac{\hbar\omega_L}{2}(\boldsymbol{\sigma}\cdot\hat{n})$ (where $|\omega_L| = |\gamma| B_0$ is the Larmor frequency; for an electron, $\gamma = -g_s\frac{e}{2m_e} \approx -\frac{e}{m_e}$).
  The time-evolution operator is:

  $$
  \hat{U}(t) = \exp\left(-\frac{i\hat{H}t}{\hbar}\right) = \cos\left(\frac{\omega_L t}{2}\right)I - i(\boldsymbol{\sigma}\cdot\hat{n})\sin\left(\frac{\omega_L t}{2}\right)
  $$

  For $\mathbf{B} = B_0\hat{z}$ and $|\psi(0)\rangle = |\chi_{+,x}\rangle$, $P(S_x = +\hbar/2, t) = \cos^2\left(\frac{\omega_L t}{2}\right)$ and $P(S_x = -\hbar/2, t) = \sin^2\left(\frac{\omega_L t}{2}\right)$, while $\langle\hat{S}_x(t)\rangle = \frac{\hbar}{2}\cos(\omega_L t)$ and $\langle\hat{S}_y(t)\rangle = \frac{\hbar}{2}\sin(\omega_L t)$.
- **Validity & Limits:** Spinors have $4\pi$ rotational periodicity: $\hat{U}(2\pi/\omega_L) = -I$, returning to $+I$ at $4\pi$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.6))

# Left: 2D projection of spin cone precession around B = B0 z-hat
theta = np.linspace(0.0, 2.0 * np.pi, 300)
rx, ry = 0.85, 0.28
ax1.plot(rx * np.cos(theta), 0.7 + ry * np.sin(theta), color='#555555', linestyle='--', lw=1.3)
ax1.annotate('', xy=(0.0, 1.35), xytext=(0.0, 0.0),
             arrowprops=dict(arrowstyle='->', color='black', lw=1.8))
ax1.text(0.06, 1.25, r'$\mathbf{B} = B_0\hat{z}$', fontsize=9)
ax1.annotate('', xy=(0.65, 0.52), xytext=(0.0, 0.0),
             arrowprops=dict(arrowstyle='->', color='black', lw=2.0))
ax1.text(0.68, 0.45, r'$\langle\mathbf{S}(t)\rangle$', fontsize=9)
ax1.annotate('', xy=(0.35, 0.96), xytext=(0.72, 0.86),
             arrowprops=dict(arrowstyle='->', color='#444444', lw=1.2, connectionstyle='arc3,rad=0.25'))
ax1.text(0.45, 1.03, r'$\omega_L$', fontsize=9)
ax1.set_xlim(-1.15, 1.15)
ax1.set_ylim(-0.1, 1.48)
ax1.set_xticks([])
ax1.set_yticks([])
ax1.set_title(r'Larmor Precession Cone')
ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.spines['left'].set_visible(False)
ax1.spines['bottom'].set_visible(False)

# Right: Probability oscillation P(Sx = +hbar/2) = cos^2(omega_L t / 2)
wt = np.linspace(0.0, 4.0 * np.pi, 400)
P_plus = np.cos(0.5 * wt)**2
P_minus = np.sin(0.5 * wt)**2
ax2.plot(wt / np.pi, P_plus, color='black', linestyle='-', lw=1.6, label=r'$P(S_x = +\hbar/2) = \cos^2(\omega_L t/2)$')
ax2.plot(wt / np.pi, P_minus, color='#666666', linestyle='--', lw=1.5, label=r'$P(S_x = -\hbar/2) = \sin^2(\omega_L t/2)$')
ax2.set_xlabel(r'$\omega_L t / \pi$')
ax2.set_ylabel(r'Probability')
ax2.set_title(r'Spin-Flip Oscillation ($\mathbf{B} \parallel \hat{z}$)')
ax2.set_xlim(0.0, 4.0)
ax2.set_ylim(-0.05, 1.28)
ax2.legend(loc='upper right', fontsize=7.5)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

*Larmor spin precession around a uniform magnetic field $\mathbf{B} = B_0\hat{z}$ and the resulting sinusoidal oscillation of the $S_x = +\hbar/2$ measurement probability.*

**GATE Exam Focus & Traps:**
- **Half-Angle Trap:** Spinor amplitudes evolve at $\omega_L t / 2$, whereas probabilities and expectation values oscillate at $\omega_L t$.
- **Pauli vs. Spin Trap:** Always check whether a Hamiltonian is written with $\boldsymbol{\sigma}$ ($\pm |\mathbf{b}|$) or $\mathbf{S} = \frac{\hbar}{2}\boldsymbol{\sigma}$ ($\pm\frac{\hbar}{2}|\mathbf{b}|$).

#### Solved GATE PYQs

**PYQ 2016 — Q.34 (MCQ)**

> **Question:** $\sigma_x, \sigma_y$ and $\sigma_z$ are the Pauli matrices. The expression $2\sigma_x\sigma_y + \sigma_y\sigma_x$ is equal to

- **(A)** $-3i\sigma_z$
- **(B)** $-i\sigma_z$
- **(C)** $i\sigma_z$
- **(D)** $3i\sigma_z$

* **Formulae & Principles Used:**
  - Pauli matrix product $\sigma_x\sigma_y = i\sigma_z$ and anticommutation $\sigma_y\sigma_x = -\sigma_x\sigma_y = -i\sigma_z$.
* **Detailed Step-by-Step Solution:**
  1. Substitute $\sigma_x\sigma_y = i\sigma_z$ and $\sigma_y\sigma_x = -i\sigma_z$:

     $$
     2\sigma_x\sigma_y + \sigma_y\sigma_x = 2(i\sigma_z) + (-i\sigma_z) = i\sigma_z
     $$

* **Final Answer:** **(C) $i\sigma_z$**
* **Exam Shortcut / Trap Check:** Never treat $\sigma_x$ and $\sigma_y$ as commuting; $\sigma_y\sigma_x = -\sigma_x\sigma_y$ immediately reduces $2\sigma_x\sigma_y + \sigma_y\sigma_x$ to $\sigma_x\sigma_y = i\sigma_z$.

**PYQ 2017 — Q.4 (MCQ)**

> **Question:** For the Hamiltonian $H = a_0 I + \vec{b} \cdot \vec{\sigma}$ where $a_0 \in \mathbb{R}$, $\vec{b}$ is a real vector, $I$ is the $2 \times 2$ identity matrix and $\vec{\sigma}$ are the Pauli matrices, the ground state energy is

- **(A)** $b$
- **(B)** $a_0 - 2b$
- **(C)** $a_0 - b$
- **(D)** $a_0$

* **Formulae & Principles Used:**
  - Eigenvalues of $\hat{n}\cdot\vec{\sigma}$ for any unit vector $\hat{n}$ are $\pm 1$, so $(\vec{b}\cdot\vec{\sigma})$ has eigenvalues $\pm b$ where $b = |\vec{b}|$.
* **Detailed Step-by-Step Solution:**
  1. Square $\vec{b}\cdot\vec{\sigma}$ using $(\vec{b}\cdot\vec{\sigma})^2 = |\vec{b}|^2 I = b^2 I$, so the eigenvalues of $\vec{b}\cdot\vec{\sigma}$ are $\pm b$.
  2. Adding $a_0 I$ shifts both eigenvalues by $a_0$: $E_\pm = a_0 \pm b$.
  3. Thus the ground-state energy is $E_- = a_0 - b$.
* **Final Answer:** **(C) $a_0 - b$**
* **Exam Shortcut / Trap Check:** $\vec{b}\cdot\vec{\sigma}$ is traceless with determinant $-b^2$, so its eigenvalues are always $\pm b$ regardless of the direction of $\vec{b}$.

**PYQ 2019 — Q.52 (NAT)**

> **Question:** Electrons with spin in the $z$-direction ($\hat{z}$) are passed through a Stern-Gerlach (SG) set up with the magnetic field at $\theta = 60^\circ$ from $\hat{z}$. The fraction of electrons that will emerge with their spin parallel to the magnetic field in the SG set up (rounded off to two decimal places) _________________

* **Formulae & Principles Used:**
  - Spin-$1/2$ eigenstate along direction $\hat{n} = (\sin\theta, 0, \cos\theta)$: $|\chi_+\rangle = \cos\left(\frac{\theta}{2}\right)|+z\rangle + \sin\left(\frac{\theta}{2}\right)|-z\rangle$.
* **Detailed Step-by-Step Solution:**
  1. The initial electron spin state is $|+z\rangle$.
  2. The probability of measuring spin parallel to $\hat{n}$ ($\theta = 60^\circ$ from $\hat{z}$) is:

     $$
     P = |\langle \chi_+ | +z \rangle|^2 = \cos^2\left(\frac{\theta}{2}\right) = \cos^2(30^\circ) = \left(\frac{\sqrt{3}}{2}\right)^2 = \frac{3}{4} = 0.75
     $$

* **Final Answer:** **0.75**
* **Exam Shortcut / Trap Check:** For spin-$1/2$, probabilities depend on the **half-angle** $\theta/2$ ($\cos^2(\theta/2)$), never $\cos^2\theta$!

**PYQ 2020 — Q.28 (MCQ)**

> **Question:** $\hat{S}_x$ denotes the spin operator defined as $\hat{S}_x = \frac{\hbar}{2}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Which one of the following is correct ?

- **(A)** The eigenstates of spin operator $\hat{S}_x$ are $|\uparrow\rangle_x \equiv \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ and $|\downarrow\rangle_x \equiv \begin{pmatrix} 0 \\ 1 \end{pmatrix}$.
- **(B)** The eigenstates of spin operator $\hat{S}_x$ are $|\uparrow\rangle_x \equiv \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix}$ and $|\uparrow\rangle_x \equiv \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}$.
- **(C)** In the spin state $\frac{1}{2}\begin{pmatrix} 1 \\ \sqrt{3} \end{pmatrix}$, upon the measurement of $\hat{S}_x$, the probability for obtaining $|\uparrow\rangle_x$ is $\frac{1}{4}$.
- **(D)** In the spin state $\frac{1}{2}\begin{pmatrix} 1 \\ \sqrt{3} \end{pmatrix}$, upon the measurement of $\hat{S}_x$, the probability for obtaining $|\uparrow\rangle_x$ is $\frac{2+\sqrt{3}}{4}$.

* **Formulae & Principles Used:**
  - Eigenstates of $\hat{S}_x$: $|\uparrow\rangle_x = \frac{1}{\sqrt{2}}\begin{pmatrix}1\\1\end{pmatrix}$ ($+\hbar/2$) and $|\downarrow\rangle_x = \frac{1}{\sqrt{2}}\begin{pmatrix}1\\-1\end{pmatrix}$ ($-\hbar/2$).
* **Detailed Step-by-Step Solution:**
  1. **(A) is FALSE** (those are eigenstates of $\hat{S}_z$). **(B) is FALSE** (it mislabels $\frac{1}{\sqrt{2}}\begin{pmatrix}1\\-1\end{pmatrix}$ as $|\uparrow\rangle_x$, when its eigenvalue is $-\hbar/2$).
  2. For $|\psi\rangle = \frac{1}{2}\begin{pmatrix} 1 \\ \sqrt{3} \end{pmatrix}$, project onto $|\uparrow\rangle_x = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}$:

     $$
     P(+\hbar/2) = \left|\frac{1}{2\sqrt{2}}(1 + \sqrt{3})\right|^2 = \frac{(1 + \sqrt{3})^2}{8} = \frac{4 + 2\sqrt{3}}{8} = \frac{2 + \sqrt{3}}{4}
     $$

  3. Thus **(D)** is correct and (C) is false.
* **Final Answer:** **(D)**
* **Exam Shortcut / Trap Check:** Note the typo trap in (B) labeling both vectors $|\uparrow\rangle_x$; always check $(1+\sqrt{3})^2/8 = (2+\sqrt{3})/4$.

**PYQ 2021 — Q.22 (MCQ)**

> **Question:** Consider a spin $S = \hbar/2$ particle in the state $\phi = \frac{1}{3}\begin{bmatrix} 2+i \\ 2 \end{bmatrix}$. The probability that a measurement finds the state with $S_x = +\hbar/2$ is

- **(A)** $17/18$
- **(B)** $5/18$
- **(C)** $15/18$
- **(D)** $11/18$

* **Formulae & Principles Used:**
  - $S_x = +\hbar/2$ eigenstate $|+\rangle_x = \frac{1}{\sqrt{2}}\begin{bmatrix}1\\1\end{bmatrix}$ and Born rule $P = |\langle +_x | \phi \rangle|^2$.
* **Detailed Step-by-Step Solution:**
  1. Check normalization: $\frac{|2+i|^2 + 2^2}{9} = \frac{5 + 4}{9} = 1$.
  2. Compute the inner product:

     $$
     \langle +_x | \phi \rangle = \frac{1}{3\sqrt{2}}\left[(2 + i) + 2\right] = \frac{4 + i}{3\sqrt{2}}
     $$

  3. Square the modulus:

     $$
     P(S_x = +\hbar/2) = \frac{4^2 + 1^2}{9 \times 2} = \frac{17}{18}
     $$

* **Final Answer:** **(A) $17/18$**
* **Exam Shortcut / Trap Check:** Add the components of the spinor before taking $|z|^2$!

**PYQ 2022 — Q.23 (MCQ)**

> **Question:** Pauli spin matrices satisfy

- **(A)** $\sigma_\alpha\sigma_\beta - \sigma_\beta\sigma_\alpha = i\epsilon_{\alpha\beta\gamma}\sigma_\gamma$
- **(B)** $\sigma_\alpha\sigma_\beta - \sigma_\beta\sigma_\alpha = 2i\epsilon_{\alpha\beta\gamma}\sigma_\gamma$
- **(C)** $\sigma_\alpha\sigma_\beta + \sigma_\beta\sigma_\alpha = \epsilon_{\alpha\beta\gamma}\sigma_\gamma$
- **(D)** $\sigma_\alpha\sigma_\beta + \sigma_\beta\sigma_\alpha = 2\delta_{\alpha\beta}$

* **Formulae & Principles Used:**
  - Fundamental Pauli matrix identity $\sigma_\alpha \sigma_\beta = \delta_{\alpha\beta} I + i\epsilon_{\alpha\beta\gamma}\sigma_\gamma$.
* **Detailed Step-by-Step Solution:**
  1. Subtracting the swapped order gives the **commutator**:

     $$
     [\sigma_\alpha, \sigma_\beta] = \sigma_\alpha\sigma_\beta - \sigma_\beta\sigma_\alpha = 2i\epsilon_{\alpha\beta\gamma}\sigma_\gamma
     $$

     which matches **(B)**!
  2. Adding the swapped order gives the **anticommutator**:

     $$
     \{\sigma_\alpha, \sigma_\beta\} = \sigma_\alpha\sigma_\beta + \sigma_\beta\sigma_\alpha = 2\delta_{\alpha\beta} I
     $$

     which matches **(D)** (with the $2\times 2$ identity matrix $I$ suppressed, as is standard in physics notation)!
  3. *Exam-Paper Note:* In GATE 2022, both **(B)** and **(D)** are mathematically valid identities (GATE awarded marks for both **(B)** and **(D)**, or treated it as MTA/multi-key).
* **Final Answer:** **(B) and (D) (both $[\sigma_\alpha,\sigma_\beta] = 2i\epsilon_{\alpha\beta\gamma}\sigma_\gamma$ and $\{\sigma_\alpha,\sigma_\beta\} = 2\delta_{\alpha\beta}I$ are exact Pauli identities)**
* **Exam Shortcut / Trap Check:** Memorize the master identity $\sigma_\alpha\sigma_\beta = \delta_{\alpha\beta}I + i\epsilon_{\alpha\beta\gamma}\sigma_\gamma$, which immediately yields both the commutator ($2i\epsilon$) and anticommutator ($2\delta$).

**PYQ 2023 — Q.25 (MCQ)**

> **Question:** An atom with non-zero magnetic moment has an angular momentum of magnitude $\sqrt{12}\hbar$. When a beam of such atoms is passed through a Stern-Gerlach apparatus, how many beams does it split into?

- **(A)** $3$
- **(B)** $7$
- **(C)** $9$
- **(D)** $25$

* **Formulae & Principles Used:**
  - Total angular momentum magnitude $|\mathbf{J}| = \sqrt{j(j+1)}\hbar$ and Stern–Gerlach multiplicity $2j + 1$.
* **Detailed Step-by-Step Solution:**
  1. Equate $\sqrt{j(j+1)}\hbar = \sqrt{12}\hbar \implies j(j+1) = 12 \implies j = 3$.
  2. Number of $m_j$ projections (split beams) is $2j + 1 = 2(3) + 1 = 7$.
* **Final Answer:** **(B) $7$**
* **Exam Shortcut / Trap Check:** Never confuse $j(j+1) = 12$ ($j=3$) with $j = 12$.

**PYQ 2025 — Q.45 (MCQ)**

> **Question:** An electron with mass $m$ and charge $q$ is in the spin up state $\begin{pmatrix} 1 \\ 0 \end{pmatrix}$ at time $t = 0$. A constant magnetic field is applied along the $y$-axis, $B = B_0\hat{j}$, where $B_0$ is a constant. The Hamiltonian of the system is $H = -\hbar\omega\sigma_y$, where $\omega = \frac{qB_0}{2m} > 0$ and $\sigma_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}$. The minimum time after which the electron will be in the spin down state along the $x$-axis, i.e., $\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix}$, is

- **(A)** $\frac{\pi}{8\omega}$
- **(B)** $\frac{\pi}{4\omega}$
- **(C)** $\frac{\pi}{2\omega}$
- **(D)** $\frac{\pi}{\omega}$

* **Formulae & Principles Used:**
  - Time-evolution operator $U(t) = e^{-iHt/\hbar} = e^{i\omega t \sigma_y} = \cos(\omega t) I + i\sin(\omega t)\sigma_y$.
* **Detailed Step-by-Step Solution:**
  1. Apply $U(t) = \cos(\omega t)I + i\sin(\omega t)\sigma_y = \begin{pmatrix} \cos(\omega t) & \sin(\omega t) \\ -\sin(\omega t) & \cos(\omega t) \end{pmatrix}$ to $|\psi(0)\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$:

     $$
     |\psi(t)\rangle = \begin{pmatrix} \cos(\omega t) \\ -\sin(\omega t) \end{pmatrix}
     $$

  2. Match $|\psi(t)\rangle$ (up to an overall phase) to $\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix}$:

     $$
     \cos(\omega t) = \frac{1}{\sqrt{2}} \quad \text{and} \quad -\sin(\omega t) = -\frac{1}{\sqrt{2}} \implies \omega t = \frac{\pi}{4} \implies t_{\min} = \frac{\pi}{4\omega}
     $$

* **Final Answer:** **(B) $\frac{\pi}{4\omega}$**
* **Exam Shortcut / Trap Check:** Use $e^{i\theta\sigma_y} = \cos\theta\,I + i\sin\theta\,\sigma_y$ directly—rotating $|+z\rangle$ by $90^\circ$ on the Bloch sphere takes half-angle $\omega t = \pi/4$.

**Logical Bridge:** When a system has both orbital and spin angular momentum (or two spinning particles), how do we combine $\mathbf{J}_1$ and $\mathbf{J}_2$ into total angular momentum eigenstates $|j, m\rangle$?

---

### 06.3 Addition of Angular Momenta & Clebsch–Gordan Coefficients

**Guiding Question:** When we add two angular momenta $\mathbf{J} = \mathbf{J}_1 + \mathbf{J}_2$, what values of total $j$ are allowed, and how do we express coupled states in terms of uncoupled product states?

**Plain-Language Idea:**
Two independent angular momenta live in a combined product space of size $(2j_1 + 1)(2j_2 + 1)$. We can describe this space in the uncoupled basis $|j_1, j_2; m_1, m_2\rangle$ or regroup the exact same states into total angular momentum eigenstates $|j_1, j_2; j, m\rangle$. The triangle rule sets the allowed $j$ values, and Clebsch–Gordan coefficients are simply the transformation matrix linking the two bases.

**Core Math, Conditions & Limits:**
- **Allowed Total Quantum Numbers & Multiplicity Check:** For $\mathbf{J} = \mathbf{J}_1 + \mathbf{J}_2$ ($[\hat{\mathbf{J}}_1, \hat{\mathbf{J}}_2] = 0$):

  $$
  j \in \{|j_1 - j_2|,\; |j_1 - j_2| + 1,\; \dots,\; j_1 + j_2\}, \qquad m = m_1 + m_2 \in \{-j, -j+1, \dots, +j\}
  $$

  Dimension (multiplicity) conservation check:

  $$
  \sum_{j=|j_1 - j_2|}^{j_1 + j_2} (2j + 1) = (2j_1 + 1)(2j_2 + 1)
  $$

- **Coupled vs. Uncoupled Bases & Clebsch–Gordan (CG) Coefficients:**
  - CSCO (uncoupled): $\{\hat{J}_1^2, \hat{J}_2^2, \hat{J}_{1z}, \hat{J}_{2z}\}$.
  - CSCO (coupled): $\{\hat{J}_1^2, \hat{J}_2^2, \hat{J}^2, \hat{J}_z\}$ (note $\hat{J}^2$ does **not** commute with $\hat{J}_{1z}$ or $\hat{J}_{2z}$).
  - Expansion: $|j, m\rangle = \sum_{m_1 + m_2 = m} C_{m_1 m_2 m}^{j_1 j_2 j}\,|j_1, m_1; j_2, m_2\rangle$, where $C_{m_1 m_2 m}^{j_1 j_2 j} = \langle j_1, j_2; m_1, m_2 | j_1, j_2; j, m\rangle$ are real CG coefficients.
- **Constructing Coupled States (Step-by-Step Ladder Method):**
  1. Start at the unique stretched state: $|j_{\max} = j_1 + j_2, m = j_1 + j_2\rangle = |j_1, j_1\rangle |j_2, j_2\rangle$.
  2. Apply $\hat{J}_- = \hat{J}_{1-} + \hat{J}_{2-}$ repeatedly to generate all $m$ states of the $j = j_1 + j_2$ multiplet.
  3. Find the next lower multiplet $|j_1 + j_2 - 1, m = j_1 + j_2 - 1\rangle$ by orthogonality to $|j_1 + j_2, j_1 + j_2 - 1\rangle$ (with Condon–Shortley sign convention: coefficient of $|j_1, m_1=j_1; j_2, m_2=j-j_1\rangle > 0$), then apply $\hat{J}_-$ again.
  For example, coupling $j_1 = 1$ and $j_2 = 1/2$ yields $j = 3/2, 1/2$ ($4 + 2 = 6$ states), with $m = +1/2$ coupled states:

  $$
  \left|\frac{3}{2}, +\frac{1}{2}\right\rangle = \sqrt{\frac{2}{3}}\,|1,0; \tfrac{1}{2},+\tfrac{1}{2}\rangle + \sqrt{\frac{1}{3}}\,|1,1; \tfrac{1}{2},-\tfrac{1}{2}\rangle, \qquad \left|\frac{1}{2}, +\frac{1}{2}\right\rangle = -\sqrt{\frac{1}{3}}\,|1,0; \tfrac{1}{2},+\tfrac{1}{2}\rangle + \sqrt{\frac{2}{3}}\,|1,1; \tfrac{1}{2},-\tfrac{1}{2}\rangle
  $$

- **Key Coupling Identity (Dot Product $\hat{\mathbf{J}}_1\cdot\hat{\mathbf{J}}_2$):**

  $$
  \hat{\mathbf{J}}_1\cdot\hat{\mathbf{J}}_2 = \frac{1}{2}\left(\hat{J}^2 - \hat{J}_1^2 - \hat{J}_2^2\right) \implies \langle \hat{\mathbf{J}}_1\cdot\hat{\mathbf{J}}_2 \rangle = \frac{\hbar^2}{2}\left[j(j+1) - j_1(j_1+1) - j_2(j_2+1)\right]
  $$

  For two spin-$1/2$ particles: triplet ($S=1$) gives $+\frac{1}{4}\hbar^2$, singlet ($S=0$) gives $-\frac{3}{4}\hbar^2$.
- **Validity & Limits:** CG coefficients vanish unless $m = m_1 + m_2$ and $|j_1 - j_2| \le j \le j_1 + j_2$.

**GATE Exam Focus & Traps:**
- **Spin-1/2 Coupling States (Memorize):**
  - Triplet ($S=1$): $|1,1\rangle = |\uparrow\uparrow\rangle$, $|1,0\rangle = \frac{1}{\sqrt{2}}(|\uparrow\downarrow\rangle + |\downarrow\uparrow\rangle)$, $|1,-1\rangle = |\downarrow\downarrow\rangle$.
  - Singlet ($S=0$): $|0,0\rangle = \frac{1}{\sqrt{2}}(|\uparrow\downarrow\rangle - |\downarrow\uparrow\rangle)$.
- **Basis Compatibility Trap:** Under $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ spin-orbit coupling, $\hat{L}_z$ and $\hat{S}_z$ are **no longer conserved**; only $\hat{L}^2, \hat{S}^2, \hat{J}^2, \hat{J}_z$ commute with $\hat{H}$.

#### Solved GATE PYQs

**PYQ 2016 — Q.29 (MCQ)**

> **Question:** If $\vec{s}_1$ and $\vec{s}_2$ are the spin operators of the two electrons of a He atom, the value of $\vec{s}_1 \cdot \vec{s}_2$ for the ground state is

- **(A)** $-\frac{3}{2}\hbar^2$
- **(B)** $-\frac{3}{4}\hbar^2$
- **(C)** $0$
- **(D)** $\frac{1}{4}\hbar^2$

* **Formulae & Principles Used:**
  - $\vec{s}_1\cdot\vec{s}_2 = \frac{1}{2}\left(S^2 - s_1^2 - s_2^2\right) = \frac{\hbar^2}{2}\left[S(S+1) - s_1(s_1+1) - s_2(s_2+1)\right]$.
* **Detailed Step-by-Step Solution:**
  1. In the Helium ground state ($1s^2$, $^1S_0$), both electrons occupy the same $1s$ spatial orbital, so Pauli exclusion forces total spin $S = 0$ (singlet).
  2. With $s_1 = s_2 = 1/2$ and $S = 0$:

     $$
     \vec{s}_1\cdot\vec{s}_2 = \frac{\hbar^2}{2}\left[0 - \frac{3}{4} - \frac{3}{4}\right] = -\frac{3}{4}\hbar^2
     $$

* **Final Answer:** **(B) $-\frac{3}{4}\hbar^2$**
* **Exam Shortcut / Trap Check:** Memorize the two-spin-1/2 values: $\vec{s}_1\cdot\vec{s}_2 = -\frac{3}{4}\hbar^2$ (singlet $S=0$) and $+\frac{1}{4}\hbar^2$ (triplet $S=1$).

**PYQ 2021 — Q.45 (NAT)**

> **Question:** For a two-nucleon system in spin singlet state, the spin is represented through the Pauli matrices $\sigma_1, \sigma_2$ for particles 1 and 2, respectively. The value of $(\sigma_1 \cdot \sigma_2)$ (in integer) is _________.

* **Formulae & Principles Used:**
  - $\vec{s}_i = \frac{\hbar}{2}\vec{\sigma}_i \implies \vec{\sigma}_1\cdot\vec{\sigma}_2 = \frac{4}{\hbar^2}(\vec{s}_1\cdot\vec{s}_2)$.
* **Detailed Step-by-Step Solution:**
  1. For a spin singlet ($S = 0$), $\vec{s}_1\cdot\vec{s}_2 = -\frac{3}{4}\hbar^2$.
  2. Multiply by $4/\hbar^2$:

     $$
     \vec{\sigma}_1\cdot\vec{\sigma}_2 = \frac{4}{\hbar^2}\left(-\frac{3}{4}\hbar^2\right) = -3
     $$

* **Final Answer:** **-3**
* **Exam Shortcut / Trap Check:** In Pauli-matrix units ($\vec{\sigma} = 2\vec{S}/\hbar$), $\vec{\sigma}_1\cdot\vec{\sigma}_2$ is $-3$ for singlet ($S=0$) and $+1$ for triplet ($S=1$).

**PYQ 2023 — Q.52 (MCQ)**

> **Question:** Consider two non-identical spin 1/2 particles labelled 1 and 2 in the spin product state $\left|\frac{1}{2}, \frac{1}{2}; \frac{1}{2}, -\frac{1}{2}\right\rangle$. The Hamiltonian of the system is $H = \frac{4\lambda}{\hbar^2}\vec{S}_1 \cdot \vec{S}_2$, where $\vec{S}_1$ and $\vec{S}_2$ are the spin operators of particles 1 and 2, respectively, and $\lambda$ is a constant with appropriate dimensions. What is the expectation value of $H$ in the above state?

- **(A)** $-\lambda$
- **(B)** $-2\lambda$
- **(C)** $\lambda$
- **(D)** $2\lambda$

* **Formulae & Principles Used:**
  - Product state $|\uparrow\downarrow\rangle = \frac{1}{\sqrt{2}}\left(|S=1, M=0\rangle + |S=0, M=0\rangle\right)$, or $\langle \vec{S}_1\cdot\vec{S}_2 \rangle = \langle S_{1z}\rangle\langle S_{2z}\rangle$ (since $\langle S_{1x}\rangle = \langle S_{1y}\rangle = 0$).
* **Detailed Step-by-Step Solution:**
  1. In the product state $|\uparrow\downarrow\rangle = \left|\frac{1}{2},\frac{1}{2}\right\rangle_1 \otimes \left|\frac{1}{2},-\frac{1}{2}\right\rangle_2$, $\langle S_{1x}\rangle = \langle S_{1y}\rangle = 0$, so:

     $$
     \langle \vec{S}_1\cdot\vec{S}_2 \rangle = \langle S_{1z}\rangle\langle S_{2z}\rangle = \left(+\frac{\hbar}{2}\right)\left(-\frac{\hbar}{2}\right) = -\frac{\hbar^2}{4}
     $$

     (Equivalently, $\frac{1}{2}(+\lambda) + \frac{1}{2}(-3\lambda) = -\lambda$.)
  2. Multiply by $\frac{4\lambda}{\hbar^2}$:

     $$
     \langle H \rangle = \frac{4\lambda}{\hbar^2}\left(-\frac{\hbar^2}{4}\right) = -\lambda
     $$

* **Final Answer:** **(A) $-\lambda$**
* **Exam Shortcut / Trap Check:** $|\uparrow\downarrow\rangle$ is an equal $50:50$ mixture of triplet ($+\lambda$) and singlet ($-3\lambda$), averaging to $-\lambda$.

**PYQ 2024 — Q.37 (MCQ)**

> **Question:** The spin-orbit interaction in a hydrogen-like atom is given by the Hamiltonian $H' = -k\vec{L} \cdot \vec{S}$ where $k$ is a real constant. The splitting between levels $^2P_{3/2}$ and $^2P_{1/2}$ due to this interaction is

- **(A)** $\frac{1}{2}k\hbar^2$
- **(B)** $\frac{3}{2}k\hbar^2$
- **(C)** $\frac{3}{4}k\hbar^2$
- **(D)** $2k\hbar^2$

* **Formulae & Principles Used:**
  - $\vec{L}\cdot\vec{S} = \frac{\hbar^2}{2}\left[j(j+1) - l(l+1) - s(s+1)\right]$.
* **Detailed Step-by-Step Solution:**
  1. For $^2P$ states, $l = 1$ and $s = 1/2$, so $l(l+1) + s(s+1) = 2 + \frac{3}{4} = \frac{11}{4}$.
  2. Evaluate $E'_j = -\frac{k\hbar^2}{2}\left[j(j+1) - \frac{11}{4}\right]$:
     - $j = 3/2$: $j(j+1) = \frac{15}{4} \implies E'_{3/2} = -\frac{k\hbar^2}{2}\left(\frac{15}{4} - \frac{11}{4}\right) = -\frac{1}{2}k\hbar^2$.
     - $j = 1/2$: $j(j+1) = \frac{3}{4} \implies E'_{1/2} = -\frac{k\hbar^2}{2}\left(\frac{3}{4} - \frac{11}{4}\right) = +k\hbar^2$.
  3. Splitting magnitude: $|E'_{1/2} - E'_{3/2}| = \left|1 - \left(-\frac{1}{2}\right)\right|k\hbar^2 = \frac{3}{2}k\hbar^2$.
* **Final Answer:** **(B) $\frac{3}{2}k\hbar^2$**
* **Exam Shortcut / Trap Check:** By the Landé interval rule, $\Delta E(j, j-1) = A j$: here $|A| = k\hbar^2$ and larger $j = 3/2 \implies \frac{3}{2}k\hbar^2$ directly!

**PYQ 2025 — Q.46 (MCQ)**

> **Question:** A system of three non-identical spin $\frac{1}{2}$ particles has the Hamiltonian $H = \frac{A}{\hbar^2}(\vec{S}_1 + \vec{S}_2) \cdot \vec{S}_3$, where $\vec{S}_1, \vec{S}_2$ and $\vec{S}_3$ are the spin operators of particles labelled 1, 2 and 3 respectively and $A$ is a constant with appropriate dimensions. The set of possible energy eigenvalues of the system is

- **(A)** $0, \frac{A}{2}, -A$
- **(B)** $0, \frac{A}{2}, -\frac{A}{2}$
- **(C)** $0, \frac{3A}{2}, -\frac{A}{2}$
- **(D)** $0, -\frac{3A}{2}, \frac{A}{2}$

* **Formulae & Principles Used:**
  - Define $\vec{S}_{12} = \vec{S}_1 + \vec{S}_2$ and total spin $\vec{S} = \vec{S}_{12} + \vec{S}_3$, so $\vec{S}_{12}\cdot\vec{S}_3 = \frac{1}{2}\left(S^2 - S_{12}^2 - S_3^2\right)$.
* **Detailed Step-by-Step Solution:**
  1. Couple $s_1 = 1/2$ and $s_2 = 1/2$ to get $s_{12} \in \{0, 1\}$.
  2. Couple $s_{12}$ with $s_3 = 1/2$ to get total spin $S$:
     - **Case 1 ($s_{12} = 0$):** $S = 1/2 \implies E = \frac{A}{2}\left[\frac{3}{4} - 0 - \frac{3}{4}\right] = 0$.
     - **Case 2 ($s_{12} = 1, S = 3/2$):** $E = \frac{A}{2}\left[\frac{15}{4} - 2 - \frac{3}{4}\right] = \frac{A}{2}(1) = +\frac{A}{2}$.
     - **Case 3 ($s_{12} = 1, S = 1/2$):** $E = \frac{A}{2}\left[\frac{3}{4} - 2 - \frac{3}{4}\right] = \frac{A}{2}(-2) = -A$.
  3. Thus the distinct eigenvalues are $0, \frac{A}{2}, -A$.
* **Final Answer:** **(A) $0, \frac{A}{2}, -A$**
* **Exam Shortcut / Trap Check:** Check trace $= 0$: $0\times 2 + \frac{A}{2}\times 4 + (-A)\times 2 = 0 + 2A - 2A = 0$ (all $2^3 = 8$ states accounted for!).

**Logical Bridge:** Real atoms and molecules rarely have exact closed-form solutions once interactions or external fields are turned on—so how do we approximate energies and states systematically?

---

## Part 06 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Orbital Angular Momentum | $\hat{L}^2 \to l(l+1)\hbar^2$, $\hat{L}_z \to m_l\hbar$, $\hat{\Pi}Y_l^m = (-1)^l Y_l^m$ | $l \in \{0,1,2,\dots\}$; $\hat{L}_+\lvert l,l\rangle = 0$ | Thinking $x \propto Y_1^1-Y_1^{-1}$ is an $\hat{L}_z$ eigenstate |
| Spin-$1/2$ & Precession | $\hat{\mathbf{S}} = \frac{\hbar}{2}\boldsymbol{\sigma}$, $\hat{U}(t) = e^{-i\hat{H}t/\hbar}$ | Spinor period $4\pi$; probability period $2\pi$ | Dropping factor of $1/2$ in $\omega_L t/2$ |
| Addition & CG Coefficients | $\lvert j_1-j_2\rvert \le j \le j_1+j_2$, $\hat{\mathbf{J}}_1\cdot\hat{\mathbf{J}}_2 = \frac{1}{2}(\hat{J}^2-\hat{J}_1^2-\hat{J}_2^2)$ | $m = m_1 + m_2$; $\sum(2j+1) = (2j_1+1)(2j_2+1)$ | Mixing coupled ($\hat{J}^2$) with uncoupled ($\hat{J}_{1z}$) CSCOs |

> **Next Question (Leads to Part 07):** When a Hamiltonian cannot be solved exactly—such as Helium or an atom in an external field—how do the variational method and perturbation theory give accurate energy estimates?

---

## Part 07: Approximation Methods
**Syllabus Keywords Covered:** Variational method / Rayleigh–Ritz (trial wavefunctions $|\psi(\alpha)\rangle$, variational bound $\langle\hat{H}\rangle \ge E_0$, optimizing parameters to estimate ground-state energies and excited states via orthogonality to lower states); Time-independent perturbation theory / TIPT (non-degenerate TIPT: first-order energy correction $E_n^{(1)} = \langle n^{(0)}|\hat{H}'|n^{(0)}\rangle$, second-order energy correction $E_n^{(2)} = \sum_{k\ne n}\frac{|\langle k^{(0)}|\hat{H}'|n^{(0)}\rangle|^2}{E_n^{(0)} - E_k^{(0)}}$, first-order state correction; degenerate TIPT: diagonalizing the perturbation matrix within the degenerate subspace to lift degeneracy and find "good" zeroth-order states).

> **Opening Question (From Previous Part):** When a Hamiltonian cannot be solved exactly—such as Helium or an atom in an external field—how do the variational method and perturbation theory give accurate energy estimates?

---

### 07.1 Variational Method (Rayleigh–Ritz)

**Guiding Question:** How can we guarantee an upper bound to an unknown ground-state energy just by guessing a parameterized trial wavefunction?

**Plain-Language Idea:**
Every trial wavefunction can be expanded in the true (unknown) energy eigenstates of the Hamiltonian. Since the ground state has the lowest possible energy $E_0$, any mixture containing excited states must have an average energy greater than or equal to $E_0$. By tuning free parameters in our trial guess to minimize $\langle \hat{H} \rangle$, we push our estimate as close to $E_0$ as possible from above—and we can even target the first excited state by forcing our trial function to be orthogonal to the ground state.

**Core Math, Conditions & Limits:**
- **Variational Theorem (Upper Bound):** For any normalizable trial ket $|\psi(\alpha)\rangle$ (not necessarily normalized), expanding $|\psi(\alpha)\rangle = \sum_n c_n |n\rangle$ in exact eigenstates ($\hat{H}|n\rangle = E_n|n\rangle$, $E_0 \le E_1 \le \dots$) gives:

  $$
  E[\psi(\alpha)] \equiv \frac{\langle \psi(\alpha) | \hat{H} | \psi(\alpha) \rangle}{\langle \psi(\alpha) | \psi(\alpha) \rangle} = \frac{\sum_n |c_n|^2 E_n}{\sum_n |c_n|^2} \ge E_0
  $$

- **Optimization Procedure:**
  1. Choose a physically sensible trial wavefunction $|\psi(\alpha_1, \alpha_2, \dots)\rangle$ obeying the system's boundary conditions, symmetry, and node count.
  2. Compute $E(\alpha_1, \dots) = \frac{\langle \psi | \hat{H} | \psi \rangle}{\langle \psi | \psi \rangle}$.
  3. Minimize with respect to each parameter: $\frac{\partial E}{\partial \alpha_i} = 0$, and evaluate $E_{\min} \ge E_0$.
- **Excited States via Orthogonality:** If a trial state $|\psi_1(\beta)\rangle$ is strictly orthogonal to the exact ground state ($\langle 0 | \psi_1(\beta) \rangle = 0$), then $c_0 = 0$ and $E[\psi_1(\beta)] \ge E_1$. For symmetric 1D potentials, any **odd** trial function is automatically orthogonal to the **even** ground state, giving an upper bound to $E_1$ directly!
- **Validity & Limits:** Adding more variational parameters (e.g., $\phi_2(r_1,r_2) = e^{-Z'(r_1+r_2)}(1 + g r_1 r_2)$ vs. $\phi_1 = e^{-Z'(r_1+r_2)}$) strictly enlarges the search space and guarantees $E_2 \le E_1$. Note that if the trial function has an error of order $\epsilon$, the energy error is only $\mathcal{O}(\epsilon^2)$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

alpha = np.linspace(0.3, 2.2, 400)
# Representative convex variational curves (e.g., Helium 1-param vs 2-param in atomic units)
E0 = -2.9037
E_1param = 0.5 * alpha**2 - (27.0 / 16.0 - 1.0) * alpha - 2.6
# Shift cleanly so min(E_1param) = -2.8477 at alpha = 1.6875
E1_curve = (alpha - 1.6875)**2 - 2.8477
E2_curve = 0.9 * (alpha - 1.85)**2 - 2.8911

fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.plot(alpha, E1_curve, color='#555555', linestyle='--', lw=1.6, label=r'1-parameter trial $E_1(\alpha)$')
ax.plot(alpha, E2_curve, color='black', linestyle='-', lw=1.7, label=r'2-parameter trial $E_2(\alpha, g_{\mathrm{opt}})$')
ax.axhline(E0, color='black', linestyle=':', lw=1.4, label=r'Exact ground state $E_0$')

ax.plot(1.6875, -2.8477, 'ks', ms=5.5, mfc='white', mew=1.4)
ax.plot(1.85, -2.8911, 'ko', ms=5.5)
ax.annotate(r'Min $E_1 > E_2$', xy=(1.6875, -2.8477), xytext=(-68, 22),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='#555555', lw=0.8))
ax.annotate(r'$E_0 < E_2 < E_1$', xy=(1.85, -2.8911), xytext=(12, 16),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(0.8, 2.3)
ax.set_ylim(-2.96, -2.35)
ax.set_xlabel(r'Variational Parameter $\alpha$')
ax.set_ylabel(r'Expectation Energy $E(\alpha)$')
ax.set_title(r'Rayleigh–Ritz Variational Upper Bound: $E(\alpha) \geq E_0$')
ax.legend(loc='upper left', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

*Rayleigh–Ritz variational energy curves $E(\alpha)$ lying strictly above the exact ground-state energy $E_0$, with a two-parameter trial function tightening the upper bound.*

**GATE Exam Focus & Traps:**
- **Normalization Trap:** Never forget the denominator $\langle \psi | \psi \rangle$ if your trial function is unnormalized.
- **Kinetic Energy Shortcut:** For real $\psi(x)$ vanishing at $\pm\infty$, $\langle \psi | -\frac{\hbar^2}{2m}\frac{d^2}{dx^2} | \psi \rangle = +\frac{\hbar^2}{2m}\int |\psi'(x)|^2\,dx$ (integration by parts avoids second-derivative cusps in piecewise trial functions).

#### Solved GATE PYQs

**PYQ 2024 — Q.28 (MCQ)**

> **Question:** Following trial wavefunctions $\phi_1 = e^{-Z'(r_1 + r_2)}$ and $\phi_2 = e^{-Z'(r_1 + r_2)}(1 + g|\vec{r}_1 - \vec{r}_2|)$ are used to get a variational estimate of the ground state energy of the helium atom. $Z'$ and $g$ are the variational parameters, $\vec{r}_1$ and $\vec{r}_2$ are the position vectors of the electrons. Let $E_0$ be the exact ground state energy of the helium atom. $E_1$ and $E_2$ are the variational estimates of the ground state energy of the helium atom corresponding to $\phi_1$ and $\phi_2$, respectively. Which one of the following options is true?

- **(A)** $E_1 \le E_0, E_2 \le E_0, E_1 \ge E_2$
- **(B)** $E_1 \ge E_0, E_2 \le E_0, E_1 \ge E_2$
- **(C)** $E_1 \le E_0, E_2 \ge E_0, E_1 \le E_2$
- **(D)** $E_1 \ge E_0, E_2 \ge E_0, E_1 \ge E_2$

* **Formulae & Principles Used:**
  - Rayleigh–Ritz variational principle: for any trial wavefunction $\phi$, $E[\phi] \ge E_0$ (upper bound to the true ground-state energy $E_0$).
* **Detailed Step-by-Step Solution:**
  1. Both $\phi_1$ and $\phi_2$ are valid symmetric spatial trial functions (paired with the antisymmetric spin singlet for He $1s^2$), so the variational theorem guarantees $E_1 \ge E_0$ and $E_2 \ge E_0$.
  2. Furthermore, $\phi_1$ is a special case of $\phi_2$ obtained by setting $g = 0$. Minimizing over the larger two-parameter family $(Z', g)$ cannot yield a higher minimum than minimizing over $Z'$ alone, so $E_2 \le E_1$ (i.e., $E_1 \ge E_2$).
* **Final Answer:** **(D) $E_1 \ge E_0, E_2 \ge E_0, E_1 \ge E_2$**
* **Exam Shortcut / Trap Check:** Variational ground-state estimates are **always** upper bounds ($\ge E_0$), and adding more variational parameters ($g$) can only lower (improve) the estimate toward $E_0$.

**Logical Bridge:** Variational methods work even without a solvable baseline, but when $\hat{H} = \hat{H}_0 + \lambda\hat{H}'$ is *close* to an exactly solved $\hat{H}_0$, how does perturbation theory compute systematic corrections?

---

### 07.2 Non-Degenerate Time-Independent Perturbation Theory (TIPT)

**Guiding Question:** When we add a small perturbation $\hat{H}'$ to a system with non-degenerate energy levels, how do the energies and eigenstates shift order by order?

**Plain-Language Idea:**
If a Hamiltonian is an exactly solvable $\hat{H}_0$ plus a tiny nudge $\lambda\hat{H}'$, we expand both the new energy and the new state as power series in $\lambda$. At first order, the energy shift is simply the average of the nudge in the unperturbed state. At second order, the perturbation mixes in other eigenstates, causing levels to repel each other—pushed apart inversely by their energy gap.

**Core Math, Conditions & Limits:**
- **Power-Series Setup:** $\hat{H} = \hat{H}_0 + \lambda\hat{H}'$, with $\hat{H}_0 |n^{(0)}\rangle = E_n^{(0)} |n^{(0)}\rangle$ (non-degenerate). Expand:

  $$
  E_n = E_n^{(0)} + \lambda E_n^{(1)} + \lambda^2 E_n^{(2)} + \dots, \qquad |n\rangle = |n^{(0)}\rangle + \lambda |n^{(1)}\rangle + \dots
  $$

- **First-Order & Second-Order Energy Corrections (setting $\lambda = 1$):**

  $$
  E_n^{(1)} = \langle n^{(0)} | \hat{H}' | n^{(0)} \rangle = H'_{nn}
  $$

  $$
  E_n^{(2)} = \sum_{k \neq n} \frac{\left|\langle k^{(0)} | \hat{H}' | n^{(0)} \rangle\right|^2}{E_n^{(0)} - E_k^{(0)}}
  $$

- **First-Order State Correction:**

  $$
  |n^{(1)}\rangle = \sum_{k \neq n} \frac{\langle k^{(0)} | \hat{H}' | n^{(0)} \rangle}{E_n^{(0)} - E_k^{(0)}} |k^{(0)}\rangle
  $$

- **Validity & Limits:** Requires $|\langle k^{(0)} | \hat{H}' | n^{(0)} \rangle| \ll |E_n^{(0)} - E_k^{(0)}|$ for all $k \neq n$. Notice that for the ground state ($E_0^{(0)} < E_k^{(0)}$), every term in $E_0^{(2)}$ has a negative denominator, so **$E_0^{(2)} \le 0$ always** (the ground-state energy always bends downward at second order).

**GATE Exam Focus & Traps:**
- **Parity Zero-Shift Trap:** If $\hat{H}_0$ is symmetric and $\hat{H}'$ is odd (e.g., $\gamma x$ or $\alpha x^3$ in a 1D harmonic oscillator or centered box), $E_n^{(1)} = 0$ identically; the leading shift is second order!
- **Sign of Denominator Trap:** The denominator is $E_n^{(0)} - E_k^{(0)}$ (initial minus intermediate), **not** $E_k^{(0)} - E_n^{(0)}$.

#### Solved GATE PYQs

**PYQ 2013 — Q.51 (MCQ)**

> **Question:** Adding the small perturbation $H' = \varepsilon \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & -1 \\ 1 & -1 & 1 \end{bmatrix}$ to $H_0 = \begin{bmatrix} 5 & 2 & 0 \\ 2 & 5 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ (common data with Q.50), a pair of eigenvalues of the perturbed Hamiltonian, using first order perturbation theory, is

- **(A)** $3 + 2\varepsilon, 7 + 2\varepsilon$
- **(B)** $3 + 2\varepsilon, 2 + \varepsilon$
- **(C)** $3, 7 + 2\varepsilon$
- **(D)** $3, 2 + 2\varepsilon$

* **Formulae & Principles Used:**
  - Non-degenerate first-order energy correction: $E_n^{(1)} = \langle \psi_n^{(0)} | H' | \psi_n^{(0)} \rangle$.
* **Detailed Step-by-Step Solution:**
  1. From Q.50, the three non-degenerate unperturbed eigenstates of $H_0$ are:
     - $E_0^{(0)} = 2$: $|v_0\rangle = (0, 0, 1)^T$
     - $E_1^{(0)} = 3$: $|v_1\rangle = \frac{1}{\sqrt{2}}(1, -1, 0)^T$
     - $E_2^{(0)} = 7$: $|v_2\rangle = \frac{1}{\sqrt{2}}(1, 1, 0)^T$
  2. Compute the first-order shifts $\langle v_n | H' | v_n \rangle$:
     - $E_0^{(1)} = \varepsilon (1) = \varepsilon \implies E_0 = 2 + \varepsilon$.
     - $E_1^{(1)} = \frac{\varepsilon}{2}\begin{pmatrix}1 & -1 & 0\end{pmatrix}\begin{pmatrix}1 & 1 & 1 \\ 1 & 1 & -1 \\ 1 & -1 & 1\end{pmatrix}\begin{pmatrix}1 \\ -1 \\ 0\end{pmatrix} = \frac{\varepsilon}{2}(0) = 0 \implies E_1 = 3$.
     - $E_2^{(1)} = \frac{\varepsilon}{2}\begin{pmatrix}1 & 1 & 0\end{pmatrix}\begin{pmatrix}1 & 1 & 1 \\ 1 & 1 & -1 \\ 1 & -1 & 1\end{pmatrix}\begin{pmatrix}1 \\ 1 \\ 0\end{pmatrix} = \frac{\varepsilon}{2}(4) = 2\varepsilon \implies E_2 = 7 + 2\varepsilon$.
  3. Among the options, $(3,\; 7 + 2\varepsilon)$ matches **(C)**.
* **Final Answer:** **(C) $3, 7 + 2\varepsilon$**
* **Exam Shortcut / Trap Check:** Check trace invariance: $\text{Tr}(H') = 3\varepsilon = \varepsilon + 0 + 2\varepsilon$, confirming all three first-order shifts instantly!

**PYQ 2014 — Q.48 (MCQ)**

> **Question:** A particle is confined to a one dimensional potential box with potential $V(x) = 0$ for $0 < x < a$, and $\infty$ otherwise. If the particle is subjected to a perturbation, within the box, $W = \beta x$, where $\beta$ is a small constant, the first order correction to the ground state energy is

- **(A)** $0$
- **(B)** $\beta a/4$
- **(C)** $\beta a/2$
- **(D)** $\beta a$

* **Formulae & Principles Used:**
  - $E_1^{(1)} = \langle \psi_1 | W | \psi_1 \rangle = \int_0^a |\psi_1(x)|^2 (\beta x)\,dx = \beta\langle x \rangle$.
* **Detailed Step-by-Step Solution:**
  1. By symmetry of the ground-state probability density $|\psi_1(x)|^2 = \frac{2}{a}\sin^2\left(\frac{\pi x}{a}\right)$ about the box midpoint $x = a/2$, the expectation value of $x$ is $\langle x \rangle = \frac{a}{2}$ (directly: $\frac{2}{a}\int_0^a x\sin^2\frac{\pi x}{a}\,dx = \frac{a}{2}$).
  2. Therefore:

     $$
     E_1^{(1)} = \beta\langle x \rangle = \frac{\beta a}{2}
     $$

* **Final Answer:** **(C) $\beta a/2$**
* **Exam Shortcut / Trap Check:** For any symmetric box $[0, a]$, $\langle x \rangle = a/2$ for *every* eigenstate $n$, so $E_n^{(1)} = \beta a/2$ without integrating!

**PYQ 2015 — Q.33 (MCQ)**

> **Question:** A particle is confined in a box of length $L$ as shown below.

```python show=false trusted=true
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot([0, 0, 0.5, 0.5, 1, 1], [1.4, 0.5, 0.5, 0.0, 0.0, 1.4], color='black', linewidth=1.8)
ax.axhline(0, color='black', linewidth=0.8, linestyle=':')
ax.annotate(r'$V_0$', xy=(0, 0.5), xytext=(-22, -4), textcoords='offset points', fontsize=11)
ax.annotate(r'$L/2$', xy=(0.5, 0), xytext=(-10, -14), textcoords='offset points', fontsize=11)
ax.annotate(r'$x=0$', xy=(0, 0), xytext=(-10, -14), textcoords='offset points', fontsize=10)
ax.annotate(r'$x=L$', xy=(1, 0), xytext=(-10, -14), textcoords='offset points', fontsize=10)
ax.set_xlim(-0.15, 1.15)
ax.set_ylim(-0.2, 1.5)
ax.axis('off')
plt.tight_layout()
```

*Perturbed infinite square well potential profile of width $L$ given in the question.*

> If the potential $V_0$ is treated as a perturbation, including the first order correction, the ground state energy is

- **(A)** $E = \frac{\hbar^2\pi^2}{2mL^2} + V_0$
- **(B)** $E = \frac{\hbar^2\pi^2}{2mL^2} - \frac{V_0}{2}$
- **(C)** $E = \frac{\hbar^2\pi^2}{2mL^2} + \frac{V_0}{4}$
- **(D)** $E = \frac{\hbar^2\pi^2}{2mL^2} + \frac{V_0}{2}$

* **Formulae & Principles Used:**
  - First-order TIPT: $E_1^{(1)} = \int_0^{L/2} V_0 |\psi_1(x)|^2\,dx$ with $\psi_1(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{\pi x}{L}\right)$.
* **Detailed Step-by-Step Solution:**
  1. From the figure, $W(x) = V_0$ on $[0, L/2]$ and $0$ on $[L/2, L]$.
  2. Since $|\psi_1(x)|^2$ is symmetric around $x = L/2$ and normalized to $1$ on $[0, L]$, its integral over the left half $[0, L/2]$ is exactly $\frac{1}{2}$:

     $$
     E_1^{(1)} = V_0 \int_0^{L/2} \frac{2}{L}\sin^2\left(\frac{\pi x}{L}\right)dx = \frac{V_0}{2}
     $$

  3. Total ground-state energy to first order: $E = \frac{\hbar^2\pi^2}{2mL^2} + \frac{V_0}{2}$.
* **Final Answer:** **(D) $E = \frac{\hbar^2\pi^2}{2mL^2} + \frac{V_0}{2}$**
* **Exam Shortcut / Trap Check:** Any symmetric half-box step $V_0$ on $[0, L/2]$ shifts *every* eigenstate $n$ by $\frac{V_0}{2}$ at first order because $\int_0^{L/2}|\psi_n|^2 dx = \frac{1}{2}$.

**PYQ 2016 — Q.24 (NAT)**

> **Question:** A hydrogen atom is in its ground state. In the presence of a uniform electric field $\vec{E} = E_0\hat{z}$, the leading order change in its energy is proportional to $(E_0)^n$. The value of the exponent $n$ is ___________

* **Formulae & Principles Used:**
  - Stark perturbation $H' = e E_0 z$; parity selection rule $\langle 100 | z | 100 \rangle = 0$; second-order TIPT $\Delta E^{(2)} = \sum_{k\neq 1s}\frac{|\langle k | H' | 1s\rangle|^2}{E_{1s} - E_k}$.
* **Detailed Step-by-Step Solution:**
  1. The ground state $|100\rangle$ is non-degenerate and has definite even parity, while $z$ has odd parity, so the first-order shift vanishes: $\Delta E^{(1)} = e E_0 \langle 100 | z | 100 \rangle = 0$.
  2. Thus the leading-order shift comes from second-order perturbation theory (quadratic Stark effect):

     $$
     \Delta E^{(2)} = -\frac{1}{2}\alpha_p E_0^2 \propto E_0^2
     $$

     giving $n = 2$.
* **Final Answer:** **2**
* **Exam Shortcut / Trap Check:** Ground-state hydrogen ($1s$) is non-degenerate, so its Stark shift is always **quadratic** ($n = 2$), unlike $n = 2$ which has linear Stark splitting ($n = 1$).

**PYQ 2017 — Q.25 (MCQ)**

> **Question:** A one dimensional simple harmonic oscillator with Hamiltonian $H_0 = \frac{p^2}{2m} + \frac{1}{2}kx^2$ is subjected to a small perturbation, $H_1 = \alpha x^3 + \beta x^4 + \gamma x$. The first order correction to the ground state energy is dependent on

- **(A)** only $\beta$
- **(B)** $\alpha$ and $\gamma$
- **(C)** $\alpha$ and $\beta$
- **(D)** only $\gamma$

* **Formulae & Principles Used:**
  - First-order shift $E_0^{(1)} = \langle 0 | H_1 | 0 \rangle$ and parity of $|0\rangle$ (even function of $x$).
* **Detailed Step-by-Step Solution:**
  1. Since $|\psi_0(x)|^2$ is an **even** function of $x$, the expectation values of all **odd** powers of $x$ vanish identically:

     $$
     \langle 0 | x | 0 \rangle = 0, \qquad \langle 0 | x^3 | 0 \rangle = 0
     $$

  2. Only the even-power term $\beta x^4$ survives: $E_0^{(1)} = \beta\langle 0 | x^4 | 0 \rangle = \frac{3\beta}{4}\left(\frac{\hbar}{m\omega}\right)^2$.
* **Final Answer:** **(A) only $\beta$**
* **Exam Shortcut / Trap Check:** Parity kills all odd-$x$ perturbations at first order ($\alpha x^3$ and $\gamma x$ only contribute at second order!).

**PYQ 2018 — Q.35 (NAT)**

> **Question:** The ground state energy of a particle of mass $m$ in an infinite potential well is $E_0$. It changes to $E_0(1 + \alpha \times 10^{-3})$, when there is a small potential bump of height $V_0 = \frac{\pi^2\hbar^2}{50mL^2}$ and width $a = L/100$, as shown in the figure. The value of $\alpha$ is ________ (up to two decimal places).

```python show=false trusted=true
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot([0, 0, 0.45, 0.45, 0.55, 0.55, 1, 1], [1.2, 0, 0, 0.35, 0.35, 0, 0, 1.2], color='black', linewidth=1.8)
ax.plot([0, 0], [1.2, 1.4], color='black', linewidth=1.5, linestyle=':')
ax.plot([1, 1], [1.2, 1.4], color='black', linewidth=1.5, linestyle=':')
ax.annotate('', xy=(0.45, 0.48), xytext=(0.30, 0.48), arrowprops=dict(arrowstyle='->', color='black', lw=1.0))
ax.annotate('', xy=(0.55, 0.48), xytext=(0.70, 0.48), arrowprops=dict(arrowstyle='->', color='black', lw=1.0))
ax.annotate(r'$a$', xy=(0.5, 0.48), xytext=(0, 5), textcoords='offset points', ha='center', fontsize=10)
ax.annotate(r'$V_0$', xy=(0.55, 0.18), xytext=(12, -4), textcoords='offset points', fontsize=10)
ax.annotate(r'$V(x)$', xy=(0, 1.3), xytext=(-32, 0), textcoords='offset points', fontsize=11)
ax.annotate(r'$x$', xy=(1.05, 0), xytext=(6, -4), textcoords='offset points', fontsize=11)
ax.set_xlim(-0.2, 1.2)
ax.set_ylim(-0.15, 1.55)
ax.axis('off')
plt.tight_layout()
```

*Infinite potential well with a rectangular step perturbation $V_0$ over $[0, L/2]$ given in the question.*

* **Formulae & Principles Used:**
  - $E_0 = \frac{\pi^2\hbar^2}{2mL^2}$, $\psi_1(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{\pi x}{L}\right)$, and narrow-bump first-order shift $\Delta E^{(1)} \approx V_0 |\psi_1(x_{\text{center}})|^2 a$.
* **Detailed Step-by-Step Solution:**
  1. Notice $V_0 = \frac{\pi^2\hbar^2}{50mL^2} = \frac{1}{25}\left(\frac{\pi^2\hbar^2}{2mL^2}\right) = \frac{E_0}{25}$.
  2. From the figure, the narrow bump of width $a = L/100$ sits at the center of the well ($x = L/2$), where $|\psi_1(L/2)|^2 = \frac{2}{L}\sin^2\left(\frac{\pi}{2}\right) = \frac{2}{L}$.
  3. Compute the first-order shift:

     $$
     \Delta E^{(1)} \approx V_0 \left(\frac{2}{L}\right) a = \left(\frac{E_0}{25}\right)\left(\frac{2}{L}\right)\left(\frac{L}{100}\right) = E_0\left(\frac{2}{2500}\right) = E_0\left(0.8 \times 10^{-3}\right)
     $$

  4. Comparing with $E_0(1 + \alpha \times 10^{-3})$ gives $\alpha = 0.80$.
* **Final Answer:** **0.80**
* **Exam Shortcut / Trap Check:** Don't forget the factor of $2$ in $|\psi_1(L/2)|^2 = \frac{2}{L}$—missing it gives $0.40$ instead of $0.80$!

**PYQ 2021 — Q.43 (MCQ)**

> **Question:** Consider a particle in a one-dimensional infinite potential well with its walls at $x = 0$ and $x = L$. The system is perturbed as shown in the figure (a linear ramp potential inside the well rising from $V(0) = 0$ at $x = 0$ to $V(L) = V_0$ at $x = L$):

```python show=false trusted=true
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6.0, 3.8))
ax.plot([0.0, 0.0, 1.0, 1.0], [1.3, 0.0, 0.55, 1.3], color='black', lw=1.8)
ax.plot([0.0, 1.0], [0.0, 0.0], color='#666666', lw=1.0, ls='--')
ax.plot([0.0, 1.0], [0.55, 0.55], color='#888888', lw=0.9, ls=':')
ax.annotate(r'$V_0$', xy=(1.0, 0.55), xytext=(8, -4), textcoords='offset points', fontsize=10.5)
ax.annotate(r'$V(0)=0$', xy=(0.0, 0.0), xytext=(-8, 2), textcoords='offset points', ha='right', fontsize=9.5)
ax.annotate(r'$x=0$', xy=(0.0, 0.0), xytext=(0, -15), textcoords='offset points', ha='center', fontsize=10)
ax.annotate(r'$x=L$', xy=(1.0, 0.0), xytext=(0, -15), textcoords='offset points', ha='center', fontsize=10)
ax.annotate(r"$V^{\prime}(x)=\frac{V_0}{L}x$", xy=(0.55, 0.3025), xytext=(-58, 22),
            textcoords='offset points', fontsize=10,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.set_xlim(-0.26, 1.20)
ax.set_ylim(-0.20, 1.42)
ax.axis('off')
plt.tight_layout()
```

*1D infinite potential well from $-a$ to $+a$ with a central perturbation over $[-a/2, a/2]$ given in the question.*

> The first order correction to the energy eigenvalue is

- **(A)** $\frac{V_0}{4}$
- **(B)** $\frac{V_0}{2}$
- **(C)** $\frac{V_0}{5}$
- **(D)** $\frac{V_0}{3}$

* **Formulae & Principles Used:**
  - Unperturbed normalized eigenstates of a 1D infinite well $[0, L]$: $\psi_n(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{n\pi x}{L}\right)$ ($n = 1, 2, 3, \dots$).
  - First-order non-degenerate TIPT correction: $E_n^{(1)} = \langle \psi_n | \hat{H}' | \psi_n \rangle = \int_0^L \psi_n^*(x) V'(x) \psi_n(x)\,dx$.
* **Detailed Step-by-Step Solution:**
  1. From the linear ramp profile rising from $0$ at $x = 0$ to $V_0$ at $x = L$, the perturbation potential is:

     $$
     V'(x) = \frac{V_0}{L} x, \qquad 0 < x < L
     $$

  2. Compute the first-order energy shift for any $n$-th eigenstate:

     $$
     E_n^{(1)} = \frac{2 V_0}{L^2} \int_0^L x \sin^2\left(\frac{n\pi x}{L}\right) dx = \frac{V_0}{L^2} \int_0^L x\left[1 - \cos\left(\frac{2n\pi x}{L}\right)\right] dx
     $$

  3. Evaluate the two integrals: $\int_0^L x\,dx = \frac{L^2}{2}$, and by integration by parts (or antisymmetry of $(x - L/2)\cos(2n\pi x/L)$ about $x = L/2$):

     $$
     \int_0^L x\cos\left(\frac{2n\pi x}{L}\right) dx = \left[\frac{L x}{2n\pi}\sin\left(\frac{2n\pi x}{L}\right)\right]_0^L - \frac{L}{2n\pi}\int_0^L \sin\left(\frac{2n\pi x}{L}\right) dx = 0
     $$

  4. Therefore, independent of $n$:

     $$
     E_n^{(1)} = \frac{V_0}{L^2}\left(\frac{L^2}{2} - 0\right) = \frac{V_0}{2}
     $$

* **Final Answer:** **(B) $\frac{V_0}{2}$**
* **Exam Shortcut / Trap Check:** Because $|\psi_n(x)|^2$ is symmetric about the well midpoint $x = L/2$, $\langle x \rangle = L/2$ for every state $n$, so $E_n^{(1)} = \frac{V_0}{L}\langle x \rangle = \frac{V_0}{2}$ immediately without integrating!

**PYQ 2022 — Q.39 (MCQ)**

> **Question:** Consider a particle in three different boxes of width $L$. The potential inside the boxes vary as shown in figures (i), (ii) and (iii) with $V_0 \ll \frac{\hbar^2\pi^2}{2mL^2}$.

```python show=false trusted=true
import matplotlib.pyplot as plt

fig, axes = plt.subplots(1, 3, figsize=(7.5, 3.2), sharey=True)
axes[0].plot([0, 0, 1/3, 1/3, 1, 1], [1.3, 0.4, 0.4, 0.0, 0.0, 1.3], color='black', lw=1.6)
axes[0].set_title(r'$\mathrm{(i)}$', fontsize=11)
axes[0].annotate(r'$L/3$', xy=(1/6, 0.4), xytext=(0, 10), textcoords='offset points', ha='center', fontsize=9)

axes[1].plot([0, 0, 1/3, 1/3, 2/3, 2/3, 1, 1], [1.3, 0.0, 0.0, 0.4, 0.4, 0.0, 0.0, 1.3], color='black', lw=1.6)
axes[1].set_title(r'$\mathrm{(ii)}$', fontsize=11)
axes[1].annotate(r'$L/3$', xy=(1/6, 0.4), xytext=(0, 10), textcoords='offset points', ha='center', fontsize=9)
axes[1].annotate(r'$L/3$', xy=(0.5, 0.4), xytext=(0, 10), textcoords='offset points', ha='center', fontsize=9)

axes[2].plot([0, 0, 1/6, 1/6, 5/6, 5/6, 1, 1], [1.3, 0.4, 0.4, 0.0, 0.0, 0.4, 0.4, 1.3], color='black', lw=1.6)
axes[2].set_title(r'$\mathrm{(iii)}$', fontsize=11)
axes[2].annotate(r'$L/6$', xy=(1/12, 0.4), xytext=(0, 10), textcoords='offset points', ha='center', fontsize=9)
axes[2].annotate(r'$2L/3$', xy=(0.5, 0.0), xytext=(0, 8), textcoords='offset points', ha='center', fontsize=9)

axes[0].set_yticks([0.0, 0.4])
axes[0].set_yticklabels([r'$0$', r'$V_0$'])
for ax in axes:
    ax.axhline(0.4, color='#777777', linestyle='--', linewidth=0.8)
    ax.set_xticks([])
    ax.set_xlim(-0.08, 1.08)
    ax.set_ylim(-0.1, 1.4)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

plt.tight_layout()
```

*Three 1D box potential profiles (i), (ii), and (iii) of width $L$ given in the question.*

> The corresponding ground-state energies of the particle are $E_1, E_2$ and $E_3$, respectively. Then

- **(A)** $E_2 > E_1 > E_3$
- **(B)** $E_3 > E_1 > E_2$
- **(C)** $E_2 > E_3 > E_1$
- **(D)** $E_3 > E_2 > E_1$

* **Formulae & Principles Used:**
  - First-order TIPT: $\Delta E^{(1)} = V_0 \int_{\text{bump}} |\psi_1(x)|^2\,dx$ with $\psi_1(x) = \sqrt{\frac{2}{L}}\sin\left(\frac{\pi x}{L}\right)$.
* **Detailed Step-by-Step Solution:**
  1. All three boxes have the same total bump width $L/3$ and height $V_0 \ll E_1^{(0)}$, so $\Delta E^{(1)}$ is proportional to the probability of the ground state $|\psi_1(x)|^2 = \frac{2}{L}\sin^2\left(\frac{\pi x}{L}\right)$ inside each bump region.
  2. Since $|\psi_1(x)|^2$ peaks sharply at the center $x = L/2$ and vanishes near the walls $x = 0, L$:
     - **(ii)** places the entire $L/3$ bump in the central peak $[L/3, 2L/3]$ ($\approx 0.609 V_0$) $\implies$ **largest** shift ($E_2$).
     - **(i)** places the $L/3$ bump on $[0, L/3]$ ($\approx 0.195 V_0$) $\implies$ **middle** shift ($E_1$).
     - **(iii)** splits the $L/3$ bump into $[0, L/6]$ and $[5L/6, L]$ right next to the walls ($\approx 0.058 V_0$) $\implies$ **smallest** shift ($E_3$).
  3. Ordering: $E_2 > E_1 > E_3$.
* **Final Answer:** **(A) $E_2 > E_1 > E_3$**
* **Exam Shortcut / Trap Check:** Because $|\psi_1|^2$ is concentrated in the middle of the box, a bump in the center raises $E_0$ the most, and bumps near the walls raise it the least—zero integration needed!

**PYQ 2025 — Q.44 (MCQ)**

> **Question:** A two-level quantum system has energy eigenvalues $E_1$ and $E_2$. A perturbing potential $H' = \lambda\Delta\sigma_x$ is introduced, where $\Delta$ is a constant having dimensions of energy, $\lambda$ is a small dimensionless parameter, and $\sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. The magnitudes of the first and the second order corrections to $E_1$ due to $H'$, respectively, are

- **(A)** $0$ and $\frac{\lambda^2\Delta^2}{|E_1-E_2|}$
- **(B)** $\frac{|\lambda\Delta|}{2}$ and $\frac{\lambda^2\Delta^2}{|E_1-E_2|}$
- **(C)** $|\lambda\Delta|$ and $\frac{\lambda^2\Delta^2}{|E_1-E_2|}$
- **(D)** $0$ and $\frac{1}{2}\frac{\lambda^2\Delta^2}{|E_1-E_2|}$

* **Formulae & Principles Used:**
  - Non-degenerate TIPT: $\Delta E_1^{(1)} = H'_{11}$ and $\Delta E_1^{(2)} = \frac{|H'_{12}|^2}{E_1 - E_2}$.
* **Detailed Step-by-Step Solution:**
  1. In the unperturbed eigenbasis $\{|1\rangle, |2\rangle\}$, $H' = \begin{pmatrix} 0 & \lambda\Delta \\ \lambda\Delta & 0 \end{pmatrix}$.
  2. First-order correction: $\Delta E_1^{(1)} = H'_{11} = 0$.
  3. Second-order correction magnitude:

     $$
     |\Delta E_1^{(2)}| = \frac{|H'_{12}|^2}{|E_1 - E_2|} = \frac{\lambda^2\Delta^2}{|E_1 - E_2|}
     $$

* **Final Answer:** **(A) $0$ and $\frac{\lambda^2\Delta^2}{|E_1-E_2|}$**
* **Exam Shortcut / Trap Check:** Off-diagonal perturbations ($\sigma_x$) always have zero first-order shift and purely second-order level repulsion $\frac{|H'_{12}|^2}{|E_1-E_2|}$.

**Logical Bridge:** What breaks down in $E_n^{(2)}$ if two unperturbed states share the exact same energy ($E_n^{(0)} = E_k^{(0)}$), causing division by zero—and how does degenerate perturbation theory fix it?

---

### 07.3 Degenerate Time-Independent Perturbation Theory (TIPT)

**Guiding Question:** How do we lift degeneracies and find the "good" zeroth-order basis states when multiple unperturbed states share the exact same energy?

**Plain-Language Idea:**
When an energy level $E^{(0)}$ is $g$-fold degenerate, any linear combination of those $g$ states has the same unperturbed energy, so the perturbation doesn't know which state to start from. To fix this, we build the $g \times g$ matrix of $\hat{H}'$ inside that degenerate subspace and diagonalize it. Its eigenvalues give the first-order energy shifts, and its eigenvectors give the unique "good" zeroth-order states that connect smoothly as the perturbation turns on.

**Core Math, Conditions & Limits:**
- **Secular Equation:** Let $\mathcal{D} = \{|\phi_1^{(0)}\rangle, |\phi_2^{(0)}\rangle, \dots, |\phi_g^{(0)}\rangle\}$ be an orthonormal basis for the $g$-fold degenerate eigenspace with unperturbed energy $E_D^{(0)}$. Build the $g \times g$ matrix $W_{ij} = \langle \phi_i^{(0)} | \hat{H}' | \phi_j^{(0)} \rangle$ and solve:

  $$
  \det\left(W - E^{(1)} I_g\right) = 0
  $$

  The $g$ roots $E_1^{(1)}, \dots, E_g^{(1)}$ are the first-order energy shifts ($E_\alpha = E_D^{(0)} + E_\alpha^{(1)}$), and the corresponding eigenvectors $\sum_j c_j^{(\alpha)}|\phi_j^{(0)}\rangle$ are the **good zeroth-order eigenstates**.
- **Shortcut Theorem (Good Basis by Symmetry):** If we find a Hermitian operator $\hat{A}$ that commutes with *both* $\hat{H}_0$ and $\hat{H}'$ ($[\hat{A}, \hat{H}_0] = [\hat{A}, \hat{H}'] = 0$) and has **distinct** eigenvalues inside $\mathcal{D}$, then the simultaneous eigenstates of $\hat{H}_0$ and $\hat{A}$ automatically diagonalize $W$—no $g \times g$ determinant needed! (Example: $\hat{L}_z$ in the $n=2$ Stark effect forces $m' = m$, decoupling $|21,\pm 1\rangle$ from $\{|200\rangle, |210\rangle\}$.)
- **Validity & Limits:** Only matrix elements *within* $\mathcal{D}$ enter the first-order secular determinant; couplings to states outside $\mathcal{D}$ ($k \notin \mathcal{D}$) enter only at second order: $E_\alpha^{(2)} = \sum_{k \notin \mathcal{D}} \frac{|\langle k^{(0)}|\hat{H}'|\alpha^{(0)}\rangle|^2}{E_D^{(0)} - E_k^{(0)}}$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

lam = np.linspace(0.0, 1.0, 200)
E_D0 = 2.0
E_plus = E_D0 + 0.8 * lam
E_minus = E_D0 - 0.6 * lam

fig, ax = plt.subplots(figsize=(6.0, 3.8))
ax.plot(lam, E_plus, color='black', linestyle='-', lw=1.7, label=r'$E_+(\lambda) = E_D^{(0)} + \lambda E_1^{(1)}$')
ax.plot(lam, E_minus, color='#444444', linestyle='--', lw=1.7, label=r'$E_-(\lambda) = E_D^{(0)} + \lambda E_2^{(1)}$')
ax.plot(0.0, E_D0, 'ko', ms=6)

ax.annotate(r'Degenerate $E_D^{(0)}$ ($g=2$)', xy=(0.0, E_D0), xytext=(0.02, 2.36),
            fontsize=8.5,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Good state $|\alpha_+\rangle$', xy=(0.78, E_D0 + 0.8 * 0.78), xytext=(-82, 12),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Good state $|\alpha_-\rangle$', xy=(0.78, E_D0 - 0.6 * 0.78), xytext=(-82, -20),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='#444444', lw=0.8))

ax.set_xlim(-0.05, 1.05)
ax.set_ylim(1.2, 3.0)
ax.set_xlabel(r'Perturbation Strength $\lambda$')
ax.set_ylabel(r'Energy $E$')
ax.set_title(r'First-Order Degenerate Perturbation Splitting')
ax.legend(loc='upper left', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

*First-order splitting of a doubly degenerate unperturbed level $E^{(0)}$ into distinct eigenstates under a symmetry-breaking perturbation $W_{\mathcal{D}}$.*

**GATE Exam Focus & Traps:**
- **Subspace Isolation Trap:** In a $3\times 3$ matrix where only levels 2 and 3 are degenerate, never diagonalize the full $3\times 3$ perturbation matrix for first-order shifts—extract only the $2\times 2$ degenerate block!
- **Incomplete Lifting Trap:** If some roots of $\det(W - E^{(1)}I) = 0$ are still equal, degeneracy is only partially lifted at first order.

#### Solved GATE PYQs

**PYQ 2012 — Q.26 (MCQ)**

> **Question:** Consider a system in the unperturbed state described by the Hamiltonian, $H_0 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$. The system is subjected to a perturbation of the form $H' = \begin{pmatrix} \delta & \delta \\ \delta & \delta \end{pmatrix}$, where $\delta \ll 1$. The energy eigenvalues of the perturbed system using the first order perturbation approximation are

- **(A)** $1$ and $(1 + 2\delta)$
- **(B)** $(1 + \delta)$ and $(1 - \delta)$
- **(C)** $(1 + 2\delta)$ and $(1 - 2\delta)$
- **(D)** $(1 + \delta)$ and $(1 - 2\delta)$

* **Formulae & Principles Used:**
  - Degenerate first-order TIPT: diagonalize $H'$ in the degenerate subspace: $\det(H' - E^{(1)}I) = 0$.
* **Detailed Step-by-Step Solution:**
  1. Since $H_0 = I$ is doubly degenerate at $E^{(0)} = 1$, find the eigenvalues of $H' = \delta\begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$:

     $$
     (\delta - E^{(1)})^2 - \delta^2 = 0 \implies E^{(1)} = 0,\; 2\delta
     $$

  2. Add to $E^{(0)} = 1$:

     $$
     E = 1 \quad \text{and} \quad 1 + 2\delta
     $$

* **Final Answer:** **(A) $1$ and $(1 + 2\delta)$**
* **Exam Shortcut / Trap Check:** $\text{det}(H') = 0$ immediately tells you one eigenvalue shift is $0$, and $\text{Tr}(H') = 2\delta$ gives the second shift $2\delta$!

**PYQ 2019 — Q.13 (MCQ)**

> **Question:** An electric field $\vec{E} = E_0\hat{z}$ is applied to a hydrogen atom in $n = 2$ excited state. Ignoring spin, the $n = 2$ state is fourfold degenerate, which in the $|l, m\rangle$ basis are given by $|0,0\rangle, |1,1\rangle, |1,0\rangle$ and $|1,-1\rangle$. If $H'$ is the interaction Hamiltonian corresponding to the applied electric field, which of the following matrix elements is nonzero?

- **(A)** $\langle 0,0 | H' | 0,0 \rangle$
- **(B)** $\langle 0,0 | H' | 1,1 \rangle$
- **(C)** $\langle 0,0 | H' | 1,0 \rangle$
- **(D)** $\langle 0,0 | H' | 1,-1 \rangle$

* **Formulae & Principles Used:**
  - Stark perturbation $H' = e E_0 z = e E_0 r\cos\theta$: selection rules $\Delta l = \pm 1$ (parity flips) and $\Delta m = 0$ (since $[L_z, z] = 0$).
* **Detailed Step-by-Step Solution:**
  1. $\Delta m = 0$ eliminates (B) ($m: 1 \to 0$) and (D) ($m: -1 \to 0$).
  2. Parity ($\Delta l = \pm 1$) eliminates (A) ($l: 0 \to 0$).
  3. Only $\langle 0, 0 | H' | 1, 0 \rangle$ satisfies both $\Delta l = \pm 1$ and $\Delta m = 0$ (evaluating to $-3ea_0 E_0 \neq 0$).
* **Final Answer:** **(C) $\langle 0,0 | H' | 1,0 \rangle$**
* **Exam Shortcut / Trap Check:** Since $H' \propto z$ is axially symmetric around $z$ ($[L_z, z] = 0$) and odd under parity, it *only* mixes states with $\Delta m = 0$ and $\Delta l = \pm 1$.

**PYQ 2021 — Q.56 (MSQ)**

> **Question:** A particle of mass $m$ in the $x$-$y$ plane is confined in an infinite two-dimensional well with vertices at $(0, 0), (0, L), (L, L), (L, 0)$. The eigenfunctions of this particle are:
>
>
> $$
> \psi_{n_x, n_y} = \frac{2}{L}\sin\left(\frac{n_x\pi x}{L}\right)\sin\left(\frac{n_y\pi y}{L}\right)
> $$
>
> If perturbation of the form $V = Cxy$, where $C$ is a real constant, is applied, then which of the following statements are correct for the first excited state ?

- **(A)** The unperturbed energy is $\frac{3\pi^2\hbar^2}{2mL^2}$.
- **(B)** The unperturbed energy is $\frac{5\pi^2\hbar^2}{2mL^2}$.
- **(C)** First order energy shift due to the applied perturbation is zero.
- **(D)** The shift ($\delta$) in energy due to the applied perturbation is determined by an equation of the form $\begin{vmatrix} a-\delta & b \\ b & a-\delta \end{vmatrix} = 0$, where $a$ and $b$ are real, non-zero constants.

* **Formulae & Principles Used:**
  - 2D box first excited state: doubly degenerate pair $\{\psi_{1,2}, \psi_{2,1}\}$ with $E^{(0)} = \frac{5\pi^2\hbar^2}{2mL^2}$; degenerate TIPT secular determinant $\det(V_{ij} - \delta\,\delta_{ij}) = 0$.
* **Detailed Step-by-Step Solution:**
  1. **Check (A) & (B):** For $(1, 2)$ and $(2, 1)$, $E^{(0)} = (1^2 + 2^2)\frac{\pi^2\hbar^2}{2mL^2} = \frac{5\pi^2\hbar^2}{2mL^2}$. Thus **(B) is TRUE** and **(A) is FALSE**.
  2. **Check (C) & (D):** In the 2D degenerate subspace $\{\psi_{1,2}, \psi_{2,1}\}$:
     - Diagonal elements $a \equiv \langle \psi_{1,2} | Cxy | \psi_{1,2} \rangle = \langle \psi_{2,1} | Cxy | \psi_{2,1} \rangle = C\left(\frac{L}{2}\right)\left(\frac{L}{2}\right) = \frac{CL^2}{4} \neq 0$ (by symmetry, $\langle x \rangle = \langle y \rangle = L/2$ for any $n_x, n_y$).
     - Off-diagonal elements $b \equiv \langle \psi_{1,2} | Cxy | \psi_{2,1} \rangle = C\langle 1|x|2\rangle\langle 2|y|1\rangle = C\left(-\frac{16L}{9\pi^2}\right)^2 = \frac{256 C L^2}{81\pi^4} \neq 0$ (real and non-zero).
     - Therefore the first-order shifts are $\delta = a \pm b \neq 0$ (**C is FALSE**), determined by $\begin{vmatrix} a-\delta & b \\ b & a-\delta \end{vmatrix} = 0$ (**D is TRUE**).
* **Final Answer:** **(B), (D)**
* **Exam Shortcut / Trap Check:** Since $x, y > 0$ everywhere on $[0, L]^2$, the diagonal expectation $a = C L^2/4$ is strictly non-zero—never confuse $[0, L]$ with $[-L/2, L/2]$!

**Logical Bridge:** We now have the full toolkit for bound and stationary systems; next, we turn to unbound particles colliding with a target—quantum scattering theory and the Born approximation.

---

## Part 07 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Variational Method | $E[\psi] = \frac{\langle\psi\rvert\hat{H}\lvert \psi\rangle}{\langle\psi\lvert \psi\rangle} \ge E_0$ | Excited state $E_1$: require $\langle 0\lvert \psi_1\rangle = 0$ | Omitting $\langle\psi\lvert \psi\rangle$ for unnormalized $\psi$ |
| Non-Degenerate TIPT | $E_n^{(1)} = H'_{nn}$, $E_n^{(2)} = \sum_{k\ne n}\frac{\lvert H'_{kn}\rvert^2}{E_n^{(0)} - E_k^{(0)}}$ | $\lvert H'_{kn}\rvert \ll \lvert E_n^{(0)} - E_k^{(0)}\rvert$; $E_0^{(2)} \le 0$ | Flipping sign of $E_n^{(0)} - E_k^{(0)}$ |
| Degenerate TIPT | $\det(W_{\mathcal{D}} - E^{(1)}I_g) = 0$ | Only states inside $\mathcal{D}$ enter 1st order | Using $H'_{nn}$ when $W_{\mathcal{D}}$ has off-diagonals |

> **Next Question (Leads to Part 08):** How do we describe a beam of unbound particles scattering off a localized potential, and how do partial waves and the Born approximation predict the angular cross section?

---

## Part 08: Elementary Scattering Theory & Born Approximation
**Syllabus Keywords Covered:** Scattering formalism (differential cross section $\frac{d\sigma}{d\Omega}$ and total cross section $\sigma_{\text{tot}}$, scattering amplitude $f(\theta, \phi)$, asymptotic wavefunction $\psi(\mathbf{r}) \sim e^{ikz} + f(\theta,\phi)\frac{e^{ikr}}{r}$, center-of-mass vs. laboratory frame basics); Partial wave analysis (phase shifts $\delta_l$ and optical theorem relation to forward scattering amplitude); Born approximation (first Born approximation formula for $f(\theta, \phi)$ via the Fourier transform of $V(\mathbf{r})$, validity condition, application to spherically symmetric potentials such as Yukawa and screened Coulomb potentials).

> **Opening Question (From Previous Part):** How do we describe a beam of unbound particles scattering off a localized potential, and how do partial waves and the Born approximation predict the angular cross section?

---

### 08.1 Scattering Formalism & Kinematics

**Guiding Question:** How do we connect the far-field scattered wavefunction $\psi(\mathbf{r})$ to the experimentally measured differential and total cross sections, and how do Lab and CM frames relate?

**Plain-Language Idea:**
In a scattering experiment, a uniform plane wave travels along $+z$ toward a localized target potential $V(\mathbf{r})$. Far from the target, the wave is a sum of the original plane wave plus an outgoing spherical ripple whose angular strength is the scattering amplitude $f(\theta, \phi)$. The differential cross section $\frac{d\sigma}{d\Omega} = |f(\theta,\phi)|^2$ measures the effective target area that deflects particles into a solid angle $d\Omega$.

**Core Math, Conditions & Limits:**
- **Asymptotic Wavefunction ($r \to \infty$):** For a short-range potential ($V(r)$ falling faster than $1/r$) and incident energy $E = \frac{\hbar^2 k^2}{2\mu} > 0$:

  $$
  \psi(\mathbf{r}) \sim A\left[e^{ikz} + f(\theta, \phi)\frac{e^{ikr}}{r}\right]
  $$

  where $k = \frac{\sqrt{2\mu E}}{\hbar}$ is the wavenumber and $(\theta, \phi)$ are the polar/azimuthal scattering angles relative to $+z$.
- **Differential & Total Cross Sections:** Computing incident flux $j_{\text{inc}} = \frac{\hbar k}{\mu}|A|^2$ and radial scattered flux $j_{\text{sc}} = \frac{\hbar k}{\mu}\frac{|A|^2 |f(\theta,\phi)|^2}{r^2}$ gives:

  $$
  \frac{d\sigma}{d\Omega} = |f(\theta, \phi)|^2, \qquad \sigma_{\text{tot}} = \int \frac{d\sigma}{d\Omega}\,d\Omega = \int_0^{2\pi} d\phi \int_0^\pi |f(\theta,\phi)|^2 \sin\theta\,d\theta
  $$

- **Center-of-Mass (CM) vs. Laboratory (Lab) Frame Basics:**
  For a projectile of mass $m_1$ hitting a stationary target of mass $m_2$, we reduce the two-body problem to a single particle of **reduced mass** $\mu = \frac{m_1 m_2}{m_1 + m_2}$ scattering in the CM frame:

  $$
  \tan\theta_{\text{Lab}} = \frac{\sin\theta_{\text{CM}}}{\cos\theta_{\text{CM}} + (m_1 / m_2)}, \qquad \left(\frac{d\sigma}{d\Omega}\right)_{\text{Lab}} = \frac{\left[1 + 2\gamma\cos\theta_{\text{CM}} + \gamma^2\right]^{3/2}}{|1 + \gamma\cos\theta_{\text{CM}}|}\left(\frac{d\sigma}{d\Omega}\right)_{\text{CM}} \quad \left(\gamma = \frac{m_1}{m_2}\right)
  $$

  Total cross section is frame-invariant: $\sigma_{\text{tot}}^{\text{Lab}} = \sigma_{\text{tot}}^{\text{CM}}$. When $m_2 \gg m_1$ ($\gamma \to 0$), Lab and CM frames coincide ($\theta_{\text{Lab}} \approx \theta_{\text{CM}}$, $\mu \approx m_1$).
- **Validity & Limits:** Asymptotic form requires $V(r)$ to fall off faster than $1/r$ as $r \to \infty$ (a bare Coulomb $1/r$ potential introduces logarithmic phase distortion). Total cross section is frame-invariant ($\sigma_{\text{tot}}^{\text{Lab}} = \sigma_{\text{tot}}^{\text{CM}}$), and Lab/CM coincide when $m_2 \gg m_1$.

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta,angles,quotes}
\begin{tikzpicture}[scale=1.05, transform shape, >=Stealth]
  % Optical / beam axis (+z)
  \draw[black!55, dashed] (-3.6, 0) -- (3.8, 0) node[right, font=\scriptsize] {$z$ ($\theta = 0$)};

  % Incident plane wavefronts
  \foreach \x in {-3.1, -2.6, -2.1} {
    \draw[black!70, thick] (\x, -1.05) -- (\x, 1.05);
  }
  \draw[->, black, very thick] (-3.4, 0) -- (-1.1, 0);
  \node[above, font=\footnotesize] at (-2.35, 1.08) {Incident plane wave $e^{ikz}$ ($\mathbf{k}$)};

  % Localized target potential V(r)
  \fill[black!15] (0,0) circle (0.36);
  \draw[black, thick] (0,0) circle (0.36);
  \node[below, font=\footnotesize] at (0, -0.45) {Target $V(\mathbf{r})$};

  % Outgoing spherical wavefront arcs
  \foreach \r in {1.15, 1.75, 2.35} {
    \draw[black!65, dashed, thick] (-45:\r) arc (-45:60:\r);
  }

  % Solid angle cone boundaries
  \draw[black!45, thin] (0,0) -- (26:3.25);
  \draw[black!45, thin] (0,0) -- (44:3.25);
  \node[right, font=\footnotesize] at (25:3.3) {$d\Omega$};

  % Scattered ray at angle theta
  \coordinate (O) at (0,0);
  \coordinate (Z) at (1.5,0);
  \coordinate (K) at (35:3.0);
  \draw[->, black, very thick] (35:0.36) -- (K)
    node[above right, font=\footnotesize, xshift=2pt, yshift=4pt] {$\mathbf{k}^\prime$: $f(\theta,\phi)\dfrac{e^{ikr}}{r}$};

  % Scattering angle arc
  \pic[draw=black, ->, angle radius=0.95cm, angle eccentricity=1.28, "$\theta$"{font=\footnotesize}] {angle = Z--O--K};
\end{tikzpicture}
```

*Quantum scattering geometry showing an incident plane wave $e^{ikz}$ scattered by a localized potential $V(r)$ into an outgoing spherical wave $f(\theta,\phi)\frac{e^{ikr}}{r}$.*

**GATE Exam Focus & Traps:**
- **Dimensions of $f(\theta,\phi)$:** Since $\frac{d\sigma}{d\Omega} = |f|^2$ has dimensions of area ($L^2$), $f(\theta, \phi)$ has dimensions of **length** ($L$).
- **Heavy-Target vs. Equal-Mass Trap:** For identical-mass elastic scattering ($m_1 = m_2$, $\gamma = 1$), $\theta_{\text{Lab}} = \theta_{\text{CM}}/2$, so forward Lab scattering is confined to $0 \le \theta_{\text{Lab}} \le \pi/2$.

**Logical Bridge:** How do we actually calculate $f(\theta)$—first by decomposing the wave into angular-momentum partial waves at low energy, and second by using the Born approximation at high energy?

---

### 08.2 Partial Wave Analysis & Optical Theorem

**Guiding Question:** How does expanding a scattered wave into angular-momentum partial waves $l = 0, 1, 2, \dots$ capture low-energy scattering via phase shifts $\delta_l$, and why does total scattering relate to the forward amplitude?

**Plain-Language Idea:**
For a spherically symmetric potential, each angular momentum $l$ scatters independently. Because particles cannot be created or destroyed in elastic scattering, the potential can only shift the *phase* of each outgoing spherical partial wave by $2\delta_l$. At low energies, only $s$-waves ($l=0$) have small enough centrifugal barriers to reach the potential. Moreover, any particle scattered into some angle is missing from the forward beam, linking $\sigma_{\text{tot}}$ directly to the imaginary part of forward scattering $f(0)$.

**Core Math, Conditions & Limits:**
- **Partial Wave Expansion ($V(r)$ spherically symmetric):**

  $$
  f(\theta) = \frac{1}{k}\sum_{l=0}^{\infty} (2l + 1)e^{i\delta_l}\sin\delta_l\,P_l(\cos\theta) = \frac{1}{2ik}\sum_{l=0}^{\infty}(2l+1)(e^{2i\delta_l} - 1)P_l(\cos\theta)
  $$

  where $\delta_l(k)$ is the real phase shift of the $l$-th partial wave and $P_l(\cos\theta)$ are Legendre polynomials ($P_0 = 1$, $P_1 = \cos\theta$).
- **Total Cross Section:** Integrating $|f(\theta)|^2$ over $d\Omega$ using $\int_{-1}^1 P_l(x)P_{l'}(x)\,dx = \frac{2}{2l+1}\delta_{ll'}$ gives:

  $$
  \sigma_{\text{tot}} = \frac{4\pi}{k^2}\sum_{l=0}^{\infty} (2l + 1)\sin^2\delta_l
  $$

- **Optical Theorem:** Evaluating $\text{Im}\,f(\theta = 0)$ using $P_l(1) = 1$ and comparing with $\sigma_{\text{tot}}$ gives:

  $$
  \sigma_{\text{tot}} = \frac{4\pi}{k}\,\text{Im}\,f(\theta = 0)
  $$

- **Validity & Limits:**
  - **Low-energy ($k R \ll 1$, where $R$ is potential range):** Only $l = 0$ ($s$-wave) contributes, giving isotropic scattering $\frac{d\sigma}{d\Omega} \approx \frac{\sin^2\delta_0}{k^2}$ and $\sigma_{\text{tot}} \approx \frac{4\pi}{k^2}\sin^2\delta_0$.
  - **Hard sphere of radius $R$:** At low energy ($kR \to 0$), $\delta_0 \approx -kR \implies \sigma_{\text{tot}} \approx 4\pi R^2$ (4 times classical area $\pi R^2$!); at high energy ($kR \gg 1$), $\sigma_{\text{tot}} \approx 2\pi R^2$ (classical + diffraction shadow).
  - **Ramsauer–Townsend / Zero-Scattering:** When $\delta_0 = n\pi$, $\sigma_0 = 0$. Unitarity bound for each partial wave: $\sigma_l \le \frac{4\pi(2l+1)}{k^2}$ (achieved at resonance $\delta_l = \pi/2$).

**GATE Exam Focus & Traps:**
- **Optical Theorem & First Born Trap:** In the **first Born approximation** for a real potential, $f^{(1)}(\theta)$ is purely **real**, so $\text{Im}\,f^{(1)}(0) = 0$—meaning the first Born approximation violates the optical theorem!
- **Hard-Sphere Limits Trap:** Memorize $\sigma_{\text{low } E} = 4\pi R^2$ vs. $\sigma_{\text{high } E} = 2\pi R^2$ for a hard sphere of radius $R$.

#### Solved GATE PYQs

**PYQ 2016 — Q.23 (NAT)**

> **Question:** Consider an elastic scattering of particles in $l = 0$ states. If the corresponding phase shift $\delta_0$ is $90^\circ$ and the magnitude of the incident wave vector is equal to $\sqrt{2\pi}\text{ fm}^{-1}$ then the total scattering cross section in units of $\text{fm}^2$ is ___________.

* **Formulae & Principles Used:**
  - Partial-wave total scattering cross section: $\sigma = \frac{4\pi}{k^2}\sum_{l=0}^{\infty}(2l + 1)\sin^2\delta_l$.
* **Detailed Step-by-Step Solution:**
  1. Keep only the $l = 0$ ($s$-wave) term with $\delta_0 = 90^\circ$ ($\sin\delta_0 = 1$) and $k^2 = 2\pi\text{ fm}^{-2}$:

     $$
     \sigma = \frac{4\pi}{k^2}(2\cdot 0 + 1)\sin^2(90^\circ) = \frac{4\pi}{2\pi}(1) = 2\text{ fm}^2
     $$

* **Final Answer:** **2**
* **Exam Shortcut / Trap Check:** At $\delta_0 = 90^\circ$ (unitarity bound for $s$-wave), $\sigma_0$ hits its maximum possible value $\frac{4\pi}{k^2}$.

**Logical Bridge:** Partial waves excel at low energy where only a few $l$ contribute; at high energy or for weak potentials, summing many partial waves is tedious—so how does the Born approximation compute $f(\theta,\phi)$ in a single integral?

---

### 08.3 First Born Approximation & Applications

**Guiding Question:** How does the first Born approximation turn the scattering amplitude into a simple 3D Fourier transform of the potential, and what does it predict for Yukawa and screened Coulomb potentials?

**Plain-Language Idea:**
When the potential $V(\mathbf{r})$ is weak compared to the particle's kinetic energy, the incoming plane wave barely bends as it crosses the target. Replacing the exact unknown wavefunction inside the scattering integral with the unperturbed plane wave gives the first Born approximation: the scattering amplitude is simply proportional to the Fourier transform of $V(\mathbf{r})$ evaluated at the momentum transfer $\mathbf{q}$.

**Core Math, Conditions & Limits:**
- **First Born Approximation Formula:** With momentum transfer $\hbar\mathbf{q} = \hbar(\mathbf{k} - \mathbf{k}')$ (elastic scattering $|\mathbf{k}| = |\mathbf{k}'| = k$, so $q = 2k\sin(\theta/2)$):

  $$
  f^{(1)}(\theta, \phi) = -\frac{\mu}{2\pi\hbar^2}\int e^{i\mathbf{q}\cdot\mathbf{r}'}\,V(\mathbf{r}')\,d^3r'
  $$

  For a **spherically symmetric** potential $V(r)$, integrating over angles gives:

  $$
  f^{(1)}(\theta) = -\frac{2\mu}{\hbar^2 q}\int_0^\infty r\,V(r)\sin(qr)\,dr, \qquad q = 2k\sin\left(\frac{\theta}{2}\right)
  $$

- **Validity Condition:** The scattered wave must be much smaller than the incident wave at the origin ($\mathbf{r}=0$), requiring:

  $$
  \frac{\mu}{\hbar^2 k}\left|\int_0^\infty V(r)\left(e^{2ikr} - 1\right)dr\right| \ll 1
  $$

  At high energy ($k R \gg 1$), this simplifies to $\frac{\bar{V} R}{\hbar v} \ll 1$ (always improves at high energy $E$ or weak potential $V_0$); at low energy ($kR \ll 1$), $\frac{\mu \bar{V} R^2}{\hbar^2} \ll 1$.
- **Application 1: Yukawa Potential ($V(r) = V_0 \frac{e^{-\mu_0 r}}{\mu_0 r}$ or $\beta\frac{e^{-\mu_0 r}}{r}$):**
  Using $\int_0^\infty e^{-\mu_0 r}\sin(qr)\,dr = \frac{q}{q^2 + \mu_0^2}$ with $V(r) = \beta\frac{e^{-\mu_0 r}}{r}$:

  $$
  f^{(1)}(\theta) = -\frac{2\mu\beta}{\hbar^2(q^2 + \mu_0^2)}, \qquad \left(\frac{d\sigma}{d\Omega}\right)_{\text{Born}} = \left[\frac{2\mu\beta}{\hbar^2\left(4k^2\sin^2(\theta/2) + \mu_0^2\right)}\right]^2
  $$

- **Application 2: Screened Coulomb & Pure Coulomb (Rutherford) Limit:**
  Setting $\beta = \frac{Z_1 Z_2 e^2}{4\pi\varepsilon_0}$ gives the screened Coulomb potential $V(r) = \frac{Z_1 Z_2 e^2}{4\pi\varepsilon_0 r}e^{-r/a}$ (screening length $a = 1/\mu_0$). Taking the unscreened limit $\mu_0 \to 0$ ($a \to \infty$) yields the exact **Rutherford differential cross section**:

  $$
  \frac{d\sigma}{d\Omega} = \left(\frac{Z_1 Z_2 e^2}{16\pi\varepsilon_0 E}\right)^2 \frac{1}{\sin^4(\theta/2)}
  $$

- **Validity & Limits:** First Born approximation assumes weak scattering ($\frac{\bar{V}R}{\hbar v} \ll 1$ at high $E$, or $\frac{\mu\bar{V}R^2}{\hbar^2} \ll 1$ at low $E$) and always yields a real $f^{(1)}(\theta)$ for real potentials, violating the optical theorem ($\mathrm{Im}\,f(0) = \frac{k}{4\pi}\sigma_{\text{tot}} > 0$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

theta_deg = np.linspace(4.0, 180.0, 500)
th = np.deg2rad(theta_deg)
k = 2.0

# Pure Rutherford: (1 / sin^4(theta/2)) normalized
dsigma_ruth = 1.0 / (np.sin(0.5 * th)**4)

# Screened Coulomb / Yukawa: 1 / (sin^2(theta/2) + (mu0/(2k))^2)^2
mu_ratio_1 = 0.25  # mu0 / (2k)
mu_ratio_2 = 0.60
dsigma_yuk1 = 1.0 / (np.sin(0.5 * th)**2 + mu_ratio_1**2)**2
dsigma_yuk2 = 1.0 / (np.sin(0.5 * th)**2 + mu_ratio_2**2)**2

fig, ax = plt.subplots(figsize=(6.4, 4.1))
ax.semilogy(theta_deg, dsigma_ruth, color='black', linestyle='-', lw=1.7,
            label=r'Pure Coulomb ($\mu_0 = 0$, diverges as $\theta \to 0$)')
ax.semilogy(theta_deg, dsigma_yuk1, color='#333333', linestyle='--', lw=1.6,
            label=r'Yukawa ($\mu_0 / 2k = 0.25$, finite plateau)')
ax.semilogy(theta_deg, dsigma_yuk2, color='#666666', linestyle='-.', lw=1.6,
            label=r'Yukawa ($\mu_0 / 2k = 0.60$, stronger screening)')

ax.annotate(r'Plateau $\propto 1/\mu_0^4$', xy=(8.0, dsigma_yuk1[8]), xytext=(4, -34),
            textcoords='offset points', fontsize=8,
            arrowprops=dict(arrowstyle='->', color='#333333', lw=0.8))

ax.set_xlim(0.0, 180.0)
ax.set_ylim(0.3, 1.0e6)
ax.set_xlabel(r'Scattering Angle $\theta$ (degrees)')
ax.set_ylabel(r'Normalized $\frac{d\sigma}{d\Omega}$ (log scale)')
ax.set_title(r'First Born Differential Cross Section: Yukawa vs. Rutherford')
ax.legend(loc='upper right', fontsize=7.5)
ax.grid(True, which='both', linestyle=':', alpha=0.55)
plt.tight_layout()
```

*First Born differential cross section contrasting the forward-divergent Rutherford ($\mu_0 = 0$) curve with the finite-forward-limit screened Yukawa ($\mu_0 > 0$) curve.*

**GATE Exam Focus & Traps:**
- **Momentum Transfer Factor-of-2 Trap:** $q = 2k\sin(\theta/2)$ (half-angle $\theta/2$, **not** $\theta$), so $q^2 = 4k^2\sin^2(\theta/2) = 2k^2(1 - \cos\theta)$.
- **Forward Divergence Trap:** Screened Coulomb/Yukawa has a **finite** total cross section $\sigma_{\text{tot}}$ because $\mu_0 > 0$ cuts off the $\theta \to 0$ divergence; pure Coulomb ($\mu_0 = 0$) has an infinite total cross section.

**Logical Bridge:** How do these scattering-amplitude and approximation tools apply to concrete GATE Physics problems across Section 3?

#### Solved GATE PYQs

**PYQ 2016 — Q.22 (MCQ)**

> **Question:** The scattering of particles by a potential can be analyzed by Born approximation. In particular, if the scattered wave is replaced by an appropriate plane wave, the corresponding Born approximation is known as the first Born approximation. Such an approximation is valid for

- **(A)** large incident energies and weak scattering potentials
- **(B)** large incident energies and strong scattering potentials
- **(C)** small incident energies and weak scattering potentials
- **(D)** small incident energies and strong scattering potentials

* **Formulae & Principles Used:**
  - First Born validity condition: $\frac{m |V_0| a^2}{\hbar^2} \ll ka$ (high $E$) or $\frac{m|V_0|a^2}{\hbar^2} \ll 1$ (weak $V_0$).
* **Detailed Step-by-Step Solution:**
  1. Replacing the exact scattering wavefunction inside the integral equation by the unperturbed incident plane wave $\psi(\mathbf{r}') \approx e^{i\mathbf{k}\cdot\mathbf{r}'}$ requires the scattered perturbation to be tiny compared to the incident wave.
  2. This holds when the scattering potential is **weak** and/or the incident particle has **large kinetic energy** ($ka \gg 1$, so it spends very little time in the potential).
* **Final Answer:** **(A) large incident energies and weak scattering potentials**
* **Exam Shortcut / Trap Check:** Contrast regimes: **Born approximation** = high energy + weak potential; **Partial-wave analysis** = low energy ($ka \ll 1$, dominated by $s$-wave).

**PYQ 2021 — Q.3 (MCQ)**

> **Question:** Consider the potential $U(r)$ defined as: $U(r) = -U_0 \frac{e^{-\alpha r}}{r}$ where $U_0$ and $\alpha$ are real constants of appropriate dimensions. According to the first Born approximation, the elastic scattering amplitude calculated with $U(r)$ for a (wave-vector) momentum transfer $q$ and $\alpha \to 0$, is proportional to (Useful integral: $\int_0^\infty \sin(qr)e^{-\alpha r} dr = \frac{q}{q^2 + \alpha^2}$)

- **(A)** $q^{-2}$
- **(B)** $q^2$
- **(C)** $q^{-1}$
- **(D)** $q$

* **Formulae & Principles Used:**
  - First Born scattering amplitude for a central potential: $f(\theta) = -\frac{2m}{\hbar^2 q}\int_0^\infty r\,U(r)\sin(qr)\,dr$.
* **Detailed Step-by-Step Solution:**
  1. Substitute $U(r) = -U_0 \frac{e^{-\alpha r}}{r}$ into the radial Born integral:

     $$
     f(\theta) = \frac{2m U_0}{\hbar^2 q}\int_0^\infty \sin(qr)e^{-\alpha r}\,dr = \frac{2m U_0}{\hbar^2 q}\left(\frac{q}{q^2 + \alpha^2}\right) = \frac{2m U_0}{\hbar^2\left(q^2 + \alpha^2\right)}
     $$

  2. Take the Coulomb limit $\alpha \to 0$:

     $$
     f(\theta) \to \frac{2m U_0}{\hbar^2 q^2} \propto q^{-2}
     $$

* **Final Answer:** **(A) $q^{-2}$**
* **Exam Shortcut / Trap Check:** Since $q = 2k\sin(\theta/2)$, $\frac{d\sigma}{d\Omega} = |f(\theta)|^2 \propto \frac{1}{q^4} \propto \frac{1}{\sin^4(\theta/2)}$ recovers the exact **Rutherford scattering** formula!

**PYQ 2025 — Q.14 (MCQ)**

> **Question:** A particle is scattered from a potential $V(\vec{r}) = g\delta^3(\vec{r})$, where $g$ is a positive constant. Using the first Born approximation, the angular $(\theta, \phi)$ dependence of differential scattering cross section $\frac{d\sigma}{d\Omega}$ is

- **(A)** Independent of $\theta$ but dependent on $\phi$
- **(B)** Dependent on $\theta$ but independent of $\phi$
- **(C)** Dependent on both $\theta$ and $\phi$
- **(D)** Independent of both $\theta$ and $\phi$

* **Formulae & Principles Used:**
  - First Born scattering amplitude: $f(\mathbf{q}) = -\frac{m}{2\pi\hbar^2}\int V(\mathbf{r})e^{-i\mathbf{q}\cdot\mathbf{r}}\,d^3r$.
* **Detailed Step-by-Step Solution:**
  1. Evaluate the Fourier transform of $V(\mathbf{r}) = g\delta^3(\mathbf{r})$:

     $$
     f(\mathbf{q}) = -\frac{m}{2\pi\hbar^2}\int g\delta^3(\mathbf{r})e^{-i\mathbf{q}\cdot\mathbf{r}}\,d^3r = -\frac{mg}{2\pi\hbar^2}
     $$

  2. Differential cross section:

     $$
     \frac{d\sigma}{d\Omega} = |f(\mathbf{q})|^2 = \left(\frac{mg}{2\pi\hbar^2}\right)^2 = \text{constant}
     $$

     which is completely isotropic—independent of both $\theta$ and $\phi$.
* **Final Answer:** **(D) Independent of both $\theta$ and $\phi$**
* **Exam Shortcut / Trap Check:** A zero-range $\delta^3(\mathbf{r})$ potential scatters purely in $s$-wave ($l=0$), so its differential cross section is isotropic (constant in $\theta, \phi$).

---

## Part 08 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Scattering Formalism | $\psi \sim e^{ikz} + f\frac{e^{ikr}}{r}$, $\frac{d\sigma}{d\Omega} = \lvert f\rvert^2$ | $\sigma_{\text{tot}}^{\text{Lab}} = \sigma_{\text{tot}}^{\text{CM}}$; $\tan\theta_{\text{Lab}} = \frac{\sin\theta_{\text{CM}}}{\cos\theta_{\text{CM}} + m_1/m_2}$ | Mixing CM and Lab angles when $m_1 \not\ll m_2$ |
| Partial Waves & Optical | $\sigma_{\text{tot}} = \frac{4\pi}{k^2}\sum(2l+1)\sin^2\delta_l = \frac{4\pi}{k}\text{Im}\,f(0)$ | Low-$E$ ($kR \ll 1$): $l=0$ only; hard sphere $4\pi R^2$ | Applying optical theorem to real 1st Born $f^{(1)}$ |
| First Born Approximation | $f^{(1)} = -\frac{2\mu}{\hbar^2 q}\int_0^\infty rV(r)\sin(qr)\,dr$ | $q = 2k\sin(\theta/2)$; valid at high $E$ / weak $V$ | Writing $q = 2k\sin\theta$ instead of $\sin(\theta/2)$ |

---
