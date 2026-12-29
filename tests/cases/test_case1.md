```yaml
title: "Atomic Physics"
author: "GATE_NOTES"
date: ""
toc: true
fontsize: 10pt
```

# GATE 2027 Physics — Section 8: Atomic and Molecular Physics

## Part 01: Spectra of One- and Many-Electron Atoms
**Syllabus Keywords Covered:** One-electron (hydrogenic) spectra (Bohr–Sommerfeld model, Rydberg formula $\frac{1}{\lambda} = R_M Z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)$, finite nuclear mass / reduced-mass correction $R_M = \frac{R_\infty}{1 + m_e/M}$, spectral series Lyman, Balmer, Paschen, Brackett, Pfund, isotope shift); Alkali (one-valence-electron) spectra (core screening, penetrating vs. non-penetrating orbitals, quantum defect $\delta_l$, effective principal quantum number $n^* = n - \delta_l$, energy levels $E_{nl} = -\frac{R_\infty hc}{(n - \delta_l)^2}$, sharp, principal, diffuse, and fundamental series); Many-electron atoms (central-field approximation, Pauli exclusion principle, total wavefunction antisymmetry, exchange interaction, singlet–triplet splitting in helium: parahelium vs. orthohelium, electronic configurations, spectroscopic term symbols $^{2S+1}L_J$, Hund's rules for ground-state term determination).

> **Opening Question (From Previous Part):** Why do isolated atoms emit and absorb light only at razor-sharp discrete wavelengths, and how do those spectral lines change as we move from hydrogen to alkali metals and many-electron atoms?

---

### 01.1 One-Electron (Hydrogenic) Spectra & Isotope Shift

**Guiding Question:** How does quantizing angular momentum explain the hydrogen spectrum, and why do heavier isotopes like deuterium shift spectral lines slightly to shorter wavelengths?

**Plain-Language Idea:**
In a one-electron atom (such as $\text{H}, \text{He}^+, \text{Li}^{2+}$), the electron moves in the pure $1/r$ Coulomb pull of a nucleus of charge $+Ze$. Quantizing its angular momentum restricts the electron to discrete energy levels $E_n \propto -Z^2/n^2$. Because the nucleus is not infinitely heavy, both the electron and the nucleus actually orbit their shared center of mass—so we replace the electron mass $m_e$ with the slightly smaller **reduced mass** $\mu$, shifting spectral lines between isotopes.

**Core Math, Conditions & Limits:**
- **Bohr–Sommerfeld Model & Energy Levels:** Quantizing circular-orbit angular momentum $L = m_e v r = n\hbar$ ($n = 1, 2, 3, \dots$) gives orbit radii $r_n = \frac{n^2 a_0}{Z}$ ($a_0 = \frac{4\pi\varepsilon_0\hbar^2}{m_e e^2} \approx 0.529\text{ \AA}$) and energies:

  $$
  E_n = -\frac{\mu Z^2 e^4}{32\pi^2 \varepsilon_0^2 \hbar^2 n^2} = -\frac{R_M h c Z^2}{n^2} \approx -\frac{13.6\,Z^2}{n^2}\text{ eV} \quad (\text{for } \mu \approx m_e)
  $$

  Sommerfeld extended circular orbits to elliptical orbits with radial ($n_r$) and azimuthal ($k$) quantum numbers ($n = n_r + k$, $k = 1, \dots, n$), keeping the same $n$-dependence non-relativistically.
- **Reduced-Mass Correction & Rydberg Formula:** For nuclear mass $M$, the two-body reduced mass is $\mu = \frac{m_e M}{m_e + M} = \frac{m_e}{1 + m_e/M}$. Thus the Rydberg constant becomes:

  $$
  R_\infty = \frac{m_e e^4}{8\varepsilon_0^2 h^3 c} \approx 1.09737 \times 10^7\text{ m}^{-1}, \qquad R_M = \frac{R_\infty}{1 + m_e/M}
  $$

  A transition between upper level $n_2$ and lower level $n_1$ ($n_2 > n_1$) emits/absorbs wavenumber $\tilde{\nu} = 1/\lambda$:

  $$
  \tilde{\nu} = \frac{1}{\lambda} = R_M Z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)
  $$

- **Hydrogen Spectral Series:**
  - **Lyman** ($n_1 = 1$, $n_2 \ge 2$): Ultraviolet (UV).
  - **Balmer** ($n_1 = 2$, $n_2 \ge 3$): Visible ($H_\alpha$: $3\to 2$ at $656.3\text{ nm}$).
  - **Paschen** ($n_1 = 3$), **Brackett** ($n_1 = 4$), **Pfund** ($n_1 = 5$): Infrared (IR).
- **Isotope Shift:** Comparing two isotopes of mass $M_1 < M_2$ (e.g., $^1\text{H}$ vs. $^2\text{D}$): since $R_{M_2} > R_{M_1}$, the heavier isotope has slightly larger transition energy and **shorter** wavelength:

  $$
  \frac{\Delta\lambda}{\lambda} = \frac{\lambda_1 - \lambda_2}{\lambda_1} \approx \frac{m_e}{M_1} - \frac{m_e}{M_2} \quad (\text{for } m_e \ll M)
  $$

- **Validity & Limits:** As $M \to \infty$, $R_M \to R_\infty$. For positronium ($e^- e^+$, $M = m_e$), $\mu = m_e/2 \implies R_{\text{pos}} = R_\infty/2$ (all wavelengths double!).

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.92, transform shape, >=Stealth]
  % Energy levels (compressed vertical spacing for clarity, labeled with exact values)
  \draw[very thick, black] (0, 0.0) -- (6.2, 0.0) node[right, font=\small] {$n=1$ ($E_1 = -13.60\;\mathrm{eV}$)};
  \draw[very thick, black] (0, 3.0) -- (6.2, 3.0) node[right, font=\small] {$n=2$ ($E_2 = -3.40\;\mathrm{eV}$)};
  \draw[very thick, black] (0, 4.4) -- (6.2, 4.4) node[right, font=\small] {$n=3$ ($E_3 = -1.51\;\mathrm{eV}$)};
  \draw[thick, black]      (0, 5.3) -- (6.2, 5.3) node[right, font=\small] {$n=4$ ($E_4 = -0.85\;\mathrm{eV}$)};
  \draw[thick, black]      (0, 6.0) -- (6.2, 6.0) node[right, font=\small] {$n=5$ ($E_5 = -0.54\;\mathrm{eV}$)};
  \draw[thick, dashed, black!65] (0, 6.7) -- (6.2, 6.7) node[right, font=\small] {$n \to \infty$ ($0\;\mathrm{eV}$, Ionization)};

  % Lyman series (to n=1)
  \draw[->, thick, black] (0.7, 3.0) -- (0.7, 0.0);
  \draw[->, thick, black] (1.1, 4.4) -- (1.1, 0.0);
  \draw[->, thick, black] (1.5, 5.3) -- (1.5, 0.0);
  \draw[->, thick, black] (1.9, 6.7) -- (1.9, 0.0);
  \node[fill=white, draw=black!50, rounded corners=1.5pt, inner sep=2.5pt, font=\footnotesize, align=center] at (1.3, 1.5) {Lyman\\(UV)};

  % Balmer series (to n=2)
  \draw[->, thick, dashed, black!80] (2.9, 4.4) -- (2.9, 3.0);
  \draw[->, thick, dashed, black!80] (3.3, 5.3) -- (3.3, 3.0);
  \draw[->, thick, dashed, black!80] (3.7, 6.0) -- (3.7, 3.0);
  \draw[->, thick, dashed, black!80] (4.1, 6.7) -- (4.1, 3.0);
  \node[fill=white, inner sep=2pt, font=\footnotesize] at (3.5, 3.7) {Balmer (Vis)};

  % Paschen series (to n=3)
  \draw[->, thick, densely dotted, black!75] (4.9, 5.3) -- (4.9, 4.4);
  \draw[->, thick, densely dotted, black!75] (5.3, 6.0) -- (5.3, 4.4);
  \draw[->, thick, densely dotted, black!75] (5.7, 6.7) -- (5.7, 4.4);
  \node[fill=white, inner sep=2pt, font=\footnotesize] at (5.3, 4.85) {Paschen (IR)};

  % Title
  \node[font=\small\bfseries] at (4.4, 7.35) {Hydrogen Atom Energy Levels \& Spectral Series ($E_n = -13.6/n^2\;\mathrm{eV}$)};
\end{tikzpicture}
```

**GATE Exam Focus & Traps:**
- **Reduced-Mass Sign Trap:** A heavier nucleus ($M_2 > M_1$) increases $\mu$ and $R_M$, so energy levels become deeper (more negative) and emitted wavelengths become **shorter** ($\lambda_{\text{D}} < \lambda_{\text{H}}$).
- **Series Limit Trap:** The shortest wavelength (series limit) in any series occurs at $n_2 \to \infty$: $\frac{1}{\lambda_{\min}} = \frac{R_M Z^2}{n_1^2}$.

**Logical Bridge:** Hydrogen has only one electron—what happens in alkali atoms like $\text{Li}$ or $\text{Na}$, where a single valence electron orbits outside a closed inner core of electrons?

---

### 01.2 Alkali (One-Valence-Electron) Spectra & Quantum Defect

**Guiding Question:** Why do alkali energy levels depend on the orbital quantum number $l$ as well as $n$, and how does the quantum defect $\delta_l$ capture core penetration?

**Plain-Language Idea:**
An alkali atom ($\text{Li, Na, K, Rb, Cs}$) has one optical valence electron outside a spherically symmetric, closed-shell core of $(Z - 1)$ electrons. Far from the core, the inner electrons screen the nucleus down to a net charge of $+1e$ (just like hydrogen). However, low-$l$ orbitals ($s$ and $p$) dive close to the nucleus—**penetrating** the inner core—where they feel a much stronger unscreened nuclear pull, lowering their energy below the hydrogenic value.

**Core Math, Conditions & Limits:**
- **Core Screening & Penetrating vs. Non-Penetrating Orbitals:**
  - Effective nuclear charge $Z_{\text{eff}}(r) \to 1$ as $r \to \infty$, and $Z_{\text{eff}}(r) \to Z$ as $r \to 0$.
  - Because radial probability near the nucleus scales as $r^{2l+2}$, **$s$-orbitals ($l=0$)** penetrate deepest, followed by $p$ ($l=1$), while $d, f$ ($l \ge 2$) are nearly **non-penetrating** (almost hydrogen-like).
- **Quantum Defect $\delta_l$ & Energy Levels:** Core penetration lowers the energy of $(n, l)$ states, modeled by replacing $n$ with the **effective principal quantum number** $n^* = n - \delta_l$:

  $$
  E_{nl} = -\frac{R_\infty h c}{\left(n - \delta_l\right)^2} = -\frac{13.6\text{ eV}}{\left(n - \delta_l\right)^2}
  $$

  where $\delta_l > 0$ is the **quantum defect**, which depends strongly on $l$ and weakly on $n$:

  $$
  \delta_s > \delta_p > \delta_d > \delta_f \approx 0 \implies E_{ns} < E_{np} < E_{nd} < E_{nf} \quad (\text{for a given } n)
  $$

- **Four Classic Alkali Spectral Series (e.g., Sodium with $3s$ ground state):**
  - **Principal series:** $n'p \leftrightarrow n_0 s$ (e.g., $np \to 3s$ in Na; observed in both absorption and emission; $3p \to 3s$ is the Na D resonance line).
  - **Sharp series:** $n's \to n_0 p$ (e.g., $ns \to 3p$).
  - **Diffuse series:** $n'd \to n_0 p$ (e.g., $nd \to 3p$).
  - **Fundamental (Bergmann) series:** $n'f \to n_0 d$ (e.g., $nf \to 3d$).
- **Validity & Limits:** The quantum-defect formula is an empirical/semiclassical parameterization valid for single-valence-electron atoms (alkalis and singly ionized alkaline earths); it ignores spin–orbit fine structure (which splits $p, d, f$ into doublets).

**GATE Exam Focus & Traps:**
- **Series Naming Trap:** In alkalis, **Principal** ends on the ground $s$ level ($p \to s$); **Sharp** ($s \to p$) and **Diffuse** ($d \to p$) both end on the lowest $p$ level; **Fundamental** ($f \to d$) ends on the lowest $d$ level.
- **Quantum Defect Ordering Trap:** Larger $\delta_l$ means *smaller* $n^* = n - \delta_l$ and therefore *more negative* (lower) energy: $\delta_s > \delta_p > \delta_d \implies E_{ns} < E_{np} < E_{nd}$.

**Logical Bridge:** When two or more valence electrons are active—starting with Helium—how do Pauli antisymmetry and electron–electron repulsion split states into singlets and triplets, and how do we label them?

---

### 01.3 Many-Electron Atoms, Exchange Symmetry & Hund's Rules

**Guiding Question:** How does the Pauli exclusion principle create an effective "exchange" energy splitting between singlet and triplet states in Helium, and how do Hund's rules pick the ground-state term $^{2S+1}L_J$?

**Plain-Language Idea:**
In a many-electron atom, each electron moves in an average **central-field** potential created by the nucleus plus all other electrons. For two electrons (like Helium), total wavefunction antisymmetry links spin to space: **spin-singlet** states ($S=0$, **parahelium**) must have symmetric spatial wavefunctions where electrons stay closer together, while **spin-triplet** states ($S=1$, **orthohelium**) must have antisymmetric spatial wavefunctions that keep electrons apart—lowering Coulomb repulsion and making triplet states lie deeper in energy!

**Core Math, Conditions & Limits:**
- **Central-Field Approximation:** The full Hamiltonian $\hat{H} = \sum_i \left(\frac{p_i^2}{2m_e} - \frac{Ze^2}{4\pi\varepsilon_0 r_i}\right) + \sum_{i<j}\frac{e^2}{4\pi\varepsilon_0 r_{ij}}$ is split into an effective central potential $\sum_i V_{\text{eff}}(r_i)$ plus residual electrostatic repulsion.
- **Total Antisymmetry & Exchange Interaction (Helium $1s\,nl$):**
  For fermions, $\Psi(1, 2) = \psi_{\text{space}}(\mathbf{r}_1, \mathbf{r}_2)\,\chi_{\text{spin}}(s_1, s_2)$ must be antisymmetric under $1 \leftrightarrow 2$:
  - **Parahelium (Singlet, $S=0$, antisymmetric spin):** $\psi_{\text{space}}^{(+)} = \frac{1}{\sqrt{2}}[\psi_a(1)\psi_b(2) + \psi_b(1)\psi_a(2)]$, energy $E_+ = E_0 + J_{\text{dir}} + K_{\text{ex}}$.
  - **Orthohelium (Triplet, $S=1$, symmetric spin):** $\psi_{\text{space}}^{(-)} = \frac{1}{\sqrt{2}}[\psi_a(1)\psi_b(2) - \psi_b(1)\psi_a(2)]$, energy $E_- = E_0 + J_{\text{dir}} - K_{\text{ex}}$.
  Since the exchange integral $K_{\text{ex}} > 0$, **$E_{\text{triplet}} < E_{\text{singlet}}$** (except for the $1s^2$ ground state, where $\psi_{1s}(1)\psi_{1s}(2) - \psi_{1s}(2)\psi_{1s}(1) \equiv 0$ forbids any $1\,^3S_1$ state, so He ground state is purely $1\,^1S_0$). Because $\Delta S = 0$ in E1 transitions, parahelium and orthohelium do not intercombine.
- **Spectroscopic Term Symbols $^{2S+1}L_J$:**
  - $S$: total spin quantum number; **$2S + 1$**: spin multiplicity ($1=$ singlet, $2=$ doublet, $3=$ triplet, $4=$ quartet, $\dots$).
  - $L \in \{0, 1, 2, 3, 4, 5, \dots\} \leftrightarrow \{S, P, D, F, G, H, \dots\}$: total orbital angular momentum.
  - $J \in \{|L-S|, |L-S|+1, \dots, L+S\}$: total angular momentum.
  - Parity superscript $^\circ$ (e.g., $^2P^\circ_{1/2}$) is added when $\sum l_i$ is **odd**.
- **Hund's Rules (for Ground-State Term of Equivalent Electrons, Applied in Order):**
  1. **Maximize $S$** (largest multiplicity $2S+1$ lies lowest).
  2. **Maximize $L$** (among states of maximum $S$, largest $L$ lies lowest).
  3. **Spin–orbit $J$:**
     - **Less than half-filled** subshell: **$J = |L - S|$** (normal multiplet).
     - **More than half-filled** subshell: **$J = L + S|$** (inverted multiplet).
     - **Exactly half-filled** subshell ($L = 0$): $J = S$.
- **Validity & Limits:** Hund's rules reliably predict the **ground-state** term of free atoms in $L$–$S$ coupling; excited-state ordering can have exceptions.

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.88, transform shape, >=Stealth]
  % Column headers
  \node[font=\small\bfseries, align=center] at (1.8, 6.4) {Parahelium ($S=0$)\\[-2pt]\footnotesize Singlet};
  \node[font=\small\bfseries, align=center] at (6.8, 6.4) {Orthohelium ($S=1$)\\[-2pt]\footnotesize Triplet};

  % Vertical divider
  \draw[dotted, black!60] (4.3, -0.3) -- (4.3, 6.0);

  % Ionization limit
  \draw[dashed, black!70] (0.2, 5.6) -- (8.4, 5.6);
  \node[above, font=\footnotesize] at (4.3, 5.6) {Ionization Limit ($0\;\mathrm{eV}$)};

  % Parahelium levels (x = 0.9 to 2.7), labels on left
  \draw[very thick, black] (0.9, 0.0) -- (2.7, 0.0);
  \node[left, font=\footnotesize, align=right] at (0.85, 0.0) {$1s^2\;^1S_0$\\[-2pt]\scriptsize ($-24.59\;\mathrm{eV}$)};

  % Scale break
  \draw[black!60, thick] (0.7, 0.8) -- (1.0, 0.95) (0.7, 0.95) -- (1.0, 1.1);
  \draw[black!60, thick] (2.6, 0.8) -- (2.9, 0.95) (2.6, 0.95) -- (2.9, 1.1);

  \draw[very thick, black] (0.9, 2.5) -- (2.7, 2.5);
  \node[left, font=\footnotesize, align=right] at (0.85, 2.5) {$1s2s\;^1S_0$\\[-2pt]\scriptsize ($-3.97\;\mathrm{eV}$)};

  \draw[very thick, black] (0.9, 3.6) -- (2.7, 3.6);
  \node[left, font=\footnotesize, align=right] at (0.85, 3.6) {$1s2p\;^1P_1$\\[-2pt]\scriptsize ($-3.37\;\mathrm{eV}$)};

  \draw[thick, black] (0.9, 4.7) -- (2.7, 4.7);
  \node[left, font=\footnotesize] at (0.85, 4.7) {$1s3s\;^1S_0$};

  % Orthohelium levels (x = 5.9 to 7.7), labels on right
  \draw[very thick, black] (5.9, 1.9) -- (7.7, 1.9);
  \node[right, font=\footnotesize, align=left] at (7.75, 1.9) {$1s2s\;^3S_1$ (Metastable)\\[-2pt]\scriptsize ($-4.77\;\mathrm{eV}$)};

  \draw[very thick, black] (5.9, 3.0) -- (7.7, 3.0);
  \node[right, font=\footnotesize, align=left] at (7.75, 3.0) {$1s2p\;^3P_{0,1,2}$\\[-2pt]\scriptsize ($-3.62\;\mathrm{eV}$)};

  \draw[thick, black] (5.9, 4.35) -- (7.7, 4.35);
  \node[right, font=\footnotesize] at (7.75, 4.35) {$1s3s\;^3S_1$};

  % Forbidden note for 1s^2 triplet
  \node[draw=black!50, dashed, rounded corners=2pt, inner sep=3pt, font=\scriptsize, align=center] at (6.8, 0.25) {No $1s^2\;^3S_1$ state\\(Pauli exclusion)};

  % Forbidden intercombination arrow in wide open center
  \draw[<->, dashed, black!65] (2.75, 2.5) -- (5.85, 1.9) node[midway, fill=white, inner sep=1.5pt, sloped, font=\scriptsize] {$\Delta S=0$ forbidden};

  % Title
  \node[font=\small\bfseries] at (4.3, 7.15) {Helium Energy Levels: Exchange Splitting ($E_{\mathrm{triplet}} < E_{\mathrm{singlet}}$)};
\end{tikzpicture}
```

**GATE Exam Focus & Traps:**
- **Helium Ground-State Trap:** There is **no** $1\,^3S_1$ state in Helium—Pauli exclusion forces $1s^2$ to be purely $^1S_0$.
- **Hund's Rule 3 Half-Shell Trap:** For $p^2$ (Carbon, $<3$ electrons), ground state is $^3P_0$ ($J = |1-1| = 0$); for $p^4$ (Oxygen, $>3$ electrons), ground state is $^3P_2$ ($J = 1+1 = 2$).

**Logical Bridge:** Hund's third rule depends on the relative energy of different $J$ levels within a term—what physical interaction couples $\mathbf{L}$ and $\mathbf{S}$, and how do $L$–$S$ and $j$–$j$ coupling schemes work?

---

## Part 01 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Hydrogenic & Isotope | $\frac{1}{\lambda} = R_M Z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)$, $R_M = \frac{R_\infty}{1+m_e/M}$ | Heavier isotope $\implies$ larger $R_M$, shorter $\lambda$ | Thinking heavier isotopes emit longer wavelengths |
| Alkali & Quantum Defect | $E_{nl} = -\frac{R_\infty hc}{(n-\delta_l)^2}$, $n^* = n - \delta_l$ | $\delta_s > \delta_p > \delta_d > \delta_f \approx 0$ | Confusing Principal ($p\to s$) with Sharp ($s\to p$) |
| Many-Electron & Hund | $^{2S+1}L_J$; $\Psi_{\text{tot}}$ antisymmetric | $E_{\text{triplet}} < E_{\text{singlet}}$; $J=\lvert L-S\rvert$ ($<50\%$), $L+S$ ($>50\%$) | Placing a $1\,^3S_1$ state in Helium's $1s^2$ ground state |

> **Next Question (Leads to Part 02):** Where does the spin–orbit interaction $\hat{H}_{\text{SO}} \propto \hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ come from, and how do light and heavy atoms couple orbital and spin angular momenta differently?

---

## Part 02: Spin–Orbit Interaction: $L$–$S$ and $j$–$j$ Coupling Schemes
**Syllabus Keywords Covered:** Spin–orbit interaction (relativistic origin and Thomas precession factor $\frac{1}{2}$, spin–orbit Hamiltonian $\hat{H}_{\text{SO}} = \frac{1}{2m_e^2 c^2}\frac{1}{r}\frac{dV}{dr}\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}} = \xi(r)\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$, energy shift $\Delta E_{\text{SO}} = \frac{A}{2}[J(J+1) - L(L+1) - S(S+1)]$, $Z^4/n^3$ scaling in hydrogen-like atoms); $L$–$S$ (Russell–Saunders) coupling (valid for light/medium-$Z$ atoms where electrostatic repulsion $\gg$ spin–orbit coupling; $\mathbf{L} = \sum\mathbf{l}_i$, $\mathbf{S} = \sum\mathbf{s}_i$, $\mathbf{J} = \mathbf{L}+\mathbf{S}$; allowed terms for non-equivalent vs. equivalent electrons; Landé interval rule $\Delta E(J, J-1) = A J$; normal vs. inverted multiplets); $j$–$j$ coupling (valid for heavy atoms where spin–orbit coupling $\gg$ residual electrostatic repulsion; $\mathbf{j}_i = \mathbf{l}_i + \mathbf{s}_i$ then $\mathbf{J} = \sum\mathbf{j}_i$; term notation $(j_1, j_2)_J$; allowed $J$ values for equivalent vs. non-equivalent electrons; state-count conservation between $L$–$S$ and $j$–$j$ schemes).

> **Opening Question (From Previous Part):** Where does the spin–orbit interaction $\hat{H}_{\text{SO}} \propto \hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ come from, and how do light and heavy atoms couple orbital and spin angular momenta differently?

---

### 02.1 Spin–Orbit Interaction & Thomas Precession

**Guiding Question:** Why does an electron's spin feel an internal magnetic field from its own orbital motion, and why does relativity cut that naive interaction energy in half?

**Plain-Language Idea:**
In the electron's own rest frame, the positively charged nucleus orbits around it, creating an internal magnetic field $\mathbf{B}_{\text{int}}$ parallel to $\mathbf{L}$. The electron's spin magnetic moment $\boldsymbol{\mu}_s$ aligns with or against $\mathbf{B}_{\text{int}}$, splitting levels with different $J$. However, transforming from the accelerating electron rest frame back to the nuclear rest frame introduces a relativistic kinematic rotation called **Thomas precession**, which multiplies the naive interaction by exactly $\frac{1}{2}$.

**Core Math, Conditions & Limits:**
- **Internal Magnetic Field & Thomas Precession Factor ($\frac{1}{2}$):**
  In a central potential $V_{\text{pot}}(r)$ (potential energy $V(r) = -e\Phi(r)$, so electric field $\mathbf{E} = \frac{1}{e r}\frac{dV}{dr}\mathbf{r}$), an electron moving at velocity $\mathbf{v}$ sees a Lorentz-transformed magnetic field:

  $$
  \mathbf{B}_{\text{int}} = -\frac{\mathbf{v} \times \mathbf{E}}{c^2} = \frac{1}{e m_e c^2 r}\frac{dV}{dr}\,\mathbf{L}
  $$

  With spin magnetic moment $\hat{\boldsymbol{\mu}}_s = -g_s\frac{e}{2m_e}\hat{\mathbf{S}}$ ($g_s = 2$), the naive energy $-\hat{\boldsymbol{\mu}}_s\cdot\mathbf{B}_{\text{int}}$ is $\frac{1}{m_e^2 c^2 r}\frac{dV}{dr}\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$. Including the **Thomas precession factor of $\frac{1}{2}$** gives the exact **spin–orbit Hamiltonian**:

  $$
  \hat{H}_{\text{SO}} = \frac{1}{2 m_e^2 c^2}\frac{1}{r}\frac{dV}{dr}\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}} \equiv \xi(r)\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}
  $$

- **Energy Shift & Hydrogen-Like $Z^4/n^3$ Scaling:**
  Using $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}} = \frac{1}{2}(\hat{J}^2 - \hat{L}^2 - \hat{S}^2)$, first-order perturbation gives:

  $$
  \Delta E_{\text{SO}} = \frac{A}{2}\left[J(J+1) - L(L+1) - S(S+1)\right], \qquad A = \hbar^2\langle \xi(r) \rangle
  $$

  For a hydrogen-like Coulomb potential $V(r) = -\frac{Ze^2}{4\pi\varepsilon_0 r}$ ($\frac{1}{r}\frac{dV}{dr} = \frac{Ze^2}{4\pi\varepsilon_0 r^3}$) and using the expectation value $\left\langle \frac{1}{r^3} \right\rangle_{nl} = \frac{Z^3}{a_0^3 n^3 l(l + 1/2)(l + 1)}$ ($l > 0$):

  $$
  \Delta E_{\text{SO}} = \frac{R_\infty h c\,\alpha^2 Z^4}{2 n^3 l\left(l + \frac{1}{2}\right)(l + 1)}\left[j(j+1) - l(l+1) - s(s+1)\right] \propto \frac{Z^4}{n^3}
  $$

  where $\alpha = \frac{e^2}{4\pi\varepsilon_0\hbar c} \approx \frac{1}{137}$ is the fine-structure constant.
- **Validity & Limits:** For $l = 0$ ($s$-states), $\hat{\mathbf{L}} = \mathbf{0}$ so $\Delta E_{\text{SO}} = 0$ (no spin–orbit splitting in $s$-states). Note that $\Delta E_{\text{SO}} \propto Z^4/n^3$ grows rapidly with $Z$, explaining why spin–orbit dominates in heavy atoms!

**GATE Exam Focus & Traps:**
- **Thomas Factor-of-$1/2$ Trap:** Never omit the $\frac{1}{2}$ in $\hat{H}_{\text{SO}} = \frac{1}{2m_e^2 c^2}\frac{1}{r}\frac{dV}{dr}\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$; it comes directly from Thomas precession.
- **$Z^4/n^3$ Scaling Trap:** Hydrogenic spin–orbit splitting scales as **$Z^4 / n^3$** (compared to gross Bohr energy $\propto Z^2 / n^2$).

**Logical Bridge:** In multi-electron atoms, spin–orbit coupling competes with residual electrostatic repulsion between electrons—leading to $L$–$S$ coupling in light atoms and $j$–$j$ coupling in heavy atoms.

---

### 02.2 $L$–$S$ (Russell–Saunders) Coupling & Landé Interval Rule

**Guiding Question:** How do we find all allowed spectroscopic terms for equivalent vs. non-equivalent electrons in $L$–$S$ coupling, and how does the Landé interval rule test whether $L$–$S$ coupling holds?

**Plain-Language Idea:**
In light and medium-$Z$ atoms, electrostatic repulsion between valence electrons is much stronger than spin–orbit coupling. First, individual orbital momenta add to $\mathbf{L}$ and spins add to $\mathbf{S}$, splitting levels into terms $^{2S+1}L$. Then weak spin–orbit coupling splits each term into a fine-structure **multiplet** of $J$ levels, whose consecutive spacing is strictly proportional to the larger $J$ (**Landé interval rule**).

**Core Math, Conditions & Limits:**
- **Vector Coupling & Term Counting:**

  $$
  \mathbf{L} = \sum_i \mathbf{l}_i, \qquad \mathbf{S} = \sum_i \mathbf{s}_i, \qquad \mathbf{J} = \mathbf{L} + \mathbf{S}
  $$

  Number of $J$ levels in a term is $(2S + 1)$ if $L \ge S$, or $(2L + 1)$ if $S > L$.
- **Non-Equivalent Electrons (e.g., $np\,n'p$, $n \neq n'$):** No Pauli restriction between different shells; all combinations of $S \in \{0, 1\}$ and $L \in \{0, 1, 2\}$ are allowed $\implies$ **6 terms**: $^1S_0, {}^1P_1, {}^1D_2, {}^3S_1, {}^3P_{0,1,2}, {}^3D_{1,2,3}$ (total microstates $= 1+3+5+3+9+15 = 36 = 6\times 6$).
- **Equivalent Electrons (e.g., $np^2$ or $nd^2$, Same $n$ and $l$):**
  Pauli exclusion forbids two electrons from having identical $(m_l, m_s)$, eliminating half the terms!
  - Total microstates for $k$ equivalent electrons in subshell $l$: $\binom{2(2l+1)}{k}$ (for $p^2$: $\binom{6}{2} = 15$; for $d^2$: $\binom{10}{2} = 45$).
  - **Shortcut for two equivalent electrons ($l^2$):** Allowed $^{2S+1}L$ terms satisfy **$L + S = \text{even}$**!
    - **$p^2$ ($l=1$, 15 states):** $^1S_0, {}^1D_2, {}^3P_{0,1,2}$ (check: $1 + 5 + 9 = 15$; $^1P, {}^3S, {}^3D$ are forbidden!).
    - **$d^2$ ($l=2$, 45 states):** $^1S, {}^1D, {}^1G, {}^3P, {}^3F$.
  - Closed subshells ($s^2, p^6, d^{10}$) always form $^1S_0$ ($L=0, S=0, J=0$). Particle–hole symmetry: $p^4$ has the exact same terms as $p^2$; $d^8$ has the same terms as $d^2$ (with inverted multiplets).
- **Landé Interval Rule:** From $\Delta E_{\text{SO}}(J) = \frac{A}{2}[J(J+1) - L(L+1) - S(S+1)]$, the gap between adjacent $J$ and $J - 1$ levels is:

  $$
  \Delta E(J, J - 1) = E_J - E_{J-1} = A J
  $$

  - **Normal multiplet ($A > 0$, less than half-filled subshell):** Lowest $J$ lies lowest; ratios for $^3P_{0,1,2}$ are $\Delta E_{2,1} : \Delta E_{1,0} = 2 : 1$; for $^4D_{1/2,3/2,5/2,7/2}$, $7 : 5 : 3$.
  - **Inverted multiplet ($A < 0$, more than half-filled subshell):** Highest $J$ lies lowest (e.g., Oxygen $2p^4$ has $^3P_2$ below $^3P_1$ below $^3P_0$).
- **Validity & Limits:** Breakdown of the Landé interval rule signals the transition away from pure $L$–$S$ coupling toward $j$–$j$ coupling in heavier atoms.

**GATE Exam Focus & Traps:**
- **$L + S = \text{even}$ Shortcut Trap:** Works cleanly for **two equivalent** electrons ($p^2, d^2, f^2$); for $p^3$ ($\binom{6}{3}=20$ states), allowed terms are $^4S^\circ_{3/2}, {}^2D^\circ_{3/2,5/2}, {}^2P^\circ_{1/2,3/2}$ ($4+10+6=20$).
- **Interval Ratio Trap:** Always label consecutive gaps by the **larger** $J$ value of each pair ($E_J - E_{J-1} = AJ$), not the smaller $J-1$.

**Logical Bridge:** What happens in very heavy atoms ($Z \gtrsim 70$) where $\hat{H}_{\text{SO}} \propto Z^4$ overtakes electrostatic repulsion, flipping the coupling order completely?

---

### 02.3 $j$–$j$ Coupling & State-Count Conservation

**Guiding Question:** How are angular momenta coupled in heavy atoms ($j$–$j$ scheme), and why must the total number of $(J, M_J)$ states match the $L$–$S$ scheme?

**Plain-Language Idea:**
In heavy atoms (such as $\text{Pb}$ or $\text{Hg}$), each electron's own spin–orbit interaction is stronger than the electrostatic repulsion between different electrons. So each electron first locks its own $\mathbf{l}_i$ and $\mathbf{s}_i$ into $\mathbf{j}_i$, and then residual electrostatic forces couple the individual $\mathbf{j}_i$'s into total $\mathbf{J}$. Regardless of coupling strength, changing the coupling scheme only regroups the same quantum states—so the total number of levels for every $J$ is strictly conserved!

**Core Math, Conditions & Limits:**
- **Coupling Hierarchy & Term Notation $(j_1, j_2)_J$:**
  1. Couple each electron: $\mathbf{j}_i = \mathbf{l}_i + \mathbf{s}_i$ ($j_i = l_i \pm 1/2$; lower $j_i = l_i - 1/2$ lies lower in energy).
  2. Couple individual $j_i$'s: $\mathbf{J} = \sum_i \mathbf{j}_i$, with $J \in \{|j_1 - j_2|, \dots, j_1 + j_2\}$ for two electrons.
  - Notation: $(j_1, j_2)_J$ (e.g., $(1/2, 3/2)_1, (1/2, 3/2)_2$).
- **Non-Equivalent vs. Equivalent Electrons:**
  - **Non-equivalent ($np\,n'p$, e.g., $4p\,5p$):** $j_1 \in \{1/2, 3/2\}$, $j_2 \in \{1/2, 3/2\}$:
    - $(1/2, 1/2) \to J = 0, 1$ (2 levels)
    - $(1/2, 3/2) \to J = 1, 2$ (2 levels)
    - $(3/2, 1/2) \to J = 1, 2$ (2 levels)
    - $(3/2, 3/2) \to J = 0, 1, 2, 3$ (4 levels)
    Total: $10$ levels ($J=0$ twice, $J=1$ thrice, $J=2$ thrice, $J=3$ once; $\sum(2J+1) = 36$ states—identical to $L$–$S$!).
  - **Equivalent ($np^2$, e.g., $\text{Pb}\;6p^2$):** Pauli exclusion restricts states:
    - **If $j_1 \neq j_2$** [e.g., $(1/2, 3/2)$]: electrons are in distinct $j$-subshells, so all $J = 1, 2$ are allowed.
    - **If $j_1 = j_2$** [e.g., $(1/2)^2$ or $(3/2)^2$]: only **even $J$** values are allowed ($J = 0, 2, \dots, 2j - 1$)!
      - $(1/2, 1/2) \to J = 0$ (1 state).
      - $(1/2, 3/2) \to J = 1, 2$ ($3+5=8$ states).
      - $(3/2, 3/2) \to J = 0, 2$ ($1+5=6$ states).
      Total: $5$ levels ($J=0$ twice, $J=1$ once, $J=2$ twice; $1+8+6 = 15$ states—exact match to $^1S_0, {}^1D_2, {}^3P_{0,1,2}$!).
- **Validity & Limits:** Pure $L$–$S$ and pure $j$–$j$ are ideal limits; Group-14 elements ($\text{C, Si, Ge, Sn, Pb}$) show a smooth transition from $L$–$S$ ($\text{C, Si}$) to $j$–$j$ ($\text{Pb}$).

```latex
% Required: \usepackage{tikz}
\begin{tikzpicture}[scale=0.92, transform shape]
  % Column titles
  \node[font=\small\bfseries] at (1.0, 5.7) {$L$–$S$ Coupling};
  \node[font=\small\bfseries] at (4.5, 5.7) {Intermediate};
  \node[font=\small\bfseries] at (8.0, 5.7) {$j$–$j$ Coupling};

  % L-S levels (left: x = 0.2 to 1.8)
  \draw[very thick, black] (0.2, 0.5) -- (1.8, 0.5); \node[left, font=\small] at (0.15, 0.5) {$^3P_0$};
  \draw[very thick, black] (0.2, 1.2) -- (1.8, 1.2); \node[left, font=\small] at (0.15, 1.2) {$^3P_1$};
  \draw[very thick, black] (0.2, 2.1) -- (1.8, 2.1); \node[left, font=\small] at (0.15, 2.1) {$^3P_2$};
  \draw[very thick, black] (0.2, 3.5) -- (1.8, 3.5); \node[left, font=\small] at (0.15, 3.5) {$^1D_2$};
  \draw[very thick, black] (0.2, 4.9) -- (1.8, 4.9); \node[left, font=\small] at (0.15, 4.9) {$^1S_0$};

  % j-j levels (right: x = 7.2 to 8.8)
  \draw[very thick, black] (7.2, 0.6) -- (8.8, 0.6); \node[right, font=\small] at (8.85, 0.6) {$(1/2, 1/2)_0$};
  \draw[very thick, black] (7.2, 2.1) -- (8.8, 2.1); \node[right, font=\small] at (8.85, 2.1) {$(1/2, 3/2)_1$};
  \draw[very thick, black] (7.2, 2.8) -- (8.8, 2.8); \node[right, font=\small] at (8.85, 2.8) {$(1/2, 3/2)_2$};
  \draw[very thick, black] (7.2, 4.0) -- (8.8, 4.0); \node[right, font=\small] at (8.85, 4.0) {$(3/2, 3/2)_2$};
  \draw[very thick, black] (7.2, 4.9) -- (8.8, 4.9); \node[right, font=\small] at (8.85, 4.9) {$(3/2, 3/2)_0$};

  % Correlation lines (conserving J)
  \draw[thick, dashed, black!75] (1.8, 0.5) -- (7.2, 0.6) node[midway, below, sloped, font=\scriptsize] {$J=0$};
  \draw[thick, black]            (1.8, 1.2) -- (7.2, 2.1) node[midway, below, sloped, font=\scriptsize] {$J=1$};
  \draw[thick, densely dotted, black!80] (1.8, 2.1) -- (7.2, 2.8) node[midway, below, sloped, font=\scriptsize] {$J=2$};
  \draw[thick, densely dotted, black!80] (1.8, 3.5) -- (7.2, 4.0) node[midway, above, sloped, font=\scriptsize] {$J=2$};
  \draw[thick, dashed, black!75] (1.8, 4.9) -- (7.2, 4.9) node[midway, above, font=\scriptsize] {$J=0$};

  % Total state count note
  \node[draw=black!50, rounded corners=2pt, inner sep=3pt, font=\footnotesize] at (4.5, -0.25) {Total microstates conserved: $\sum (2J+1) = 15$ in both schemes};

  % Title
  \node[font=\small\bfseries] at (4.5, 6.35) {$p^2$ Correlation Diagram: $L$–$S$ to $j$–$j$ Coupling};
\end{tikzpicture}
```

**GATE Exam Focus & Traps:**
- **Equivalent $j$–$j$ Even-$J$ Rule:** For two equivalent electrons with $j_1 = j_2 = j$, **only even $J$** ($0, 2, \dots, 2j-1$) survive Pauli exclusion (so $(3/2)^2$ gives $J=0, 2$, never $J=1, 3$).
- **State-Count Conservation Trap:** You can always cross-check your $L$–$S$ or $j$–$j$ term list by checking that $\sum (2J+1)$ and the count of each $J$ value match identically!

**Logical Bridge:** Now that we have spin–orbit coupling, let us zoom in on the complete relativistic **fine structure** of hydrogen and the much tinier **hyperfine structure** caused by the atomic nucleus itself.

---

## Part 02 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Spin–Orbit & Thomas | $\hat{H}_{\text{SO}} = \frac{1}{2m_e^2 c^2}\frac{1}{r}\frac{dV}{dr}\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ | $\Delta E_{\text{SO}} \propto \frac{Z^4}{n^3}$; zero for $l=0$ | Dropping Thomas $\frac{1}{2}$ or $Z^4/n^3$ scaling |
| $L$–$S$ Coupling | $\Delta E(J, J-1) = A J$ (Landé rule) | $l^2$ equivalent: $L+S = \text{even}$ only | Using $p^2$ non-equivalent terms ($^1P,^3S,^3D$) |
| $j$–$j$ Coupling | $\mathbf{j}_i = \mathbf{l}_i + \mathbf{s}_i$, $\mathbf{J} = \sum\mathbf{j}_i$ | Equivalent $(j)^2 \implies$ even $J$ only | Allowing odd $J$ in $(3/2, 3/2)$ for $p^2$ |

> **Next Question (Leads to Part 03):** Which three relativistic terms combine to form the fine structure of hydrogen, and how does the magnetic and electric interaction with the nucleus split levels even further into hyperfine structure?

---

## Part 03: Fine and Hyperfine Structures
**Syllabus Keywords Covered:** Fine structure of hydrogen-like atoms (three $\mathcal{O}(\alpha^2)$ relativistic corrections: relativistic kinetic energy $\hat{H}_{\text{rel}} = -\frac{p^4}{8m_e^3 c^2}$, spin–orbit coupling $\hat{H}_{\text{SO}}$, and Darwin term $\hat{H}_D = \frac{\pi\hbar^2}{2m_e^2 c^2}\frac{Ze^2}{4\pi\varepsilon_0}\delta(\mathbf{r})$ nonzero only for $s$-states; combined Dirac fine-structure formula $E_{nj} = E_n\left[1 + \frac{(Z\alpha)^2}{n^2}\left(\frac{n}{j+1/2} - \frac{3}{4}\right)\right]$ depending only on $n$ and $j$; Lamb shift lifting $2s_{1/2}$–$2p_{1/2}$ degeneracy; alkali doublet splitting e.g. Na $D_1, D_2$ lines); Hyperfine structure (nuclear magnetic dipole $\boldsymbol{\mu}_I = g_I\mu_N\mathbf{I}/\hbar$ and nuclear electric quadrupole moment for $I \ge 1, J \ge 1$; total angular momentum $\mathbf{F} = \mathbf{I} + \mathbf{J}$ with $\lvert I-J\rvert \le F \le I+J$; magnetic dipole shift $\Delta E_{\text{HF}} = \frac{A_{\text{HF}}}{2}[F(F+1)-I(I+1)-J(J+1)]$; hyperfine interval rule $\Delta E(F,F-1) = A_{\text{HF}}F$; Fermi contact term for $s$-electrons; level counting $2I+1$ if $J\ge I$ or $2J+1$ if $I > J$; $21\text{ cm}$ / $1420\text{ MHz}$ hydrogen $F=1\to 0$ transition).

> **Opening Question (From Previous Part):** Which three relativistic terms combine to form the fine structure of hydrogen, and how does the magnetic and electric interaction with the nucleus split levels even further into hyperfine structure?

---

### 03.1 Fine Structure of Hydrogen-Like Atoms & Alkali Doublets

**Guiding Question:** Why do relativistic kinetic energy, spin–orbit coupling, and the Darwin term merge into a single Dirac formula that depends only on $n$ and $j$, and why do $2s_{1/2}$ and $2p_{1/2}$ still split slightly?

**Plain-Language Idea:**
Expanding the relativistic Dirac equation for an electron in a Coulomb field to order $\alpha^2$ ($\sim 10^{-4}$) produces three corrections: (1) relativistic mass/kinetic correction, (2) spin–orbit coupling (for $l > 0$), and (3) the **Darwin term**, a smeared-out "zitterbewegung" contact interaction at the nucleus that affects **only $s$-states** ($l=0$). Remarkably, when you add all three together in hydrogen, the $l$-dependence cancels out completely, leaving $E_{nj}$ dependent only on $n$ and $j$—until quantum electrodynamics (QED) lifts the remaining $2s_{1/2}$–$2p_{1/2}$ degeneracy (**Lamb shift**).

**Core Math, Conditions & Limits:**
- **Three $\mathcal{O}(\alpha^2)$ Relativistic Corrections:**
  1. **Relativistic Kinetic Energy:** Expanding $\sqrt{p^2 c^2 + m_e^2 c^4} - m_e c^2 = \frac{p^2}{2m_e} - \frac{p^4}{8m_e^3 c^2} + \dots$:

     $$
     \hat{H}_{\text{rel}} = -\frac{\hat{p}^4}{8 m_e^3 c^2} \implies \Delta E_{\text{rel}} = \frac{E_n (Z\alpha)^2}{n^2}\left(\frac{n}{l + 1/2} - \frac{3}{4}\right) \quad (\text{always negative})
     $$

  2. **Spin–Orbit Coupling ($l > 0$):** $\hat{H}_{\text{SO}} = \frac{1}{2m_e^2 c^2}\frac{1}{r}\frac{dV}{dr}\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ (gives $0$ for $l=0$).
  3. **Darwin Term ($l = 0$ only):** Rapid quantum jitter (zitterbewegung) smears the electron over a Compton wavelength $\hbar/(m_e c)$:

     $$
     \hat{H}_D = \frac{\pi\hbar^2}{2 m_e^2 c^2}\left(\frac{Ze^2}{4\pi\varepsilon_0}\right)\delta(\mathbf{r}) \implies \Delta E_D = \frac{\pi\hbar^2}{2m_e^2 c^2}\frac{Ze^2}{4\pi\varepsilon_0}|\psi_{nl0}(0)|^2 = -E_n\frac{(Z\alpha)^2}{n}\delta_{l,0}
     $$

     Non-zero **only** for $s$-states ($l=0$), because $|\psi_{nl}(0)|^2 = 0$ for $l \ge 1$.
- **Combined Dirac Fine-Structure Formula:** Adding $\Delta E_{\text{rel}} + \Delta E_{\text{SO}} + \Delta E_D$ gives the exact $\mathcal{O}(\alpha^2)$ result for **all** $l$ (including $l=0$):

  $$
  E_{nj} = E_n\left[1 + \frac{(Z\alpha)^2}{n^2}\left(\frac{n}{j + \frac{1}{2}} - \frac{3}{4}\right)\right] \qquad \left(E_n = -\frac{13.6\,Z^2}{n^2}\text{ eV}\right)
  $$

  Notice $E_{nj}$ depends **only** on $n$ and $j$, so $2s_{1/2}$ and $2p_{1/2}$ are degenerate in Dirac theory ($j = 1/2$ lies below $j = 3/2$!).
- **Lamb Shift (QED Effect):** Interaction of the electron with vacuum electromagnetic fluctuations and virtual $e^- e^+$ pairs shifts $2s_{1/2}$ **upward** relative to $2p_{1/2}$ by $\sim 1057\text{ MHz}$ ($\approx 4.37\times 10^{-6}\text{ eV}$).
- **Alkali Doublet Splitting (e.g., Sodium $D_1, D_2$ Lines):**
  In alkalis, the valence $3s$ state ($l=0$) is unsplit ($3\,^2S_{1/2}$), while $3p$ ($l=1$) splits by spin–orbit coupling into $3\,^2P_{1/2}$ (lower) and $3\,^2P_{3/2}$ (higher):
  - **$D_1$ line:** $3\,^2P_{1/2} \to 3\,^2S_{1/2}$ ($589.6\text{ nm}$, longer $\lambda$, lower energy).
  - **$D_2$ line:** $3\,^2P_{3/2} \to 3\,^2S_{1/2}$ ($589.0\text{ nm}$, shorter $\lambda$, higher energy, $2\times$ statistical weight).
- **Validity & Limits:** Fine-structure splitting scales as $(Z\alpha)^2 |E_n| \propto \frac{Z^4}{n^3}$; for $Z=1, n=2$, $\Delta E(2p_{3/2} - 2p_{1/2}) = \frac{13.6\alpha^2}{16} \approx 4.53\times 10^{-5}\text{ eV}$ ($\approx 0.365\text{ cm}^{-1}$).

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.95, transform shape, >=Stealth]
  % Stage labels
  \node[font=\small\bfseries, align=center] at (1.0, 5.2) {Bohr\\[-2pt]\footnotesize (Gross)};
  \node[font=\small\bfseries, align=center] at (4.4, 5.2) {Dirac\\[-2pt]\footnotesize (Fine Structure)};
  \node[font=\small\bfseries, align=center] at (8.0, 5.2) {QED\\[-2pt]\footnotesize (Lamb Shift)};

  % Bohr level
  \draw[very thick, black] (0.2, 2.8) -- (1.8, 2.8);
  \node[left, font=\small] at (0.15, 2.8) {$E_2$};

  % Connecting dashed lines Bohr -> Dirac
  \draw[dotted, black!60] (1.8, 2.8) -- (3.5, 4.0);
  \draw[dotted, black!60] (1.8, 2.8) -- (3.5, 1.3);

  % Dirac levels
  \draw[very thick, black] (3.5, 4.0) -- (5.3, 4.0);
  \node[above, font=\footnotesize] at (4.4, 4.05) {$2p_{3/2}$ ($j=3/2$)};

  \draw[very thick, black] (3.5, 1.3) -- (5.3, 1.3);
  \node[below, font=\footnotesize] at (4.4, 1.22) {$2s_{1/2},\; 2p_{1/2}$ (deg.)};

  % Dirac splitting arrow
  \draw[<->, black!80] (4.4, 1.35) -- (4.4, 3.95) node[midway, fill=white, inner sep=2pt, font=\footnotesize] {$10.95\;\mathrm{GHz}$};

  % Connecting dashed lines Dirac -> QED
  \draw[dotted, black!60] (5.3, 4.0) -- (7.1, 4.0);
  \draw[dotted, black!60] (5.3, 1.3) -- (7.1, 1.9);
  \draw[dotted, black!60] (5.3, 1.3) -- (7.1, 1.1);

  % QED levels
  \draw[very thick, black] (7.1, 4.0) -- (8.9, 4.0);
  \node[right, font=\small] at (8.95, 4.0) {$2p_{3/2}$};

  \draw[very thick, black] (7.1, 1.9) -- (8.9, 1.9);
  \node[right, font=\small] at (8.95, 1.9) {$2s_{1/2}$};

  \draw[very thick, black] (7.1, 1.1) -- (8.9, 1.1);
  \node[right, font=\small] at (8.95, 1.1) {$2p_{1/2}$};

  % Lamb shift arrow
  \draw[<->, black!80] (8.0, 1.15) -- (8.0, 1.85);
  \node[right, font=\footnotesize] at (8.95, 1.5) {\scriptsize Lamb: $1057\;\mathrm{MHz}$};

  % Title
  \node[font=\small\bfseries] at (4.8, 6.0) {Hydrogen $n=2$ Fine Structure \& QED Lamb Shift (Not to Scale)};
\end{tikzpicture}
```

**GATE Exam Focus & Traps:**
- **Darwin Term Trap:** $\hat{H}_D \propto \delta(\mathbf{r})$ affects **only $s$-states ($l=0$)**, precisely filling in the $l=0$ gap where $\hat{H}_{\text{SO}} = 0$ so Dirac's $E_{nj}$ formula holds for all $l$.
- **Na $D_1$ vs. $D_2$ Trap:** $D_1$ ($589.6\text{ nm}$) comes from $J = 1/2 \to 1/2$ (smaller $\Delta E$, longer $\lambda$), while $D_2$ ($589.0\text{ nm}$) comes from $J = 3/2 \to 1/2$ (larger $\Delta E$, shorter $\lambda$).

**Logical Bridge:** Zooming in ~1000 times finer than fine structure reveals **hyperfine structure**, caused by the spin and shape of the atomic nucleus itself.

---

### 03.2 Hyperfine Structure & The $21\text{ cm}$ Hydrogen Line

**Guiding Question:** How does the nuclear magnetic moment (and quadrupole moment) split atomic levels into hyperfine multiplets, and how does this create the famous $21\text{ cm}$ astrophysical hydrogen line?

**Plain-Language Idea:**
An atomic nucleus with spin $I \neq 0$ acts like a tiny bar magnet ($\boldsymbol{\mu}_I \propto \mathbf{I}$) sitting inside the magnetic field generated by the surrounding electrons. Coupling nuclear spin $\mathbf{I}$ with total electronic angular momentum $\mathbf{J}$ forms total atomic angular momentum $\mathbf{F} = \mathbf{I} + \mathbf{J}$, splitting each fine-structure $J$-level into closely spaced **hyperfine levels** (roughly $m_e/M_p \sim 1/1836$ smaller than fine structure). For $s$-electrons, the dominant interaction is the **Fermi contact** overlap right at $r = 0$, which splits the hydrogen $1s$ ground state into $F=1$ and $F=0$—emitting the $21\text{ cm}$ radio line.

**Core Math, Conditions & Limits:**
- **Nuclear Magnetic Dipole & Electric Quadrupole Moments:**

  $$
  \boldsymbol{\mu}_I = g_I \mu_N \frac{\mathbf{I}}{\hbar}, \qquad \mu_N = \frac{e\hbar}{2m_p} \approx \frac{\mu_B}{1836}
  $$

  where $g_I$ is the nuclear $g$-factor and $\mu_N$ is the nuclear magneton. Nuclei with **$I \ge 1$** (and electronic states with **$J \ge 1$**) also have a nuclear electric quadrupole moment $Q$, adding a smaller quadrupole term that breaks the magnetic interval rule.
- **Total Angular Momentum $\mathbf{F} = \mathbf{I} + \mathbf{J}$ & Level Counting:**

  $$
  F \in \{|I - J|,\; |I - J| + 1,\; \dots,\; I + J\}
  $$

  Number of hyperfine levels from a single $J$-level is **$\min(2I+1, 2J+1)$**: i.e., **$2I + 1$ if $J \ge I$**, and **$2J + 1$ if $I > J$**.
- **Magnetic Dipole Shift & Hyperfine Interval Rule:**
  From $\hat{H}_{\text{HF}} = A_{\text{HF}}\,\hat{\mathbf{I}}\cdot\hat{\mathbf{J}} / \hbar^2$:

  $$
  \Delta E_{\text{HF}} = \frac{A_{\text{HF}}}{2}\left[F(F+1) - I(I+1) - J(J+1)\right], \qquad \Delta E(F, F - 1) = A_{\text{HF}} F
  $$

  Notice the exact **hyperfine interval rule**: $\Delta E(F, F-1) \propto F$ (analogous to Landé's $J$-rule).
- **Fermi Contact Term ($s$-Electrons, $l=0$) & $21\text{ cm}$ Hydrogen Line:**
  For $s$-electrons, the orbital field vanishes, leaving the contact interaction at the nucleus:

  $$
  \hat{H}_{\text{contact}} = \frac{2\mu_0}{3} g_e \mu_B g_I \mu_N |\psi_s(0)|^2 \frac{\hat{\mathbf{I}}\cdot\hat{\mathbf{S}}}{\hbar^2}
  $$

  For ground-state hydrogen ($1\,^2S_{1/2}$: $J = S = 1/2$, proton $I = 1/2$):
  - $F = 1$ (triplet, parallel spins, higher energy: $+\frac{1}{4}A_{\text{HF}}$) and $F = 0$ (singlet, antiparallel spins, lower energy: $-\frac{3}{4}A_{\text{HF}}$).
  - Splitting $\Delta E = A_{\text{HF}} \approx 5.87 \times 10^{-6}\text{ eV}$, corresponding to frequency **$\nu = 1420.4\text{ MHz}$** and wavelength **$\lambda = \frac{c}{\nu} \approx 21.1\text{ cm}$** (an M1 magnetic dipole transition).
- **Validity & Limits:** Nuclear electric quadrupole interaction vanishes identically whenever $I = 0, 1/2$ OR $J = 0, 1/2$ (spherical charge/field symmetry).

**GATE Exam Focus & Traps:**
- **Level-Count Trap:** Always count hyperfine sublevels as **$2\min(I, J) + 1$**—not always $2I+1$ (e.g., for $J = 1/2$ and $I = 3/2$, there are only $2(1/2)+1 = 2$ levels: $F=1, 2$, not $4$!).
- **Quadrupole Condition Trap:** Quadrupole hyperfine splitting requires **both** $I \ge 1$ **and** $J \ge 1$.

**Logical Bridge:** So far we have studied isolated atoms in zero external field; what happens to atomic energy levels and spectral lines when we place an atom inside an external magnetic field $\mathbf{B}$ or electric field $\boldsymbol{\mathcal{E}}$?

---

## Part 03 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Hydrogen Fine Structure | $E_{nj} = E_n\left[1 + \frac{(Z\alpha)^2}{n^2}\left(\frac{n}{j+1/2} - \frac{3}{4}\right)\right]$ | Darwin term $\hat{H}_D \neq 0$ for $l=0$ only; Lamb lifts $2s_{1/2}$–$2p_{1/2}$ | Thinking $\hat{H}_D$ acts on $p, d$ states or $2s_{1/2} = 2p_{1/2}$ in QED |
| Hyperfine Structure | $\Delta E_{\text{HF}} = \frac{A_{\text{HF}}}{2}[F(F+1)-I(I+1)-J(J+1)]$, $\Delta E(F,F-1) = A_{\text{HF}}F$ | Levels $= \min(2I+1, 2J+1)$; $21\text{ cm}$ ($1420\text{ MHz}$) for H $1s$ | Using $2I+1$ when $J < I$, or expecting quadrupole for $I=1/2$ |

> **Next Question (Leads to Part 04):** How do external magnetic fields (Zeeman and Paschen–Back effects) and external electric fields (linear and quadratic Stark effects) split atomic spectral lines?

---

## Part 04: Zeeman, Paschen–Back, and Stark Effects
**Syllabus Keywords Covered:** Normal Zeeman effect (singlet states $S=0 \implies g_J=1$ in $\mathbf{B}=B\hat{z}$, $\hat{H}_Z = \frac{\mu_B B}{\hbar}\hat{L}_z$, $\Delta E = m_l\mu_B B$, Lorentz triplet $\pi$ unshifted and $\sigma^\pm$ shifted by $\pm\frac{eB}{4\pi m_e}$, polarization in transverse vs. longitudinal observation); Anomalous Zeeman effect (weak field $\mu_B B \ll \Delta E_{\text{SO}}$ with $S \neq 0$, Landé $g$-factor $g_J = 1 + \frac{J(J+1)+S(S+1)-L(L+1)}{2J(J+1)}$, $\Delta E = g_J m_J\mu_B B$, selection rules $\Delta m_J = 0, \pm 1$, counting split components e.g. Na $D_1 \to 4$, $D_2 \to 6$); Paschen–Back effect (strong field $\mu_B B \gg \Delta E_{\text{SO}}$ breaking $\mathbf{L}$–$\mathbf{S}$ coupling, $\Delta E = (m_L + 2m_S)\mu_B B + A m_L m_S$, $\Delta m_L = 0,\pm 1, \Delta m_S = 0$, restoring 3-line Lorentz triplet); Stark effect (static electric field $\mathcal{E}\hat{z}$, $\hat{H}_S = e\mathcal{E}z$; linear Stark effect in degenerate H $n=2$ mixing $|200\rangle$ and $|210\rangle$ with shifts $\pm 3ea_0\mathcal{E}$ while $|21,\pm 1\rangle$ unshifted; quadratic Stark effect in non-degenerate ground states $\Delta E^{(2)} = -\frac{1}{2}\alpha_p\mathcal{E}^2$, H $1s$ polarizability $\alpha_p = \frac{9}{2}\cdot 4\pi\varepsilon_0 a_0^3$).

> **Opening Question (From Previous Part):** How do external magnetic fields (Zeeman and Paschen–Back effects) and external electric fields (linear and quadratic Stark effects) split atomic spectral lines?

---

### 04.1 Normal Zeeman Effect & Polarization

**Guiding Question:** Why do spin-singlet ($S = 0$) atoms split into exactly three equally spaced spectral lines in a magnetic field, and why does the central $\pi$ line disappear when viewed parallel to $\mathbf{B}$?

**Plain-Language Idea:**
When an atom has zero total spin ($S = 0$, as in parahelium or group-2 singlets), its magnetic moment comes purely from orbital motion ($\boldsymbol{\mu}_L = -\frac{e}{2m_e}\mathbf{L}$). A magnetic field $\mathbf{B} = B\hat{z}$ splits every $L$-level into $(2L+1)$ equally spaced sublevels separated by $\mu_B B$. Because *both* upper and lower levels share the exact same spacing $\mu_B B$, all allowed transitions ($\Delta m_l = 0, \pm 1$) collapse onto just **three** distinct frequencies—the **Lorentz triplet**.

**Core Math, Conditions & Limits:**
- **Zeeman Hamiltonian & Energy Shift ($S = 0 \implies J = L, g_J = 1$):**
  From $U = -\hat{\boldsymbol{\mu}}_L\cdot\mathbf{B}$ with $\hat{\boldsymbol{\mu}}_L = -\frac{e}{2m_e}\hat{\mathbf{L}}$ and $\mu_B = \frac{e\hbar}{2m_e}$:

  $$
  \hat{H}_Z = \frac{\mu_B B}{\hbar}\hat{L}_z \implies \Delta E = m_l \mu_B B, \qquad m_l \in \{-l, \dots, +l\}
  $$

- **Lorentz Triplet & Selection Rules ($\Delta m_l = 0, \pm 1$):**
  For any singlet transition $(L', m_l') \to (L, m_l)$ with $\Delta m_l = m_l' - m_l$:
  - **$\pi$-component ($\Delta m_l = 0$):** Unshifted ($\Delta\nu = 0$, $\nu = \nu_0$).
  - **$\sigma^\pm$-components ($\Delta m_l = \pm 1$):** Shifted by $\Delta E = \pm \mu_B B$, giving frequency and wavelength shifts:

    $$
    \Delta\nu_L = \pm\frac{\mu_B B}{h} = \pm\frac{e B}{4\pi m_e}, \qquad |\Delta\lambda| = \frac{\lambda^2}{c}\Delta\nu_L = \frac{e B \lambda^2}{4\pi m_e c}
    $$

- **Polarization in Transverse vs. Longitudinal Observation:**
  - **Transverse ($\perp \mathbf{B}$):** All **3 lines** ($\sigma^-, \pi, \sigma^+$) are visible and **linearly (plane) polarized**—$\pi$ polarized $\parallel \mathbf{B}$, $\sigma^\pm$ polarized $\perp \mathbf{B}$.
  - **Longitudinal ($\parallel \mathbf{B}$):** An oscillating dipole along $\mathbf{B}$ ($\pi$, $\Delta m_l = 0$) does **not** radiate along its own axis, so only **2 circularly polarized $\sigma^\pm$ lines** are observed!
- **Validity & Limits:** Normal Zeeman splitting occurs strictly for $S = 0$ singlet transitions (regardless of field strength, provided $\mu_B B \ll$ Coulomb term gaps).

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.84, transform shape, >=Stealth]
  % Left: Energy-level transitions
  \node[font=\small\bfseries] at (2.8, 6.35) {$^1D_2 \to {}^1P_1$: $9$ Transitions $\to 3$ Lines};

  % Upper ^1D_2 (5 sublevels)
  \node[left, font=\small] at (0.3, 4.6) {$^1D_2$};
  \foreach \m/\y in {2/5.4, 1/5.0, 0/4.6, -1/4.2, -2/3.8} {
    \draw[thick, black] (0.5, \y) -- (5.1, \y);
    \node[right, font=\scriptsize] at (5.15, \y) {$m_l = \m$};
  }

  % Lower ^1P_1 (3 sublevels)
  \node[left, font=\small] at (0.3, 1.5) {$^1P_1$};
  \foreach \m/\y in {1/1.9, 0/1.5, -1/1.1} {
    \draw[thick, black] (0.5, \y) -- (5.1, \y);
    \node[right, font=\scriptsize] at (5.15, \y) {$m_l = \m$};
  }

  % Spacing bracket on left
  \draw[<->, black!70] (0.3, 5.0) -- (0.3, 5.4) node[midway, left, font=\scriptsize] {$\mu_B B$};

  % sigma+ transitions (Delta m_l = +1, higher energy)
  \draw[->, thick, black] (0.8, 5.4) -- (0.8, 1.9);
  \draw[->, thick, black] (1.15, 5.0) -- (1.15, 1.5);
  \draw[->, thick, black] (1.5, 4.6) -- (1.5, 1.1);
  \node[font=\footnotesize] at (1.15, 0.55) {$\sigma^+$ ($+1$)};

  % pi transitions (Delta m_l = 0, unshifted)
  \draw[->, thick, dashed, black!75] (2.45, 5.0) -- (2.45, 1.9);
  \draw[->, thick, dashed, black!75] (2.8, 4.6) -- (2.8, 1.5);
  \draw[->, thick, dashed, black!75] (3.15, 4.2) -- (3.15, 1.1);
  \node[font=\footnotesize] at (2.8, 0.55) {$\pi$ ($0$)};

  % sigma- transitions (Delta m_l = -1, lower energy)
  \draw[->, thick, densely dotted, black!75] (4.1, 4.6) -- (4.1, 1.9);
  \draw[->, thick, densely dotted, black!75] (4.45, 4.2) -- (4.45, 1.5);
  \draw[->, thick, densely dotted, black!75] (4.8, 3.8) -- (4.8, 1.1);
  \node[font=\footnotesize] at (4.45, 0.55) {$\sigma^-$ ($-1$)};

  % Right: Observation views (shifted right for clean separation)
  \draw[dotted, black!50] (6.85, 0.2) -- (6.85, 6.0);
  \node[font=\small\bfseries] at (9.65, 6.35) {Polarization by Viewing Angle};

  % Transverse view
  \node[font=\footnotesize\bfseries] at (9.65, 5.45) {Transverse ($\perp \mathbf{B}$): $3$ Lines};
  \draw[very thick, black] (8.15, 3.9) -- (8.15, 5.0);
  \node[font=\scriptsize] at (8.15, 3.65) {$\sigma^-$ ($\perp$)};
  \draw[very thick, dashed, black] (9.65, 3.9) -- (9.65, 5.0);
  \node[font=\scriptsize] at (9.65, 3.65) {$\pi$ ($\parallel$)};
  \draw[very thick, black] (11.15, 3.9) -- (11.15, 5.0);
  \node[font=\scriptsize] at (11.15, 3.65) {$\sigma^+$ ($\perp$)};
  \node[font=\scriptsize, black!70] at (9.65, 3.25) {All linearly polarized};

  % Longitudinal view
  \node[font=\footnotesize\bfseries] at (9.65, 2.55) {Longitudinal ($\parallel \mathbf{B}$): $2$ Lines};
  \draw[very thick, black] (8.15, 1.1) -- (8.15, 2.2);
  \node[font=\scriptsize] at (8.15, 0.85) {$\sigma^-$ (circ.)};
  \draw[dotted, black!45] (9.65, 1.1) -- (9.65, 2.2);
  \node[font=\scriptsize, black!60] at (9.65, 0.85) {$\pi$ absent};
  \draw[very thick, black] (11.15, 1.1) -- (11.15, 2.2);
  \node[font=\scriptsize] at (11.15, 0.85) {$\sigma^+$ (circ.)};
  \node[font=\scriptsize, black!70] at (9.65, 0.42) {Circularly polarized ($\sigma^\pm$)};
\end{tikzpicture}
```

**GATE Exam Focus & Traps:**
- **Distinct Lines vs. Transitions Trap:** In $^1D_2 \to {}^1P_1$, there are **9** allowed $m_l' \to m_l$ transitions, but they produce only **3 distinct spectral lines** (transverse) or **2 lines** (longitudinal).
- **Spectrometer Resolution Trap:** To resolve a normal Zeeman doublet/triplet with resolution $\Delta\lambda_{\min}$, minimum field is $B_{\min} = \frac{4\pi m_e c}{e \lambda^2}\Delta\lambda_{\min}$ (convert $\lambda$ from $\text{nm}$ to $\text{m}$ before squaring!).

**Logical Bridge:** Most atoms—like Sodium or Hydrogen—have $S \neq 0$, where spin contributes $g_s = 2$ (twice the orbital magnetic ratio); how does that change the Zeeman pattern in a weak magnetic field?

---

### 04.2 Anomalous Zeeman Effect & Landé $g_J$-Factor

**Guiding Question:** Why does an atom with non-zero spin ($S \neq 0$) split into more than three lines in a weak magnetic field, and how do we calculate the Landé $g$-factor $g_J$?

**Plain-Language Idea:**
Because electron spin has $g_s = 2$ while orbital motion has $g_l = 1$, the total magnetic moment $\hat{\boldsymbol{\mu}}_J$ is **not** antiparallel to $\hat{\mathbf{J}}$. In a **weak** magnetic field ($\mu_B B \ll \Delta E_{\text{SO}}$), $\mathbf{L}$ and $\mathbf{S}$ stay tightly coupled and precess rapidly around $\mathbf{J}$, while $\mathbf{J}$ precesses slowly around $\mathbf{B}$. Projecting $\hat{\boldsymbol{\mu}}_J$ onto $\hat{\mathbf{J}}$ gives the **Landé $g$-factor** $g_J$, which differs between upper and lower levels—so transitions no longer overlap, creating rich multi-line patterns (like 4 lines for Na $D_1$ and 6 lines for Na $D_2$).

**Core Math, Conditions & Limits:**
- **Weak-Field Regime ($\mu_B B \ll \Delta E_{\text{SO}}$):** Treat $\hat{H}_Z = \frac{\mu_B B}{\hbar}(\hat{L}_z + 2\hat{S}_z)$ as a perturbation on the fine-structure eigenstates $|L, S, J, m_J\rangle$.
- **Landé $g$-Factor & Energy Shift:** Projecting $\hat{\mathbf{L}} + 2\hat{\mathbf{S}} = \hat{\mathbf{J}} + \hat{\mathbf{S}}$ onto $\hat{\mathbf{J}}$ gives $\langle \hat{L}_z + 2\hat{S}_z \rangle = g_J m_J \hbar$:

  $$
  g_J = 1 + \frac{J(J+1) + S(S+1) - L(L+1)}{2 J(J+1)} = \frac{3}{2} + \frac{S(S+1) - L(L+1)}{2 J(J+1)}
  $$

  $$
  \Delta E = g_J m_J \mu_B B, \qquad m_J \in \{-J, -J+1, \dots, +J\}
  $$

  Special values: pure orbital ($S=0 \implies g_J = 1$); pure spin ($L=0 \implies g_J = 2$); $^2P_{1/2}$ ($g = 2/3$); $^2P_{3/2}$ ($g = 4/3$); $^2D_{3/2}$ ($g = 4/5$).
- **Selection Rules & Line Counting:**
  $\Delta m_J = 0$ ($\pi$) and $\Delta m_J = \pm 1$ ($\sigma^\pm$). Because $g_{J'} \neq g_J$, all allowed transitions generally have distinct energies!
  - **Na $D_1$ ($^2P_{1/2} \to {}^2S_{1/2}$):** $g_{1/2}^P = 2/3$, $g_{1/2}^S = 2$. $2 \times 2$ sublevels $\implies$ **$4$ lines** ($2\pi + 2\sigma$).
  - **Na $D_2$ ($^2P_{3/2} \to {}^2S_{1/2}$):** $g_{3/2}^P = 4/3$, $g_{1/2}^S = 2$. $4 \to 2$ sublevels $\implies$ **$6$ lines** ($2\pi + 4\sigma$).
  - **General line-counting formulas (when $g_{J'} \neq g_J$):**
    - For $\Delta J = \pm 1$ ($J_{\min} + 1 \leftrightarrow J_{\min}$): $\Delta m_J = 0, +1, -1$ each give $(2J_{\min}+1)$ lines $\implies N_{\text{lines}} = 3(2J_{\min} + 1) = 6 J_{\min} + 3$ (e.g., $3/2 \to 1/2$ gives $6$ lines).
    - For $\Delta J = 0$ ($J \to J$ with $J > 0$): $(2J+1)$ $\pi$-lines plus $2(2J)$ $\sigma$-lines $\implies N_{\text{lines}} = 6J + 1$ (e.g., $1/2 \to 1/2$ gives $4$ lines).
- **Validity & Limits:** Strictly valid only when $\mu_B B \ll \Delta E_{\text{SO}}$ ($J$ remains a good quantum number). Note special case $J=0$: $g_0$ is undefined and $m_J = 0 \implies \Delta E = 0$ (no splitting).

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.88, transform shape, >=Stealth]
  % Left panel: Na D1 (^2P_1/2 -> ^2S_1/2, 4 lines)
  \node[font=\small\bfseries] at (2.2, 5.8) {Na $D_1$ ($^2P_{1/2} \to {}^2S_{1/2}$): $4$ Lines};

  % ^2P_1/2 (g = 2/3)
  \node[left, font=\scriptsize, align=right] at (0.35, 4.4) {$^2P_{1/2}$\\[-2pt]$g=\frac{2}{3}$};
  \draw[thick, black] (0.5, 4.65) -- (3.9, 4.65) node[right, font=\scriptsize] {$+1/2$};
  \draw[thick, black] (0.5, 4.15) -- (3.9, 4.15) node[right, font=\scriptsize] {$-1/2$};

  % ^2S_1/2 (g = 2)
  \node[left, font=\scriptsize, align=right] at (0.35, 1.5) {$^2S_{1/2}$\\[-2pt]$g=2$};
  \draw[thick, black] (0.5, 2.15) -- (3.9, 2.15) node[right, font=\scriptsize] {$+1/2$};
  \draw[thick, black] (0.5, 0.85) -- (3.9, 0.85) node[right, font=\scriptsize] {$-1/2$};

  % 4 D1 transitions
  \draw[->, thick, black]                (1.0, 4.65) -- (1.0, 2.15); % pi
  \draw[->, thick, dashed, black!75]     (1.8, 4.65) -- (1.8, 0.85); % sigma+
  \draw[->, thick, dashed, black!75]     (2.6, 4.15) -- (2.6, 2.15); % sigma-
  \draw[->, thick, black]                (3.4, 4.15) -- (3.4, 0.85); % pi
  \node[font=\footnotesize] at (2.2, 0.25) {$2\pi + 2\sigma = 4$ lines};

  % Vertical separator
  \draw[dotted, black!55] (4.95, 0.0) -- (4.95, 5.5);

  % Right panel: Na D2 (^2P_3/2 -> ^2S_1/2, 6 lines)
  \node[font=\small\bfseries] at (7.8, 5.8) {Na $D_2$ ($^2P_{3/2} \to {}^2S_{1/2}$): $6$ Lines};

  % ^2P_3/2 (g = 4/3)
  \node[left, font=\scriptsize, align=right] at (5.95, 4.4) {$^2P_{3/2}$\\[-2pt]$g=\frac{4}{3}$};
  \draw[thick, black] (6.1, 5.15) -- (9.6, 5.15) node[right, font=\scriptsize] {$+3/2$};
  \draw[thick, black] (6.1, 4.65) -- (9.6, 4.65) node[right, font=\scriptsize] {$+1/2$};
  \draw[thick, black] (6.1, 4.15) -- (9.6, 4.15) node[right, font=\scriptsize] {$-1/2$};
  \draw[thick, black] (6.1, 3.65) -- (9.6, 3.65) node[right, font=\scriptsize] {$-3/2$};

  % ^2S_1/2 (g = 2)
  \node[left, font=\scriptsize, align=right] at (5.95, 1.5) {$^2S_{1/2}$\\[-2pt]$g=2$};
  \draw[thick, black] (6.1, 2.15) -- (9.6, 2.15) node[right, font=\scriptsize] {$+1/2$};
  \draw[thick, black] (6.1, 0.85) -- (9.6, 0.85) node[right, font=\scriptsize] {$-1/2$};

  % 6 D2 transitions
  \draw[->, thick, dashed, black!75] (6.45, 5.15) -- (6.45, 2.15); % +3/2 -> +1/2 (sigma+)
  \draw[->, thick, black]            (7.00, 4.65) -- (7.00, 2.15); % +1/2 -> +1/2 (pi)
  \draw[->, thick, dashed, black!75] (7.55, 4.65) -- (7.55, 0.85); % +1/2 -> -1/2 (sigma+)
  \draw[->, thick, dashed, black!75] (8.10, 4.15) -- (8.10, 2.15); % -1/2 -> +1/2 (sigma-)
  \draw[->, thick, black]            (8.65, 4.15) -- (8.65, 0.85); % -1/2 -> -1/2 (pi)
  \draw[->, thick, dashed, black!75] (9.20, 3.65) -- (9.20, 0.85); % -3/2 -> -1/2 (sigma-)
  \node[font=\footnotesize] at (7.8, 0.25) {$2\pi + 4\sigma = 6$ lines (solid $\pi$, dashed $\sigma^\pm$)};
\end{tikzpicture}
```

**GATE Exam Focus & Traps:**
- **Na $D_1 / D_2$ & Total $n=2 \to n=1$ Trap:** Na $D_1$ splits into **4** lines, Na $D_2$ splits into **6** lines, so the full $2\,^2P \to 1\,^2S$ transition in weak $B$ produces **$4 + 6 = 10$ lines**!
- **Pure-Spin $g$-Factor Trap:** For $^2S_{1/2}$ ($L=0, S=1/2, J=1/2$), $g_J = 2$, so the gap between $m_J = +1/2$ and $-1/2$ is $2\mu_B B$ (not $\mu_B B$).

**Logical Bridge:** What happens if we crank up the external magnetic field until $\mu_B B$ is much *stronger* than the internal spin–orbit coupling $\Delta E_{\text{SO}}$?

---

### 04.3 Paschen–Back Effect (Strong-Field Limit)

**Guiding Question:** How does a strong magnetic field uncouple $\mathbf{L}$ and $\mathbf{S}$, and why does it restore a simple three-line spectral pattern?

**Plain-Language Idea:**
When the external magnetic field is much stronger than the atom's internal spin–orbit splitting ($\mu_B B \gg \Delta E_{\text{SO}}$), $\mathbf{L}$ and $\mathbf{S}$ break apart and precess independently around $\mathbf{B}$. Total $J$ is no longer a good quantum number—instead, $m_L$ and $m_S$ become good quantum numbers. Because $\Delta m_S = 0$ during electric dipole transitions, the spin energy cancels out of every transition, restoring a three-line **Lorentz triplet**!

**Core Math, Conditions & Limits:**
- **Strong-Field Regime ($\mu_B B \gg \Delta E_{\text{SO}}$):** Unperturbed Hamiltonian includes $\hat{H}_Z = \frac{\mu_B B}{\hbar}(\hat{L}_z + 2\hat{S}_z)$ as dominant, with $\hat{H}_{\text{SO}} = A\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}/\hbar^2$ treated as a first-order perturbation in the $|L, S, m_L, m_S\rangle$ basis:

  $$
  \Delta E = \left(m_L + 2m_S\right)\mu_B B + A m_L m_S
  $$

  (since $\langle m_L, m_S | \hat{L}_x\hat{S}_x + \hat{L}_y\hat{S}_y | m_L, m_S \rangle = 0$, leaving only $A m_L m_S$).
- **Selection Rules & Spectrum:**
  Electric dipole radiation acts only on spatial coordinates, so:

  $$
  \Delta m_L = 0, \pm 1, \qquad \Delta m_S = 0
  $$

  Ignoring the small $A m_L m_S$ term, $\Delta E_{\text{upper}} - \Delta E_{\text{lower}} = (\Delta m_L + 2\Delta m_S)\mu_B B = \Delta m_L\,\mu_B B \in \{0, \pm \mu_B B\}$—restoring the **3-line normal Zeeman triplet**!
- **Validity & Limits:** Notice that states with the same $(m_L + 2m_S)$ can be degenerate in the pure Zeeman limit (ignoring $\hat{H}_{\text{SO}}$). For example, in a $d$-level ($l=2, s=1/2$) without spin–orbit coupling, $m_l + 2m_s \in \{+3, +2, +1, 0, -1, -2, -3\}$: the values $+1, 0, -1$ each occur twice (e.g., $(2, -1/2)$ and $(0, +1/2)$ both give $+1$), yielding **3 doubly degenerate** states!

**GATE Exam Focus & Traps:**
- **$J$ Conservation Trap:** In the Paschen–Back regime, **$J$ is NOT conserved**, while $m_L$ and $m_S$ **are** good quantum numbers.
- **Degeneracy Counting Trap:** In strong $B$ without spin–orbit coupling, check all pairs $(m_L, m_S)$ that give equal $(m_L + 2m_S)$ to count degeneracies accurately.

**Logical Bridge:** Magnetic fields couple to magnetic dipoles ($\hat{\mathbf{L}} + 2\hat{\mathbf{S}}$); what happens when we instead apply a static **electric field** $\boldsymbol{\mathcal{E}}$, which couples to the electric dipole $-e\mathbf{r}$?

---

### 04.4 Linear & Quadratic Stark Effects

**Guiding Question:** Why does a static electric field shift the hydrogen $1s$ ground state quadratically ($\propto \mathcal{E}^2$), while splitting the $n = 2$ excited state linearly ($\propto \mathcal{E}$)?

**Plain-Language Idea:**
An electric field $\mathcal{E}\hat{z}$ pulls the electron and nucleus in opposite directions ($\hat{H}_S = e\mathcal{E}z$). Because $z$ is an **odd-parity** operator, any non-degenerate state of definite parity (such as the $1s$ ground state) has zero average dipole moment, so its first-order Stark shift vanishes—leaving a weak, negative **quadratic Stark shift** from induced polarization. However, in excited hydrogen ($n = 2$), the $2s$ (even) and $2p_z$ (odd) states are **degenerate**, so the electric field mixes them into permanent-dipole hybrids that shift **linearly** with $\mathcal{E}$.

**Core Math, Conditions & Limits:**
- **Stark Hamiltonian:** $\hat{H}_S = -(-e\mathbf{r})\cdot\boldsymbol{\mathcal{E}} = e\mathcal{E}z = e\mathcal{E}r\cos\theta$.
- **Linear Stark Effect (Hydrogen $n = 2$ Degenerate Manifold):**
  Basis: $\{|200\rangle, |210\rangle, |211\rangle, |21,-1\rangle\}$. Selection rules for $z$: $\Delta l = \pm 1$ (parity change) and $\Delta m_l = 0$ (since $[L_z, z] = 0$).
  - $|211\rangle$ and $|21,-1\rangle$ have zero matrix elements with all other $n=2$ states $\implies$ **unshifted at first order** ($\Delta E^{(1)} = 0$).
  - $|200\rangle$ and $|210\rangle$ couple via $\langle 200 | e\mathcal{E}z | 210 \rangle = -3 e a_0 \mathcal{E}$, forming a $2\times 2$ secular matrix $\begin{pmatrix} 0 & -3ea_0\mathcal{E} \\ -3ea_0\mathcal{E} & 0 \end{pmatrix}$ whose eigenvalues and hybridized eigenstates are:

    $$
    \Delta E_\pm^{(1)} = \pm 3 e a_0 \mathcal{E}, \qquad |\psi_\pm\rangle = \frac{1}{\sqrt{2}}\left(|200\rangle \mp |210\rangle\right)
    $$

- **Quadratic Stark Effect (Non-Degenerate Ground State $1s$):**
  First-order shift $\langle 100 | e\mathcal{E}z | 100 \rangle = 0$ by parity. Second-order perturbation theory gives:

  $$
  \Delta E^{(2)} = \sum_{k \neq 1s} \frac{|\langle k | e\mathcal{E}z | 1s \rangle|^2}{E_{1s}^{(0)} - E_k^{(0)}} = -\frac{1}{2}\alpha_p \mathcal{E}^2 < 0
  $$

  For hydrogen $1s$, the exact static electric polarizability $\alpha_p$ and energy shift are:

  $$
  \alpha_p = \frac{9}{2}\left(4\pi\varepsilon_0 a_0^3\right) \text{ (SI)}, \qquad \Delta E_{1s}^{(2)} = -\frac{9}{4}\left(4\pi\varepsilon_0 a_0^3\right)\mathcal{E}^2
  $$

  (In general $n, Z$: $\alpha_p \propto \frac{n^6}{Z^4}a_0^3 \implies \Delta E^{(2)} \propto -\frac{n^6}{Z^4}\mathcal{E}^2$.)
- **Validity & Limits:** Linear Stark effect requires $l$-degeneracy (pure Coulomb $1/r$ in hydrogen) and $\Delta E_{\text{Stark}} \gg \Delta E_{\text{SO}}$; in alkalis (where $ns$ and $np$ are *not* degenerate) or in weak fields on hydrogen where fine structure separates $2s_{1/2}$ and $2p_{1/2}$, the Stark shift starts out **quadratic**!

                  ```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

E_fld = np.linspace(0.0, 1.0, 300)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.8))

# Left: n=2 Linear Stark
ax1.plot(E_fld, 3.0 * E_fld, color='black', linestyle='-', lw=1.8, label=r'$\Delta E_+ = +3ea_0\mathcal{E}$')
ax1.plot(E_fld, 0.0 * E_fld, color='#555555', linestyle='--', lw=1.7, label=r'$|21,\pm 1\rangle$: $\Delta E = 0$ (2-fold)')
ax1.plot(E_fld, -3.0 * E_fld, color='#222222', linestyle='-.', lw=1.8, label=r'$\Delta E_- = -3ea_0\mathcal{E}$')
ax1.set_xlim(0.0, 1.0)
ax1.set_ylim(-3.6, 4.4)
ax1.set_xlabel(r'Electric Field $\mathcal{E}$ (arb. units)')
ax1.set_ylabel(r'Energy Shift $\Delta E / (e a_0)$')
ax1.set_title(r'Linear Stark Effect ($n=2$ H)')
ax1.legend(loc='upper left', fontsize=7.5)
ax1.grid(True, linestyle=':', alpha=0.6)

# Right: n=1 Quadratic Stark
dE_quad = -2.25 * (E_fld**2)
ax2.plot(E_fld, dE_quad, color='black', linestyle='-', lw=1.9, label=r'$\Delta E_{1s}^{(2)} = -\frac{1}{2}\alpha_p\mathcal{E}^2$')
ax2.axhline(0.0, color='#888888', linestyle=':', lw=1.0)
ax2.annotate(r'No 1st-order shift' + '\n' + r'(definite parity)', xy=(0.15, 0.0), xytext=(0.22, -0.48),
             fontsize=8, arrowprops=dict(arrowstyle='->', color='#555555', lw=0.8))
ax2.set_xlim(0.0, 1.0)
ax2.set_ylim(-2.6, 0.25)
ax2.set_xlabel(r'Electric Field $\mathcal{E}$ (arb. units)')
ax2.set_ylabel(r'Energy Shift $\Delta E$ (arb. units)')
ax2.set_title(r'Quadratic Stark Effect ($1s$ H)')
ax2.legend(loc='lower left', fontsize=8)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
   ```

**GATE Exam Focus & Traps:**
- **Ground-State Exponent Trap:** For hydrogen $1s$ in a uniform electric field $\mathcal{E}$, leading-order shift scales as $\mathcal{E}^2$ ($n=2$, quadratic, always **negative**).
- **Degeneracy vs. Parity Trap:** Only $|200\rangle$ and $|210\rangle$ mix in $n=2$ linear Stark effect; $|21,\pm 1\rangle$ remain unshifted at first order.

**Logical Bridge:** Both Zeeman and Stark spectra depend on which transitions between split sublevels are actually allowed—how do we derive electric dipole transition rates, line shapes, and exact selection rules?

---

## Part 04 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Normal Zeeman | $\Delta E = m_l \mu_B B$, $\Delta\nu_L = \pm\frac{eB}{4\pi m_e}$ | $S = 0$ only; 3 lines ($\perp$), 2 ($\parallel$) | Counting 9 transitions instead of 3 distinct lines |
| Anomalous Zeeman | $\Delta E = g_J m_J \mu_B B$, $g_J = \frac{3}{2} + \frac{S(S+1)-L(L+1)}{2J(J+1)}$ | Weak field ($\mu_B B \ll \Delta E_{\text{SO}}$) | Forgetting Na $D_1 \to 4$, $D_2 \to 6$ ($10$ total) |
| Paschen–Back | $\Delta E = (m_L + 2m_S)\mu_B B + A m_L m_S$ | Strong field ($\mu_B B \gg \Delta E_{\text{SO}}$); $\Delta m_S = 0$ | Assuming $J$ stays conserved in strong $B$ |
| Stark Effect | $n=2$: $\pm 3ea_0\mathcal{E}$; $1s$: $-\frac{1}{2}\alpha_p\mathcal{E}^2$ | $\alpha_p(1s) = \frac{9}{2}(4\pi\varepsilon_0 a_0^3)$ | Giving $1s$ a linear Stark shift |

> **Next Question (Leads to Part 05):** How does time-dependent perturbation theory determine radiative lifetimes, spectral line widths, and the selection rules for E1, M1, and E2 transitions?

---

## Part 05: Electric Dipole Transitions and Selection Rules
**Syllabus Keywords Covered:** Transition rates and line shapes (time-dependent perturbation theory, Fermi's golden rule, electric dipole E1 approximation $e^{i\mathbf{k}\cdot\mathbf{r}} \approx 1$, dipole matrix element $\langle f\lvert\hat{\mathbf{d}}\rvert i\rangle$, spontaneous radiative lifetime $\tau = 1/A_{fi}$, spectral line broadening mechanisms: natural, Doppler, pressure/collisional); One-electron E1 selection rules (parity inversion / Laporte rule, $\Delta n = \text{any}$, $\Delta l = \pm 1$, $\Delta m_l = 0,\pm 1$, $\Delta s = 0$, $\Delta j = 0,\pm 1$ with $j=0\not\to 0$, $\Delta m_j = 0,\pm 1$); Many-electron E1 selection rules in $L$–$S$ coupling (parity change $\Delta l_i = \pm 1$, $\Delta S = 0$, $\Delta L = 0,\pm 1$ with $L=0\not\to 0$, $\Delta J = 0,\pm 1$ with $J=0\not\to 0$, $\Delta M_J = 0,\pm 1$ with $M_J=0\not\to 0$ for $\Delta J=0$, hyperfine $\Delta F = 0,\pm 1$ with $F=0\not\to 0$); Forbidden transitions (magnetic dipole M1 and electric quadrupole E2 selection rules with no parity change, metastable states H $2s_{1/2}$, M1 $21\text{ cm}$ line).

> **Opening Question (From Previous Part):** How does time-dependent perturbation theory determine radiative lifetimes, spectral line widths, and the selection rules for E1, M1, and E2 transitions?

---

### 05.1 Transition Rates, Fermi's Golden Rule & Line Broadening

**Guiding Question:** Why is the electric dipole approximation valid for optical wavelengths, how does it set the spontaneous lifetime $\tau$, and what physical effects broaden every spectral line?

**Plain-Language Idea:**
An electromagnetic wave of wavelength $\lambda \sim 500\text{ nm}$ is thousands of times larger than an atom ($a_0 \sim 0.05\text{ nm}$), so the spatial wave $e^{i\mathbf{k}\cdot\mathbf{r}}$ is nearly constant across the atom—allowing us to set $e^{i\mathbf{k}\cdot\mathbf{r}} \approx 1$ (**electric dipole E1 approximation**). **Fermi's golden rule** connects the transition rate to $|\langle f|\hat{\mathbf{d}}|i\rangle|^2$, giving the Einstein spontaneous emission coefficient $A_{fi}$ and lifetime $\tau = 1/A_{fi}$. Even for an isolated atom, finite lifetime, thermal motion, and collisions broaden each spectral line.

**Core Math, Conditions & Limits:**
- **Fermi's Golden Rule & E1 Approximation:** For $kr \sim \frac{2\pi a_0}{\lambda} \ll 1$, expanding $e^{i\mathbf{k}\cdot\mathbf{r}} = 1 + i\mathbf{k}\cdot\mathbf{r} + \dots$ keeps the leading electric dipole operator $\hat{\mathbf{d}} = -e\mathbf{r}$:

  $$
  W_{i \to f} = \frac{2\pi}{\hbar}\left|\langle f | \hat{H}' | i \rangle\right|^2 \rho(E_f), \qquad A_{fi} = \frac{\omega_{fi}^3 \left|\langle f | \hat{\mathbf{d}} | i \rangle\right|^2}{3\pi\varepsilon_0 \hbar c^3}
  $$

  Spontaneous radiative lifetime of state $i$ (summing over all lower states $f$): $\tau_i = \frac{1}{\sum_f A_{fi}}$.
- **Three Spectral Line Broadening Mechanisms:**
  1. **Natural (Radiative) Broadening:** From $\Delta E\,\tau \ge \hbar/2$, finite lifetime $\tau$ produces a **Lorentzian** profile of FWHM $\Delta\nu_{\text{nat}} = \frac{1}{2\pi}\left(\frac{1}{\tau_i} + \frac{1}{\tau_f}\right)$ (intrinsic/homogeneous).
  2. **Doppler Broadening:** Thermal Maxwell–Boltzmann velocities along the line of sight produce a **Gaussian** profile (inhomogeneous) with FWHM:

     $$
     \Delta\nu_D = \frac{2\nu_0}{c}\sqrt{\frac{2 k_B T \ln 2}{M}} \propto \nu_0 \sqrt{\frac{T}{M}}
     $$

  3. **Pressure (Collisional) Broadening:** Interatomic collisions interrupt the phase of radiating wavetrains (effective lifetime $\tau_c$), yielding a **Lorentzian** profile whose width scales linearly with gas pressure $P$: $\Delta\nu_{\text{coll}} \propto \frac{1}{\tau_c} \propto n\bar{v}\sigma \propto \frac{P}{\sqrt{T}}$.
- **Validity & Limits:** At room temperature in low-pressure gases, Doppler broadening ($\sim 10^9\text{ Hz}$) typically dominates natural broadening ($\sim 10^7\text{ Hz}$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

# Equal FWHM = 2.0 (half-width gamma = 1.0)
x = np.linspace(-4.5, 4.5, 600)
gamma = 1.0
I_lor = 1.0 / (1.0 + (x / gamma)**2)
I_gau = np.exp(-np.log(2.0) * (x / gamma)**2)

fig, ax = plt.subplots(figsize=(6.3, 4.0))
ax.plot(x, I_lor, color='black', linestyle='-', lw=1.8, label=r'Lorentzian (Natural / Pressure)')
ax.plot(x, I_gau, color='#555555', linestyle='--', lw=1.8, label=r'Gaussian (Doppler)')

ax.axhline(0.5, color='#888888', linestyle=':', lw=1.0)
ax.plot([-1.0, 1.0], [0.5, 0.5], 'ko', ms=4)
ax.annotate(r'Equal FWHM $= 2\gamma$', xy=(1.0, 0.5), xytext=(1.45, 0.56),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Heavy Lorentzian wings', xy=(2.6, I_lor[np.argmin(np.abs(x - 2.6))]), xytext=(1.9, 0.25),
            fontsize=8, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(-4.5, 4.5)
ax.set_ylim(0.0, 1.12)
ax.set_xlabel(r'Frequency Detuning $(\nu - \nu_0) / \gamma$')
ax.set_ylabel(r'Normalized Intensity $I(\nu) / I_0$')
ax.set_title(r'Spectral Line Shapes at Equal FWHM: Lorentzian vs. Gaussian')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Line Shape Trap:** **Natural** and **pressure/collisional** broadening are homogeneous and give **Lorentzian** profiles; **Doppler** broadening is inhomogeneous and gives a **Gaussian** profile.
- **Doppler Scaling Trap:** $\Delta\nu_D \propto \sqrt{T/M}$, so cooling or using heavier molecules narrows Doppler lines.

**Logical Bridge:** Which pairs of initial and final quantum states actually have non-zero dipole matrix element $\langle f|\hat{\mathbf{d}}|i\rangle \neq 0$?

---

### 05.2 One-Electron & Many-Electron E1 Selection Rules

**Guiding Question:** How do angular momentum conservation and spatial parity restrict electric dipole (E1) transitions in one-electron and $L$–$S$ coupled many-electron atoms?

**Plain-Language Idea:**
A photon carries $1\hbar$ of intrinsic spin angular momentum and odd spatial parity. Absorbing or emitting an electric dipole photon therefore forces the atom's parity to **flip** (even $\leftrightarrow$ odd, the **Laporte rule**) while changing total angular momentum by at most $1$ unit. Because the electric dipole operator $\hat{\mathbf{d}} = -e\sum_i \mathbf{r}_i$ does not touch electron spin, spin is conserved ($\Delta S = 0$) in $L$–$S$ coupling.

**Core Math, Conditions & Limits:**
- **One-Electron E1 Selection Rules:**
  - **Parity (Laporte rule):** Must invert ($\Delta l = \pm 1$); $\Delta n = \text{any}$.
  - **Orbital & Spin:** $\Delta l = \pm 1$, $\Delta m_l = 0, \pm 1$, $\Delta s = 0$.
  - **Total $j$:** $\Delta j = 0, \pm 1$ (with **$j = 0 \not\to 0$**), $\Delta m_j = 0, \pm 1$.
- **Many-Electron E1 Selection Rules ($L$–$S$ Coupling):**
  1. **Parity (Laporte rule):** Total configuration parity $(-1)^{\sum l_i}$ **must change** (even $\leftrightarrow$ odd). For a single-electron jump, $\Delta l_i = \pm 1$ (for a rare two-electron jump, $\Delta l_1 = \pm 1$ and $\Delta l_2 = 0, \pm 2$).
  2. **Spin:** **$\Delta S = 0$** (no singlet $\leftrightarrow$ triplet transitions in light atoms).
  3. **Total Orbital $L$:** **$\Delta L = 0, \pm 1$** (with **$L = 0 \not\to 0$**; note $\Delta L = 0$ *is* allowed in multi-electron atoms, e.g., $2p\,3s\;^3P^\circ \to 2p^2\;^3P$, because parity still changes!).
  4. **Total $J$ & $M_J$:** **$\Delta J = 0, \pm 1$** (with **$J = 0 \not\to 0$**), **$\Delta M_J = 0, \pm 1$** (with **$M_J = 0 \not\to 0$ when $\Delta J = 0$**).
  5. **Hyperfine E1:** **$\Delta F = 0, \pm 1$** (with **$F = 0 \not\to 0$**).
- **Validity & Limits:** $\Delta S = 0$ breaks down in heavy atoms ($j$–$j$ coupling), allowing intercombination lines such as Mercury's $253.7\text{ nm}$ ($^3P_1^\circ \to {}^1S_0$).

**GATE Exam Focus & Traps:**
- **$\Delta L = 0$ Multi-Electron Trap:** In a **one-electron** atom, $\Delta l = 0$ is forbidden; in a **many-electron** atom, $\Delta L = 0$ (e.g., $^3P^\circ \to {}^3P$) **is allowed** as long as parity flips (one electron has $\Delta l_i = \pm 1$)!
- **Zero-to-Zero Trap:** $J=0 \to J=0$, $L=0 \to L=0$, $F=0 \to F=0$, and ($M_J=0 \to M_J=0$ for $\Delta J = 0$) are all strictly forbidden for E1.

**Logical Bridge:** What happens when an excited atom has *no* E1-allowed downward path—can it still decay via much slower magnetic dipole (M1) or electric quadrupole (E2) radiation?

---

### 05.3 Forbidden Transitions: M1 & E2 Selection Rules

**Guiding Question:** Why is the hydrogen $2s_{1/2}$ state metastable, and what selection rules govern "forbidden" M1 and E2 transitions like the $21\text{ cm}$ line?

**Plain-Language Idea:**
When electric dipole radiation is blocked by parity or angular-momentum rules, the atom falls back on the next terms in the multipole expansion of $e^{i\mathbf{k}\cdot\mathbf{r}}$: **magnetic dipole (M1)** and **electric quadrupole (E2)** radiation. Both M1 ($\sim \hat{\mathbf{L}} + 2\hat{\mathbf{S}}$) and E2 ($\sim x_i x_j$) are **even-parity** operators, so they connect states of the **same parity**—making them $\sim 10^5$–$10^8$ times slower than E1 and creating long-lived **metastable states**.

**Core Math, Conditions & Limits:**
- **M1 (Magnetic Dipole) Selection Rules:**
  - **Parity:** **No parity change** (even $\leftrightarrow$ even, odd $\leftrightarrow$ odd).
  - **Angular momentum:** $\Delta J = 0, \pm 1$ ($J = 0 \not\to 0$); $\Delta M_J = 0, \pm 1$; in $L$–$S$: $\Delta L = 0, \Delta S = 0$; hyperfine $\Delta F = 0, \pm 1$ ($F=0\not\to 0$).
  - **Key Example:** The $21\text{ cm}$ ($1420\text{ MHz}$) hydrogen $F=1 \to 0$ transition connects two $1s$ states of the **same even parity**, so it is an **M1** transition ($\tau \sim 10^7\text{ years}$!).
- **E2 (Electric Quadrupole) Selection Rules:**
  - **Parity:** **No parity change** (even $\leftrightarrow$ even, odd $\leftrightarrow$ odd).
  - **Angular momentum:** $\Delta J = 0, \pm 1, \pm 2$ (with $J=0 \not\to 0$, $J=1/2 \not\to 1/2$, $J=0 \not\leftrightarrow 1$); $\Delta L = 0, \pm 1, \pm 2$ ($L=0 \not\to 0$, $L=0 \not\leftrightarrow 1$), $\Delta S = 0$.
- **Metastable Hydrogen $2s_{1/2}$:** Below $2s_{1/2}$ lies only $1s_{1/2}$ (same parity, $l=0 \to 0 \implies$ E1, M1 single-photon, and E2 all forbidden, though relativistic M1 is hugely suppressed), so $2s_{1/2}$ decays mainly by **two-photon** E1 emission ($\tau \approx 0.12\text{ s}$ vs. $1.6\text{ ns}$ for $2p_{1/2}$).
- **Validity & Limits:** Transition rate hierarchy: $\text{E1} : \text{M1} : \text{E2} \sim 1 : \alpha^2 : (ka_0)^2 \sim 1 : 10^{-5} : 10^{-8}$.

**GATE Exam Focus & Traps:**
- **Parity Comparison Trap:** **E1** requires **parity change**; **M1 and E2** require **no parity change**.
- **E2 $J=1/2$ Trap:** Because E2 carries 2 units of angular momentum, $J = 0 \to 0$, $J = 0 \leftrightarrow 1$, and $J = 1/2 \to 1/2$ are all forbidden in E2.

**Logical Bridge:** Having mastered isolated atoms, we now bind two atoms together into a **diatomic molecule**—how do rotational and vibrational motions create completely new infrared and microwave spectra?

---

## Part 05 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Rates & Broadening | $A_{fi} \propto \omega^3\lvert\langle f\lvert\hat{\mathbf{d}}\rvert i\rangle\rvert^2$, $\Delta\nu_D \propto \nu_0\sqrt{T/M}$ | Natural/Pressure = Lorentzian; Doppler = Gaussian | Calling Doppler broadening Lorentzian |
| E1 Selection Rules | Parity flips; $\Delta S=0, \Delta L=0,\pm 1, \Delta J=0,\pm 1$ | $J=0 \not\to 0$; $\Delta l_i = \pm 1$ (1-$e^-$ jump) | Forbidding $\Delta L = 0$ in multi-electron atoms |
| M1 & E2 Forbidden | Parity **unchanged** | M1: $\Delta J=0,\pm 1$; E2: $\Delta J=0,\pm 1,\pm 2$ | Assigning parity change to M1 or E2 |

> **Next Question (Leads to Part 06):** Why can we separate electronic, vibrational, and rotational motion in a diatomic molecule, and what spectra do pure rotations, anharmonic vibrations, and combined ro-vibrational transitions produce?

---

## Part 06: Rotational and Vibrational Spectra of Diatomic Molecules
**Syllabus Keywords Covered:** Born–Oppenheimer approximation (separation of nuclear and electronic motion, $E_{\text{el}} \gg E_{\text{vib}} \gg E_{\text{rot}}$ scaling $1 : \sqrt{m_e/M} : m_e/M$); Pure rotational / microwave spectra (rigid rotor $I = \mu r_0^2$, $E_J = \frac{\hbar^2}{2I}J(J+1)$, term $F(J) = BJ(J+1)$ with $B = \frac{\hbar}{4\pi c I}$ in $\text{cm}^{-1}$, permanent dipole gross selection rule, $\Delta J = \pm 1$, $\tilde{\nu} = 2B(J+1)$ with $2B$ spacing, centrifugal distortion $F(J) = BJ(J+1) - D J^2(J+1)^2$, isotopic substitution $B \propto 1/\mu$, Boltzmann population $N_J \propto (2J+1)e^{-hcBJ(J+1)/(k_B T)}$ and $J_{\max} = \sqrt{\frac{k_B T}{2hcB}} - \frac{1}{2}$); Pure vibrational / IR spectra (harmonic $G(v) = \tilde{\nu}_e(v+\frac{1}{2})$, $\frac{d\mu}{dr}\neq 0$, $\Delta v = \pm 1$, Morse anharmonic $G(v) = \tilde{\nu}_e(v+\frac{1}{2}) - \tilde{\nu}_e x_e(v+\frac{1}{2})^2$, $\Delta v = \pm 1,\pm 2,\pm 3,\dots$, fundamental/overtones/hot bands, $D_e = \frac{\tilde{\nu}_e}{4x_e}$ vs. $D_0 = D_e - G(0)$, Birge–Sponer plot, isotope shift $\tilde{\nu}_e \propto 1/\sqrt{\mu}$); Vibration–rotation spectra ($T(v,J) = G(v) + F_v(J)$ with $B_v = B_e - \alpha_e(v+\frac{1}{2})$, $\Delta v = \pm 1, \Delta J = \pm 1$, no Q-branch for $\Sigma\to\Sigma$, R-branch $\tilde{\nu}_R = \tilde{\nu}_0 + 2B(J+1)$, P-branch $\tilde{\nu}_P = \tilde{\nu}_0 - 2BJ$, absent $\tilde{\nu}_0$ / $4B$ gap, $B_v$-dependence causing P-branch divergence and R-branch convergence).

> **Opening Question (From Previous Part):** Why can we separate electronic, vibrational, and rotational motion in a diatomic molecule, and what spectra do pure rotations, anharmonic vibrations, and combined ro-vibrational transitions produce?

---

### 06.1 Born–Oppenheimer Approximation & Energy Scales

**Guiding Question:** Why can we treat electrons as moving instantaneously around almost-frozen nuclei, and how do electronic, vibrational, and rotational energies compare?

**Plain-Language Idea:**
Nuclei are thousands of times heavier than electrons ($M/m_e \sim 10^3$–$10^5$), so electrons rearrange almost instantaneously whenever the nuclei shift slightly. The **Born–Oppenheimer approximation** separates the fast electronic motion from the slow nuclear vibration and rotation, letting us write total molecular energy simply as $E_{\text{tot}} = E_{\text{el}} + E_{\text{vib}} + E_{\text{rot}}$.

**Core Math, Conditions & Limits:**
- **Energy-Scale Hierarchy ($m_e / M \ll 1$):**
  For electronic energy $E_{\text{el}} \sim \frac{\hbar^2}{m_e a^2}$ ($\sim 1\text{–}10\text{ eV}$, UV/visible), nuclear vibration ($k \sim E_{\text{el}}/a^2$) has $\hbar\omega_{\text{vib}} = \hbar\sqrt{k/M} \sim \sqrt{\frac{m_e}{M}} E_{\text{el}}$ ($\sim 0.05\text{–}0.5\text{ eV}$, IR), and molecular rotation ($I \sim M a^2$) has $E_{\text{rot}} \sim \frac{\hbar^2}{M a^2} \sim \frac{m_e}{M} E_{\text{el}}$ ($\sim 10^{-4}\text{–}10^{-3}\text{ eV}$, microwave):

  $$
  E_{\text{el}} : E_{\text{vib}} : E_{\text{rot}} \approx 1 : \sqrt{\frac{m_e}{M}} : \frac{m_e}{M}
  $$

- **Validity & Limits:** Breaks down near curve crossings or conical intersections where electronic states become nearly degenerate (vibronic coupling).

**GATE Exam Focus & Traps:**
- **Mass-Ratio Scaling Trap:** Memorize the exact scaling: $E_{\text{vib}} \propto (m_e/M)^{1/2}$ and $E_{\text{rot}} \propto (m_e/M)^1$ relative to $E_{\text{el}}$.

**Logical Bridge:** Starting at the lowest energy scale (microwave), how does a rotating diatomic molecule produce an equally spaced ladder of spectral lines?

---

### 06.2 Pure Rotational (Microwave) Spectra & Boltzmann Populations

**Guiding Question:** Why must a molecule have a permanent dipole moment to show a microwave spectrum, why are rigid-rotor lines spaced by $2B$, and which $J$ level gives the strongest line?

**Plain-Language Idea:**
A rotating diatomic molecule with a permanent electric dipole moment (a **heteronuclear** molecule like $\text{CO}$ or $\text{HCl}$) sweeps out an oscillating electric field that absorbs or emits microwaves; symmetric **homonuclear** molecules ($\text{H}_2, \text{N}_2, \text{O}_2$) have zero dipole and are microwave-inactive. Treating the bond as a rigid rod gives evenly spaced spectral lines separated by $2B$, while real bonds stretch slightly at high $J$ (**centrifugal distortion**). Because level degeneracy $(2J+1)$ rises with $J$ while the Boltzmann factor falls, the line intensity peaks at a specific $J_{\max}$.

**Core Math, Conditions & Limits:**
- **Rigid Rotor Energy & Term Value ($I = \mu r_0^2$, $\mu = \frac{m_1 m_2}{m_1 + m_2}$):**

  $$
  E_J = \frac{\hbar^2}{2I}J(J+1), \qquad F(J) = \frac{E_J}{hc} = B J(J+1)\text{ cm}^{-1}, \qquad B = \frac{\hbar}{4\pi c I} = \frac{h}{8\pi^2 c I}
  $$

- **Selection Rules & Line Positions:**
  - **Gross rule:** Molecule must possess a **permanent electric dipole moment** ($\boldsymbol{\mu}_0 \neq \mathbf{0}$).
  - **Specific rule:** $\Delta J = \pm 1$. Absorption $J \to J + 1$ ($J = 0, 1, 2, \dots$) gives lines at:

    $$
    \tilde{\nu}_{J \to J+1} = F(J+1) - F(J) = 2B(J + 1) \implies 2B,\; 4B,\; 6B,\; \dots \quad (\text{constant spacing } 2B)
    $$

- **Non-Rigid Rotor (Centrifugal Distortion):** Real bonds stretch as rotation speeds up, lowering energy at high $J$:

  $$
  F(J) = B J(J+1) - D J^2(J+1)^2, \qquad \tilde{\nu}_{J \to J+1} = 2B(J+1) - 4D(J+1)^3
  $$

  where $D = \frac{4 B^3}{\tilde{\nu}_e^2} > 0$ is the centrifugal distortion constant ($D \ll B$).
- **Isotopic Substitution ($B \propto 1/\mu$):** Since bond length $r_0$ is unchanged (Born–Oppenheimer), $I \propto \mu \implies B' / B = \mu / \mu'$, allowing precision determination of nuclear mass ratios.
- **Boltzmann Population & Peak Intensity $J_{\max}$:**
  Each $J$ level has $(2J+1)$ degeneracy, so relative population is:

  $$
  \frac{N_J}{N_0} = (2J + 1) \exp\left[-\frac{h c B J(J+1)}{k_B T}\right]
  $$

  Setting $\frac{dN_J}{dJ} = 0$ gives the most populated (strongest) rotational level:

  $$
  J_{\max} = \sqrt{\frac{k_B T}{2 h c B}} - \frac{1}{2} \quad (\text{round to nearest integer})
  $$

- **Validity & Limits:** Microwave rotational spectroscopy requires $B$ in $\text{cm}^{-1}$ when using $hcB/(k_B T)$; in frequency units ($B_{\text{Hz}} = \frac{h}{8\pi^2 I}$), spacing is $2B_{\text{Hz}}$ and replace $hcB$ with $h B_{\text{Hz}}$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

J = np.arange(0, 16)
# Choose hcB/(k_B T) = 0.03 => J_max = sqrt(1/0.06) - 0.5 = 3.58 (~4)
beta_B = 0.03
pop = (2 * J + 1) * np.exp(-beta_B * J * (J + 1))
pop_norm = pop / np.max(pop)
J_max = np.sqrt(1.0 / (2.0 * beta_B)) - 0.5

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.8), gridspec_kw={'height_ratios': [1.0, 1.2]})

# Top: Population N_J / N_0
ax1.plot(J, pop_norm, 'ko-', lw=1.4, ms=4.5, label=r'$(2J+1)e^{-hcBJ(J+1)/k_BT}$')
ax1.axvline(J_max, color='#666666', linestyle='--', lw=1.1)
ax1.annotate(rf'$J_{{\max}} \approx {J_max:.1f}$', xy=(J_max, 0.98), xytext=(J_max - 0.1, 0.48), ha='center',
             fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax1.set_xlim(-0.5, 15.5)
ax1.set_ylim(0.0, 1.15)
ax1.set_xlabel(r'Rotational Quantum Number $J$')
ax1.set_ylabel(r'Relative Population')
ax1.set_title(r'Boltzmann Rotational Population & Microwave Stick Spectrum')
ax1.legend(loc='upper right', fontsize=8)
ax1.grid(True, linestyle=':', alpha=0.6)

# Bottom: Stick spectrum at nu_tilde = 2B(J+1)
J_tr = np.arange(0, 13)
nu_B = 2 * (J_tr + 1)
intens = pop_norm[:13]
ax2.vlines(nu_B, 0.0, intens, color='black', lw=2.0)
ax2.annotate('', xy=(4.0, 0.25), xytext=(2.0, 0.25),
             arrowprops=dict(arrowstyle='<->', color='#444444', lw=1.0))
ax2.text(3.0, 0.12, r'$2B$', ha='center', fontsize=8.5)
ax2.set_xlim(0.0, 28.0)
ax2.set_ylim(0.0, 1.12)
ax2.set_xlabel(r'Wavenumber $\tilde{\nu} / B$ ($J \to J+1$)')
ax2.set_ylabel(r'Line Intensity')
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **First Line vs. Spacing Trap:** The **first** rotational line ($J = 0 \to 1$) is at **$2B$**, and the **spacing** between adjacent lines is also **$2B$** (unlike Raman, where first is $6B$ and spacing is $4B$!).
- **$J_{\max}$ Formula Trap:** Do not forget the $-\frac{1}{2}$ in $J_{\max} = \sqrt{\frac{k_B T}{2hcB}} - \frac{1}{2}$.

**Logical Bridge:** Now let us step up in energy by ~1000× into the **infrared** region, where the chemical bond itself stretches and compresses like a spring.

---

### 06.3 Pure Vibrational (Infrared) Spectra & Morse Anharmonicity

**Guiding Question:** How does bond anharmonicity break the equal spacing of harmonic vibrations, allow overtones, and let us measure the dissociation energy from a Birge–Sponer plot?

**Plain-Language Idea:**
A diatomic bond vibrating near its equilibrium length $r_e$ behaves like a quantum harmonic oscillator with equally spaced levels $\tilde{\nu}_e(v + \frac{1}{2})$, producing a single infrared absorption line whenever the dipole moment changes with bond length ($\frac{d\mu}{dr} \neq 0$). Real bonds, however, break if stretched too far (**Morse potential**), which squeezes higher vibrational levels closer together and unlocks weak **overtones** ($\Delta v = \pm 2, \pm 3, \dots$). Plotting the shrinking level spacing $\Delta G$ vs. $v$ (**Birge–Sponer plot**) extrapolates directly to the dissociation limit!

**Core Math, Conditions & Limits:**
- **Harmonic Oscillator Model:** $\tilde{\nu}_e = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}}$ (in $\text{cm}^{-1}$), $G(v) = \tilde{\nu}_e\left(v + \frac{1}{2}\right)$ ($v = 0, 1, 2, \dots$).
  - **Gross selection rule:** $\frac{d\mu}{dr} \neq 0$ (dipole moment must *change* during vibration—heteronuclear active, homonuclear inactive).
  - **Specific rule (harmonic):** $\Delta v = \pm 1$, giving a single line at $\tilde{\nu}_e$.
- **Anharmonic Morse Potential & Energy Terms:**
  $V(r) = D_e\left[1 - e^{-a(r-r_e)}\right]^2$ gives exact vibrational term values:

  $$
  G(v) = \tilde{\nu}_e\left(v + \frac{1}{2}\right) - \tilde{\nu}_e x_e\left(v + \frac{1}{2}\right)^2 \quad (\text{cm}^{-1})
  $$

  where $x_e > 0$ is the anharmonicity constant ($x_e \sim 0.01$).
  - **Anharmonic selection rules:** $\Delta v = \pm 1, \pm 2, \pm 3, \dots$
    - **Fundamental** ($v = 0 \to 1$): $\Delta G_{1/2} = \tilde{\nu}_e(1 - 2x_e)$ (strongest).
    - **First overtone** ($v = 0 \to 2$): $2\tilde{\nu}_e(1 - 3x_e)$ (weak).
    - **Second overtone** ($v = 0 \to 3$): $3\tilde{\nu}_e(1 - 4x_e)$ (very weak).
    - **Hot bands** ($v = 1 \to 2$, etc.): $\tilde{\nu}_e(1 - 4x_e)$ (weak at room $T$; grow rapidly as $T$ rises!).
- **Dissociation Energy ($D_e$ vs. $D_0$) & Birge–Sponer Plot:**
  Adjacent spacing $\Delta G_{v+1/2} = G(v+1) - G(v) = \tilde{\nu}_e - 2\tilde{\nu}_e x_e(v+1)$ decreases linearly with $v$ until $\Delta G = 0$ at $v_{\max}$:

  $$
  D_e = \frac{\tilde{\nu}_e}{4 x_e} \quad (\text{from potential minimum}), \qquad D_0 = D_e - G(0) = D_e - \frac{1}{2}\tilde{\nu}_e + \frac{1}{4}\tilde{\nu}_e x_e \quad (\text{from } v=0)
  $$

  In a **Birge–Sponer plot** ($\Delta G_{v+1/2}$ vs. $v + 1/2$), the area under the line equals $D_0$.
- **Isotope Shift:** Because force constant $k$ is electronic (mass-independent), $\tilde{\nu}_e = \frac{1}{2\pi c}\sqrt{\frac{k}{\mu}} \propto \frac{1}{\sqrt{\mu}}$.
- **Validity & Limits:** The Morse potential is exact up to quadratic $(v+1/2)^2$ terms; real potentials near dissociation deviate slightly, so linear Birge–Sponer extrapolation tends to slightly overestimate $D_0$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 4.0))

# Left: Morse vs Harmonic potential
r = np.linspace(0.55, 3.2, 500)
re = 1.0
De = 1.0
a = 1.6
V_morse = De * (1.0 - np.exp(-a * (r - re)))**2
V_harm = De * (a * (r - re))**2

ax1.plot(r, V_morse, color='black', lw=1.8, label=r'Morse $V(r)$')
ax1.plot(r, V_harm, color='#777777', ls='--', lw=1.3, label=r'Harmonic')
ax1.axhline(De, color='#555555', ls=':', lw=1.0)
ax1.text(2.45, 1.03, r'$D_e$', fontsize=8.5)

# Converging vibrational levels
xe = 0.08
we = 0.32
for v in range(6):
    Gv = we * (v + 0.5) - we * xe * (v + 0.5)**2
    if Gv < De:
        # turning points: 1 - exp(-a(r-re)) = +/- sqrt(Gv/De)
        s = np.sqrt(Gv / De)
        r_left = re - np.log(1.0 + s) / a
        r_right = re - np.log(1.0 - s) / a
        ax1.plot([r_left, r_right], [Gv, Gv], color='#333333', lw=1.1)

# D_0 arrow from v=0
G0 = we * 0.5 - we * xe * 0.25
ax1.annotate('', xy=(2.75, De), xytext=(2.75, G0),
             arrowprops=dict(arrowstyle='<->', color='black', lw=1.0))
ax1.text(2.80, 0.55, r'$D_0$', fontsize=8.5)

ax1.set_xlim(0.55, 3.15)
ax1.set_ylim(0.0, 1.25)
ax1.set_xlabel(r'Internuclear Distance $r / r_e$')
ax1.set_ylabel(r'Potential Energy $V(r) / D_e$')
ax1.set_title(r'Morse Potential & Levels')
ax1.legend(loc='upper left', fontsize=7.5)
ax1.grid(True, linestyle=':', alpha=0.5)

# Right: Birge-Sponer Plot
v_half = np.linspace(0.5, 6.25, 100)  # v + 1/2
dG = we - 2.0 * we * xe * (v_half + 0.5)
dG = np.maximum(dG, 0.0)
ax2.plot(v_half, dG, color='black', lw=1.8, label=r'$\Delta G_{v+1/2}$')
ax2.fill_between(v_half, 0.0, dG, color='#dddddd', alpha=0.7, label=r'Area $= D_0$')
ax2.set_xlim(0.0, 6.8)
ax2.set_ylim(0.0, 0.35)
ax2.set_xlabel(r'$v + 1/2$')
ax2.set_ylabel(r'Level Spacing $\Delta G_{v+1/2}$')
ax2.set_title(r'Birge–Sponer Plot')
ax2.legend(loc='upper right', fontsize=8)
ax2.grid(True, linestyle=':', alpha=0.5)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **$D_e$ vs. $D_0$ Trap:** $D_e = \frac{\tilde{\nu}_e}{4x_e}$ is measured from the **bottom of the potential well**, whereas spectroscopic dissociation energy $D_0 = D_e - G(0)$ is measured from the **$v=0$ ground level**!
- **Overtone Ratio Trap:** Because of anharmonicity ($x_e > 0$), the first overtone ($0\to 2$) is **strictly less** than twice the fundamental ($0\to 1$): $\tilde{\nu}_{0\to 2} = 2\tilde{\nu}_{0\to 1} - 2\tilde{\nu}_e x_e$.

**Logical Bridge:** Molecules in the gas phase rotate *while* they vibrate—how do simultaneous changes in $v$ and $J$ split a single IR band into P- and R-branches?

---

### 06.4 Vibration–Rotation (Ro-Vibrational) Spectra: P- & R-Branches

**Guiding Question:** Why does an infrared vibration–rotation band of a diatomic molecule split into two series (P- and R-branches) around a missing central line $\tilde{\nu}_0$?

**Plain-Language Idea:**
When a heteronuclear diatomic molecule absorbs an IR photon ($v = 0 \to 1$), angular momentum conservation forces its rotational state to change by $\Delta J = \pm 1$ (since $\Delta J = 0$ is forbidden for $\Sigma \to \Sigma$ states with no electronic angular momentum along the bond). Transitions with $\Delta J = -1$ form the low-frequency **P-branch**, $\Delta J = +1$ form the high-frequency **R-branch**, and the absent $\Delta J = 0$ (**Q-branch**) leaves a characteristic **$4B$ central gap** at the band origin $\tilde{\nu}_0$.

**Core Math, Conditions & Limits:**
- **Combined Ro-Vibrational Term & Vibration–Rotation Interaction:**

  $$
  T(v, J) = G(v) + F_v(J) = G(v) + B_v J(J+1), \qquad B_v = B_e - \alpha_e\left(v + \frac{1}{2}\right)
  $$

  where $\alpha_e > 0$ is small ($B_1 < B_0$ because average bond length expands in higher $v$).
- **Selection Rules & P-, R-Branches ($v = 0 \to 1$, $\Delta J = J' - J''$):**
  For a $\Sigma$ electronic ground state, $\Delta v = \pm 1$ and **$\Delta J = \pm 1$** ($\Delta J = 0$ forbidden).
  - **Constant-$B$ Approximation ($B_1 \approx B_0 = B$, $\tilde{\nu}_0 = G(1) - G(0)$):**
    - **R-branch ($\Delta J = +1$, $J'' = 0, 1, 2, \dots$):** $\tilde{\nu}_R(J'') = \tilde{\nu}_0 + 2B(J'' + 1)$ $\implies \tilde{\nu}_0 + 2B, \tilde{\nu}_0 + 4B, \dots$
    - **P-branch ($\Delta J = -1$, $J'' = 1, 2, 3, \dots$):** $\tilde{\nu}_P(J'') = \tilde{\nu}_0 - 2B J''$ $\implies \tilde{\nu}_0 - 2B, \tilde{\nu}_0 - 4B, \dots$
    - **Absent Band Origin ($\tilde{\nu}_0$):** No $J'' \to J''$ transition, leaving a **$4B$ gap** between $P(1)$ and $R(0)$!
  - **Exact $B_v$-Dependence ($B_1 < B_0$, writing $m = J'' + 1$ for R and $m = -J''$ for P):**

    $$
    \tilde{\nu}(m) = \tilde{\nu}_0 + (B_1 + B_0)m + (B_1 - B_0)m^2 \qquad (m = \pm 1, \pm 2, \dots)
    $$

    Since $B_1 - B_0 = -\alpha_e < 0$, the quadratic term bends lines to lower wavenumbers: **R-branch lines converge** (get closer together) and **P-branch lines diverge** (spread farther apart)!
- **Validity & Limits:** A **Q-branch** ($\Delta J = 0$) *can* appear in diatomic molecules that have unpaired electronic orbital angular momentum along the axis ($\Lambda \neq 0$, such as $\text{NO}$ in a $^2\Pi$ state) or in perpendicular vibrations of polyatomic molecules.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

B0, B1 = 1.0, 0.94  # B1 < B0
nu0 = 100.0
J_vals = np.arange(1, 10)  # P(1)..P(9)
nu_P = nu0 - (B1 + B0) * J_vals + (B1 - B0) * (J_vals**2)

J_r = np.arange(0, 9)  # R(0)..R(8)
m_r = J_r + 1
nu_R = nu0 + (B1 + B0) * m_r + (B1 - B0) * (m_r**2)

# Envelope intensity
pop_P = (2 * J_vals + 1) * np.exp(-0.045 * J_vals * (J_vals + 1))
pop_R = (2 * J_r + 1) * np.exp(-0.045 * J_r * (J_r + 1))
pop_P /= np.max(pop_R)
pop_R /= np.max(pop_R)

fig, ax = plt.subplots(figsize=(6.5, 4.0))
ax.vlines(nu_P, 0.0, pop_P, color='#444444', lw=1.8, label=r'P-branch ($\Delta J=-1$, diverges)')
ax.vlines(nu_R, 0.0, pop_R, color='black', lw=1.8, label=r'R-branch ($\Delta J=+1$, converges)')
ax.axvline(nu0, color='#888888', linestyle=':', lw=1.2)
ax.text(nu0, 1.04, r'Missing Q ($\tilde{\nu}_0$)', ha='center', fontsize=8,
        bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='none', alpha=0.9))

ax.annotate('', xy=(nu_R[0], 0.25), xytext=(nu_P[0], 0.25),
            arrowprops=dict(arrowstyle='<->', color='black', lw=1.0))
ax.text(nu0, 0.14, r'$4B$ gap', ha='center', fontsize=8.5,
        bbox=dict(boxstyle='round,pad=0.15', fc='white', ec='#888888', lw=0.6))

ax.set_xlim(77.0, 117.0)
ax.set_ylim(0.0, 1.18)
ax.set_xlabel(r'Wavenumber $\tilde{\nu}$ (with $B_0=1$, $\tilde{\nu}_0=100$)')
ax.set_ylabel(r'Relative Intensity')
ax.set_title(r'Ro-Vibrational Band ($\Sigma \to \Sigma$): P- & R-Branches ($B_1 < B_0$)')
ax.legend(loc='upper left', fontsize=7.8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Central Gap Trap:** The spacing between $P(1)$ ($\tilde{\nu}_0 - 2B$) and $R(0)$ ($\tilde{\nu}_0 + 2B$) is **$4B$** (twice the normal $2B$ spacing inside each branch!).
- **Convergence/Divergence Trap:** Because $B_1 < B_0$ ($r_1 > r_0$), the **R-branch converges** and the **P-branch diverges** (never the reverse!).

**Logical Bridge:** So far the molecule stayed in its ground electronic state; what happens when a visible or UV photon kicks an electron into a higher electronic potential curve $V'(r)$?

---

## Part 06 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Born–Oppenheimer | $E_{\text{el}} : E_{\text{vib}} : E_{\text{rot}} \approx 1 : \sqrt{m_e/M} : m_e/M$ | $m_e \ll M$ separation | Swapping $\sqrt{m_e/M}$ and $m_e/M$ |
| Pure Rotational (MW) | $F(J) = BJ(J+1) - DJ^2(J+1)^2$, $\tilde{\nu} = 2B(J+1)$ | $\boldsymbol{\mu}_0 \neq 0$; $J_{\max} = \sqrt{\frac{k_B T}{2hcB}} - \frac{1}{2}$ | Expecting MW lines from homonuclear $\text{N}_2, \text{O}_2$ |
| Pure Vibrational (IR) | $G(v) = \tilde{\nu}_e(v+\frac{1}{2}) - \tilde{\nu}_e x_e(v+\frac{1}{2})^2$ | $\frac{d\mu}{dr} \neq 0$; $D_e = \frac{\tilde{\nu}_e}{4x_e}$, $D_0 = D_e - G(0)$ | Confusing $D_e$ (well bottom) with $D_0$ ($v=0$) |
| Ro-Vibrational | $\tilde{\nu}_{R,P} = \tilde{\nu}_0 + (B_1+B_0)m + (B_1-B_0)m^2$ | No Q-branch ($\Sigma\to\Sigma$); $4B$ gap at $\tilde{\nu}_0$ | Thinking R-branch diverges instead of converges |

> **Next Question (Leads to Part 07):** When a molecule undergoes an *electronic* transition in the UV/visible, why do vertical transitions on $V(r)$ curves (the Franck–Condon principle) and Fortrat parabolas govern the band intensities and band heads?

---

## Part 07: Electronic Transitions in Diatomic Molecules & Franck–Condon Principle
**Syllabus Keywords Covered:** Molecular electronic states and selection rules (term symbols $^{2S+1}\Lambda_{g/u}^{\pm}$ with $\Lambda = 0,1,2 \to \Sigma,\Pi,\Delta$, molecular potential energy curves $V(r)$, electronic selection rules $\Delta\Lambda = 0,\pm 1$, $\Delta S = 0$, $g \leftrightarrow u$, $\Sigma^+ \leftrightarrow \Sigma^+$, $\Sigma^- \leftrightarrow \Sigma^-$); Vibronic progressions and rotational fine structure (vibronic wavenumbers $\tilde{\nu} = \tilde{\nu}_e + G'(v') - G''(v'')$, band progressions and sequences, rotational P-, Q- allowed when $\Delta\Lambda \neq 0$ or $\Lambda \neq 0$, and R-branches, Fortrat parabola and band-head formation: red-degraded for $B' < B''$, violet-degraded for $B' > B''$); Franck–Condon principle (classical vertical transitions on $V(r)$ curves and quantum overlap factor $\lvert\langle \psi_{v'} \lvert \psi_{v''} \rangle\rvert^2$, intensity patterns for $\Delta r_e = 0$, small $\Delta r_e$, and large $\Delta r_e$ including dissociation continuum, predissociation basics).

> **Opening Question (From Previous Part):** When a molecule undergoes an *electronic* transition in the UV/visible, why do vertical transitions on $V(r)$ curves (the Franck–Condon principle) and Fortrat parabolas govern the band intensities and band heads?

---

### 07.1 Molecular Electronic States & Selection Rules

**Guiding Question:** How do we label electronic states of diatomic molecules with $^{2S+1}\Lambda_{g/u}^{\pm}$, and which electronic transitions are electric-dipole allowed?

**Plain-Language Idea:**
In a diatomic molecule, the cylindrical electric field along the internuclear $z$-axis breaks spherical symmetry, so total orbital angular momentum $L$ is no longer conserved—only its projection $\Lambda = |M_L|$ along the bond axis is a good quantum number. States with $\Lambda = 0, 1, 2, \dots$ are labeled $\Sigma, \Pi, \Delta, \dots$. Just like atoms, allowed UV/visible transitions obey strict symmetry selection rules on $\Lambda$, spin $S$, inversion parity ($g \leftrightarrow u$ for homonuclear molecules), and reflection symmetry ($\Sigma^+ \leftrightarrow \Sigma^+$).

**Core Math, Conditions & Limits:**
- **Molecular Term Symbol $^{2S+1}\Lambda_{g/u}^{\pm}$:**
  - $\Lambda = |\sum m_{l,i}| \in \{0, 1, 2, 3, \dots\} \leftrightarrow \{\Sigma, \Pi, \Delta, \Phi, \dots\}$ (orbital projection along bond axis; $\Sigma$ is non-degenerate, $\Pi, \Delta, \dots$ are 2-fold orbitally degenerate).
  - $2S + 1$: spin multiplicity.
  - **Reflection symmetry ($\pm$ for $\Sigma$ states only):** $+$ if electronic wavefunction stays unchanged upon reflection through a plane containing the nuclei; $-$ if it changes sign.
  - **Inversion symmetry ($g/u$ for homonuclear diatomics only):** *gerade* ($g$, even under inversion through molecular center) or *ungerade* ($u$, odd).
- **Electronic Electric-Dipole Selection Rules:**
  1. **$\Delta\Lambda = 0, \pm 1$** ($\Sigma \leftrightarrow \Sigma$, $\Sigma \leftrightarrow \Pi$, $\Pi \leftrightarrow \Delta$, etc.).
  2. **$\Delta S = 0$** (no singlet $\leftrightarrow$ triplet in light molecules).
  3. **Homonuclear parity (Laporte):** **$g \leftrightarrow u$** ONLY ($g \not\leftrightarrow g$, $u \not\leftrightarrow u$).
  4. **$\Sigma$ reflection:** **$\Sigma^+ \leftrightarrow \Sigma^+$** and **$\Sigma^- \leftrightarrow \Sigma^-$** ($\Sigma^+ \not\leftrightarrow \Sigma^-$).
- **Validity & Limits:** Spin–orbit coupling in heavy molecules (e.g., $\text{I}_2$) relaxes $\Delta S = 0$ slightly, allowing weak singlet–triplet bands.

**GATE Exam Focus & Traps:**
- **Reflection Sign Trap:** $\Sigma^+ \leftrightarrow \Sigma^+$ and $\Sigma^- \leftrightarrow \Sigma^-$ are **allowed**, whereas $\Sigma^+ \leftrightarrow \Sigma^-$ is **forbidden** (unlike parity $g \leftrightarrow u$, which *must* flip!).
- **$g/u$ Scope Trap:** $g$ and $u$ labels apply **only** to centrosymmetric (homonuclear) molecules like $\text{H}_2, \text{N}_2, \text{O}_2$, never to heteronuclear $\text{CO}$ or $\text{HCl}$.

**Logical Bridge:** Each electronic transition carries a whole forest of vibrational and rotational sub-bands—how do we organize them into progressions, Fortrat parabolas, and band heads?

---

### 07.2 Vibronic Progressions, Fortrat Parabola & Band Heads

**Guiding Question:** Why do electronic spectra show sharp "band heads" where rotational lines pile up and turn back, and how does the Fortrat parabola predict red- vs. violet-degraded bands?

**Plain-Language Idea:**
Unlike pure IR bands where $B_1$ and $B_0$ differ by less than $1\%$, an electronic excitation changes chemical bonding dramatically—so upper and lower rotational constants $B'$ and $B''$ can differ by $10\%$–$30\%$. Plotting line wavenumber $\tilde{\nu}(m)$ vs. running index $m$ traces a **Fortrat parabola**. The vertex of this parabola is the **band head**, where many rotational lines crowd together before reversing direction—creating a sharp edge shaded either toward lower wavenumbers (**red-degraded**) or higher wavenumbers (**violet-degraded**).

**Core Math, Conditions & Limits:**
- **Vibronic Coarse Structure (Double Prime = Lower State, Single Prime = Upper State):**
  Ignoring rotation, electronic + vibrational transition wavenumbers are:

  $$
  \tilde{\nu} = \tilde{\nu}_e + G'(v') - G''(v'')
  $$

  - **Band progression:** Series of bands sharing a common lower $v''$ (e.g., $v''=0 \to v' = 0, 1, 2, \dots$ in absorption) or common upper $v'$ (in emission).
  - **Sequence:** Group of bands with constant $\Delta v = v' - v''$ (e.g., $0\to 0, 1\to 1, 2\to 2$).
- **Rotational Fine Structure (P-, Q-, R-Branches):**
  - $\Delta J = \pm 1$ always; **Q-branch ($\Delta J = 0$) is allowed** whenever $\Delta\Lambda \neq 0$ or $\Lambda \neq 0$ (e.g., $\Pi \leftrightarrow \Sigma$ or $\Pi \leftrightarrow \Pi$), and forbidden only for $\Sigma \leftrightarrow \Sigma$.
  - Combining P ($m = -J''$) and R ($m = J'' + 1$) into one equation ($\tilde{\nu}_0 = \text{band origin}$):

    $$
    \tilde{\nu}_{P,R}(m) = \tilde{\nu}_0 + (B' + B'')m + (B' - B'')m^2 \qquad (m = \pm 1, \pm 2, \dots)
    $$

    and for Q-branch ($q = J''$): $\tilde{\nu}_Q(q) = \tilde{\nu}_0 + (B' - B'')q + (B' - B'')q^2$.
- **Fortrat Parabola & Band-Head Vertex:** Differentiating $\tilde{\nu}_{P,R}(m)$ with respect to $m$ sets the vertex (band head):

  $$
  m_{\text{head}} = -\frac{B' + B''}{2(B' - B'')}
  $$

  - **If $B' < B''$** (excited bond is *longer/weaker*, most common): $m_{\text{head}} > 0$ (head forms in the **R-branch**), and lines shade toward lower wavenumber (**red-degraded**).
  - **If $B' > B''$** (excited bond is *shorter/stronger*): $m_{\text{head}} < 0$ (head forms in the **P-branch**), and lines shade toward higher wavenumber (**violet-degraded**).
- **Validity & Limits:** Since $m$ is an integer, the actual band-head line is the integer closest to $m_{\text{head}}$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

B_pp = 1.0
B_p = 0.90  # B' < B'' => red-degraded, head in R-branch (m > 0)
m = np.linspace(-10.0, 22.0, 400)
nu_m = (B_p + B_pp) * m + (B_p - B_pp) * (m**2)  # nu_tilde - nu_0

m_head = -(B_p + B_pp) / (2.0 * (B_p - B_pp))
nu_head = (B_p + B_pp) * m_head + (B_p - B_pp) * (m_head**2)

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.8), sharex=True, gridspec_kw={'height_ratios': [1.6, 0.9]})

ax1.plot(nu_m[m >= 0], m[m >= 0], color='black', lw=1.8, label=r'R-branch ($m > 0$)')
ax1.plot(nu_m[m < 0], m[m < 0], color='#555555', ls='--', lw=1.8, label=r'P-branch ($m < 0$)')
ax1.plot(nu_head, m_head, 'ko', ms=6)
ax1.axvline(nu_head, color='#888888', ls=':', lw=1.1)
ax1.axvline(0.0, color='#aaaaaa', ls=':', lw=1.0)
ax1.annotate(rf'Band head ($m={m_head:.1f}$)', xy=(nu_head, m_head), xytext=(nu_head - 14.0, m_head + 3.5),
             fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax1.set_ylabel(r'Running Index $m$')
ax1.set_title(r'Fortrat Parabola ($B^{\prime} < B^{\prime\prime} \Rightarrow$ Red-Degraded Band Head)')
ax1.set_ylim(-10.5, 22.5)
ax1.legend(loc='upper left', fontsize=8)
ax1.grid(True, linestyle=':', alpha=0.5)

# Bottom: Stick spectrum projection
m_int = np.arange(-10, 22)
m_int = m_int[m_int != 0]
nu_int = (B_p + B_pp) * m_int + (B_p - B_pp) * (m_int**2)
ax2.vlines(nu_int, 0.0, 1.0, color='black', lw=1.2)
ax2.axvline(nu_head, color='#888888', ls=':', lw=1.1)
ax2.text(nu_head - 3.0, 0.55, r'$\leftarrow$ Shaded to red', ha='right', fontsize=8,
         bbox=dict(boxstyle='round,pad=0.18', fc='white', ec='#888888', lw=0.6))
ax2.set_xlim(-28.0, 12.0)
ax2.set_ylim(0.0, 1.2)
ax2.set_xlabel(r'Wavenumber Shift $\tilde{\nu} - \tilde{\nu}_0$ (units of $B^{\prime\prime}$)')
ax2.set_ylabel(r'Lines')
ax2.set_yticks([])
ax2.grid(True, axis='x', linestyle=':', alpha=0.5)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Red vs. Violet Shading Trap:** **$B' < B''$** (longer excited bond) $\implies$ head in **R-branch** $\implies$ **red-degraded**; **$B' > B''$** (shorter excited bond) $\implies$ head in **P-branch** $\implies$ **violet-degraded**.
- **Q-Branch Allowance Trap:** Unlike $\Sigma \to \Sigma$ IR bands (no Q-branch), electronic $\Pi \leftrightarrow \Sigma$ bands **do** have a strong Q-branch!

**Logical Bridge:** Notice there is *no* selection rule on $\Delta v$ in electronic transitions—so what decides which vibrational transitions $(v''=0 \to v')$ are bright and which are dark?

---

### 07.3 The Franck–Condon Principle & Predissociation

**Guiding Question:** Why do electronic transitions appear as vertical arrows on potential energy curves, and how does the shift in equilibrium bond length $\Delta r_e = r_e' - r_e''$ control the vibrational intensity pattern and dissociation?

**Plain-Language Idea:**
An electronic jump takes roughly $10^{-15}\text{ s}$—so fast that the heavy nuclei barely move during the transition. On a $V(r)$ plot, the molecule therefore leaps **straight up vertically** at fixed internuclear distance $r$. Quantum mechanically, the transition intensity is proportional to the squared overlap $|\langle \psi_{v'} | \psi_{v''} \rangle|^2$ between the lower and upper vibrational wavefunctions. How much the upper curve's equilibrium radius $r_e'$ shifts relative to $r_e''$ determines whether the $(0,0)$ band dominates, a higher $v'$ band peaks, or the molecule flies apart (**dissociation / predissociation**).

**Core Math, Conditions & Limits:**
- **Quantum Mechanical Franck–Condon Factor:** Separating electronic dipole moment $\mathbf{d}_e$ from nuclear coordinates (Born–Oppenheimer) gives the vibronic transition dipole:

  $$
  \langle \psi_{e'} \psi_{v'} | \hat{\mathbf{d}} | \psi_{e''} \psi_{v''} \rangle \approx \mathbf{R}_{e'e''} \, \langle \psi_{v'} | \psi_{v''} \rangle \implies I_{v'v''} \propto \left|\langle \psi_{v'} | \psi_{v''} \rangle\right|^2
  $$

  where $\left|\langle \psi_{v'} | \psi_{v''} \rangle\right|^2$ is the **Franck–Condon factor** (overlap integral of vibrational wavefunctions).
- **Three Classic $\Delta r_e = r_e' - r_e''$ Intensity Patterns (from $v'' = 0$, peaked at $r_e''$):**
  1. **$\Delta r_e = 0$ ($r_e' = r_e''$):** Vertical line from $r_e''$ hits the center of $v' = 0$ directly. The **$(0,0)$ band is strongest**, and $(1,0), (2,0), \dots$ fade rapidly.
  2. **Small/Moderate $\Delta r_e > 0$ ($r_e' > r_e''$):** Vertical line from $r_e''$ hits the inner turning-point wall of an excited $v' > 0$ state (where $\psi_{v'}$ has its largest lobe). Intensity rises to a peak at some $v'_{\max} > 0$ and then falls.
  3. **Large $\Delta r_e \gg 0$ ($r_e' \gg r_e''$):** Vertical line from $r_e''$ shoots *above* the upper state's dissociation limit $D_e'$! A short vibrational progression is followed immediately by a **continuous absorption spectrum** (photodissociation).
- **Predissociation:** Occurs when a bound excited potential curve $V_1'(r)$ is crossed by a repulsive (or lower-dissociation) electronic curve $V_2'(r)$. Above the crossing energy—even *below* the true dissociation limit of $V_1'$—the molecule can cross non-radiatively onto $V_2'$ and break apart, blurring rotational fine structure into a **central continuum** between sharp bands.
- **Validity & Limits:** For $v'' = 0$, the maximum of $|\psi_0(r)|^2$ is at $r = r_e''$ (center); for $v' \ge 1$, $|\psi_{v'}(r)|^2$ peaks near the **classical turning points**.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.65, 2.55, 500)
V_g = 2.2 * (1.0 - np.exp(-1.8 * (r - 1.0)))**2
V_e = 2.8 + 2.0 * (1.0 - np.exp(-1.5 * (r - 1.32)))**2

fig, ax = plt.subplots(figsize=(6.4, 4.3))
ax.plot(r, V_g, color='black', lw=1.8, label=r'Ground state $V^{\prime\prime}(r)$ ($r_e^{\prime\prime}$)')
ax.plot(r, V_e, color='#444444', ls='--', lw=1.8, label=r'Excited state $V^{\prime}(r)$ ($r_e^{\prime} > r_e^{\prime\prime}$)')

# v''=0 level
E_g0 = 0.25
ax.plot([0.85, 1.18], [E_g0, E_g0], color='black', lw=1.4)
ax.text(0.82, E_g0, r'$v^{\prime\prime}=0$', ha='right', va='center', fontsize=8)

# Excited v'=0,1,2,3 levels
for v, dE in enumerate([0.22, 0.62, 0.98, 1.30]):
    Ev = 2.8 + dE
    s = np.sqrt(dE / 2.0)
    rl = 1.32 - np.log(1.0 + s) / 1.5
    rr = 1.32 - np.log(1.0 - s) / 1.5
    ax.plot([rl, rr], [Ev, Ev], color='#333333', lw=1.2)
    ax.text(rr + 0.03, Ev, rf'$v^{{\prime}}={v}$', va='center', fontsize=7.5)

# Vertical Franck-Condon transition from r_e'' = 1.0 up to v'=2 turning point
ax.annotate('', xy=(1.0, 2.8 + 0.98), xytext=(1.0, E_g0),
            arrowprops=dict(arrowstyle='->', color='black', lw=1.8))
ax.text(1.03, 2.15, r'Vertical transition' + '\n' + r'(nuclei stationary)', fontsize=8)

# Inset bar chart of FC intensity
ax_in = ax.inset_axes([0.62, 0.12, 0.34, 0.28])
vp = np.arange(0, 6)
fc = [0.12, 0.32, 0.35, 0.15, 0.05, 0.01]
ax_in.bar(vp, fc, color='#444444', edgecolor='black', lw=0.7)
ax_in.set_xticks(vp)
ax_in.set_yticks([])
ax_in.set_xlabel(r'$v^{\prime}$', fontsize=7.5)
ax_in.set_title(r'$|\langle\psi_{v^{\prime}}|\psi_0\rangle|^2$', fontsize=8)

ax.set_xlim(0.65, 2.55)
ax.set_ylim(0.0, 5.2)
ax.set_xlabel(r'Internuclear Distance $r$')
ax.set_ylabel(r'Potential Energy $V(r)$')
ax.set_title(r'Franck–Condon Principle ($r_e^{\prime} > r_e^{\prime\prime}$)')
ax.legend(loc='upper left', fontsize=7.8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Vertical Transition Trap:** In the Franck–Condon principle, $r$ stays constant during the electronic jump (**vertical** arrow), whereas nuclear momentum also stays nearly zero (so the arrow lands at a classical turning point of the upper $v'$ state!).
- **Predissociation vs. Dissociation Trap:** Ordinary dissociation gives a continuum **above** $D_0'$, whereas **predissociation** produces a blurred continuum **below** $D_0'$ due to curve crossing.

**Logical Bridge:** So far we have only studied direct *absorption and emission* of photons; what happens when a high-frequency laser photon *scatters* inelastically off a molecule—the **Raman effect**?

---

## Part 07 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Molecular States & Rules | $^{2S+1}\Lambda_{g/u}^\pm$; $\Delta\Lambda=0,\pm 1, \Delta S=0$ | $g\leftrightarrow u$, $\Sigma^+\leftrightarrow\Sigma^+$, $\Sigma^-\leftrightarrow\Sigma^-$ | Allowing $g\leftrightarrow g$ or $\Sigma^+\leftrightarrow\Sigma^-$ |
| Fortrat & Band Head | $m_{\text{head}} = -\frac{B'+B''}{2(B'-B'')}$ | $B'<B'' \implies$ R-head (red); $B'>B'' \implies$ P-head (violet) | Reversing red-degraded vs. violet-degraded signs |
| Franck–Condon | $I_{v'v''} \propto \lvert\langle \psi_{v'} \lvert \psi_{v''} \rangle\rvert^2$ | Vertical transition ($r = \text{const}$); $\Delta r_e=0 \implies (0,0)$ max | Assuming $(0,0)$ is always strongest when $r_e' \neq r_e''$ |

> **Next Question (Leads to Part 08):** How does inelastic light scattering (the Raman effect) probe rotational and vibrational levels of *non-polar* homonuclear molecules that are completely invisible in microwave and IR spectroscopy?

---

## Part 08: Raman Effect and Basics of Raman Spectroscopy
**Syllabus Keywords Covered:** Scattering mechanism and polarizability (classical induced dipole $\mathbf{p} = \boldsymbol{\alpha}\mathbf{E}$ and quantum virtual-state picture; gross selection rules: anisotropic polarizability for rotational Raman and $\frac{\partial\alpha}{\partial q} \neq 0$ for vibrational Raman, making homonuclear diatomics $\text{H}_2, \text{N}_2, \text{O}_2$ Raman active); Rayleigh, Stokes, and anti-Stokes lines (elastic Rayleigh $\tilde{\nu}_0$, red-shifted Stokes $\tilde{\nu}_0 - \Delta\tilde{\nu}$, blue-shifted anti-Stokes $\tilde{\nu}_0 + \Delta\tilde{\nu}$; intensity ratio $\frac{I_{\text{anti-Stokes}}}{I_{\text{Stokes}}} = \left(\frac{\tilde{\nu}_0 + \Delta\tilde{\nu}}{\tilde{\nu}_0 - \Delta\tilde{\nu}}\right)^4 e^{-hc\Delta\tilde{\nu}/(k_B T)}$); Pure rotational Raman spectra (selection rule $\Delta J = 0, \pm 2$ / O- and S-branches; Raman shifts $\lvert\Delta\tilde{\nu}\rvert = B(4J+6)$ for $J=0,1,2,\dots$; first line at $6B$ and spacing $4B$ vs. $2B$ in microwave; nuclear-spin statistical weights alternating line intensities in homonuclear diatomics); Vibrational Raman spectra and symmetry (selection rules $\Delta v = \pm 1$ and $\Delta J = 0, \pm 2$ / O-, Q-, S-branches; rule of mutual exclusion for centrosymmetric molecules; depolarization ratio basics).

> **Opening Question (From Previous Part):** How does inelastic light scattering (the Raman effect) probe rotational and vibrational levels of *non-polar* homonuclear molecules that are completely invisible in microwave and IR spectroscopy?

---

### 08.1 Raman Scattering Mechanism, Rayleigh, Stokes & Anti-Stokes Lines

**Guiding Question:** Why does scattering laser light off a molecule produce red-shifted (Stokes) and blue-shifted (anti-Stokes) sidebands, and why are anti-Stokes lines weaker than Stokes lines?

**Plain-Language Idea:**
When monochromatic light of frequency $\nu_0$ hits a molecule, its oscillating electric field $\mathbf{E}$ distorts the electron cloud, inducing an oscillating dipole $\mathbf{p} = \boldsymbol{\alpha}\mathbf{E}$ (where $\boldsymbol{\alpha}$ is the **polarizability**). Most photons scatter elastically at the exact same frequency (**Rayleigh**). However, if the polarizability itself changes as the molecule rotates or vibrates, the scattered light picks up beat frequencies $\nu_0 \pm \nu_{\text{mol}}$: **Stokes lines** (molecule gains energy from the photon) and **anti-Stokes lines** (already-excited molecule gives energy to the photon).

**Core Math, Conditions & Limits:**
- **Classical Induced Dipole & Quantum Virtual State:**
  $\mathbf{p}(t) = \boldsymbol{\alpha}(q, \theta)\,\mathbf{E}_0\cos(2\pi\nu_0 t)$. Expanding $\alpha(q) = \alpha_0 + \left(\frac{\partial\alpha}{\partial q}\right)_0 q_0\cos(2\pi\nu_m t)$ yields three scattered frequencies: $\nu_0$ (**Rayleigh**), $\nu_0 - \nu_m$ (**Stokes**), and $\nu_0 + \nu_m$ (**anti-Stokes**).
  Quantum mechanically, the incident photon $h\nu_0$ excites the molecule to a short-lived **virtual state** (not a real eigenstate), returning to a higher level (Stokes) or lower level (anti-Stokes).
- **Gross Selection Rules:**
  - **Rotational Raman active:** Molecule must have **anisotropic polarizability** (all linear/diatomic molecules—including homonuclear $\text{H}_2, \text{N}_2, \text{O}_2$—are rotationally Raman active! Only spherical tops like $\text{CH}_4, \text{SF}_6$ are rotationally Raman inactive).
  - **Vibrational Raman active:** Polarizability must change during vibration: $\left(\frac{\partial\alpha}{\partial q}\right)_0 \neq 0$ (symmetric stretch of $\text{H}_2, \text{CO}_2$ is strongly Raman active!).
- **Rayleigh, Stokes & Anti-Stokes Intensity Ratio:**
  Since Rayleigh/Raman scattering intensity scales as $\tilde{\nu}_{\text{scatt}}^4$ and the initial excited-state population is suppressed by the Boltzmann factor $e^{-hc\Delta\tilde{\nu}/(k_B T)}$:

  $$
  \frac{I_{\text{anti-Stokes}}}{I_{\text{Stokes}}} = \left(\frac{\tilde{\nu}_0 + \Delta\tilde{\nu}}{\tilde{\nu}_0 - \Delta\tilde{\nu}}\right)^4 \exp\left(-\frac{h c \Delta\tilde{\nu}}{k_B T}\right)
  $$

  For vibrational Raman ($\Delta\tilde{\nu} \sim 1000\text{ cm}^{-1}$ at $300\text{ K}$), $e^{-hc\Delta\tilde{\nu}/(k_B T)} \ll 1$, so anti-Stokes lines are **much weaker** than Stokes lines (whereas for low-energy rotational Raman, both have comparable strength).
- **Validity & Limits:** Intensity ratio formula assumes thermal equilibrium at temperature $T$ and excitation far from electronic resonance (non-resonant Raman).

**GATE Exam Focus & Traps:**
- **$\tilde{\nu}^4$ Prefactor Trap:** Do not forget the $\left(\frac{\tilde{\nu}_0 + \Delta\tilde{\nu}}{\tilde{\nu}_0 - \Delta\tilde{\nu}}\right)^4$ scattering-efficiency factor when computing exact anti-Stokes/Stokes ratios (it slightly favors anti-Stokes, though the Boltzmann exponential usually dominates).
- **Spherical Top Trap:** $\text{CH}_4$ and $\text{SF}_6$ are inactive in **both** microwave *and* pure rotational Raman (isotropic polarizability ellipsoid), though they have Raman-active *vibrations*!

**Logical Bridge:** What exact line positions and intensity alternations appear in the pure rotational Raman spectrum of a diatomic molecule?

---

### 08.2 Pure Rotational Raman Spectra & Nuclear-Spin Alternation

**Guiding Question:** Why is the selection rule $\Delta J = \pm 2$ in rotational Raman (instead of $\pm 1$ in microwave), giving a $6B$ first shift and $4B$ spacing, and why do alternate lines disappear in $\text{O}_2$ or $\text{CO}_2$?

**Plain-Language Idea:**
A cigar-shaped linear molecule's polarizability ellipsoid looks identical every $180^\circ$ (half-turn) of end-over-end rotation—twice per full revolution! That double frequency flips the Raman selection rule from $\Delta J = \pm 1$ to **$\Delta J = 0, \pm 2$**. As a result, the first rotational Raman line sits **$6B$** away from the Rayleigh line, and consecutive lines are spaced by **$4B$** (twice the $2B$ microwave spacing). In homonuclear molecules like $\text{O}_2$ or $\text{H}_2$, identical-nucleus exchange symmetry makes alternate $J$ levels either completely missing or weighted by nuclear spin!

**Core Math, Conditions & Limits:**
- **Selection Rule & Line Positions:**
  From $F(J) = B J(J+1)$ and $\Delta J = 0$ (Rayleigh), $\Delta J = +2$ (**S-branch**):

  $$
  |\Delta\tilde{\nu}_S(J)| = F(J+2) - F(J) = B\left[(J+2)(J+3) - J(J+1)\right] = B(4J + 6) \qquad (J = 0, 1, 2, \dots)
  $$

  - **First Stokes / anti-Stokes shift ($J=0 \to 2$):** **$6B$** from $\tilde{\nu}_0$.
  - **Subsequent lines ($J=1, 2, \dots$):** $10B, 14B, 18B, \dots$ $\implies$ **constant spacing = $4B$**.
  - **O-branch ($\Delta J = -2$, $J \ge 2$):** Gives the exact same shifts on the anti-Stokes side (or vice versa depending on labeling).
- **Nuclear-Spin Statistical Weights (Homonuclear Diatomics with Nuclear Spin $I$):**
  Total wavefunction must be symmetric (integer $I$, bosons) or antisymmetric (half-integer $I$, fermions) under nuclear exchange:
  - **$I = 0$ (bosonic spinless nuclei, e.g., $^{16}\text{O}_2$, $^{12}\text{C}^{16}\text{O}_2$):** Total wavefunction must be symmetric under nuclear exchange. In $^{16}\text{O}_2$, the $^3\Sigma_g^-$ ground electronic state is odd ($-1$) under nuclear exchange, forcing the rotational factor $(-1)^J$ to be odd—so **even $J$ levels are strictly missing**, leaving only $J = 1, 3, 5, \dots$ with Raman spacing $8B$ (first line at $10B$ for $J=1 \to 3$). Conversely, in $^{12}\text{C}^{16}\text{O}_2$ ($^1\Sigma_g^+$, even electronic symmetry), **odd $J$ levels are missing**, leaving only $J = 0, 2, 4, \dots$.
  - **General $I \neq 0$:** Ratio of statistical weights of symmetric to antisymmetric nuclear spin states is $\frac{I + 1}{I}$:
    - **$\text{H}_2$ ($I = 1/2$, fermions):** Ortho-$\text{H}_2$ (odd $J$, triplet nuclear spin) : Para-$\text{H}_2$ (even $J$, singlet nuclear spin) $= \mathbf{3 : 1}$ intensity alternation!
    - **$\text{N}_2$ ($I = 1$, bosons):** Even $J$ : Odd $J$ $= (I+1)/I = \mathbf{2 : 1}$ alternation.
- **Validity & Limits:** Centrifugal distortion $D$ is usually neglected in rotational Raman unless high-resolution spectra at high $J$ are analyzed.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

J = np.arange(0, 6)
shifts = 4 * J + 6  # 6, 10, 14, 18, 22, 26
intens = (2 * J + 1) * np.exp(-0.08 * J * (J + 1))
intens = 0.72 * intens / np.max(intens)

fig, ax = plt.subplots(figsize=(6.5, 3.9))
ax.vlines(0.0, 0.0, 1.0, color='black', lw=2.6, label=r'Rayleigh ($\Delta\tilde{\nu}=0$)')
ax.vlines(-shifts, 0.0, intens, color='#333333', lw=1.8, label=r'Stokes ($-6B, -10B, \dots$)')
ax.vlines(shifts, 0.0, 0.75 * intens, color='#666666', ls='--', lw=1.8, label=r'Anti-Stokes ($+6B, +10B, \dots$)')

ax.annotate('', xy=(6.0, 0.16), xytext=(0.0, 0.16),
            arrowprops=dict(arrowstyle='<->', color='black', lw=0.9))
ax.text(3.0, 0.21, r'$6B$', ha='center', fontsize=8.5)

ax.annotate('', xy=(10.0, 0.16), xytext=(6.0, 0.16),
            arrowprops=dict(arrowstyle='<->', color='#444444', lw=0.9))
ax.text(8.0, 0.21, r'$4B$', ha='center', fontsize=8.5)

ax.set_xlim(-29.0, 29.0)
ax.set_ylim(0.0, 1.18)
ax.set_xlabel(r'Raman Wavenumber Shift $\Delta\tilde{\nu} / B$')
ax.set_ylabel(r'Relative Intensity')
ax.set_title(r'Pure Rotational Raman Spectrum ($\Delta J = \pm 2$: $6B$ First Shift, $4B$ Spacing)')
ax.legend(loc='upper right', fontsize=7.8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **$6B$ and $4B$ vs. $2B$ Trap:** Pure rotational **microwave** has first line at **$2B$** and spacing **$2B$**; pure rotational **Raman** has first line at **$6B$** and spacing **$4B$**!
- **$\text{O}_2$ vs. $\text{CO}_2$ Missing Lines Trap:** Both have $I=0$ nuclei, so **every alternate $J$ is missing** (effective spacing doubles from $4B$ to $8B$): in $\text{CO}_2$ ($^1\Sigma_g^+$) odd $J$ vanish; in $\text{O}_2$ ($^3\Sigma_g^-$) even $J$ vanish!

**Logical Bridge:** What happens when a molecule undergoes a *vibrational* Raman transition ($\Delta v = \pm 1$), and how does symmetry separate IR-active modes from Raman-active modes?

---

### 08.3 Vibrational Raman Spectra, Mutual Exclusion & Depolarization

**Guiding Question:** Why does vibrational Raman feature a strong central Q-branch ($\Delta J = 0$), what is the rule of mutual exclusion for centrosymmetric molecules, and what does the depolarization ratio measure?

**Plain-Language Idea:**
When a molecule vibrates and scatters light simultaneously, $\Delta v = \pm 1$ combines with $\Delta J = 0, \pm 2$. Unlike IR ro-vibrational spectra of diatomics where $\Delta J = 0$ is forbidden, vibrational Raman *allows* $\Delta J = 0$, creating a strong, sharp central **Q-branch** flanked by weak **O-** ($\Delta J = -2$) and **S-branches** ($\Delta J = +2$). In molecules with a center of inversion (like $\text{CO}_2$ or benzene), IR and Raman obey the **rule of mutual exclusion**: no vibrational mode can be active in both!

**Core Math, Conditions & Limits:**
- **Vibrational Raman Branches ($\Delta v = +1$ Stokes, $\Delta J = 0, \pm 2$):**
  - **Q-branch ($\Delta J = 0$, all $J$):** $\tilde{\nu}_Q = \tilde{\nu}_0 - \tilde{\nu}_{\text{vib}}$ (all $J$ lines pile up into one intense sharp peak if $B_1 \approx B_0$).
  - **O-branch ($\Delta J = -2$, $J \ge 2$):** $\tilde{\nu}_O = \tilde{\nu}_0 - \tilde{\nu}_{\text{vib}} + B(4J - 2)$.
  - **S-branch ($\Delta J = +2$, $J \ge 0$):** $\tilde{\nu}_S = \tilde{\nu}_0 - \tilde{\nu}_{\text{vib}} - B(4J + 6)$.
- **Rule of Mutual Exclusion (Centrosymmetric Molecules):**
  If a molecule has an inversion center ($i$):
  - **IR-active modes** must change the dipole moment $\hat{\mathbf{d}}$ (odd parity, **$u$**).
  - **Raman-active modes** must change the polarizability $\boldsymbol{\alpha}$ (quadratic tensor $x_i x_j$, even parity, **$g$**).
  - Therefore: **No vibrational mode can be both IR-active and Raman-active** (e.g., in $\text{CO}_2$: symmetric stretch is Raman-only; asymmetric stretch and bend are IR-only).
- **Depolarization Ratio ($\rho$):**
  When illuminated with plane-polarized incident light, the ratio of perpendicular ($I_\perp$) to parallel ($I_\parallel$) scattered intensity is $\rho = \frac{I_\perp}{I_\parallel}$:
  - **Totally symmetric vibrations:** **Polarized** ($0 \le \rho < \frac{3}{4}$).
  - **Non-totally symmetric vibrations:** **Depolarized** ($\rho = \frac{3}{4}$ for plane-polarized excitation, or $\frac{6}{7}$ for unpolarized light).
- **Validity & Limits:** Mutual exclusion holds strictly **only** for molecules possessing a center of inversion; in non-centrosymmetric molecules (e.g., $\text{H}_2\text{O}, \text{NH}_3$), modes can be active in both IR and Raman!

**GATE Exam Focus & Traps:**
- **Mutual Exclusion Trap:** If an experiment sees the **same** vibrational frequency in both IR and Raman, the molecule **cannot** have a center of inversion (e.g., $\text{N}_2\text{O}$ is linear asymmetric $\text{N–N–O}$, not symmetric).
- **O/Q/S vs. P/Q/R Trap:** IR ro-vibrational bands have **P, R** (and sometimes Q) branches ($\Delta J = \pm 1, 0$); Raman bands have **O, Q, S** branches ($\Delta J = -2, 0, +2$).

**Logical Bridge:** Leaving optical and vibrational photons behind, our final Part explores four powerhouse resonance and nuclear/inner-shell spectroscopies: **NMR**, **ESR**, **X-Ray**, and **Mössbauer**.

---

## Part 08 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Scattering & Ratio | $\frac{I_{\text{aS}}}{I_S} = \left(\frac{\tilde{\nu}_0 + \Delta\tilde{\nu}}{\tilde{\nu}_0 - \Delta\tilde{\nu}}\right)^4 e^{-hc\Delta\tilde{\nu}/(k_B T)}$ | Rot: anisotropic $\alpha$; Vib: $\frac{\partial\alpha}{\partial q} \neq 0$ | Dropping $\tilde{\nu}^4$ prefactor in ratio |
| Rotational Raman | $\lvert\Delta\tilde{\nu}\rvert = B(4J + 6)$, $\Delta J = 0, \pm 2$ | First line $6B$, spacing $4B$; $\text{H}_2$ $3:1$, $\text{O}_2$ even-$J$ missing | Using microwave $2B$ spacing instead of $4B$ |
| Vibrational Raman | O-, Q-, S-branches ($\Delta v = \pm 1, \Delta J = 0, \pm 2$) | Centrosymmetric $\implies$ IR ($u$) $\cap$ Raman ($g$) $= \emptyset$; $\rho < 3/4$ polarized | Applying mutual exclusion to $\text{H}_2\text{O}$ or $\text{N}_2\text{O}$ |

> **Next Question (Leads to Part 09):** How do radio-frequency nuclear spins (NMR), microwave electron spins (ESR), inner-shell core electrons (X-rays), and recoilless nuclear $\gamma$-rays (Mössbauer) probe atomic and chemical environments?

---

## Part 09: NMR, ESR, X-Ray, and Mössbauer Spectroscopies
**Syllabus Keywords Covered:** Nuclear Magnetic Resonance / NMR (nuclei $I \neq 0$ in $B_0$, $\nu = \frac{\gamma_I B_0}{2\pi} = \frac{g_I \mu_N B_0}{h}$ in RF range, $\Delta m_I = \pm 1$, diamagnetic shielding and chemical shift $\delta = \frac{\nu - \nu_{\text{ref}}}{\nu_{\text{ref}}}\times 10^6\text{ ppm}$, spin–spin $J$-coupling $n+1$ rule for $I=1/2$, relaxation times $T_1, T_2$); Electron Spin Resonance / ESR / EPR (unpaired $S \neq 0$ in $B_0$, $h\nu = g_e\mu_B B_0$ with $g_e \approx 2.0023$ in microwave range, $\Delta m_S = \pm 1, \Delta m_I = 0$, hyperfine splitting $2I+1$ lines for single nucleus and $2nI+1$ lines with binomial ratios for $n$ equivalent $I=1/2$ nuclei); X-ray spectroscopy (continuous Bremsstrahlung and Duane–Hunt cutoff $\lambda_{\min} = \frac{hc}{eV}$, characteristic X-rays $K_\alpha, K_\beta, L_\alpha$, Moseley's law $\sqrt{\nu} = a(Z-b)$ e.g. $\tilde{\nu}_{K_\alpha} = R_\infty(Z-1)^2(1 - \frac{1}{4})$, absorption edges, spin–orbit doublets $K_{\alpha_1}, K_{\alpha_2}$, Auger electron emission); Mössbauer spectroscopy (recoilless nuclear $\gamma$-ray emission/absorption, free recoil $E_R = \frac{E_\gamma^2}{2Mc^2}$ vs. $\Gamma = \hbar/\tau$, Lamb–Mössbauer fraction $f = e^{-k^2\langle x^2\rangle}$, Doppler velocity scanning $\Delta E = \frac{v}{c}E_\gamma$, isomer shift $\propto \lvert\psi_s(0)\rvert^2$, electric quadrupole splitting for $I\ge 1$, nuclear magnetic Zeeman splitting e.g. $^{57}\text{Fe}$ 6-line sextet for $I_e=3/2 \to I_g=1/2$ with $\Delta m_I = 0,\pm 1$).

> **Opening Question (From Previous Part):** How do radio-frequency nuclear spins (NMR), microwave electron spins (ESR), inner-shell core electrons (X-rays), and recoilless nuclear $\gamma$-rays (Mössbauer) probe atomic and chemical environments?

---

### 09.1 Nuclear Magnetic Resonance (NMR) & $J$-Coupling

**Guiding Question:** How does a static magnetic field $B_0$ split nuclear spin states into the radio-frequency regime, and how do chemical shift $\delta$ and $J$-coupling reveal molecular structure?

**Plain-Language Idea:**
Nuclei with non-zero spin $I \neq 0$ (like $^1\text{H}, {}^{13}\text{C}, {}^{19}\text{F}, {}^{31}\text{P}$) act like weak magnets inside a strong field $B_0$ ($\sim 1$–$20\text{ T}$), absorbing **radio-frequency** (RF) photons to flip $m_I$ by $\pm 1$. Surrounding electrons slightly shield the nucleus from $B_0$, shifting its resonance by parts per million (**chemical shift** $\delta$). Neighboring non-equivalent nuclei also talk through bonding electrons (**$J$-coupling**), splitting each peak into $(2nI + 1)$ sub-peaks!

**Core Math, Conditions & Limits:**
- **Resonance Frequency & Selection Rule ($\Delta m_I = \pm 1$):**
  With nuclear magnetic moment $\mu_{I,z} = \gamma_I I_z = g_I \mu_N m_I$, adjacent $m_I$ levels split by:

  $$
  \Delta E = h\nu = g_I \mu_N B_0 \implies \nu = \frac{\gamma_I B_0}{2\pi} = \frac{g_I \mu_N B_0}{h} \qquad (\text{RF range: } 10\text{–}1000\text{ MHz})
  $$

  *(Note: Spinless even–even nuclei like $^{12}\text{C}, {}^{16}\text{O}$ have $I = 0$ and are NMR-inactive.)*
- **Diamagnetic Shielding & Chemical Shift ($\delta$):**
  Induced electron currents create $B_{\text{loc}} = B_0(1 - \sigma)$, where $\sigma$ is the shielding constant. Defining $\delta$ relative to a standard reference (TMS) makes $\delta$ **independent of $B_0$**:

  $$
  \delta = \frac{\nu_{\text{sample}} - \nu_{\text{ref}}}{\nu_{\text{ref}}} \times 10^6\text{ ppm}
  $$

- **Spin–Spin ($J$-) Coupling & Relaxation Times ($T_1, T_2$):**
  - Coupling through bonding electrons splits a signal due to $n$ equivalent neighboring nuclei of spin $I$ into **$2nI + 1$ lines**. For $I = 1/2$ protons, this gives **$n + 1$ lines** with **Pascal's triangle (binomial) intensity ratios** (e.g., $1:2:1$ triplet, $1:3:3:1$ quartet), separated by field-independent coupling constant $J$ (in Hz).
  - **Relaxation times:** **$T_1$** (spin–lattice / longitudinal relaxation: energy transfer to surroundings); **$T_2$** (spin–spin / transverse relaxation: phase decoherence among spins; sets natural linewidth $\Delta\nu \sim 1/(\pi T_2)$). Always $T_2 \le T_1$.
- **Validity & Limits:** Simple $(n+1)$ Pascal splitting holds in the weak-coupling limit $|\nu_A - \nu_X| \gg J$ ($AX$ system).

**GATE Exam Focus & Traps:**
- **Field-Dependence Trap:** Peak separation in Hz from **chemical shift** scales linearly with $B_0$ ($\Delta\nu \propto B_0$, while $\delta$ in ppm is constant), whereas **$J$-coupling** (in Hz) is **independent of $B_0$**!
- **Relaxation Order Trap:** $T_2 \le T_1$ always (transverse dephasing is at least as fast as longitudinal energy relaxation).

**Logical Bridge:** Replacing the heavy nucleus ($\mu_N$) with a light unpaired electron ($\mu_B \approx 1836\,\mu_N$) boosts the resonance frequency from RF straight into the **microwave** band—**Electron Spin Resonance (ESR)**.

---

### 09.2 Electron Spin Resonance (ESR / EPR) & Hyperfine Multiplets

**Guiding Question:** Why does ESR operate in the microwave region instead of RF, and how do nearby nuclei split an ESR signal into $2nI+1$ hyperfine lines?

**Plain-Language Idea:**
Any molecule, free radical, or crystal defect with an **unpaired electron** ($S \neq 0$) has a magnetic moment ~660× larger than a proton, so in a modest magnetic field ($B_0 \sim 0.3\text{ T}$) it resonates at **microwave** frequencies ($\sim 9\text{–}10\text{ GHz}$). While the electron flips ($\Delta m_S = \pm 1$), nearby magnetic nuclei do not flip ($\Delta m_I = 0$), creating a hyperfine multiplet whose line count and binomial intensities identify which nuclei the unpaired electron visits.

**Core Math, Conditions & Limits:**
- **ESR Resonance Condition ($g_e \approx 2.0023$):**

  $$
  \Delta E = h\nu = g_e \mu_B B_0 \implies \nu \approx 28\text{ GHz/T} \times B_0 \quad (\text{microwave range})
  $$

- **Selection Rules & Hyperfine Splitting:**
  - **Selection rules:** **$\Delta m_S = \pm 1$** and **$\Delta m_I = 0$**.
  - **Single nucleus of spin $I$:** Splits the ESR line into **$2I + 1$ equally intense lines** (e.g., $I = 1/2$ gives 2 lines; $^{14}\text{N}$ with $I=1$ gives 3 equal lines).
  - **$n$ equivalent nuclei of spin $I$:** Splits the ESR line into **$2nI + 1$ lines**. For $n$ equivalent $I = 1/2$ nuclei (e.g., methyl radical $\cdot\text{CH}_3$, $n=3$), gives $n + 1$ lines ($4$ lines) with **binomial intensity ratios** ($1:3:3:1$).
  - For two non-equivalent groups ($n_1$ nuclei of spin $I_1$, $n_2$ of spin $I_2$): $(2n_1 I_1 + 1)(2n_2 I_2 + 1)$ lines.
- **Validity & Limits:** Fine structure in ESR (zero-field splitting) occurs only when $S \ge 1$ (two or more unpaired spins, e.g., triplet states); ESR spectra are commonly recorded as **first-derivative** curves ($dI/dB$ vs. $B$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.9))

# Left: S=1/2, I=1/2 four-level diagram vs B0
B = np.linspace(0.0, 1.0, 200)
a_hf = 0.25
E_up_p = 0.5 * B + 0.25 * a_hf
E_up_m = 0.5 * B - 0.25 * a_hf
E_dn_m = -0.5 * B + 0.25 * a_hf
E_dn_p = -0.5 * B - 0.25 * a_hf

ax1.plot(B, E_up_p, 'k-', lw=1.6, label=r'$m_S=+1/2, m_I=+1/2$')
ax1.plot(B, E_up_m, 'k--', lw=1.6, label=r'$m_S=+1/2, m_I=-1/2$')
ax1.plot(B, E_dn_m, color='#555555', ls='--', lw=1.5)
ax1.plot(B, E_dn_p, color='#555555', ls='-', lw=1.5)

# Two allowed Delta m_S = +/-1, Delta m_I = 0 transitions
ax1.annotate('', xy=(0.58, 0.5 * 0.58 + 0.25 * a_hf), xytext=(0.58, -0.5 * 0.58 - 0.25 * a_hf),
             arrowprops=dict(arrowstyle='<->', color='black', lw=1.3))
ax1.annotate('', xy=(0.82, 0.5 * 0.82 - 0.25 * a_hf), xytext=(0.82, -0.5 * 0.82 + 0.25 * a_hf),
             arrowprops=dict(arrowstyle='<->', color='#444444', lw=1.3))
ax1.text(0.54, 0.0, r'$\Delta m_I=0$', ha='right', va='center', fontsize=8)

ax1.set_xlim(0.0, 1.05)
ax1.set_ylim(-0.68, 0.68)
ax1.set_xlabel(r'Magnetic Field $B_0$ (arb. units)')
ax1.set_ylabel(r'Energy $E$')
ax1.set_title(r'ESR Hyperfine Levels ($S=1/2, I=1/2$)')
ax1.legend(loc='upper left', fontsize=7)
ax1.grid(True, linestyle=':', alpha=0.5)

# Right: 1:3:3:1 first-derivative quartet for .CH_3
b_scan = np.linspace(-3.0, 3.0, 800)
centers = [-1.5, -0.5, 0.5, 1.5]
weights = [1.0, 3.0, 3.0, 1.0]
w = 0.14
deriv = np.zeros_like(b_scan)
for c0, wt in zip(centers, weights):
    deriv += -wt * 2.0 * (b_scan - c0) / ((w**2 + (b_scan - c0)**2)**2)
deriv /= np.max(np.abs(deriv))

ax2.plot(b_scan, deriv, color='black', lw=1.5)
ax2.axhline(0.0, color='#888888', lw=0.8)
for c0, lbl in zip(centers, ['1', '3', '3', '1']):
    ax2.text(c0, 1.08, lbl, ha='center', fontsize=8.5, fontweight='bold')
ax2.set_xlim(-2.6, 2.6)
ax2.set_ylim(-1.15, 1.25)
ax2.set_xlabel(r'Magnetic Field $B - B_{\mathrm{res}}$ (arb. units)')
ax2.set_ylabel(r'Derivative Signal $dI/dB$')
ax2.set_title(r'$\cdot\mathrm{CH}_3$ Quartet ($1:3:3:1$)')
ax2.grid(True, linestyle=':', alpha=0.5)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Selection Rule Trap:** In ESR, $\Delta m_S = \pm 1$ and **$\Delta m_I = 0$** (the nucleus stays in the same $m_I$ state during the electron spin flip!).
- **Single vs. Multiple Nuclei Trap:** A *single* nucleus of spin $I=1$ gives $2(1)+1 = 3$ **equal-intensity** ($1:1:1$) lines, whereas *two* equivalent $I=1/2$ nuclei give $2+1=3$ lines with **$1:2:1$** binomial intensity!

**Logical Bridge:** Shifting from low-energy magnetic resonances ($10^{-6}$–$10^{-4}\text{ eV}$) to high-energy inner-shell atomic transitions ($1$–$100\text{ keV}$) brings us to **X-ray spectroscopy**.

---

### 09.3 X-Ray Spectroscopy: Bremsstrahlung, Moseley's Law & Auger Effect

**Guiding Question:** How do accelerating electrons generate both a sharp-cutoff continuous X-ray spectrum and element-specific Moseley lines, and what is the competing Auger process?

**Plain-Language Idea:**
When high-voltage electrons ($V \sim 10\text{–}50\text{ kV}$) slam into a metal target, two things happen: (1) electrons decelerate in nuclear electric fields, emitting a continuous **Bremsstrahlung** spectrum whose shortest wavelength $\lambda_{\min}$ occurs when an electron loses all its kinetic energy $eV$ in one photon; and (2) fast electrons knock out inner-shell ($K$ or $L$) core electrons, causing outer electrons to drop down and emit **characteristic X-rays** ($K_\alpha, K_\beta$)—or transfer that energy to eject an **Auger electron** instead.

**Core Math, Conditions & Limits:**
- **Duane–Hunt Cutoff (Continuous Bremsstrahlung):** Converting full electron kinetic energy $K = eV$ into a single X-ray photon $hc/\lambda_{\min}$ gives:

  $$
  \lambda_{\min} = \frac{h c}{e V} \approx \frac{12400}{V\text{ (volts)}}\text{ \AA}
  $$

  Notice $\lambda_{\min}$ depends **only** on accelerating voltage $V$, completely independent of the target material!
- **Characteristic X-Rays & Moseley's Law:**
  When an outer electron drops to fill an inner vacancy, inner-shell screening reduces nuclear charge to $(Z - b)$:

  $$
  \sqrt{\nu} = a(Z - b) \implies \tilde{\nu}_{K_\alpha} = R_\infty (Z - 1)^2 \left(\frac{1}{1^2} - \frac{1}{2^2}\right) = \frac{3}{4} R_\infty (Z - 1)^2
  $$

  (with $b \approx 1$ for $K_\alpha$ [$n=2 \to 1$], $b \approx 7.4$ for $L_\alpha$ [$n=3 \to 2$]).
- **Absorption Edges & Spin–Orbit Doublets:**
  - **Absorption edges ($K, L_{\text{I}}, L_{\text{II}}, L_{\text{III}}$):** Sharp jumps in X-ray absorption where photon energy $h\nu$ exceeds the binding energy of a core shell (notice $K$-edge energy $> K_\beta > K_\alpha$).
  - **Spin–orbit doublets:** $2p$ splits into $2p_{3/2}$ and $2p_{1/2}$, splitting $K_\alpha$ into **$K_{\alpha_1}$** ($2p_{3/2} \to 1s_{1/2}$, higher energy, $2\times$ intensity) and **$K_{\alpha_2}$** ($2p_{1/2} \to 1s_{1/2}$).
- **Auger Electron Emission (Radiationless Competitor):** Instead of emitting an X-ray photon when an $L$-electron fills a $K$-vacancy, the released energy $(E_K - E_L)$ ejects a second outer electron ($L$ or $M$) with element-specific kinetic energy $K_{\text{Auger}} \approx E_K - E_L - E_M$ (independent of incident beam energy).
- **Validity & Limits:** Moseley's $(Z-1)^2$ formula is non-relativistic; at very high $Z$, relativistic fine-structure corrections appear.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

lam = np.linspace(0.15, 2.4, 800)
lam_min = 0.35

# Bremsstrahlung (Kramers' law ~ (lam/lam_min - 1)/lam^3 for lam > lam_min)
I_brem = np.where(lam > lam_min, ((lam / lam_min) - 1.0) / (lam**3), 0.0)
I_brem /= np.max(I_brem)
I_brem *= 0.35

# Characteristic K_beta (shorter) and K_alpha (longer, taller)
K_beta = 0.48 * np.exp(-((lam - 0.63) / 0.015)**2)
K_alpha = 0.90 * np.exp(-((lam - 0.71) / 0.015)**2)
I_tot = I_brem + K_beta + K_alpha

fig, ax = plt.subplots(figsize=(6.3, 4.0))
ax.plot(lam, I_tot, color='black', lw=1.7, label=r'Total X-ray spectrum')
ax.plot(lam, I_brem, color='#666666', ls='--', lw=1.2, label=r'Continuous Bremsstrahlung')

ax.plot(lam_min, 0.0, 'ko', ms=5)
ax.annotate(r'Duane–Hunt $\lambda_{\min} = \frac{hc}{eV}$', xy=(lam_min, 0.02), xytext=(0.45, 0.10),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'$K_\beta$', xy=(0.63, 0.80), xytext=(0.42, 0.92),
            fontsize=9, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'$K_\alpha$', xy=(0.71, 1.22), xytext=(0.92, 1.18),
            fontsize=9, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(0.15, 2.35)
ax.set_ylim(0.0, 1.38)
ax.set_xlabel(r'Wavelength $\lambda$ ($\mathrm{\AA}$)')
ax.set_ylabel(r'Relative Intensity')
ax.set_title(r'X-Ray Emission Spectrum: Bremsstrahlung & Characteristic Lines')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Duane–Hunt Target Trap:** $\lambda_{\min} = \frac{hc}{eV}$ depends **only on voltage $V$**, never on target atomic number $Z$, whereas $K_\alpha, K_\beta$ wavelengths scale as $(Z - b)^{-2}$.
- **Moseley Screening Trap:** Use **$(Z - 1)^2$** (not $Z^2$) for $K_\alpha$ wavenumber!

**Logical Bridge:** Finally, jumping from keV atomic X-rays to $10\text{–}100\text{ keV}$ nuclear $\gamma$-rays—how did Mössbauer overcome nuclear recoil to achieve sub-nanometer-per-second resolution?

---

### 09.4 Mössbauer Spectroscopy: Recoilless Fraction & Hyperfine Observables

**Guiding Question:** Why does free-nucleus recoil normally destroy nuclear $\gamma$-ray resonance, how does locking nuclei in a solid crystal fix this, and what do the isomer shift, quadrupole splitting, and $^{57}\text{Fe}$ sextet measure?

**Plain-Language Idea:**
When a free nucleus emits a $\gamma$-ray of energy $E_\gamma \sim 14.4\text{ keV}$ (in $^{57}\text{Fe}$), momentum conservation kicks the nucleus backward, stealing recoil energy $E_R$ that is millions of times larger than the $\gamma$-ray's natural linewidth $\Gamma$—so another nucleus cannot reabsorb it! Rudolf Mössbauer discovered that embedding the nucleus inside a rigid crystal lattice transfers the recoil momentum to the **entire crystal** ($M_{\text{crystal}} \to \infty \implies E_R \to 0$), yielding ultra-sharp **recoilless** resonance scanned via tiny mm/s Doppler velocities.

**Core Math, Conditions & Limits:**
- **Recoil Energy vs. Natural Linewidth & Lamb–Mössbauer Fraction:**
  For a free nucleus of mass $M$ emitting a $\gamma$-photon of momentum $p_\gamma = E_\gamma / c$:

  $$
  E_R = \frac{p_\gamma^2}{2M} = \frac{E_\gamma^2}{2 M c^2}, \qquad \Gamma = \frac{\hbar}{\tau} \qquad (\text{for } ^{57}\text{Fe}: E_\gamma = 14.4\text{ keV},\; E_R \approx 1.9\times 10^{-3}\text{ eV} \gg \Gamma \approx 4.7\times 10^{-9}\text{ eV})
  $$

  In a solid crystal, the fraction of **zero-phonon (recoilless)** events is the **Lamb–Mössbauer fraction**:

  $$
  f = \exp\left(-k^2 \langle x^2 \rangle\right) \qquad \left(k = \frac{E_\gamma}{\hbar c},\; \langle x^2 \rangle = \text{mean-square vibrational amplitude}\right)
  $$

  Thus $f$ increases at **low temperature $T$**, **high Debye temperature $\Theta_D$**, and **moderate $E_\gamma$**.
- **Doppler Velocity Scanning:** Moving the source at velocity $v$ ($\sim \text{mm/s}$) shifts photon energy by:

  $$
  \Delta E = \frac{v}{c} E_\gamma
  $$

- **Three Hyperfine Observables (e.g., $^{57}\text{Fe}$ with $I_g = 1/2$, $I_e = 3/2$):**
  1. **Isomer (Chemical) Shift ($\delta_{\text{IS}}$):** Electrostatic shift from finite nuclear radius difference $(R_e^2 - R_g^2)$ interacting with $s$-electron density at the nucleus $|\psi_s(0)|^2$:

     $$
     \delta_{\text{IS}} \propto \left(R_e^2 - R_g^2\right)\left(|\psi_s(0)|_{\text{absorber}}^2 - |\psi_s(0)|_{\text{source}}^2\right)
     $$

     Measures oxidation state and $s$-electron density (since $p, d, f$ vanish at $r=0$).
  2. **Electric Quadrupole Splitting ($\Delta E_Q$):** Interaction of nuclear quadrupole moment $Q$ (**requires $I \ge 1$**) with an asymmetric **electric field gradient (EFG)** $V_{zz} \neq 0$. In $^{57}\text{Fe}$, $I_e = 3/2$ splits into **two** degenerate pairs ($m_I = \pm 3/2$ and $m_I = \pm 1/2$), while $I_g = 1/2$ stays unsplit $\implies$ **2-line doublet**.
  3. **Nuclear Magnetic Zeeman Splitting:** Internal hyperfine magnetic field $B_{\text{int}}$ splits $I_e = 3/2$ into 4 levels ($2I_e+1$) and $I_g = 1/2$ into 2 levels ($2I_g+1$). With M1 selection rule **$\Delta m_I = 0, \pm 1$**, this produces the famous **6-line $^{57}\text{Fe}$ sextet**!
- **Validity & Limits:** Mössbauer spectroscopy works only in solids (liquids/gases cannot absorb recoil into a lattice) and for $\gamma$-energies $\lesssim 150\text{ keV}$ (otherwise $f = e^{-k^2\langle x^2\rangle} \to 0$).

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.88, transform shape, >=Stealth]
  % Column titles
  \node[font=\small\bfseries, align=center] at (1.1, 5.7) {Isomer Shift\\[-2pt]\footnotesize ($1$ line)};
  \node[font=\small\bfseries, align=center] at (4.1, 5.7) {Quadrupole\\[-2pt]\footnotesize ($2$ lines)};
  \node[font=\small\bfseries, align=center] at (8.1, 5.7) {Magnetic Zeeman ($B_{\mathrm{int}}$)\\[-2pt]\footnotesize ($\Delta m_I = 0, \pm 1 \Rightarrow 6$-line sextet)};

  % 1. Isomer Shift
  \draw[very thick, black] (0.3, 4.4) -- (1.9, 4.4);
  \node[left, font=\scriptsize] at (0.25, 4.4) {$I_e = \frac{3}{2}$};
  \draw[very thick, black] (0.3, 1.0) -- (1.9, 1.0);
  \node[left, font=\scriptsize] at (0.25, 1.0) {$I_g = \frac{1}{2}$};
  \draw[->, thick, black] (1.1, 4.4) -- (1.1, 1.0) node[midway, fill=white, inner sep=1.5pt, font=\scriptsize] {$\delta_{\mathrm{IS}}$};

  % 2. Quadrupole Splitting
  \draw[very thick, black] (3.3, 4.75) -- (4.9, 4.75) node[right, font=\scriptsize] {$\pm 3/2$};
  \draw[very thick, black] (3.3, 4.05) -- (4.9, 4.05) node[right, font=\scriptsize] {$\pm 1/2$};
  \draw[<->, black!70] (5.42, 4.05) -- (5.42, 4.75) node[midway, right, font=\scriptsize] {$\Delta E_Q$};
  \draw[very thick, black] (3.3, 1.0) -- (4.9, 1.0) node[right, font=\scriptsize] {$\pm 1/2$};
  \draw[->, thick, black] (3.85, 4.75) -- (3.85, 1.0);
  \draw[->, thick, dashed, black!80] (4.35, 4.05) -- (4.35, 1.0);

  % 3. Magnetic Zeeman Splitting (4 excited, 2 ground -> 6 allowed transitions)
  \foreach \m/\y in {{+3/2}/5.0, {+1/2}/4.6, {-1/2}/4.2, {-3/2}/3.8} {
    \draw[thick, black] (6.4, \y) -- (9.8, \y);
    \node[right, font=\scriptsize] at (9.85, \y) {$\m$};
  }
  \draw[thick, black] (6.4, 1.35) -- (9.8, 1.35) node[right, font=\scriptsize] {$-1/2$};
  \draw[thick, black] (6.4, 0.65) -- (9.8, 0.65) node[right, font=\scriptsize] {$+1/2$};

  % 6 allowed transitions (Delta m_I = 0, +/-1)
  \draw[->, thick, black]            (6.75, 5.0) -- (6.75, 0.65); % +3/2 -> +1/2
  \draw[->, thick, black]            (7.30, 4.6) -- (7.30, 0.65); % +1/2 -> +1/2
  \draw[->, thick, black]            (7.85, 4.2) -- (7.85, 0.65); % -1/2 -> +1/2
  \draw[->, thick, dashed, black!75] (8.40, 4.6) -- (8.40, 1.35); % +1/2 -> -1/2
  \draw[->, thick, dashed, black!75] (8.95, 4.2) -- (8.95, 1.35); % -1/2 -> -1/2
  \draw[->, thick, dashed, black!75] (9.50, 3.8) -- (9.50, 1.35); % -3/2 -> -1/2

  % Dividers
  \draw[dotted, black!50] (2.5, 0.3) -- (2.5, 5.3);
  \draw[dotted, black!50] (6.20, 0.3) -- (6.20, 5.3);
\end{tikzpicture}
```

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

v = np.linspace(-10.0, 10.0, 900)  # Doppler velocity (mm/s)
def lorentz(x, x0, g=0.22):
    return (g**2) / ((x - x0)**2 + g**2)

trans_iso = 1.0 - 0.55 * lorentz(v, 0.4)
trans_quad = 1.0 - 0.45 * (lorentz(v, -0.7) + lorentz(v, 1.3))
pos_sex = [-5.3, -3.1, -0.9, 0.9, 3.1, 5.3]
int_sex = [0.60, 0.40, 0.22, 0.22, 0.40, 0.60]
trans_sex = 1.0 - sum(amp * lorentz(v, p) for p, amp in zip(pos_sex, int_sex))

fig, ax = plt.subplots(figsize=(6.4, 4.1))
ax.plot(v, trans_iso + 2.0, color='#666666', ls=':', lw=1.5, label=r'Isomer shift ($1$ line)')
ax.plot(v, trans_quad + 1.0, color='#333333', ls='--', lw=1.5, label=r'Quadrupole doublet ($2$ lines)')
ax.plot(v, trans_sex, color='black', ls='-', lw=1.6, label=r'Magnetic sextet ($6$ lines)')
ax.set_xlim(-8.5, 8.5)
ax.set_ylim(0.25, 3.45)
ax.set_yticks([])
ax.set_xlabel(r'Doppler Velocity $v$ ($\mathrm{mm/s}$)')
ax.set_ylabel(r'Relative Transmission (offset)')
ax.set_title(r'$^{57}\mathrm{Fe}$ Mössbauer Transmission Spectra ($\Delta E = \frac{v}{c}E_\gamma$)')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, axis='x', linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Recoil Factor-of-2 Trap:** Total energy mismatch between free emission ($E_\gamma - E_R$) and free absorption ($E_\gamma + E_R$) is **$2 E_R$** (not $E_R$).
- **Quadrupole & Sextet Trap:** In $^{57}\text{Fe}$, $I_g = 1/2$ has **zero** quadrupole moment, so quadrupole splitting affects **only** $I_e = 3/2$ (giving a **doublet**); magnetic splitting with $\Delta m_I = 0, \pm 1$ gives **6 lines** (not 8, because $+3/2 \to -1/2$ and $-3/2 \to +1/2$ violate $|\Delta m_I| \le 1$!).

---

## Part 09 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| NMR & $J$-Coupling | $\nu = \frac{g_I\mu_N B_0}{h}$, $\delta = \frac{\nu-\nu_{\text{ref}}}{\nu_{\text{ref}}}\times 10^6\text{ ppm}$ | $\Delta m_I = \pm 1$; $n+1$ lines ($I=1/2$); $T_2 \le T_1$ | Scaling $J$-coupling (Hz) with $B_0$ |
| ESR / EPR | $h\nu = g_e\mu_B B_0$ ($g_e \approx 2.0023$) | $\Delta m_S = \pm 1, \Delta m_I = 0$; $2nI+1$ lines | Allowing $\Delta m_I = \pm 1$ in ESR transitions |
| X-Ray & Auger | $\lambda_{\min} = \frac{hc}{eV}$, $\tilde{\nu}_{K_\alpha} = \frac{3}{4}R_\infty(Z-1)^2$ | $\lambda_{\min}$ independent of $Z$; Auger radiationless | Using $Z^2$ instead of $(Z-1)^2$ in Moseley's law |
| Mössbauer | $E_R = \frac{E_\gamma^2}{2Mc^2}$, $f = e^{-k^2\langle x^2\rangle}$, $\Delta E = \frac{v}{c}E_\gamma$ | Quadrupole needs $I \ge 1$; $^{57}\text{Fe}$: $\Delta m_I = 0,\pm 1 \implies 6$ lines | Counting 8 lines instead of 6 in $^{57}\text{Fe}$ sextet |
`
