```yaml
title: "Solid State Physics"
author: "GATE_NOTES"
date: ""
toc: true
fontsize: 10pt
```
# GATE 2027 Physics — Section 9: Solid State Physics

## Part 01: Elements of Crystallography
**Syllabus Keywords Covered:** Lattice and basis (Bravais lattices: 7 crystal systems, 14 Bravais lattices in 3D, 5 in 2D; primitive vs. conventional unit cells; Wigner–Seitz primitive cell; lattice translation vectors; basis); Common crystal structures (Simple Cubic SC, Body-Centered Cubic BCC, Face-Centered Cubic FCC, Hexagonal Close-Packed HCP with ideal $c/a = \sqrt{8/3}$, Diamond, Zinc Blende $\text{ZnS}$, $\text{NaCl}$, $\text{CsCl}$; coordination number, nearest-neighbor distance, number of atoms per unit cell, atomic packing fraction APF); Crystal planes and directions (Miller indices $(hkl)$ for planes and $[uvw]$ for directions, families $\{hkl\}$ and $\langle uvw\rangle$, interplanar spacing $d_{hkl}$ in cubic and general orthorhombic/tetragonal/hexagonal forms, angle between planes); Crystal symmetries (rotational symmetry operations 1-, 2-, 3-, 4-, 6-fold; crystallographic restriction theorem excluding 5-fold symmetry; reflection planes, inversion centers, point groups, space groups).

> **Opening Question (From Previous Part):** How do atoms arrange themselves in periodic solids, and how can we describe every crystal geometry using a small repeating mathematical blueprint?

---

### 01.1 Lattice, Basis & Unit Cells

**Guiding Question:** How do we separate the repeating geometry of a crystal from the actual atoms sitting at each site, and how do we choose the smallest repeating building block?

**Plain-Language Idea:**
A crystal is built from two parts: an infinite grid of mathematical points called a **space lattice**, and an identical group of one or more atoms called a **basis** attached to every grid point. Every point in a Bravais lattice looks identical to every other point. To study the whole crystal, we only need to study one repeating box—a **unit cell**—which can be chosen either as the smallest possible cell (primitive) or as a larger, more symmetric box (conventional).

**Core Math, Conditions & Limits:**
- **Lattice Translation Vectors & Basis:** Any two lattice points are connected by a translation vector:

  $$
  \mathbf{R} = n_1 \mathbf{a}_1 + n_2 \mathbf{a}_2 + n_3 \mathbf{a}_3
  $$

  where $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$ are primitive translation vectors and $n_1, n_2, n_3$ are integers. Adding a basis of atoms at fractional coordinates $(u_j, v_j, w_j)$ gives $\text{Crystal Structure} = \text{Lattice} + \text{Basis}$.
- **Primitive vs. Conventional Unit Cell:**
  - A **primitive cell** has minimum volume $V_p = |\mathbf{a}_1 \cdot (\mathbf{a}_2 \times \mathbf{a}_3)|$ and contains **exactly 1 lattice point** per cell.
  - A **conventional cell** may contain multiple lattice points (e.g., 2 in BCC, 4 in FCC) to display full cubic symmetry.
  - Primitive vectors of BCC and FCC in terms of conventional cube edge $a$:
    - **BCC:** $\mathbf{a}_1 = \frac{a}{2}(\hat{\mathbf{x}} + \hat{\mathbf{y}} - \hat{\mathbf{z}})$, $\mathbf{a}_2 = \frac{a}{2}(-\hat{\mathbf{x}} + \hat{\mathbf{y}} + \hat{\mathbf{z}})$, $\mathbf{a}_3 = \frac{a}{2}(\hat{\mathbf{x}} - \hat{\mathbf{y}} + \hat{\mathbf{z}})$, volume $V_p = \frac{a^3}{2}$.
    - **FCC:** $\mathbf{a}_1 = \frac{a}{2}(\hat{\mathbf{x}} + \hat{\mathbf{y}})$, $\mathbf{a}_2 = \frac{a}{2}(\hat{\mathbf{y}} + \hat{\mathbf{z}})$, $\mathbf{a}_3 = \frac{a}{2}(\hat{\mathbf{z}} + \hat{\mathbf{x}})$, volume $V_p = \frac{a^3}{4}$ (rhombohedral cell with $60^\circ$ angles).
- **Wigner–Seitz Primitive Cell:** Constructed by drawing lines from a lattice point to all neighboring lattice points and placing perpendicular bisecting planes at their midpoints. The smallest enclosed volume around the origin is the Wigner–Seitz cell (always primitive, with volume $V_p$ and full point symmetry of the lattice).
- **7 Crystal Systems & 14 Bravais Lattices (3D) / 5 in 2D:**
  - **3D (14 Bravais lattices):** Cubic ($a=b=c, \alpha=\beta=\gamma=90^\circ$; P, I, F = 3), Tetragonal ($a=b\neq c, \alpha=\beta=\gamma=90^\circ$; P, I = 2), Orthorhombic ($a\neq b\neq c, \alpha=\beta=\gamma=90^\circ$; P, C, I, F = 4), Monoclinic ($a\neq b\neq c, \alpha=\gamma=90^\circ\neq\beta$; P, C = 2), Triclinic ($a\neq b\neq c, \alpha\neq\beta\neq\gamma\neq 90^\circ$; P = 1), Trigonal/Rhombohedral ($a=b=c, \alpha=\beta=\gamma\neq 90^\circ$; P = 1), Hexagonal ($a=b\neq c, \alpha=\beta=90^\circ, \gamma=120^\circ$; P = 1).
  - `[Not covered in uploaded sources]` **2D (5 Bravais lattices):** Oblique ($a_1\neq a_2, \gamma\neq 90^\circ$), Rectangular ($a_1\neq a_2, \gamma=90^\circ$), Centered Rectangular ($a_1\neq a_2, \gamma=90^\circ$), Square ($a_1=a_2, \gamma=90^\circ$), and Hexagonal ($a_1=a_2, \gamma=120^\circ$).
- **Validity & Limits:** A primitive cell is not unique in shape, but its volume $V_p$ is strictly invariant for a given lattice.

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=1.0, >=Stealth]
  \fill[black!12]
    (1.0, -0.582) -- (1.0, 0.582) -- (-0.30, 1.118) --
    (-1.0, 0.582) -- (-1.0, -0.582) -- (0.30, -1.118) -- cycle;
  \draw[black, very thick]
    (1.0, -0.582) -- (1.0, 0.582) -- (-0.30, 1.118) --
    (-1.0, 0.582) -- (-1.0, -0.582) -- (0.30, -1.118) -- cycle;

  \foreach \nx/\ny in {2.0/0.0, -2.0/0.0, 0.7/1.7, -0.7/-1.7, -1.3/1.7, 1.3/-1.7} {
    \draw[black!35, dotted, thick] (0,0) -- (\nx,\ny);
  }
  \draw[black!60, dashed] (1.0,-1.25) -- (1.0,1.25);
  \draw[black!60, dashed] (-1.0,-1.25) -- (-1.0,1.25);
  \draw[black!60, dashed] (-1.5, 1.612) -- (1.65, 0.315);
  \draw[black!60, dashed] (-1.65, -0.315) -- (1.5, -1.612);
  \draw[black!60, dashed] (-1.55, 0.162) -- (0.65, 1.844);
  \draw[black!60, dashed] (-0.65, -1.844) -- (1.55, -0.162);

  \foreach \i in {-1,0,1} {
    \foreach \j in {-1,0,1} {
      \fill[black] ({\i*2.0 + \j*0.7}, {\j*1.7}) circle (2.2pt);
    }
  }

  \draw[->, black, very thick] (0,0) -- (2.0,0.0) node[pos=0.74, below=4pt, fill=white, inner sep=1pt] {$\mathbf{a}_1$};
  \draw[->, black, very thick] (0,0) -- (0.7,1.7) node[pos=0.80, right=5pt, fill=white, inner sep=1pt] {$\mathbf{a}_2$};
  \node[above left=2pt, font=\small, fill=black!12, inner sep=1pt] at (0,0) {$O$};
  \node[font=\footnotesize, align=center, fill=black!12, inner sep=1.5pt] at (-0.02, -0.56) {Wigner--Seitz\\[-2pt]primitive cell};
  \node[font=\small] at (0.35, 2.25) {\textbf{2D Oblique Lattice \& Wigner--Seitz Primitive Cell}};
\end{tikzpicture}
```

*Wigner--Seitz primitive cell constructed from perpendicular bisectors of nearest-neighbor vectors in a 2D oblique lattice.*

**GATE Exam Focus & Traps:**
- **Lattice vs. Structure Trap:** HCP and Diamond are **crystal structures**, **not** Bravais lattices—each is a Bravais lattice (hexagonal or FCC) combined with a **2-atom basis**.
- **Primitive Volume Trap:** Conventional cubic cell volume is $a^3$, whereas primitive cell volume is $a^3$ (SC), $a^3/2$ (BCC), and $a^3/4$ (FCC).

#### Solved GATE PYQs

**PYQ 2018 — Q.7 (MCQ)**

> **Question:** For the given unit cells of a two dimensional square lattice, which option lists all the primitive cells ?

```latex
\begin{tikzpicture}[scale=1.2]
    % Lattice points (7 columns x 4 rows)
    \foreach \x in {0,...,6} {
        \foreach \y in {0,...,3} {
            \fill (\x,\y) circle (2.8pt);
        }
    }

    % Shape 1 (Square)
    \draw[very thick] (0,2) rectangle (1,3);
    \node[font=\Large] at (0.5,2.5) {1};

    % Shape 2 (Parallelogram)
    \draw[very thick] (0,0) -- (1,0) -- (2,1) -- (1,1) -- cycle;
    \node[font=\Large] at (1,0.5) {2};

    % Shape 3 (Wigner-Seitz / Centered Square)
    \draw[very thick] (2.5,0.5) rectangle (3.5,1.5);
    \node[font=\Large] at (3.28,1.15) {3};

    % Shape 4 (Shifted Square)
    \draw[very thick] (4.8,1.2) rectangle (5.8,2.2);
    \node[font=\Large] at (5.3,1.7) {4};

    % Shape 5 (2x1 Rectangle)
    \draw[very thick] (2,2) rectangle (4,3);
    \node[font=\Large] at (3,2.5) {5};
\end{tikzpicture}

```

*Five candidate unit cells drawn on a two-dimensional square Bravais lattice.*

- **(a)** 1 and 2
- **(b)** 1, 2 and 3
- **(c)** 1, 2, 3 and 4
- **(d)** 1, 2, 3, 4 and 5

* **Formulae & Principles Used:**
  - A **primitive unit cell** of a 2D Bravais lattice with lattice constant $a$ has the minimum area $A_{\text{prim}} = a^2$ and contains **exactly 1 lattice point** on average (counting corners as $1/4$, edge points as $1/2$, and interior points as $1$).
* **Detailed Step-by-Step Solution:**
  1. **Cell 1** is a $1 \times 1$ square with 4 corner lattice points: $4 \times \frac{1}{4} = 1$ lattice point and area $a^2$ $\implies$ **primitive**.
  2. **Cell 2** is a sheared parallelogram of base $a$ and height $a$ (area $a^2$) with 4 corner lattice points: $4 \times \frac{1}{4} = 1$ lattice point $\implies$ **primitive**.
  3. **Cell 3** is a $1 \times 1$ square (area $a^2$) centered on 1 interior lattice point (with 0 points on its edges/corners; equivalent to a Wigner–Seitz cell): $1$ lattice point $\implies$ **primitive**.
  4. **Cell 4** is a $1 \times 1$ square (area $a^2$) shifted so 1 lattice point lies at its center: $1$ lattice point $\implies$ **primitive**.
  5. **Cell 5** is a $2 \times 1$ rectangle (area $2a^2$) containing $4 \times \frac{1}{4} + 2 \times \frac{1}{2} = 2$ lattice points $\implies$ **non-primitive**.
* **Final Answer:** **(c) 1, 2, 3 and 4**
* **Exam Shortcut / Trap Check:** A primitive cell does **not** need lattice points at its corners—any cell of area $a^2$ (containing 1 net lattice point) that tiles the plane by translations is primitive.

---

**PYQ 2025 — Q.12 (MCQ)**

> **Question:** Consider a crystal that has a basis of one atom. Its primitive vectors are $\overrightarrow{a_1} = a\hat{i}$, $\overrightarrow{a_2} = a\hat{j}$, $\overrightarrow{a_3} = \frac{a}{2}(\hat{i} + \hat{j} + \hat{k})$, where $\hat{i}, \hat{j}, \hat{k}$ are the unit vectors in the $x, y$ and $z$ directions of the Cartesian coordinate system and $a$ is a positive constant. Which one of the following is the correct option regarding the type of the Bravais lattice?

- **(A)** It is BCC and the volume of the primitive cell is $\frac{a^3}{2}$
- **(B)** It is FCC and the volume of the primitive cell is $\frac{a^3}{4}$
- **(C)** It is BCC and the volume of the primitive cell is $\frac{a^3}{8}$
- **(D)** It is FCC and the volume of the primitive cell is $a^3$

* **Formulae & Principles Used:**
  - Primitive cell volume: $V_p = |\mathbf{a}_1 \cdot (\mathbf{a}_2 \times \mathbf{a}_3)|$.
  - Lattice points generated by integer combinations $n_1\mathbf{a}_1 + n_2\mathbf{a}_2 + n_3\mathbf{a}_3$ ($n_i \in \mathbb{Z}$).
* **Detailed Step-by-Step Solution:**
  1. Compute the primitive cell volume:

     $$
     V_p = \left|\mathbf{a}_1 \cdot (\mathbf{a}_2 \times \mathbf{a}_3)\right| = \begin{vmatrix} a & 0 & 0 \\ 0 & a & 0 \\ a/2 & a/2 & a/2 \end{vmatrix} = \frac{a^3}{2}
     $$

  2. Inside the conventional cube $[0, a]^3$ of volume $a^3$, there are $a^3 / V_p = 2$ lattice points: $(0,0,0)$ from $n_3 = 0$ and the body center $\left(\frac{a}{2}, \frac{a}{2}, \frac{a}{2}\right)$ from $n_3 = 1$, which is the **Body-Centered Cubic (BCC)** Bravais lattice.
* **Final Answer:** **(A) It is BCC and the volume of the primitive cell is $\frac{a^3}{2}$**
* **Exam Shortcut / Trap Check:** BCC has $2$ atoms per conventional cube ($V_p = a^3/2$), whereas FCC has $4$ ($V_p = a^3/4$); the $\frac{a}{2}(\hat{i}+\hat{j}+\hat{k})$ body-center vector immediately identifies BCC.

**Logical Bridge:** Now that we have the 14 Bravais grids, what do the most common real crystal structures look like when we pack atoms onto them?

---

### 01.2 Common Crystal Structures & Packing Fractions

**Guiding Question:** How tightly can identical spheres pack in cubic and hexagonal crystals, and how do two-atom structures like Diamond, $\text{NaCl}$, $\text{CsCl}$, and $\text{ZnS}$ fit into cubic lattices?

**Plain-Language Idea:**
Assuming atoms act like hard spheres touching their nearest neighbors, we can calculate the exact fraction of space filled—the **atomic packing fraction (APF)**. Simple cubic leaves almost half the space empty, while FCC and HCP achieve the maximum possible packing density for identical spheres ($74\%$). Adding a second type of atom onto the lattice creates ionic and covalent crystals such as $\text{NaCl}$, $\text{CsCl}$, $\text{ZnS}$, and Diamond.

**Core Math, Conditions & Limits:**
- **Atomic Packing Fraction (APF):**

  $$
  \text{APF} = \frac{N_{\text{eff}} \times \frac{4}{3}\pi r^3}{V_{\text{cell}}}
  $$

  where $N_{\text{eff}}$ is the effective number of atoms per conventional unit cell, $r$ is the hard-sphere atomic radius, and $V_{\text{cell}}$ is the unit cell volume.
- **Comparison of Monatomic Structures (Side $a$, Radius $r$):**
  - **SC:** $N_{\text{eff}} = 1$, coordination number $\text{CN} = 6$, nearest-neighbor distance $d_{\text{NN}} = a = 2r$, $\text{APF} = \frac{\pi}{6} \approx 0.524$ ($52\%$).
  - **BCC:** $N_{\text{eff}} = 2$ (1 center + $8\times\frac{1}{8}$ corners), $\text{CN} = 8$, touching along body diagonal $\sqrt{3}a = 4r \implies d_{\text{NN}} = \frac{\sqrt{3}a}{2}$, $\text{APF} = \frac{\sqrt{3}\pi}{8} \approx 0.680$ ($68\%$).
  - **FCC:** $N_{\text{eff}} = 4$ ($6\times\frac{1}{2}$ faces + $8\times\frac{1}{8}$ corners), $\text{CN} = 12$, touching along face diagonal $\sqrt{2}a = 4r \implies d_{\text{NN}} = \frac{a}{\sqrt{2}}$, $\text{APF} = \frac{\pi}{3\sqrt{2}} \approx 0.740$ ($74\%$).
  - **HCP:** Hexagonal lattice with 2-atom basis at $(0,0,0)$ and $(\frac{2}{3},\frac{1}{3},\frac{1}{2})$. $N_{\text{eff}} = 6$ in full hexagonal prism ($2$ per primitive rhombus cell), $\text{CN} = 12$, $d_{\text{NN}} = a = 2r$. Ideal height-to-base ratio from regular tetrahedron geometry:

    $$
    \left(\frac{c}{a}\right)_{\text{ideal}} = \sqrt{\frac{8}{3}} \approx 1.633, \qquad V_{\text{hex prism}} = \frac{3\sqrt{3}}{2}a^2 c, \qquad \text{APF} = \frac{\pi}{3\sqrt{2}} \approx 0.740 \; (74\%)
    $$

- **Two-Atom & Compound Cubic Structures:**
  - **Diamond (C, Si, Ge):** FCC Bravais lattice + 2 identical atoms at $(0,0,0)$ and $(\frac{1}{4},\frac{1}{4},\frac{1}{4})$. $N_{\text{eff}} = 8$ atoms/cell, $\text{CN} = 4$ (tetrahedral), $d_{\text{NN}} = \frac{\sqrt{3}a}{4} = 2r$, $\text{APF} = \frac{\sqrt{3}\pi}{16} \approx 0.340$ ($34\%$).
  - **Zinc Blende ($\text{ZnS}$):** FCC lattice + 2 *different* atoms: $\text{Zn}$ at $(0,0,0)$ and $\text{S}$ at $(\frac{1}{4},\frac{1}{4},\frac{1}{4})$. $N_{\text{eff}} = 8$ atoms ($4$ formula units/cell), $\text{CN} = 4$, $d_{\text{NN}} = \frac{\sqrt{3}a}{4}$.
  - **Rock Salt ($\text{NaCl}$):** FCC lattice + $\text{Na}^+$ at $(0,0,0)$ and $\text{Cl}^-$ at $(\frac{1}{2},0,0)$ (two interpenetrating FCC sublattices shifted by $a/2$). $4$ formula units/cell, $\text{CN} = 6$ (octahedral), $d_{\text{NN}} = a/2$.
  - **Cesium Chloride ($\text{CsCl}$):** SC Bravais lattice + $\text{Cs}^+$ at $(0,0,0)$ and $\text{Cl}^-$ at $(\frac{1}{2},\frac{1}{2},\frac{1}{2})$. $1$ formula unit/cell, $\text{CN} = 8$, $d_{\text{NN}} = \frac{\sqrt{3}a}{2}$.
- **Validity & Limits:** Hard-sphere APF applies to monatomic crystals with equal radii; in ionic crystals, $r_+ \neq r_-$.

**GATE Exam Focus & Traps:**
- **$\text{CsCl}$ Lattice Trap:** $\text{CsCl}$ has a **Simple Cubic** Bravais lattice with a 2-ion basis—**not** a BCC Bravais lattice (since the corner ion and body-center ion are different species).
- **Diamond Density Trap:** Remember $N_{\text{eff}} = 8$ (not 4) for Diamond when computing mass density $\rho = \frac{N_{\text{eff}} M}{N_A a^3}$.

#### Solved GATE PYQs

**PYQ 2016 — Q.37 (NAT)**

> **Question:** Atoms, which can be assumed to be hard spheres of radius $R$, are arranged in an fcc lattice with lattice constant $a$, such that each atom touches its nearest neighbours. Take the center of one of the atoms as the origin. Another atom of radius $r$ (assumed to be hard sphere) is to be accommodated at a position $(0, a/2, 0)$ without distorting the lattice. The maximum value of $r/R$ is ____________. (Give your answer upto two decimal places).

* **Formulae & Principles Used:**
  - In an FCC lattice, nearest-neighbor spheres touch along the face diagonal: $4R = \sqrt{2}\,a \implies a = 2\sqrt{2}\,R$.
  - The site $(0, a/2, 0)$ is an **octahedral interstitial void** along the cube edge between $(0,0,0)$ and $(0,a,0)$.
* **Detailed Step-by-Step Solution:**
  1. Along the $y$-edge of length $a$, the host atoms at $(0,0,0)$ and $(0,a,0)$ each have radius $R$, and the guest atom of radius $r$ sits at $(0, a/2, 0)$.
  2. Touching without lattice distortion requires:

     $$
     2R + 2r = a = 2\sqrt{2}\,R
     $$

  3. Divide both sides by $2R$:

     $$
     1 + \frac{r}{R} = \sqrt{2} \implies \frac{r}{R} = \sqrt{2} - 1 \approx 0.4142 \approx 0.41
     $$

* **Final Answer:** **0.41** (accepted range: $0.41$–$0.42$)
* **Exam Shortcut / Trap Check:** Memorize both FCC void radius ratios: octahedral void $r/R = \sqrt{2} - 1 \approx 0.414$ (at edge centers and body center) and tetrahedral void $r/R = \sqrt{3/2} - 1 \approx 0.225$.

---

**PYQ 2023 — Q.18 (MCQ)**

> **Question:** A compound consists of three ions $X, Y$ and $Z$. The $Z$ ions are arranged in an FCC arrangement. The $X$ ions occupy $1/6$ of the tetrahedral voids and the $Y$ ions occupy $1/3$ of the octahedral voids. Which one of the following is the CORRECT chemical formula of the compound?

- **(a)** $XY_2Z_4$
- **(b)** $XYZ_3$
- **(c)** $XYZ_2$
- **(d)** $XYZ_4$

* **Formulae & Principles Used:**
  - An FCC unit cell with $N = 4$ host ions contains **$N = 4$ octahedral voids** and **$2N = 8$ tetrahedral voids**.
* **Detailed Step-by-Step Solution:**
  1. Number of $Z$ ions per FCC unit cell: $N_Z = 4$.
  2. Number of $X$ ions (occupying $1/6$ of $8$ tetrahedral voids): $N_X = \frac{1}{6} \times 8 = \frac{4}{3}$.
  3. Number of $Y$ ions (occupying $1/3$ of $4$ octahedral voids): $N_Y = \frac{1}{3} \times 4 = \frac{4}{3}$.
  4. Take the simplest integer ratio $N_X : N_Y : N_Z = \frac{4}{3} : \frac{4}{3} : 4 = 1 : 1 : 3$, giving $XYZ_3$.
* **Final Answer:** **(b) $XYZ_3$**
* **Exam Shortcut / Trap Check:** Never mix up the void counts per FCC cell—there are $4$ octahedral voids ($= Z_{\text{eff}}$) and $8$ tetrahedral voids ($= 2Z_{\text{eff}}$).

---

**PYQ 2025 — Q.11 (MCQ)**

> **Question:** For a two-dimensional hexagonal lattice with lattice constant $a$, the atomic density is

- **(A)** $\frac{1}{\sqrt{3}a^2}$
- **(B)** $\frac{1}{\sqrt{6}a^2}$
- **(C)** $\frac{4}{3\sqrt{3}a^2}$
- **(D)** $\frac{1}{3\sqrt{3}a^2}$

* **Formulae & Principles Used:**
  - 2D atomic (areal) density: $\rho_{2\text{D}} = \frac{\text{Number of atoms per cell}}{\text{Area of the cell}}$.
  - Area of a regular hexagon of side length $a$: $A_{\text{hex}} = 6 \times \frac{\sqrt{3}}{4}a^2 = \frac{3\sqrt{3}}{2}a^2$.
* **Detailed Step-by-Step Solution:**
  1. In the 2D hexagonal (honeycomb) cell of side $a$, each of the 6 corner atoms is shared equally among 3 adjacent hexagons, so the effective number of atoms per hexagon is:

     $$
     n_{\text{eff}} = 6 \times \frac{1}{3} = 2
     $$

  2. Dividing by the hexagon area $A_{\text{hex}} = \frac{3\sqrt{3}}{2}a^2$:

     $$
     \rho_{2\text{D}} = \frac{2}{\frac{3\sqrt{3}}{2}a^2} = \frac{4}{3\sqrt{3}\,a^2}
     $$

* **Final Answer:** **(C) $\frac{4}{3\sqrt{3}a^2}$**
* **Exam Shortcut / Trap Check:** In a 2D honeycomb hexagon of side $a$, each vertex is shared by $3$ hexagons ($6 \times \frac{1}{3} = 2$ atoms per hexagon), not $6 \times \frac{1}{6} = 1$.

**Logical Bridge:** Inside any of these unit cells, how do we label specific atomic planes and directions and calculate the perpendicular distance between parallel planes?

---

### 01.3 Crystal Planes, Directions & Interplanar Spacing

**Guiding Question:** How do Miller indices uniquely label planes and directions in a crystal, and what formula gives the spacing $d_{hkl}$ between parallel planes?

**Plain-Language Idea:**
To talk precisely about crystal faces and cleavage planes, we label them using **Miller indices** $(hkl)$. Taking the reciprocals of a plane's axis intercepts and clearing fractions turns infinite intercepts (when a plane is parallel to an axis) into clean zeros. The perpendicular distance $d_{hkl}$ between neighboring parallel planes shrinks as $h, k, l$ grow larger.

**Core Math, Conditions & Limits:**
- **Directions $[uvw]$ and Family $\langle uvw \rangle$:** Vector $\mathbf{r} = u\mathbf{a}_1 + v\mathbf{a}_2 + w\mathbf{a}_3$ reduced to smallest integers gives $[uvw]$ (negative index written with a bar, e.g., $[\bar{1}00]$). Symmetry-equivalent directions form the family $\langle uvw \rangle$.
- **Planes $(hkl)$ and Family $\{hkl\}$:**
  1. Find intercepts $(p, q, s)$ along $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$ in units of $a, b, c$.
  2. Take reciprocals $(1/p, 1/q, 1/s)$ and clear fractions to get the smallest integers $(hkl)$. Symmetry-equivalent planes form $\{hkl\}$.
- **Interplanar Spacing $d_{hkl}$:**
  - **Orthorhombic** ($a\neq b\neq c, \alpha=\beta=\gamma=90^\circ$):

    $$
    \frac{1}{d_{hkl}^2} = \frac{h^2}{a^2} + \frac{k^2}{b^2} + \frac{l^2}{c^2}
    $$

  - **Tetragonal** ($a = b \neq c$): $\frac{1}{d_{hkl}^2} = \frac{h^2 + k^2}{a^2} + \frac{l^2}{c^2}$.
  - **Cubic** ($a = b = c$):

    $$
    d_{hkl} = \frac{a}{\sqrt{h^2 + k^2 + l^2}}
    $$

  - **Hexagonal** ($a = b \neq c, \gamma = 120^\circ$):

    $$
    \frac{1}{d_{hkl}^2} = \frac{4}{3}\left(\frac{h^2 + hk + k^2}{a^2}\right) + \frac{l^2}{c^2}
    $$

- **Angle Between Planes in Cubic Crystals:** Between $(h_1 k_1 l_1)$ and $(h_2 k_2 l_2)$, since $[hkl]$ is normal to $(hkl)$ in cubic systems:

  $$
  \cos\phi = \frac{h_1 h_2 + k_1 k_2 + l_1 l_2}{\sqrt{h_1^2 + k_1^2 + l_1^2}\sqrt{h_2^2 + k_2^2 + l_2^2}}
  $$

- **Validity & Limits:** A direction $[uvw]$ lies parallel to plane $(hkl)$ iff $hu + kv + lw = 0$ (Weiss zone law, valid in **all** crystal systems). However, the direction $[hkl]$ is perpendicular to the plane $(hkl)$ **only in cubic crystals** (and along principal axes in orthogonal systems), not in general non-orthogonal systems. In FCC/BCC, $(200)$ is treated as a distinct plane spacing $d_{200} = a/2$ parallel to $(100)$ ($d_{100} = a$).

**GATE Exam Focus & Traps:**
- **Hexagonal $hk$ Cross-Term Trap:** Never drop the $+hk$ term in $\frac{4}{3}\frac{h^2 + hk + k^2}{a^2}$ for hexagonal $d_{hkl}$.
- **Negative Intercept Trap:** An intercept at $-a$ gives $\bar{1}$ (bar over 1), not a minus sign in front of the whole parentheses.

#### Solved GATE PYQs

**PYQ 2012 — Q.36 (MCQ)**

> **Question:** A simple cubic crystal with lattice parameter $a_c$ undergoes transition into a tetragonal structure with lattice parameter $a_t = b_t = \sqrt{2}a_c$ and $c_t = 2a_c$, below a certain temperature. The ratio of the interplanar spacings of $(101)$ planes for the cubic and the tetragonal structure is

- **(a)** $\sqrt{\frac{1}{6}}$
- **(b)** $\frac{1}{6}$
- **(c)** $\sqrt{\frac{3}{8}}$
- **(d)** $\frac{3}{8}$

* **Formulae & Principles Used:**
  - Orthorhombic/tetragonal interplanar spacing: $\frac{1}{d_{hkl}^2} = \frac{h^2 + k^2}{a^2} + \frac{l^2}{c^2}$.
* **Detailed Step-by-Step Solution:**
  1. For the simple cubic $(101)$ plane ($a = b = c = a_c$):

     $$
     d_c = \frac{a_c}{\sqrt{1^2 + 0^2 + 1^2}} = \frac{a_c}{\sqrt{2}}
     $$

  2. For the tetragonal $(101)$ plane ($a_t = \sqrt{2}\,a_c$, $c_t = 2a_c$):

     $$
     \frac{1}{d_t^2} = \frac{1^2 + 0^2}{(\sqrt{2}\,a_c)^2} + \frac{1^2}{(2a_c)^2} = \frac{1}{2a_c^2} + \frac{1}{4a_c^2} = \frac{3}{4a_c^2} \implies d_t = \frac{2a_c}{\sqrt{3}}
     $$

  3. Take the ratio:

     $$
     \frac{d_c}{d_t} = \frac{a_c/\sqrt{2}}{2a_c/\sqrt{3}} = \frac{\sqrt{3}}{2\sqrt{2}} = \sqrt{\frac{3}{8}}
     $$

* **Final Answer:** **(c) $\sqrt{\frac{3}{8}}$**
* **Exam Shortcut / Trap Check:** Keep track of the square root when inverting $1/d^2$—forgetting to take the square root gives the trap option (d) $3/8$.

---

**PYQ 2014 — Q.19 (MCQ)**

> **Question:** The Miller indices of a plane passing through the three points having coordinates $(0, 0, 1)$, $(1, 0, 0)$, $\left(\frac{1}{2}, \frac{1}{2}, \frac{1}{4}\right)$ are

- **(a)** $(2\ 1\ 2)$
- **(b)** $(1\ 1\ 1)$
- **(c)** $(1\ 2\ 1)$
- **(d)** $(2\ 1\ 1)$

* **Formulae & Principles Used:**
  - Intercept form of a crystal plane: $\frac{x}{p} + \frac{y}{q} + \frac{z}{r} = 1$, where $(p, q, r)$ are the axial intercepts; Miller indices are $(hkl) = \text{LCM}\!\left(\frac{1}{p}, \frac{1}{q}, \frac{1}{r}\right)$.
* **Detailed Step-by-Step Solution:**
  1. Since the plane passes through $(1, 0, 0)$ and $(0, 0, 1)$, its $x$- and $z$-intercepts are $p = 1$ and $r = 1$.
  2. Substitute the third point $\left(\frac{1}{2}, \frac{1}{2}, \frac{1}{4}\right)$ into $x + \frac{y}{q} + z = 1$:

     $$
     \frac{1}{2} + \frac{1}{2q} + \frac{1}{4} = 1 \implies \frac{1}{2q} = \frac{1}{4} \implies q = 2
     $$

  3. Take reciprocals of intercepts $(1, 2, 1)$: $\left(1, \frac{1}{2}, 1\right)$. Multiply by $2$ to clear fractions: $(2\ 1\ 2)$.
* **Final Answer:** **(a) $(2\ 1\ 2)$**
* **Exam Shortcut / Trap Check:** Verify directly by plugging all three points into $2x + y + 2z = 2$: $2(0)+0+2(1)=2$, $2(1)+0+0=2$, and $2(1/2)+1/2+2(1/4)=2$.

---

**PYQ 2015 — Q.2 (NAT)**

> **Question:** The lattice parameters $a, b, c$ of an orthorhombic crystal are related by $a = 2b = 3c$. In units of $a$, the interplanar separation between the $(110)$ planes is_______ (upto three decimal places).

* **Formulae & Principles Used:**
  - Orthorhombic interplanar spacing: $\frac{1}{d_{hkl}^2} = \frac{h^2}{a^2} + \frac{k^2}{b^2} + \frac{l^2}{c^2}$.
* **Detailed Step-by-Step Solution:**
  1. Express $b$ and $c$ in terms of $a$: $b = a/2$, $c = a/3$.
  2. For $(hkl) = (110)$:

     $$
     \frac{1}{d_{110}^2} = \frac{1^2}{a^2} + \frac{1^2}{(a/2)^2} + 0 = \frac{1}{a^2} + \frac{4}{a^2} = \frac{5}{a^2}
     $$

  3. Thus:

     $$
     \frac{d_{110}}{a} = \frac{1}{\sqrt{5}} \approx 0.4472 \approx 0.447
     $$

* **Final Answer:** **0.447** (accepted range: $0.445$–$0.450$)
* **Exam Shortcut / Trap Check:** Notice $l = 0$ means $c$ does not enter $d_{110}$ at all, and $b = a/2$ enters squared as $1/(1/2)^2 = 4$.

**Logical Bridge:** Beyond translational periodicity, crystals also obey strict rotational and mirror symmetries—why are 5-fold rotations strictly forbidden in periodic lattices?

---

### 01.4 Crystal Symmetries & Crystallographic Restriction Theorem

**Guiding Question:** Which rotational symmetries can coexist with a periodic crystal lattice, and how do point and space groups classify crystal symmetries?

**Plain-Language Idea:**
A crystal lattice must remain unchanged when shifted by any lattice vector AND when rotated by a symmetry angle $\theta$. Trying to tile flat space with regular pentagons (5-fold symmetry) leaves gaps, and the same geometry forbids 5-fold, 7-fold, or higher rotational symmetries in periodic crystals. Combining allowed rotations with mirrors and inversions gives the 32 **point groups**, and adding translations produces the 230 **space groups**.

**Core Math, Conditions & Limits:**
- **Symmetry Operations:**
  - **Proper rotation ($n$-fold axis):** Rotation by $\theta = \frac{2\pi}{n}$ leaves the lattice invariant.
  - **Reflection plane ($m$):** Mirror reflection across a plane.
  - **Inversion center ($\bar{1}$):** $\mathbf{r} \to -\mathbf{r}$ (maps every point to an equidistant opposite point).
  - **Roto-inversion ($\bar{n}$):** Rotation by $2\pi/n$ followed by inversion.
- **Crystallographic Restriction Theorem (Proof):** Consider two lattice points separated by primitive vector $\mathbf{a}$ along a row. Rotating by $+\theta$ and $-\theta$ around adjacent points produces two new lattice points separated by $a' = a + 2a\cos\theta$, which must be an integer multiple of $a$:

  $$
  a + 2a\cos\theta = m a \implies \cos\theta = \frac{m - 1}{2} \in \left[-1, 1\right], \qquad m \in \mathbb{Z}
  $$

  Since $m - 1 \in \{-2, -1, 0, 1, 2\}$, $\cos\theta \in \{-1, -\frac{1}{2}, 0, \frac{1}{2}, 1\}$, allowing **only** $\theta = 360^\circ, 180^\circ, 120^\circ, 90^\circ, 60^\circ$:

  $$
  n \in \{1, 2, 3, 4, 6\} \quad \text{ONLY (5-fold and } n \ge 7 \text{ are strictly forbidden)}
  $$

- **Point Groups vs. Space Groups:**
  - **Point groups (32 in 3D):** Symmetry operations that leave at least one point fixed (combinations of $n$, $m$, $\bar{1}$, $\bar{n}$).
  - **Space groups (230 in 3D):** Combine point-group operations with lattice translations, plus compound operations **screw axis** (rotation + fractional translation) and **glide plane** (reflection + fractional translation).
- **Validity & Limits:** Quasicrystals can display 5-fold diffraction symmetry precisely because they lack periodic translational order (not Bravais lattices).

**GATE Exam Focus & Traps:**
- **Restriction Values Trap:** Remember $n = 1, 2, 3, 4, 6$ only—never $5$ or $n \ge 7$ in any periodic crystal.
- **Point vs. Space Group Trap:** Screw axes and glide planes belong to **space groups** (they involve translation), never to point groups.

---

## Part 01 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Lattice, Basis & Cells | $\mathbf{R} = n_1\mathbf{a}_1 + n_2\mathbf{a}_2 + n_3\mathbf{a}_3$ | Primitive cell has $1$ lattice point ($V_p = a^3/2$ BCC, $a^3/4$ FCC) | Calling HCP or Diamond a Bravais lattice |
| Crystal Structures | $\text{APF} = \frac{N_{\text{eff}}(4\pi r^3/3)}{V_{\text{cell}}}$, $(c/a)_{\text{HCP}} = \sqrt{8/3}$ | APF: SC $52\%$, BCC $68\%$, FCC/HCP $74\%$, Diamond $34\%$ | Treating $\text{CsCl}$ as BCC instead of SC + 2-ion basis |
| Planes & Spacings | $d_{\text{cubic}} = \frac{a}{\sqrt{h^2+k^2+l^2}}$, $\frac{1}{d_{\text{hex}}^2} = \frac{4(h^2+hk+k^2)}{3a^2} + \frac{l^2}{c^2}$ | $[hkl] \perp (hkl)$ holds in cubic crystals | Dropping the $+hk$ term in hexagonal $d_{hkl}$ |
| Symmetries | $2\cos\theta = m - 1 \implies n \in \{1, 2, 3, 4, 6\}$ | 32 point groups, 230 space groups in 3D | Including 5-fold symmetry in periodic crystals |

> **Next Question (Leads to Part 02):** Now that we know how real-space lattices are built, how do we shine X-rays, neutrons, or electrons on a crystal to measure its structure experimentally?

---

## Part 02: Diffraction Methods for Structure Determination
**Syllabus Keywords Covered:** Reciprocal lattice (primitive reciprocal vectors $\mathbf{b}_1 = \frac{2\pi(\mathbf{a}_2\times\mathbf{a}_3)}{\mathbf{a}_1\cdot(\mathbf{a}_2\times\mathbf{a}_3)}$ and cyclic permutations, $\mathbf{G}_{hkl} = h\mathbf{b}_1 + k\mathbf{b}_2 + l\mathbf{b}_3 \perp (hkl)$ with $\lvert\mathbf{G}_{hkl}\rvert = \frac{2\pi}{d_{hkl}}$, reciprocal lattice of SC $\to$ SC, BCC $\to$ FCC, FCC $\to$ BCC, Brillouin zones as Wigner–Seitz cell of reciprocal lattice); Diffraction conditions (Bragg's law $2d_{hkl}\sin\theta = n\lambda$, Laue diffraction condition $\Delta\mathbf{k} = \mathbf{G}$ or $2\mathbf{k}\cdot\mathbf{G} = G^2$, equivalence of Bragg and Laue, Ewald sphere construction); Scattering amplitudes and selection rules (atomic form factor $f$, geometric structure factor $S_{hkl} = \sum_j f_j e^{-i2\pi(h u_j + k v_j + l w_j)}$, systematic absences for SC, BCC, FCC, Diamond); Experimental diffraction methods (Laue method, rotating crystal method, powder / Debye–Scherrer method and $\sin^2\theta$ ratios, neutron and electron diffraction basics).

> **Opening Question (From Previous Part):** Now that we know how real-space lattices are built, how do we shine X-rays, neutrons, or electrons on a crystal to measure its structure experimentally?

---

### 02.1 Reciprocal Lattice & Brillouin Zones

**Guiding Question:** Why do we construct a "reciprocal" lattice in wavevector space, and how do its vectors directly encode real-space crystal planes?

**Plain-Language Idea:**
Every periodic crystal acts like a 3D diffraction grating whose Fourier components live on a dual grid called the **reciprocal lattice**. Each vector $\mathbf{G}_{hkl}$ in this reciprocal space points perpendicular to the real-space planes $(hkl)$, and its length is inversely proportional to the interplanar spacing $d_{hkl}$. Taking the Wigner–Seitz cell around the origin of the reciprocal lattice defines the **first Brillouin zone**, which governs both X-ray diffraction and electron energy bands.

**Core Math, Conditions & Limits:**
- **Primitive Reciprocal Lattice Vectors:** From direct primitive vectors $\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$:

  $$
  \mathbf{b}_1 = 2\pi\frac{\mathbf{a}_2 \times \mathbf{a}_3}{\mathbf{a}_1\cdot(\mathbf{a}_2\times\mathbf{a}_3)}, \qquad \mathbf{b}_2 = 2\pi\frac{\mathbf{a}_3 \times \mathbf{a}_1}{\mathbf{a}_1\cdot(\mathbf{a}_2\times\mathbf{a}_3)}, \qquad \mathbf{b}_3 = 2\pi\frac{\mathbf{a}_1 \times \mathbf{a}_2}{\mathbf{a}_1\cdot(\mathbf{a}_2\times\mathbf{a}_3)}
  $$

  satisfying the orthogonality relation $\mathbf{a}_i \cdot \mathbf{b}_j = 2\pi \delta_{ij}$ and volume relation $V_{\text{rec}} = |\mathbf{b}_1\cdot(\mathbf{b}_2\times\mathbf{b}_3)| = \frac{(2\pi)^3}{V_p}$.
- **Reciprocal Lattice Vector & Plane Normal:** Any vector $\mathbf{G}_{hkl} = h\mathbf{b}_1 + k\mathbf{b}_2 + l\mathbf{b}_3$ ($h,k,l \in \mathbb{Z}$) satisfies $e^{i\mathbf{G}\cdot\mathbf{R}} = 1$. Moreover, $\mathbf{G}_{hkl}$ is **strictly perpendicular** to the $(hkl)$ crystal plane, with magnitude:

  $$
  \lvert\mathbf{G}_{hkl}\rvert = \frac{2\pi}{d_{hkl}} \qquad \left(\text{for a multiple } n(hkl),\; d_{nh,nk,nl} = \frac{d_{hkl}}{n} \implies \lvert\mathbf{G}_{nh,nk,nl}\rvert = \frac{2\pi n}{d_{hkl}}\right)
  $$

- **Reciprocal Lattices of Cubic Bravais Lattices:**
  - **SC (edge $a$) $\to$ SC** with cube edge $\frac{2\pi}{a}$.
  - **BCC (edge $a$) $\to$ FCC** with conventional cube edge $\frac{4\pi}{a}$ (first Brillouin zone is a **rhombic dodecahedron**, 12 faces).
  - **FCC (edge $a$) $\to$ BCC** with conventional cube edge $\frac{4\pi}{a}$ (first Brillouin zone is a **truncated octahedron**, 14 faces: 8 hexagonal + 6 square).
- **Brillouin Zones:** The first Brillouin zone is the Wigner–Seitz primitive cell of the reciprocal lattice, bounded by perpendicular bisector planes of the shortest $\mathbf{G}$ vectors ($\mathbf{k}\cdot\hat{\mathbf{G}} = \frac{1}{2}|\mathbf{G}|$).
- **Validity & Limits:** Note the $2\pi$ factor in solid-state physics ($\mathbf{a}_i\cdot\mathbf{b}_j = 2\pi\delta_{ij}$) vs. crystallography (which sometimes omits $2\pi$); GATE Physics uses the $2\pi$ convention.

**GATE Exam Focus & Traps:**
- **BCC $\leftrightarrow$ FCC Duality Trap:** Reciprocal of BCC is **FCC**, and reciprocal of FCC is **BCC**, both with conventional reciprocal cube side $\frac{4\pi}{a}$ (not $\frac{2\pi}{a}$).
- **Zone Volume Trap:** Volume of the first Brillouin zone equals $\frac{(2\pi)^3}{V_p}$, so for FCC ($V_p = a^3/4$), $V_{\text{BZ}} = 4\left(\frac{2\pi}{a}\right)^3$.

#### Solved GATE PYQs

**PYQ 2013 — Q.38 (MCQ)**

> **Question:** A lattice has the following primitive vectors (in $\text{\AA}$): $\vec{a} = 2(\hat{j} + \hat{k}), \vec{b} = 2(\hat{k} + \hat{i}), \vec{c} = 2(\hat{i} + \hat{j})$. The reciprocal lattice corresponding to the above lattice is

- **(a)** BCC lattice with cube edge of $\left(\frac{\pi}{2}\right)\text{\AA}^{-1}$
- **(b)** BCC lattice with cube edge of $(2\pi)\text{\AA}^{-1}$
- **(c)** FCC lattice with cube edge of $\left(\frac{\pi}{2}\right)\text{\AA}^{-1}$
- **(d)** FCC lattice with cube edge of $(2\pi)\text{\AA}^{-1}$

* **Formulae & Principles Used:**
  - Reciprocal primitive vectors: $\mathbf{a}^* = \frac{2\pi(\mathbf{b} \times \mathbf{c})}{\mathbf{a}\cdot(\mathbf{b} \times \mathbf{c})}$, and cyclic permutations.
  - The reciprocal of an FCC lattice is a **BCC** lattice.
* **Detailed Step-by-Step Solution:**
  1. The given vectors $\frac{a_0}{2}(\hat{j}+\hat{k}), \frac{a_0}{2}(\hat{k}+\hat{i}), \frac{a_0}{2}(\hat{i}+\hat{j})$ are the primitive vectors of an **FCC** lattice with conventional cube edge $a_0 = 4\text{ \AA}$.
  2. Compute the primitive cell volume:

     $$
     V = \mathbf{a}\cdot(\mathbf{b}\times\mathbf{c}) = 2^3 \begin{vmatrix} 0 & 1 & 1 \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{vmatrix} = 8(2) = 16\text{ \AA}^3
     $$

  3. Compute $\mathbf{a}^*$:

     $$
     \mathbf{b} \times \mathbf{c} = 4\begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 0 & 1 \\ 1 & 1 & 0 \end{vmatrix} = 4(-\hat{i} + \hat{j} + \hat{k}) \implies \mathbf{a}^* = \frac{2\pi \cdot 4}{16}(-\hat{i} + \hat{j} + \hat{k}) = \frac{\pi}{2}(-\hat{i} + \hat{j} + \hat{k})\text{ \AA}^{-1}
     $$

     Similarly, $\mathbf{b}^* = \frac{\pi}{2}(\hat{i} - \hat{j} + \hat{k})$ and $\mathbf{c}^* = \frac{\pi}{2}(\hat{i} + \hat{j} - \hat{k})$, which are the primitive vectors of a **BCC** reciprocal lattice (with prefactor $\frac{\pi}{2}\text{ \AA}^{-1}$, matching the official GATE 2013 key **(a)**). *(Note: Strictly, the conventional BCC cube edge is $2 \times \frac{\pi}{2} = \pi\text{ \AA}^{-1}$, while GATE 2013 quoted the $\frac{2\pi}{a_0} = \frac{\pi}{2}$ vector coefficient in option (a).)*
* **Final Answer:** **(a) BCC lattice with cube edge of $\left(\frac{\pi}{2}\right)\text{\AA}^{-1}$**
* **Exam Shortcut / Trap Check:** FCC $\leftrightarrow$ BCC duality immediately eliminates options (c) and (d), and $\frac{2\pi}{a_0} = \frac{2\pi}{4} = \frac{\pi}{2}$ selects (a) over (b).

---

**PYQ 2017 — Q.40 (MCQ)**

> **Question:** The real space primitive lattice vectors are $\vec{a}_1 = a\hat{x}$ and $\vec{a}_2 = \frac{a}{2}(\hat{x} + \sqrt{3}\hat{y})$. The reciprocal space unit vectors $\vec{b}_1$ and $\vec{b}_2$ for this lattice are, respectively

- **(a)** $\frac{2\pi}{a}\left(\hat{x} - \frac{\hat{y}}{\sqrt{3}}\right)$ and $\frac{4\pi}{\sqrt{3}a}\hat{y}$
- **(b)** $\frac{2\pi}{a}\left(\hat{x} + \frac{\hat{y}}{\sqrt{3}}\right)$ and $\frac{4\pi}{\sqrt{3}a}\hat{y}$
- **(c)** $\frac{2\pi}{a}\left(\hat{x} + \frac{\hat{y}}{\sqrt{3}}\right)$ and $\frac{4\pi}{\sqrt{3}a}\hat{x}$
- **(d)** $\frac{2\pi}{a}\left(\hat{x} - \frac{\hat{y}}{\sqrt{3}}\right)$ and $\frac{4\pi}{\sqrt{3}a}\hat{x}$

* **Formulae & Principles Used:**
  - 2D reciprocal lattice orthogonality condition: $\mathbf{a}_i \cdot \mathbf{b}_j = 2\pi\delta_{ij}$ (or taking $\mathbf{a}_3 = \hat{z}$ in the 3D formula).
* **Detailed Step-by-Step Solution:**
  1. Since $\mathbf{a}_1 \cdot \mathbf{b}_2 = 0$ and $\mathbf{a}_1 = a\hat{x}$, $\mathbf{b}_2$ must point purely along $\hat{y}$ (eliminating (c) and (d)).
  2. From $\mathbf{a}_2 \cdot \mathbf{b}_2 = 2\pi$:

     $$
     \frac{a}{2}(\hat{x} + \sqrt{3}\hat{y}) \cdot (b_{2y}\hat{y}) = 2\pi \implies \frac{\sqrt{3}a}{2}b_{2y} = 2\pi \implies \mathbf{b}_2 = \frac{4\pi}{\sqrt{3}a}\hat{y}
     $$

  3. From $\mathbf{a}_1 \cdot \mathbf{b}_1 = 2\pi \implies b_{1x} = \frac{2\pi}{a}$, and $\mathbf{a}_2 \cdot \mathbf{b}_1 = 0$:

     $$
     \frac{a}{2}\left(b_{1x} + \sqrt{3}b_{1y}\right) = 0 \implies b_{1y} = -\frac{b_{1x}}{\sqrt{3}} = -\frac{2\pi}{\sqrt{3}a} \implies \mathbf{b}_1 = \frac{2\pi}{a}\left(\hat{x} - \frac{\hat{y}}{\sqrt{3}}\right)
     $$

* **Final Answer:** **(a) $\frac{2\pi}{a}\left(\hat{x} - \frac{\hat{y}}{\sqrt{3}}\right)$ and $\frac{4\pi}{\sqrt{3}a}\hat{y}$**
* **Exam Shortcut / Trap Check:** Always test $\mathbf{a}_i \cdot \mathbf{b}_j = 2\pi\delta_{ij}$ by inspection—it takes 10 seconds and prevents any cross-product sign mistake.

**Logical Bridge:** How does a wave with wavevector $\mathbf{k}$ reflect off a crystal, and why do Bragg's real-space law and Laue's reciprocal-space condition give the exact same answer?

---

### 02.2 Diffraction Conditions: Bragg, Laue & Ewald Sphere

**Guiding Question:** When do scattered waves interfere constructively to produce a sharp diffraction peak, and how does the Ewald sphere visualize all allowed reflections at once?

**Plain-Language Idea:**
Constructive interference occurs only when waves scattered from parallel atomic planes differ in path length by an integer number of wavelengths (**Bragg's law**), or equivalently when the change in wavevector equals a reciprocal lattice vector $\mathbf{G}$ (**Laue condition**). Drawing a sphere of radius $k = 2\pi/\lambda$ in reciprocal space—the **Ewald sphere**—immediately shows which $\mathbf{G}$ points lie on the sphere surface and therefore produce bright diffraction spots.

**Core Math, Conditions & Limits:**
- **Bragg's Law:** For planes of spacing $d_{hkl}$, glancing angle $\theta$ (scattering angle $2\theta$), and wavelength $\lambda$:

  $$
  2 d_{hkl}\sin\theta = n\lambda \qquad (n = 1, 2, 3, \dots)
  $$

- **Laue Diffraction Condition (Elastic Scattering $|\mathbf{k}'| = |\mathbf{k}| = 2\pi/\lambda$):**
  Define scattering vector $\Delta\mathbf{k} = \mathbf{k}' - \mathbf{k}$. Constructive interference across all lattice sites $\mathbf{R}$ requires $e^{i\Delta\mathbf{k}\cdot\mathbf{R}} = 1 \implies \Delta\mathbf{k} = \mathbf{G}$, or $\mathbf{k}' = \mathbf{k} + \mathbf{G}$.
  Squaring $|\mathbf{k} + \mathbf{G}|^2 = k^2$ (or using $\mathbf{k}' = \mathbf{k} - \mathbf{G}$ depending on sign convention for $\mathbf{G}$, since $-\mathbf{G}$ is also in the reciprocal lattice) gives:

  $$
  2\mathbf{k}\cdot\mathbf{G} + G^2 = 0 \quad \text{or} \quad 2\mathbf{k}\cdot\hat{\mathbf{G}} = |\mathbf{G}| \quad (\text{choosing } \mathbf{G} \to -\mathbf{G})
  $$

- **Equivalence of Bragg and Laue:** With angle $\theta$ between $\mathbf{k}$ and the reflecting plane (so $\mathbf{k}\cdot\hat{\mathbf{G}} = k\sin\theta$), substituting $k = \frac{2\pi}{\lambda}$ and $|\mathbf{G}| = \frac{2\pi n}{d_{hkl}}$ into $2k\sin\theta = |\mathbf{G}|$ yields $2d_{hkl}\sin\theta = n\lambda$.
- **Ewald Sphere Construction:** Draw $\mathbf{k}$ ending at the reciprocal origin $O$, and draw a sphere of radius $k = 2\pi/\lambda$ centered at the tail of $\mathbf{k}$. Any reciprocal lattice point $\mathbf{G}$ touching the surface of this sphere satisfies $\mathbf{k}' = \mathbf{k} + \mathbf{G}$ with $|\mathbf{k}'| = k$ and produces a Bragg peak.
- **Validity & Limits:** Diffraction requires $\sin\theta = \frac{n\lambda}{2d_{hkl}} \le 1$, so **no diffraction is possible if $\lambda > 2d_{\max}$** (cutoff wavelength $\lambda_{\max} = 2d_{\max}$).

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.95, >=Stealth]
  \foreach \x in {-1,0,1,2,3,4} {
    \foreach \y in {-2,-1,0,1,2} {
      \fill[black!75] (\x,\y) circle (1.8pt);
    }
  }

  \draw[black, thick] (-0.5, 0) circle (2.5);
  \fill[black] (-0.5, 0) circle (2.0pt) node[below left=2pt, font=\small] {$C$};
  \fill[black] (2.0, 0) circle (2.5pt) node[below right=2pt, font=\small] {$O$};
  \fill[black] (1.0, 2.0) circle (2.5pt) node[above right=2pt, font=\small] {$\mathbf{G}$};

  \draw[black!50, dashed, thick] (0.8, -0.6) -- (3.0, 0.5) node[right, font=\scriptsize, black!80, fill=white, inner sep=1pt] {Bragg plane};

  \draw[->, black, very thick] (-0.5, 0) -- (2.0, 0) node[midway, below=4pt, font=\small, fill=white, inner sep=1pt] {$\mathbf{k}$ ($|\mathbf{k}| = 2\pi/\lambda$)};
  \draw[->, black, very thick] (-0.5, 0) -- (1.0, 2.0) node[midway, above left=2pt, font=\small, fill=white, inner sep=1pt] {$\mathbf{k}'$};
  \draw[->, black!70, very thick, dashed] (2.0, 0) -- (1.0, 2.0) node[pos=0.54, right=7pt, yshift=2pt, font=\small, black, fill=white, inner sep=1.5pt] {$\mathbf{G} = \mathbf{k}' - \mathbf{k}$};

  \draw[black, thick] (0.35, 0) arc[start angle=0, end angle=53.13, radius=0.85];
  \node[font=\small, fill=white, inner sep=1pt] at (0.60, 0.34) {$2\theta$};

  \node[font=\small] at (1.5, 2.85) {\textbf{2D Ewald Sphere Construction ($\Delta\mathbf{k} = \mathbf{G}$)}};
\end{tikzpicture}
```

*2D Ewald sphere construction illustrating elastic diffraction whenever the scattered wavevector $\mathbf{k}'$ meets a reciprocal lattice point $\mathbf{G}$.*

**GATE Exam Focus & Traps:**
- **Angle $\theta$ vs. $2\theta$ Trap:** In Bragg's law $2d\sin\theta = n\lambda$, $\theta$ is the **Bragg glancing angle** (between beam and plane), whereas experiments often quote the **scattering angle $2\theta$** (between incident and diffracted beams).
- **Wavelength Cutoff Trap:** For X-ray diffraction to see at least one peak, $\lambda$ must satisfy $\lambda \le 2d_{\max}$.

#### Solved GATE PYQs

**PYQ 2014 — Q.43 (NAT)**

> **Question:** Neutrons moving with speed $10^3\text{ m/s}$ are used for the determination of crystal structure. If the Bragg angle for the first order diffraction is $30^\circ$, the interplanar spacing of the crystal is ________ $\text{\AA}$.
> (Given: $m_n = 1.675 \times 10^{-27}\text{ kg}, h = 6.626 \times 10^{-34}\text{ J s}$)

* **Formulae & Principles Used:**
  - de Broglie wavelength: $\lambda = \frac{h}{m_n v}$.
  - Bragg's law ($n=1$): $2d\sin\theta = n\lambda$.
* **Detailed Step-by-Step Solution:**
  1. Compute the neutron de Broglie wavelength:

     $$
     \lambda = \frac{6.626 \times 10^{-34}}{1.675 \times 10^{-27} \times 10^3} \approx 3.9558 \times 10^{-10}\text{ m} = 3.956\text{ \AA}
     $$

  2. Apply Bragg's law with $n = 1$ and $\sin 30^\circ = 0.5$:

     $$
     d = \frac{\lambda}{2\sin 30^\circ} = \frac{3.956\text{ \AA}}{2(0.5)} = 3.956\text{ \AA} \approx 3.96\text{ \AA}
     $$

* **Final Answer:** **3.96** $\text{\AA}$ (accepted range: $3.90$–$4.00$)
* **Exam Shortcut / Trap Check:** At $\theta = 30^\circ$ ($n=1$), $2\sin 30^\circ = 1$, so $d = \lambda$ directly!

---

**PYQ 2022 — Q.62 (NAT)**

> **Question:** In an X-Ray diffraction experiment on a solid with FCC structure, five diffraction peaks corresponding to $(111)$, $(200)$, $(220)$, $(311)$ and $(222)$ planes are observed using $1.54\text{ \AA}$ X-rays. On using $3\text{ \AA}$ X-rays on the same solid, the number of observed peaks will be _________.

* **Related Sub-Topics:** Sub-Topic 02.3 (FCC selection rules).
* **Formulae & Principles Used:**
  - Bragg condition: $\sin\theta = \frac{\lambda}{2d_{hkl}} = \frac{\lambda\sqrt{h^2+k^2+l^2}}{2a} \le 1 \implies \sqrt{h^2+k^2+l^2} \le \frac{2a}{\lambda}$.
  - FCC allowed reflections (all $h,k,l$ same parity): $(111), (200), (220), (311), (222), (400), \dots$ with $h^2+k^2+l^2 = 3, 4, 8, 11, 12, 16, \dots$
* **Detailed Step-by-Step Solution:**
  1. At $\lambda_1 = 1.54\text{ \AA}$, the fifth peak $(222)$ ($h^2+k^2+l^2 = 12$) is observed, while the sixth FCC peak $(400)$ ($h^2+k^2+l^2 = 16$) is **not** observed:

     $$
     \sqrt{12} \le \frac{2a}{1.54\text{ \AA}} < 4 \implies 2.667\text{ \AA} \le a < 3.08\text{ \AA}
     $$

  2. Now switch to $\lambda_2 = 3\text{ \AA}$:

     $$
     \frac{2a}{3\text{ \AA}} \in [1.778,\; 2.053)
     $$

     For $(111)$, $\sqrt{3} \approx 1.732 < 1.778$, so $(111)$ is always observed. For $(200)$, $\sqrt{4} = 2$; since standard FCC crystals with $a < 3.0\text{ \AA}$ satisfy $2a/3 < 2$, only the $(111)$ peak satisfies $\sin\theta \le 1$ (giving **1** observed peak; note that if $3.00\text{ \AA} \le a < 3.08\text{ \AA}$, $(200)$ would also appear at $\theta \ge 77^\circ$).
* **Final Answer:** **1**
* **Exam Shortcut / Trap Check:** Roughly doubling $\lambda$ from $1.54\text{ \AA}$ to $3\text{ \AA}$ halves the cutoff $\frac{2a}{\lambda}$ from $\in [\sqrt{12}, 4)$ to $\in [1.78, 2.05)$, leaving only $(111)$ ($\sqrt{3} = 1.732$).

---

**PYQ 2023 — Q.45 (MCQ)**

> **Question:** A neutron beam with a wave vector $\vec{k}$ and an energy $20.4\text{ meV}$ diffracts from a crystal with an outgoing wave vector $\vec{k}'$. One of the diffraction peaks is observed for the reciprocal lattice vector $\vec{G}$ of magnitude $3.14\text{ \AA}^{-1}$. What is the diffraction angle in degrees (rounded off to the nearest integer) that $\vec{k}$ makes with the plane? (Use mass of neutron $= 1.67 \times 10^{-27}\text{ Kg}$)

- **(a)** 15
- **(b)** 30
- **(c)** 45
- **(d)** 60

* **Formulae & Principles Used:**
  - Elastic Laue condition: $2k\sin\theta = G$, where $k = \frac{\sqrt{2 m_n E}}{\hbar}$ and $\theta$ is the Bragg glancing angle between $\mathbf{k}$ and the reflecting plane.
* **Detailed Step-by-Step Solution:**
  1. Convert energy to Joules: $E = 20.4 \times 10^{-3} \times 1.602 \times 10^{-19} = 3.268 \times 10^{-21}\text{ J}$.
  2. Compute $k$:

     $$
     k = \frac{\sqrt{2(1.67 \times 10^{-27})(3.268 \times 10^{-21})}}{1.055 \times 10^{-34}} \approx 3.133 \times 10^{10}\text{ m}^{-1} = 3.133\text{ \AA}^{-1}
     $$

  3. Apply $2k\sin\theta = G$:

     $$
     \sin\theta = \frac{G}{2k} = \frac{3.14}{2(3.133)} \approx 0.501 \implies \theta \approx 30^\circ
     $$

* **Final Answer:** **(b) 30**
* **Exam Shortcut / Trap Check:** Note that $G = 3.14\text{ \AA}^{-1} \approx k$, so $2k\sin\theta = k \implies \sin\theta = 1/2 \implies \theta = 30^\circ$.

---

**PYQ 2024 — Q.39 (MCQ)**

> **Question:** The X-ray diffraction pattern of a monatomic cubic crystal with rigid spherical atoms of radius $1.56\text{ \AA}$ shows several Bragg reflections of which the reflection appearing at the lowest $2\theta$ value in from $(111)$ plane. If the wavelength of X-ray used is $0.78\text{ \AA}$, Bragg angle (in $2\theta$, rounded off to one decimal place) corresponding to this reflection and the crystal structure, respectively, are

- **(A)** $21.6^\circ$ and body centered cubic
- **(B)** $17.6^\circ$ and face centered cubic
- **(C)** $10.8^\circ$ and body centered cubic
- **(D)** $8.8^\circ$ and face centered cubic

* **Related Sub-Topics:** Sub-Topic 01.2 (FCC $a$–$R$ relation) and Sub-Topic 02.3 (FCC selection rules).
* **Formulae & Principles Used:**
  - Lowest-angle allowed reflection is $(111)$ ($h+k+l = 3$ odd, unmixed parity) $\implies$ **FCC** structure ($a = 2\sqrt{2}\,R$).
  - Bragg's law: $2d_{111}\sin\theta = \lambda$ with $d_{111} = \frac{a}{\sqrt{3}}$.
* **Detailed Step-by-Step Solution:**
  1. Because $(111)$ is allowed and is the lowest-angle peak (missing $(100)$ and $(110)$), the lattice must be **FCC** (since BCC requires $h+k+l = \text{even}$, forbidding $(111)$).
  2. For FCC, $a = 2\sqrt{2}\,R = 2\sqrt{2}(1.56\text{ \AA}) = 4.412\text{ \AA}$, so:

     $$
     d_{111} = \frac{a}{\sqrt{3}} = \frac{4.412}{\sqrt{3}} \approx 2.547\text{ \AA}
     $$

  3. Find $\theta$ and $2\theta$:

     $$
     \sin\theta = \frac{\lambda}{2d_{111}} = \frac{0.78}{2(2.547)} \approx 0.1531 \implies \theta \approx 8.81^\circ \implies 2\theta \approx 17.6^\circ
     $$

* **Final Answer:** **(B) $17.6^\circ$ and face centered cubic**
* **Exam Shortcut / Trap Check:** Always check whether the question asks for $\theta$ or **$2\theta$**—option (D) $8.8^\circ$ is the half-angle $\theta$ trap!

---

**PYQ 2025 — Q.33 (NAT)**

> **Question:** Powder X-ray diffraction pattern of a cubic solid with lattice constant $a$ has the $(111)$ diffraction peak at $\theta = 30^\circ$. If the lattice expands such that the lattice constant becomes $1.25a$, the angle (in degrees) corresponding to the $(111)$ peak changes to $\sin^{-1}\left(\frac{1}{n}\right)$. The value of $n$ (rounded off to one decimal place) is _____

* **Formulae & Principles Used:**
  - $2 d_{111}\sin\theta = \lambda$ with $d_{111} = \frac{a}{\sqrt{3}} \implies a\sin\theta = \text{constant}$ (for fixed $\lambda$ and $(hkl)$).
* **Detailed Step-by-Step Solution:**
  1. Equate $a\sin\theta$ before and after thermal expansion:

     $$
     a\sin 30^\circ = (1.25a)\sin\theta' \implies \sin\theta' = \frac{0.5}{1.25} = \frac{1}{2.5}
     $$

  2. Comparing with $\theta' = \sin^{-1}\left(\frac{1}{n}\right)$ gives $n = 2.5$.
* **Final Answer:** **2.5**
* **Exam Shortcut / Trap Check:** Lattice expansion increases $d_{hkl}$, which **decreases** the Bragg angle $\theta$ ($\sin\theta \propto 1/a$).

**Logical Bridge:** Even when a plane satisfies Bragg's law, why do certain peaks vanish completely in BCC, FCC, and Diamond crystals?

---

### 02.3 Scattering Amplitudes, Structure Factor & Selection Rules

**Guiding Question:** How does the arrangement of atoms inside a single unit cell cancel out specific Bragg reflections via destructive interference?

**Plain-Language Idea:**
Every atom in the basis scatters waves with a strength set by its electron cloud (**atomic form factor** $f_j$) and a phase set by its position inside the unit cell. Adding these waves gives the **geometric structure factor** $S_{hkl}$. When atoms at body centers or face centers sit exactly half a wavelength out of phase with corner atoms, the waves cancel identically ($S_{hkl} = 0$), producing **systematic absences** that act as a fingerprint of the crystal structure.

**Core Math, Conditions & Limits:**
- **Atomic Form Factor $f_j$:** Measures scattering amplitude of atom $j$ relative to a single point electron:

  $$
  f_j(\mathbf{G}) = \int n_j(\mathbf{r}) e^{-i\mathbf{G}\cdot\mathbf{r}}\,d^3r = 4\pi \int_0^\infty n_j(r) r^2 \frac{\sin(Gr)}{Gr}\,dr
  $$

  In the forward limit ($G \to 0, \theta \to 0$), $\frac{\sin(Gr)}{Gr} \to 1 \implies f_j(0) = Z_j$ (atomic number).
- **Geometric Structure Factor $S_{hkl}$ & Intensity $I_{hkl} \propto |S_{hkl}|^2$:** For a conventional cell with $N$ basis atoms at fractional coordinates $(u_j, v_j, w_j)$:

  $$
  S_{hkl} = \sum_{j=1}^{N} f_j e^{-i2\pi(h u_j + k v_j + l w_j)}
  $$

- **Systematic Selection Rules (Identical Atoms $f_j = f$):**
  - **SC** [$(0,0,0)$]: $S_{hkl} = f$. **All $(hkl)$ allowed.**
  - **BCC** [$(0,0,0), (\frac{1}{2},\frac{1}{2},\frac{1}{2})$]: $S_{hkl} = f\left[1 + e^{-i\pi(h+k+l)}\right] = f\left[1 + (-1)^{h+k+l}\right]$.
    - Allowed ($S = 2f$): **$h + k + l = \text{even}$** (e.g., $110, 200, 211, 220$). Forbidden: $h+k+l = \text{odd}$ (e.g., $100, 111$).
  - **FCC** [$(0,0,0), (\frac{1}{2},\frac{1}{2},0), (\frac{1}{2},0,\frac{1}{2}), (0,\frac{1}{2},\frac{1}{2})$]: $S_{hkl} = f\left[1 + (-1)^{h+k} + (-1)^{k+l} + (-1)^{l+h}\right]$.
    - Allowed ($S = 4f$): **$h, k, l$ all even OR all odd** (unmixed, e.g., $111, 200, 220, 311$). Forbidden: mixed parity.
  - **Diamond** (FCC + basis $(0,0,0), (\frac{1}{4},\frac{1}{4},\frac{1}{4})$): $S_{hkl}^{\text{diam}} = S_{hkl}^{\text{FCC}}\left[1 + e^{-i\frac{\pi}{2}(h+k+l)}\right]$.
    - Allowed: **FCC rule ($h,k,l$ unmixed) PLUS $h+k+l \neq 4n+2$** (i.e., $h,k,l$ all odd gives $|S|^2 = 32f^2$; all even with $h+k+l = 4n$ gives $|S|^2 = 64f^2$; all even with $h+k+l = 4n+2$ like $(200), (222)$ is **forbidden**).
- **Two-Species Compounds ($\text{NaCl}$, $\text{CsCl}$):**
  - **$\text{CsCl}$:** $S_{hkl} = f_{\text{Cs}} + f_{\text{Cl}}(-1)^{h+k+l}$ (superlattice reflections $h+k+l=\text{odd}$ have $S = f_{\text{Cs}} - f_{\text{Cl}} \neq 0$, so all $(hkl)$ are allowed unless $f_1 = f_2$).
  - **$\text{NaCl}$:** $S_{hkl} = S_{hkl}^{\text{FCC}} [f_{\text{Na}} + f_{\text{Cl}}(-1)^{h+k+l}]$ (unmixed only: strong if all even, weak if all odd). In $\text{KCl}$, $f_{\text{K}^+} \approx f_{\text{Cl}^-}$ (isoelectronic, 18 electrons each), so all-odd peaks like $(111)$ vanish and it mimics SC with lattice constant $a/2$!
- **Validity & Limits:** The atomic form factor $f_j(\mathbf{G})$ assumes elastic scattering off a spherically symmetric electron cloud and decreases monotonically as $\frac{\sin\theta}{\lambda}$ increases; finite-temperature lattice vibrations further reduce all Bragg intensities by the Debye–Waller factor $e^{-2W}$.

**GATE Exam Focus & Traps:**
- **Diamond $(200)$ Trap:** $(200)$ is allowed in FCC ($h,k,l$ all even) but **forbidden** in Diamond ($2+0+0 = 2 = 4(0)+2$).
- **$\text{KCl}$ Isoelectronic Trap:** $\text{K}^+$ and $\text{Cl}^-$ have equal electron counts ($Z=18$), killing $(111)$ X-ray reflections (though neutron diffraction still sees them!).

#### Solved GATE PYQs

**PYQ 2020 — Q.52 (NAT)**

> **Question:** Consider a simple cubic monoatomic Bravais lattice which has a basis with vectors $\vec{r}_1 = 0, \vec{r}_2 = \frac{a}{4}(\hat{x} + \hat{y} + \hat{z})$ where $a$ is the lattice parameter. The Bragg reflection is observed due to the change in the wave vector between the incident and the scattered beam as given by $\vec{K} = n_1\vec{G}_1 + n_2\vec{G}_2 + n_3\vec{G}_3$, where $\vec{G}_1, \vec{G}_2$ and $\vec{G}_3$ are primitive reciprocal lattice vectors. For $n_1 = 3, n_2 = 3$ and $n_3 = 2$ the geometrical structure factor is _______.

* **Formulae & Principles Used:**
  - Geometrical structure factor for identical atoms ($f_j = 1$): $S_{n_1 n_2 n_3} = \sum_j e^{-i\mathbf{K}\cdot\mathbf{r}_j} = \sum_j e^{-i2\pi(n_1 u_j + n_2 v_j + n_3 w_j)}$.
* **Detailed Step-by-Step Solution:**
  1. The basis fractional coordinates are $(u_1, v_1, w_1) = (0, 0, 0)$ and $(u_2, v_2, w_2) = \left(\frac{1}{4}, \frac{1}{4}, \frac{1}{4}\right)$.
  2. For $(n_1, n_2, n_3) = (3, 3, 2)$:

     $$
     S_{332} = 1 + \exp\left[-i2\pi\left(\frac{3 + 3 + 2}{4}\right)\right] = 1 + e^{-i4\pi} = 1 + 1 = 2
     $$

* **Final Answer:** **2**
* **Exam Shortcut / Trap Check:** Because $n_1 + n_2 + n_3 = 8$ is a multiple of $4$, both basis atoms scatter in phase, giving the maximum structure factor $S = 2$ (and $|S|^2 = 4$).

**Logical Bridge:** How do experimentalists turn these selection rules into diffraction spots or rings in the laboratory using X-rays, neutrons, and electrons?

---

### 02.4 Experimental Diffraction Methods (X-Ray, Neutron & Electron)

**Guiding Question:** Why do single-crystal methods need either polychromatic beams or crystal rotation, and how does powder diffraction identify cubic crystal types from $\sin^2\theta$ ratios?

**Plain-Language Idea:**
With a fixed single crystal and a single wavelength, almost no reciprocal lattice points hit the Ewald sphere. Experimentalists solve this in three ways: use white (polychromatic) X-rays (**Laue method**), spin the single crystal (**rotating crystal method**), or crush the sample into randomly oriented microcrystals (**powder / Debye–Scherrer method**) so every allowed plane automatically finds the Bragg angle and forms concentric cones.

**Core Math, Conditions & Limits:**
- **Three Classic X-Ray Methods:**
  - **Laue Method:** Single crystal fixed, **polychromatic** X-rays ($\lambda_{\min} \le \lambda \le \lambda_{\max}$). Gives Laue spots; used to determine crystal orientation and symmetry.
  - **Rotating Crystal Method:** Single crystal rotated about one axis, **monochromatic** X-rays. Reciprocal points sweep through the Ewald sphere, producing layer lines on a cylindrical film.
  - **Powder (Debye–Scherrer) Method:** Polycrystalline powder, **monochromatic** X-rays. All orientations exist simultaneously, forming diffraction cones at angle $2\theta$.
- **Identifying Cubic Bravais Lattices via $\sin^2\theta$ Ratios:**
  From $\lambda = 2d_{hkl}\sin\theta$ and $d_{hkl} = \frac{a}{\sqrt{h^2+k^2+l^2}}$:

  $$
  \sin^2\theta = \frac{\lambda^2}{4a^2}\left(h^2 + k^2 + l^2\right) \propto \left(h^2 + k^2 + l^2\right) \equiv s
  $$

  Examining the sequence of allowed $s = h^2 + k^2 + l^2$ ratios uniquely identifies the lattice:
  - **SC:** $s = 1, 2, 3, 4, 5, 6, 8, \dots$ (ratio $1 : 2 : 3 : 4 : 5 : 6$ — notice $s=7$ is impossible as a sum of 3 squares).
  - **BCC:** $s = 2, 4, 6, 8, 10, 12, \dots$ (ratio $1 : 2 : 3 : 4 : 5 : 6$, all even).
  - **FCC:** $s = 3, 4, 8, 11, 12, 16, \dots$ (first two peaks have ratio $\frac{\sin^2\theta_1}{\sin^2\theta_2} = \frac{3}{4}$).
  - **Diamond:** $s = 3, 8, 11, 16, 19, \dots$ (ratio $3 : 8 : 11 : 16$, $s=4$ is absent!).
- **Neutron & Electron Diffraction Basics:**
  - **Neutrons** ($E = \frac{p^2}{2m_n} = \frac{h^2}{2m_n\lambda^2}$): Uncharged, interact with **nuclei** (great for light atoms like H) and carry magnetic moment (probe **magnetic structures**, e.g., antiferromagnetic order).
  - **Electrons** ($E = eV \implies \lambda \approx \frac{12.27}{\sqrt{V\text{ (volts)}}}\text{ \AA}$ non-relativistically): Charged, scatter strongly off electrostatic potential; low penetration depth makes them ideal for **surface diffraction** (LEED) and thin films (TEM).
- **Validity & Limits:** Thermal vibrations reduce Bragg peak intensities by the **Debye–Waller factor** $e^{-2W} = e^{-\frac{1}{3}G^2\langle u^2\rangle}$ without broadening the peaks.

**GATE Exam Focus & Traps:**
- **First Two Peaks $\sin^2\theta$ Trap:** Ratio $\frac{\sin^2\theta_1}{\sin^2\theta_2} = \frac{3}{4}$ immediately signals **FCC** (peaks $(111)$ and $(200)$); ratio $\frac{1}{2}$ signals **SC or BCC** (distinguished by $s=7$ gap vs. $14$ or density); ratio $\frac{3}{8}$ signals **Diamond**.
- **X-Ray vs. Neutron/Electron Energy Trap:** For the same $\lambda \approx 1\text{ \AA}$, X-ray photons have $E \sim 12.4\text{ keV}$, electrons have $E \sim 150\text{ eV}$, and thermal neutrons have $E \sim 0.08\text{ eV}$.

---

## Part 02 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Reciprocal Lattice | $\mathbf{b}_1 = \frac{2\pi(\mathbf{a}_2\times\mathbf{a}_3)}{V_p}$, $\lvert\mathbf{G}_{hkl}\rvert = \frac{2\pi}{d_{hkl}}$ | SC $\to$ SC; BCC $\leftrightarrow$ FCC ($a_{\text{rec}} = 4\pi/a$) | Using $2\pi/a$ instead of $4\pi/a$ for BCC/FCC reciprocal cube |
| Bragg, Laue & Ewald | $2d_{hkl}\sin\theta = n\lambda \iff 2\mathbf{k}\cdot\mathbf{G} = G^2$ | Requires $\lambda \le 2d_{\max}$ | Confusing Bragg angle $\theta$ with scattering angle $2\theta$ |
| Structure Factor | $S_{hkl} = \sum_j f_j e^{-i2\pi(hu_j+kv_j+lw_j)}$ | BCC: $h+k+l$ even; FCC: unmixed; Diamond: FCC + $\neq 4n+2$ | Allowing $(200)$ in Diamond or $(111)$ in $\text{KCl}$ X-ray |
| Powder & Probes | $\sin^2\theta = \frac{\lambda^2}{4a^2}(h^2+k^2+l^2)$ | FCC $\frac{\sin^2\theta_1}{\sin^2\theta_2} = \frac{3}{4}$; Diamond $\frac{3}{8}$ | Mixing up X-ray, neutron, and electron energy scales at $\lambda=1\text{ \AA}$ |

> **Next Question (Leads to Part 03):** Now that we know how atoms are arranged in crystals, what physical forces hold them together at a fixed equilibrium spacing $r_0$?

---

## Part 03: Bonding in Solids
**Syllabus Keywords Covered:** Types of chemical bonding (ionic, covalent, metallic, van der Waals / molecular, hydrogen bonding; characteristic bond energies, directionality, physical properties); Ionic crystals (electrostatic attraction and short-range Pauli repulsion $U(r) = -\frac{\alpha e^2}{4\pi\varepsilon_0 r} + \frac{B}{r^n}$ or Born–Mayer $Ae^{-r/\rho}$, Madelung constant $\alpha$ including 1D alternating-charge chain $\alpha = 2\ln 2$, equilibrium bond length $r_0$, cohesive energy, bulk modulus $B = V\frac{d^2U}{dV^2}$); Molecular / van der Waals crystals (dipole–dipole / London dispersion interaction, Lennard–Jones 6–12 potential $U(r) = 4\epsilon[(\sigma/r)^{12} - (\sigma/r)^6]$, equilibrium spacing, cohesive energy).

> **Opening Question (From Previous Part):** Now that we know how atoms are arranged in crystals, what physical forces hold them together at a fixed equilibrium spacing $r_0$?

---

### 03.1 Types of Chemical Bonding in Solids

**Guiding Question:** Why do solids fall into five distinct bonding classes—ionic, covalent, metallic, van der Waals, and hydrogen-bonded—and how does each bond shape their physical properties?

**Plain-Language Idea:**
Every crystal forms because electrons can lower their total energy when atoms come together, balanced at short range by Pauli-exclusion repulsion between overlapping core electron shells. Strong electron transfer creates **ionic** bonds; shared electron pairs create directional **covalent** bonds; a delocalized sea of electrons creates **metallic** bonds; and weak fluctuating or polar dipoles create **van der Waals** and **hydrogen** bonds.

**Core Math, Conditions & Limits:**
- **Comparison of the Five Bond Types:**
  - **Ionic** (e.g., $\text{NaCl}, \text{CsCl}$): Electrostatic attraction between $\pm$ ions. **Non-directional**, high cohesive energy ($5\text{–}10\text{ eV/pair}$), high melting point, electrical **insulator** at room temperature (ionic conduction when molten), brittle, transparent in visible, absorbs in IR.
  - **Covalent** (e.g., Diamond, $\text{Si}, \text{Ge}$): Electron-pair sharing (antiparallel spins). **Strongly directional** (tetrahedral $sp^3$), high cohesive energy ($4\text{–}7\text{ eV/bond}$), very hard, semiconductors/insulators.
  - **Metallic** (e.g., $\text{Na}, \text{Cu}, \text{Al}$): Ion cores embedded in a delocalized conduction electron gas. **Non-directional**, moderate cohesive energy ($1\text{–}4\text{ eV/atom}$), ductile/malleable, high electrical & thermal conductivity, opaque/lustrous.
  - **Van der Waals / Molecular** (e.g., solid $\text{Ar}, \text{Ne}, \text{Kr}$): Induced dipole–dipole (London dispersion) attraction. **Non-directional**, very weak ($0.01\text{–}0.2\text{ eV/atom}$), very low melting/boiling points, insulators.
  - **Hydrogen** (e.g., ice $\text{H}_2\text{O}$, $\text{HF}$, $\text{KH}_2\text{PO}_4$): Proton ($\text{H}^+$) bridges two strongly electronegative atoms ($\text{F}, \text{O}, \text{N}$). **Directional**, weak-to-moderate ($0.1\text{–}0.5\text{ eV/bond}$).
- **Validity & Limits:** Real solids often show mixed bonding (e.g., $\text{GaAs}$ is partly covalent and partly ionic).

**GATE Exam Focus & Traps:**
- **Directionality Trap:** Covalent and hydrogen bonds are **directional** (governing open structures like Diamond/ice), whereas ionic, metallic, and van der Waals bonds are **non-directional** (favoring close-packed or high-CN structures).

**Logical Bridge:** Let us compute the exact equilibrium spacing, cohesive energy, and stiffness of an ionic crystal by summing all attractive and repulsive ion-pair energies.

---

### 03.2 Ionic Crystals, Madelung Constant & Bulk Modulus

**Guiding Question:** How do we sum the alternating $+q$ and $-q$ electrostatic interactions across an entire crystal to find its equilibrium spacing $r_0$, cohesive energy, and bulk modulus $B$?

**Plain-Language Idea:**
In an ionic crystal, every ion attracts its nearest opposite-charge neighbors, repels its next-nearest same-charge neighbors, and so on to infinity. Grouping this alternating series cleanly yields a single geometry-dependent number—the **Madelung constant** $\alpha$. Balancing this electrostatic pull against a sharp short-range repulsion ($B/r^n$ or $Ae^{-r/\rho}$) fixes the equilibrium bond length $r_0$, cohesive energy, and crystal stiffness (bulk modulus).

**Core Math, Conditions & Limits:**
- **1D Alternating-Charge Chain (Madelung Constant):** Placing a negative reference ion at the origin with alternating $\pm q$ ions at $\pm r_0, \pm 2r_0, \pm 3r_0, \dots$ gives total electrostatic energy per ion pair (or per ion):

  $$
  U_{\text{elec}} = -\frac{e^2}{4\pi\varepsilon_0 r_0}\left[2\left(1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots\right)\right] = -\frac{\alpha e^2}{4\pi\varepsilon_0 r_0} \implies \alpha_{\text{1D}} = 2\ln 2 \approx 1.386
  $$

  (using $\ln(1+x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \dots$ at $x = 1$). Typical 3D values: $\alpha_{\text{NaCl}} \approx 1.748$, $\alpha_{\text{CsCl}} \approx 1.763$, $\alpha_{\text{ZnS}} \approx 1.638$.
- **Total Lattice Energy (Power-Law & Born–Mayer Forms):** For $N$ ion pairs (univalent ions $\pm e$) with nearest-neighbor distance $r$:
  1. **Power-law repulsion:** $U_{\text{tot}}(r) = N\left(-\frac{\alpha e^2}{4\pi\varepsilon_0 r} + \frac{B}{r^n}\right)$ (where $B = z\lambda'$ for $z$ nearest neighbors).
     Setting $\left.\frac{dU_{\text{tot}}}{dr}\right|_{r=r_0} = 0$ eliminates $B = \frac{\alpha e^2 r_0^{n-1}}{4\pi\varepsilon_0 n}$, giving the **equilibrium cohesive energy**:

     $$
     U_0 = U_{\text{tot}}(r_0) = -\frac{N \alpha e^2}{4\pi\varepsilon_0 r_0}\left(1 - \frac{1}{n}\right)
     $$

  2. **Born–Mayer exponential repulsion:** $U_{\text{tot}}(r) = N\left(-\frac{\alpha e^2}{4\pi\varepsilon_0 r} + z\lambda e^{-r/\rho}\right)$.
     Setting $\left.\frac{dU_{\text{tot}}}{dr}\right|_{r=r_0} = 0$ eliminates $z\lambda e^{-r_0/\rho} = \frac{\alpha e^2 \rho}{4\pi\varepsilon_0 r_0^2}$, giving:

     $$
     U_0 = -\frac{N\alpha e^2}{4\pi\varepsilon_0 r_0}\left(1 - \frac{\rho}{r_0}\right)
     $$

- **Bulk Modulus $B$ (or $K$) & Compressibility $\beta = 1/B$:**
  Using $V = N c_v r^3$ (for $\text{NaCl}$, $V_{\text{cell}} = (2r)^3 = 8r^3$ for 4 pairs, so volume per pair is $2r^3$, i.e., $c_v = 2$) and $\left.\frac{dU_{\text{tot}}}{dr}\right|_{r_0} = 0$:

  $$
  B = V\left.\frac{d^2 U_{\text{tot}}}{dV^2}\right|_{V_0} = \frac{1}{9 c_v N r_0}\left.\frac{d^2 U_{\text{tot}}}{dr^2}\right|_{r_0}
  $$

  For power-law repulsion in $\text{NaCl}$ ($c_v = 2$): $B = \frac{\alpha e^2 (n - 1)}{72\pi\varepsilon_0 r_0^4}$. For Born–Mayer ($c_v = 2$): $B = \frac{\alpha e^2}{72\pi\varepsilon_0 r_0^4}\left(\frac{r_0}{\rho} - 2\right)$.
- **Validity & Limits:** Cohesive energy relative to **neutral atoms** requires adding the ionization energy $I$ and subtracting the electron affinity $E_A$ (Born–Haber cycle): $E_{\text{coh}}^{\text{atoms}} = |U_{\text{ions}}| - I + E_A$. Typically $n \approx 8\text{–}10$ and $\rho/r_0 \approx 0.1$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

r = np.linspace(0.68, 2.8, 500)  # r / r_0
n = 9.0
# Normalized so U_attr(1) = -1, U_rep(1) = 1/n, U_tot(1) = -(1 - 1/n)
U_attr = -1.0 / r
U_rep = (1.0 / n) / (r**n)
U_tot = U_attr + U_rep
U0 = -(1.0 - 1.0 / n)

fig, ax = plt.subplots(figsize=(6.4, 4.1))
ax.plot(r, U_attr, color='#555555', linestyle='--', lw=1.5, label=r'Attractive Madelung ($-\alpha e^2 / 4\pi\varepsilon_0 r$)')
ax.plot(r, U_rep, color='#777777', linestyle='-.', lw=1.5, label=r'Short-range repulsion ($+B / r^n$)')
ax.plot(r, U_tot, color='black', linestyle='-', lw=2.0, label=r'Total potential $U(r)$')

ax.axhline(0.0, color='#888888', lw=0.9)
ax.plot([1.0, 1.0], [0.0, U0], color='#555555', linestyle=':', lw=1.1)
ax.plot(1.0, U0, 'ko', ms=6)
ax.annotate(r'Minimum $U_0$ at $r = r_0$', xy=(1.0, U0), xytext=(1.22, U0 - 0.12),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.9))

ax.set_xlim(0.68, 2.8)
ax.set_ylim(-1.45, 1.25)
ax.set_xlabel(r'Interionic Separation $r / r_0$')
ax.set_ylabel(r'Normalized Potential Energy $U(r)$')
ax.set_title(r'Ionic Crystal Potential Energy & Equilibrium Spacing $r_0$')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Ions vs. Neutral Atoms Trap:** Lattice energy $U_0$ is defined relative to **separated ions**; cohesive energy relative to **neutral atoms** must include $(I - E_A)$.
- **Volume Factor $c_v$ Trap:** In bulk modulus $B$, $c_v = 2$ for $\text{NaCl}$ ($2r^3$ per ion pair), whereas for $\text{CsCl}$ ($a = \frac{2r}{\sqrt{3}} \implies V/N = a^3 = \frac{8}{3\sqrt{3}}r^3$), $c_v = \frac{8}{3\sqrt{3}}$.

#### Solved GATE PYQs

**PYQ 2013 — Q.39 (MCQ)**

> **Question:** The total energy of an ionic solid is given by an expression $E = -\frac{\alpha e^2}{4\pi\varepsilon_0 r} + \frac{B}{r^9}$ where $\alpha$ is Madelung constant, $r$ is the distance between the nearest neighbours in the crystal and $B$ is a constant. If $r_0$ is the equilibrium separation between the nearest neighbours then the value of $B$ is

- **(a)** $\frac{\alpha e^2 r_0^8}{36\pi\epsilon_0}$
- **(b)** $\frac{\alpha e^2 r_0^8}{4\pi\epsilon_0}$
- **(c)** $\frac{\alpha e^2 r_0^{10}}{29\pi\epsilon_0}$
- **(d)** $\frac{\alpha e^2 r_0^{10}}{36\pi\epsilon_0}$

* **Formulae & Principles Used:**
  - Equilibrium condition: $\left.\frac{dE}{dr}\right|_{r = r_0} = 0$.
* **Detailed Step-by-Step Solution:**
  1. Differentiate $E(r)$ with respect to $r$ and set to zero at $r = r_0$:

     $$
     \left.\frac{dE}{dr}\right|_{r_0} = \frac{\alpha e^2}{4\pi\varepsilon_0 r_0^2} - \frac{9B}{r_0^{10}} = 0
     $$

  2. Solve for $B$:

     $$
     B = \frac{\alpha e^2 r_0^8}{9 \times 4\pi\varepsilon_0} = \frac{\alpha e^2 r_0^8}{36\pi\varepsilon_0}
     $$

* **Final Answer:** **(a) $\frac{\alpha e^2 r_0^8}{36\pi\epsilon_0}$**
* **Exam Shortcut / Trap Check:** Check dimensions: $B/r^9$ must have dimensions of energy ($\sim e^2/(4\pi\varepsilon_0 r)$), so $B \propto r_0^8$—immediately eliminating (c) and (d).

---

**PYQ 2015 — Q.42 (NAT)**

> **Question:** The binding energy per molecule of NaCl (lattice parameter is $0.563\text{ nm}$) is $7.95\text{ eV}$. The repulsive term of the potential is of the form $K/r^9$, where $K$ is a constant. The value of the Madelung constant is ____________(upto three decimal places)
> (Electron charge $e = 1.6 \times 10^{-19}\text{ C}$; $\varepsilon_0 = 8.854 \times 10^{-12}\text{ C}^2\text{ N}^{-1}\text{ m}^{-2}$)

* **Formulae & Principles Used:**
  - Equilibrium ionic binding energy per ion pair ($n = 9$): $U_0 = \frac{\alpha e^2}{4\pi\varepsilon_0 r_0}\left(1 - \frac{1}{n}\right)$.
  - In NaCl, nearest-neighbor distance $r_0 = \frac{a}{2}$.
* **Detailed Step-by-Step Solution:**
  1. Compute $r_0 = \frac{0.563\text{ nm}}{2} = 0.2815\text{ nm} = 2.815 \times 10^{-10}\text{ m}$ and $U_0 = 7.95 \times 1.6 \times 10^{-19} = 1.272 \times 10^{-18}\text{ J}$.
  2. Solve for $\alpha$ using $1 - \frac{1}{9} = \frac{8}{9}$:

     $$
     \alpha = \frac{4\pi\varepsilon_0 r_0 U_0}{e^2 \left(\frac{8}{9}\right)} = \frac{4\pi(8.854 \times 10^{-12})(2.815 \times 10^{-10})(1.272 \times 10^{-18})}{(1.6 \times 10^{-19})^2 \times (8/9)} \approx 1.751
     $$

* **Final Answer:** **1.751** (accepted range: $1.745$–$1.755$)
* **Exam Shortcut / Trap Check:** In NaCl, the lattice parameter $a = 2r_0$ is the distance between *like* ions, so always divide $a$ by $2$ to get $r_0$!

**Logical Bridge:** What happens when atoms have completely filled electron shells—like noble gases—so they cannot transfer or share electrons at all?

---

### 03.3 Molecular (van der Waals) Crystals & Lennard–Jones Potential

**Guiding Question:** How do neutral, closed-shell inert-gas atoms attract one another to form crystals, and how do we calculate their equilibrium spacing and cohesive energy from the Lennard–Jones 6–12 potential?

**Plain-Language Idea:**
Even a spherically symmetric noble-gas atom has a fluctuating electron cloud that creates a momentary electric dipole. That instantaneous dipole polarizes a neighboring atom, producing a weak $1/r^6$ **London dispersion** attraction. Modeling the short-range Pauli repulsion as $1/r^{12}$ gives the famous **Lennard–Jones 6–12 potential**, which predicts both the crystal spacing and cohesive energy accurately.

**Core Math, Conditions & Limits:**
- **Lennard–Jones 6–12 Potential (Pair Interaction):**

  $$
  U_{\text{pair}}(r) = 4\epsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6}\right]
  $$

  where $\epsilon$ is the potential well depth and $\sigma$ is the finite distance where $U_{\text{pair}}(\sigma) = 0$.
  - For an **isolated pair**, $\frac{dU_{\text{pair}}}{dr} = 0$ gives $r_{\min} = 2^{1/6}\sigma \approx 1.122\,\sigma$ and $U_{\min} = -\epsilon$.
- **Crystal Cohesive Energy & Equilibrium Spacing ($N$ atoms in FCC):**
  Summing over all pairs in an infinite crystal with nearest-neighbor distance $R$ (defining $r_{ij} = p_{ij} R$):

  $$
  U_{\text{tot}}(R) = \frac{1}{2} N \left(4\epsilon\right)\left[\sum_{j\neq 0}\left(\frac{\sigma}{p_{ij} R}\right)^{12} - \sum_{j\neq 0}\left(\frac{\sigma}{p_{ij} R}\right)^{6}\right] = 2N\epsilon\left[A_{12}\left(\frac{\sigma}{R}\right)^{12} - A_6\left(\frac{\sigma}{R}\right)^{6}\right]
  $$

  For an **FCC** inert-gas crystal, lattice sums are $A_{12} = 12.13188$ and $A_6 = 14.45392$ (close to the 12 nearest neighbors).
  Minimizing $\frac{dU_{\text{tot}}}{dR} = 0$ yields:

  $$
  \frac{R_0}{\sigma} = \left(\frac{2 A_{12}}{A_6}\right)^{1/6} \approx 1.09, \qquad U_0 = -\frac{N\epsilon}{2}\frac{A_6^2}{A_{12}} \approx -8.61 N\epsilon
  $$

- **Validity & Limits:** Quantum zero-point kinetic energy reduces the classical binding energy significantly in light inert gases (especially $\text{He}$, which remains liquid at $T \to 0$ under atmospheric pressure, and $\text{Ne}$).

**GATE Exam Focus & Traps:**
- **Pair vs. Crystal $R_0$ Trap:** An isolated dimer equilibrates at $2^{1/6}\sigma \approx 1.122\sigma$, whereas an FCC crystal pulls slightly closer to $1.09\sigma$ due to next-nearest-neighbor attraction.
- **Factor-of-$1/2$ Trap:** Always include $\frac{1}{2}$ when summing pair potentials over all $N$ atoms so each bond is not counted twice.


#### Solved GATE PYQs

**PYQ 2017 — Q.31 (NAT)**

> **Question:** The total energy of an inert-gas crystal is given by $E(R) = \frac{0.5}{R^{12}} - \frac{1}{R^6}$ (in eV), where $R$ is the inter-atomic spacing in Angstroms. The equilibrium separation between the atoms is ________ Angstroms. (up to two decimal places).

* **Formulae & Principles Used:**
  - Minimum energy condition: $\left.\frac{dE}{dR}\right|_{R = R_0} = 0$.
* **Detailed Step-by-Step Solution:**
  1. Differentiate $E(R) = 0.5\,R^{-12} - R^{-6}$:

     $$
     \frac{dE}{dR} = -\frac{6}{R^{13}} + \frac{6}{R^7} = 0 \implies R_0^6 = 1 \implies R_0 = 1.00\text{ \AA}
     $$

* **Final Answer:** **1.00** $\text{\AA}$
* **Exam Shortcut / Trap Check:** For $E(R) = A R^{-12} - B R^{-6}$, equilibrium is always at $R_0^6 = 2A/B$; here $2(0.5)/1 = 1$.

---

**PYQ 2019 — Q.4 (NAT)**

> **Question:** Consider a three-dimensional crystal of $N$ inert gas atoms. The total energy is given by
>
> $$
> U(R) = 2N\varepsilon\left[p\left(\frac{\sigma}{R}\right)^{12} - q\left(\frac{\sigma}{R}\right)^6\right],
> $$
>
> where $p = 12.13, q = 14.45$, and $R$ is the nearest neighbour distance between two atoms. The two constants, $\varepsilon$ and $\sigma$, have the dimensions of energy and length, respectively. The equilibrium separation between two nearest neighbour atoms in units of $\sigma$ (rounded off to two decimal places) is ________.

* **Formulae & Principles Used:**
  - Equilibrium condition: $\left.\frac{dU}{dR}\right|_{R = R_0} = 0$.
* **Detailed Step-by-Step Solution:**
  1. Set $x = \sigma / R$ and differentiate $U$ with respect to $x$:

     $$
     \frac{dU}{dx} = 2N\varepsilon\left(12 p x^{11} - 6 q x^5\right) = 0 \implies x_0^6 = \frac{q}{2p}
     $$

  2. Invert to get $R_0 / \sigma = 1/x_0$:

     $$
     \frac{R_0}{\sigma} = \left(\frac{2p}{q}\right)^{1/6} = \left(\frac{2 \times 12.13}{14.45}\right)^{1/6} = (1.6789)^{1/6} \approx 1.0902 \approx 1.09
     $$

* **Final Answer:** **1.09** (accepted range: $1.08$–$1.10$)
* **Exam Shortcut / Trap Check:** This is Kittel's classic FCC Lennard–Jones result ($p \approx 12.13, q \approx 14.45 \implies R_0 = 1.09\,\sigma$, slightly smaller than the 2-atom equilibrium $2^{1/6}\sigma \approx 1.122\sigma$).
---

## Part 03 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Chemical Bonding | Ionic, covalent, metallic, vdW, H-bond | Covalent/H directional; others non-directional | Classifying covalent/H-bonds as non-directional |
| Ionic Crystals | $U_0 = -\frac{N\alpha e^2}{4\pi\varepsilon_0 r_0}(1 - \frac{1}{n})$, $\alpha_{\text{1D}} = 2\ln 2$ | Born–Mayer: $(1 - \frac{\rho}{r_0})$; $B = \frac{\alpha e^2(n-1)}{72\pi\varepsilon_0 r_0^4}$ ($\text{NaCl}$) | Forgetting $(I - E_A)$ when converting to neutral atoms |
| Molecular / vdW | $U(r) = 4\epsilon\left[(\frac{\sigma}{r})^{12} - (\frac{\sigma}{r})^6\right]$ | Isolated pair $r_{\min} = 2^{1/6}\sigma$; FCC crystal $R_0 = 1.09\sigma$ | Double-counting pairs (missing $1/2$ factor) |

> **Next Question (Leads to Part 04):** Atoms in a crystal are not frozen at their equilibrium positions $r_0$—how do their collective thermal vibrations propagate as waves (phonons), and how do they govern the specific heat and thermal conductivity of solids?

---

## Part 04: Lattice Vibrations & Thermal Properties of Solids
**Syllabus Keywords Covered:** 1D monatomic linear chain (equations of motion in harmonic approximation, dispersion relation $\omega(k) = 2\sqrt{\frac{C}{M}}\lvert\sin(\frac{ka}{2})\rvert$, first Brillouin zone $-\frac{\pi}{a} \le k \le \frac{\pi}{a}$, phase vs. group velocity with $v_g = 0$ at zone boundaries, long-wavelength acoustic limit $\omega = v_s k$); 1D diatomic linear chain (masses $M_1, M_2$ giving acoustic and optical branches, frequency gap at zone boundary $k = \pm\frac{\pi}{a}$, number of acoustic $3$ vs. optical $3p-3$ branches in 3D for $p$-atom basis); Phonons and specific heat (quantization of lattice vibrations / phonons with Bose–Einstein statistics $\mu=0$, phonon density of states, Dulong–Petit law $C_V = 3Nk_B$, Einstein model with $\omega_E$, Debye model with cutoff $\omega_D$, $\Theta_D = \frac{\hbar\omega_D}{k_B}$, Debye $T^3$ law in 3D and $T^d$ scaling in $d$ dimensions); Anharmonic effects (thermal expansion from asymmetry of potential, lattice thermal conductivity $\kappa = \frac{1}{3}C_V v l$, normal $N$ vs. Umklapp $U$ phonon–phonon scattering).

> **Opening Question (From Previous Part):** Atoms in a crystal are not frozen at their equilibrium positions $r_0$—how do their collective thermal vibrations propagate as waves (phonons), and how do they govern the specific heat and thermal conductivity of solids?

---

### 04.1 1D Monatomic Linear Chain

**Guiding Question:** When identical atoms of mass $M$ are connected by springs of stiffness $C$ at spacing $a$, why does their wave frequency flatten out at $k = \pm\pi/a$ instead of growing linearly forever?

**Plain-Language Idea:**
In a continuous elastic string, waves of any arbitrarily short wavelength can travel at the same speed. In a discrete crystal lattice, however, you cannot have a wave shorter than twice the atomic spacing $2a$—atoms simply cannot wiggle *between* empty space. Because of this discrete spacing, the frequency $\omega(k)$ bends over into a sine curve and reaches zero slope (standing wave, zero group velocity) at the Brillouin zone boundaries $k = \pm\pi/a$.

**Core Math, Conditions & Limits:**
- **Equation of Motion (Harmonic, Nearest-Neighbor Approximation):** Let $u_s$ be the displacement of the $s$-th atom of mass $M$ connected by force constant $C$:

  $$
  M\frac{d^2 u_s}{dt^2} = C\left(u_{s+1} + u_{s-1} - 2u_s\right)
  $$

- **Dispersion Relation:** Substituting traveling wave $u_s(t) = u_0 e^{i(s k a - \omega t)}$ gives $-M\omega^2 = C(e^{ika} + e^{-ika} - 2) = -2C(1 - \cos ka) = -4C\sin^2\left(\frac{ka}{2}\right)$:

  $$
  \omega(k) = 2\sqrt{\frac{C}{M}}\left|\sin\left(\frac{ka}{2}\right)\right|, \qquad \omega_{\max} = 2\sqrt{\frac{C}{M}}
  $$

- **First Brillouin Zone & Counting Modes:** Independent physical wavevectors lie strictly in $-\frac{\pi}{a} \le k \le \frac{\pi}{a}$ (any $k' = k + \frac{2\pi m}{a}$ gives identical atomic displacements). For $N$ atoms with periodic boundary conditions, there are **$N$ distinct $k$ values** in the first Brillouin zone.
- **Phase Velocity vs. Group Velocity:**

  $$
  v_p = \frac{\omega}{k}, \qquad v_g = \frac{d\omega}{dk} = a\sqrt{\frac{C}{M}}\cos\left(\frac{ka}{2}\right)\,\text{sgn}(k)
  $$

  - **Long-wavelength acoustic limit ($ka \ll 1$):** $\sin\left(\frac{ka}{2}\right) \approx \frac{ka}{2} \implies \omega \approx \left(a\sqrt{\frac{C}{M}}\right)k = v_s k$, so $v_p = v_g = v_s = a\sqrt{\frac{C}{M}}$ (non-dispersive sound waves).
  - **Zone boundary ($k = \pm\frac{\pi}{a}$):** $v_g = 0$ (standing wave caused by Bragg reflection of lattice waves at $\lambda = 2a$).
- **Validity & Limits:** Assumes small oscillations (harmonic potential) and nearest-neighbor forces only.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

ka_pi = np.linspace(-1.0, 1.0, 500)
omega = np.abs(np.sin(0.5 * np.pi * ka_pi))  # omega / omega_max
omega_lin = 0.5 * np.pi * np.abs(ka_pi)

fig, ax = plt.subplots(figsize=(6.3, 4.0))
ax.plot(ka_pi, omega, color='black', linestyle='-', lw=1.9, label=r'$\omega(k)/\omega_{\max} = |\sin(ka/2)|$')
ax.plot(ka_pi, omega_lin, color='#666666', linestyle='--', lw=1.3, label=r'Acoustic limit $\omega = v_s |k|$')

ax.axvline(-1.0, color='#888888', linestyle=':', lw=1.1)
ax.axvline(1.0, color='#888888', linestyle=':', lw=1.1)
ax.plot([-1.0, 1.0], [1.0, 1.0], 'ko', ms=5)
ax.annotate(r'Zone edge: $v_g = \frac{d\omega}{dk} = 0$', xy=(1.0, 1.0), xytext=(0.28, 1.08),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Slope $= v_s$', xy=(0.25, 0.5 * np.pi * 0.25), xytext=(0.46, 0.34),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='#555555', lw=0.8))

ax.set_xlim(-1.12, 1.12)
ax.set_ylim(0.0, 1.25)
ax.set_xlabel(r'Wavevector $k a / \pi$ (1st Brillouin Zone)')
ax.set_ylabel(r'Normalized Frequency $\omega / \omega_{\max}$')
ax.set_title(r'1D Monatomic Linear Chain Dispersion ($\omega_{\max} = 2\sqrt{C/M}$)')
ax.legend(loc='lower center', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Group Velocity at Zone Edge Trap:** At $k = \pm\pi/a$, $v_g = 0$ (standing wave), whereas $v_p = \frac{2a}{\pi}\sqrt{\frac{C}{M}} \neq 0$.
- **Zone Periodicity Trap:** Adding $G = \frac{2\pi}{a}$ to $k$ does not create a new physical vibration—all unique modes live inside $[-\pi/a, \pi/a]$.

#### Solved GATE PYQs

**PYQ 2012 — Q.50 (MCQ)**

> **Question:** **Common data for Q.50 and Q.51**
> The dispersion relation for a one dimensional monatomic crystal with lattice spacing $a$, which interacts via nearest neighbour harmonic potential is given by
>
> $$
> \omega = A\left|\sin\frac{Ka}{2}\right|,
> $$
>
> where $A$ is a constant of a appropriate unit.
>
> The group velocity at the boundary of the first Brillouin zone is

- **(a)** $0$
- **(b)** $1$
- **(c)** $\frac{Aa}{2}$
- **(d)** $\frac{Aa}{2\sqrt{2}}$

* **Formulae & Principles Used:**
  - Group velocity: $v_g = \frac{d\omega}{dK}$.
  - First Brillouin zone (BZ) boundary of a 1D monatomic chain: $K = \pm \frac{\pi}{a}$.
* **Detailed Step-by-Step Solution:**
  1. Differentiate $\omega(K) = A\sin\left(\frac{Ka}{2}\right)$ for $0 < K \le \frac{\pi}{a}$:

     $$
     v_g = \frac{d\omega}{dK} = \frac{Aa}{2}\cos\left(\frac{Ka}{2}\right)
     $$

  2. Evaluate at the BZ boundary $K = \frac{\pi}{a}$:

     $$
     v_g\left(\frac{\pi}{a}\right) = \frac{Aa}{2}\cos\left(\frac{\pi}{2}\right) = 0
     $$

* **Final Answer:** **(a) $0$**
* **Exam Shortcut / Trap Check:** At the Brillouin zone boundary $K = \pm\pi/a$, Bragg reflection creates a **standing wave**, so $v_g = 0$ always.

---

**PYQ 2012 — Q.51 (MCQ)**

> **Question:** **Common data for Q.50 and Q.51**
> The dispersion relation for a one dimensional monatomic crystal with lattice spacing $a$, which interacts via nearest neighbour harmonic potential is given by
>
> $$
> \omega = A\left|\sin\frac{Ka}{2}\right|,
> $$
>
> where $A$ is a constant of a appropriate unit.
>
> The force constant between the nearest neighbour of the lattice is ($M$ is the mass of the atom)

- **(a)** $\frac{MA^2}{4}$
- **(b)** $\frac{MA^2}{2}$
- **(c)** $MA^2$
- **(d)** $2MA^2$

* **Formulae & Principles Used:**
  - 1D monatomic harmonic chain dispersion: $\omega(K) = 2\sqrt{\frac{C}{M}}\left|\sin\frac{Ka}{2}\right|$, where $C$ is the nearest-neighbor force constant.
* **Detailed Step-by-Step Solution:**
  1. Equate the amplitude $A$ to $2\sqrt{\frac{C}{M}}$:

     $$
     A = 2\sqrt{\frac{C}{M}} \implies A^2 = \frac{4C}{M} \implies C = \frac{MA^2}{4}
     $$

* **Final Answer:** **(a) $\frac{MA^2}{4}$**
* **Exam Shortcut / Trap Check:** Remember the cutoff frequency at $K = \pi/a$ is $\omega_{\max} = \sqrt{4C/M} = 2\sqrt{C/M}$, not $\sqrt{2C/M}$.

---

**PYQ 2015 — Q.5 (NAT)**

> **Question:** The dispersion relation for phonons in a one dimensional monatomic Bravais lattice with lattice spacing $a$ and consisting of ions of masses $M$ is given by, $\omega = \sqrt{\frac{2C}{M}[1 - \cos(ka)]}$, where $\omega$ is the frequency of oscillation, $k$ is the wavevector and $C$ is the spring constant. For the long wavelength modes ($\lambda \gg a$), the ratio of the phase velocity to the group velocity is_______

* **Formulae & Principles Used:**
  - Phase velocity $v_p = \frac{\omega}{k}$ and group velocity $v_g = \frac{d\omega}{dk}$.
  - Long-wavelength limit ($\lambda \gg a \implies ka \ll 1$): $1 - \cos(ka) \approx \frac{(ka)^2}{2}$.
* **Detailed Step-by-Step Solution:**
  1. For $ka \ll 1$, the dispersion becomes linear (non-dispersive sound waves):

     $$
     \omega \approx \sqrt{\frac{2C}{M}\cdot\frac{k^2 a^2}{2}} = a\sqrt{\frac{C}{M}}\,k \equiv v_s k
     $$

  2. Therefore, $v_p = \frac{\omega}{k} = v_s$ and $v_g = \frac{d\omega}{dk} = v_s$, giving:

     $$
     \frac{v_p}{v_g} = 1
     $$

* **Final Answer:** **1**
* **Exam Shortcut / Trap Check:** In the long-wavelength acoustic limit ($\omega \propto k$), the crystal acts as an elastic continuum with zero dispersion, so $v_p = v_g$.

**Logical Bridge:** What changes when each primitive unit cell contains *two* different atoms ($M_1 \neq M_2$) instead of one?

---

### 04.2 1D Diatomic Linear Chain

**Guiding Question:** Why does adding a second atom to the basis split the vibration spectrum into an acoustic branch and an optical branch separated by a forbidden frequency gap?

**Plain-Language Idea:**
When two different masses $M_1$ and $M_2$ alternate along a chain (unit cell length $a$, nearest-neighbor spacing $a/2$), they can vibrate in two distinct ways. In the **acoustic branch**, neighboring atoms move *together* (in phase) like ordinary sound waves. In the **optical branch**, the two atoms inside each cell vibrate *against each other* (out of phase), creating an oscillating dipole in ionic crystals that couples strongly to infrared light—leaving a forbidden frequency gap between the two branches at the zone boundary.

**Core Math, Conditions & Limits:**
- **Coupled Equations & Dispersion Relation:** For masses $M_1 > M_2$ in a primitive cell of length $a$ (nearest-neighbor spacing $a/2$, spring constant $C$):

  $$
  \omega_\pm^2(k) = C\left(\frac{1}{M_1} + \frac{1}{M_2}\right) \pm C\sqrt{\left(\frac{1}{M_1} + \frac{1}{M_2}\right)^2 - \frac{4\sin^2(ka/2)}{M_1 M_2}}
  $$

  *(Note: If the nearest-neighbor distance is $a$ so the repeat unit is $2a$, replace $ka/2$ by $ka$ and the zone boundary is $\pm\frac{\pi}{2a}$.)*
- **Key Limiting Frequencies ($M_1 > M_2$, repeat cell $a$):**
  - **At $k = 0$ (Zone Center):**
    - **Acoustic ($\omega_-$):** $\omega_- \to 0$ ($\omega_- \approx v_s k$, in-phase motion $u_1/u_2 = +1$).
    - **Optical ($\omega_+$):** $\omega_+(0) = \sqrt{2C\left(\frac{1}{M_1} + \frac{1}{M_2}\right)}$ (out-of-phase motion $M_1 u_1 + M_2 u_2 = 0$, center of mass fixed).
  - **At $k = \pm\frac{\pi}{a}$ (Zone Boundary):**
    - **Top of Acoustic:** $\omega_-(\pi/a) = \sqrt{\frac{2C}{M_1}}$ (heavier mass $M_1$ oscillates, lighter mass $M_2$ is at rest!).
    - **Bottom of Optical:** $\omega_+(\pi/a) = \sqrt{\frac{2C}{M_2}}$ (lighter mass $M_2$ oscillates, heavier mass $M_1$ is at rest!).
    - **Forbidden Frequency Gap:** Between $\sqrt{2C/M_1}$ and $\sqrt{2C/M_2}$; no real $k$ modes exist inside this gap.
- **3D Generalization ($p$-Atom Basis, $N$ Primitive Cells):**
  Total degrees of freedom $= 3pN$. Each wavevector $\mathbf{k}$ ($N$ values in 1st BZ) has **$3p$ branches**:
  - **$3$ acoustic branches** ($1$ LA longitudinal + $2$ TA transverse; $\omega \to 0$ as $k \to 0$).
  - **$3p - 3$ optical branches** ($p - 1$ LO + $2p - 2$ TO).
- **Validity & Limits:** If $M_1 = M_2$ (and equal springs), the gap at $k = \pm\pi/a$ closes ($\sqrt{2C/M_1} = \sqrt{2C/M_2}$) and the optical branch unfolds into the second half of the monatomic Brillouin zone!

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

ka_pi = np.linspace(0.0, 1.0, 400)
M1, M2, C = 2.5, 1.0, 1.0  # M1 > M2
inv_sum = 1.0 / M1 + 1.0 / M2
rad = np.sqrt(inv_sum**2 - 4.0 * np.sin(0.5 * np.pi * ka_pi)**2 / (M1 * M2))

w_opt = np.sqrt(C * (inv_sum + rad))
w_ac = np.sqrt(C * (inv_sum - rad))
w_ac_max = np.sqrt(2.0 * C / M1)
w_op_min = np.sqrt(2.0 * C / M2)

fig, ax = plt.subplots(figsize=(6.4, 4.1))
ax.plot(ka_pi, w_opt, color='black', linestyle='-', lw=1.9, label=r'Optical branch ($\omega_+$)')
ax.plot(ka_pi, w_ac, color='#444444', linestyle='--', lw=1.9, label=r'Acoustic branch ($\omega_-$)')
ax.axhspan(w_ac_max, w_op_min, color='#dddddd', alpha=0.75, label=r'Forbidden frequency gap')

ax.text(0.5, 0.5 * (w_ac_max + w_op_min), r'Band Gap', ha='center', va='center', fontsize=9, fontweight='bold')
ax.annotate(r'$\sqrt{2C/M_2}$', xy=(1.0, w_op_min), xytext=(0.72, w_op_min + 0.14),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'$\sqrt{2C/M_1}$', xy=(1.0, w_ac_max), xytext=(0.72, w_ac_max - 0.22),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='#444444', lw=0.8))

ax.set_xlim(0.0, 1.05)
ax.set_ylim(0.0, 2.38)
ax.set_xlabel(r'Wavevector $k a / \pi$')
ax.set_ylabel(r'Angular Frequency $\omega$ (units of $\sqrt{C}$)')
ax.set_title(r'1D Diatomic Chain Dispersion ($M_1 > M_2$)')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Which Mass Moves at Zone Boundary Trap:** At $k = \pi/a$, the **lower** acoustic frequency $\sqrt{2C/M_1}$ involves the **heavier** mass $M_1$, while the **upper** optical frequency $\sqrt{2C/M_2}$ involves the **lighter** mass $M_2$.
- **Branch Count Trap:** Diamond and $\text{NaCl}$ have $p = 2$ atoms per *primitive* cell $\implies 3(2) = 6$ branches ($3$ acoustic + $3$ optical), **not** $3 \times 8$ or $3 \times 4$!

#### Solved GATE PYQs

**PYQ 2016 — Q.15 (MCQ)**

> **Question:** A one-dimensional linear chain of atoms contains two types of atoms of masses $m_1$ and $m_2$ (where $m_2 > m_1$), arranged alternately. The distance between successive atoms is the same. Assume that the harmonic approximation is valid. At the first Brillouin zone boundary, which of the following statements is correct?

- **(a)** The atoms of mass $m_2$ are at rest in the optical mode, while they vibrate in the acoustical mode.
- **(b)** The atoms of mass $m_1$ are at rest in the optical mode, while they vibrate in the acoustical mode.
- **(c)** Both types of atoms vibrate with equal amplitudes in the optical as well as in the acoustical modes.
- **(d)** Both types of atoms vibrate, but with unequal, non-zero amplitudes in the optical as well as in the acoustical modes.

* **Formulae & Principles Used:**
  - At the 1st BZ boundary ($k = \frac{\pi}{2a'}$ where $a'$ is interatomic spacing) of a diatomic chain with $m_2 > m_1$:
    - **Optical branch** (higher frequency): $\omega_+^2 = \frac{2C}{m_1}$, amplitude ratio $u_2 / u_1 = 0$ (heavier atoms $m_2$ are stationary).
    - **Acoustic branch** (lower frequency): $\omega_-^2 = \frac{2C}{m_2}$, amplitude ratio $u_1 / u_2 = 0$ (lighter atoms $m_1$ are stationary).
* **Detailed Step-by-Step Solution:**
  1. From the equations of motion at $k a_{\text{cell}} = \pi$:

     $$
     (2C - m_1\omega^2)u_1 = 0, \qquad (2C - m_2\omega^2)u_2 = 0
     $$

  2. Since $m_1 < m_2$, the higher-frequency **optical** root $\omega_+ = \sqrt{2C/m_1}$ satisfies $2C - m_2\omega_+^2 \neq 0 \implies u_2 = 0$ (heavy mass $m_2$ is at rest while $m_1$ oscillates).
  3. The lower-frequency **acoustic** root $\omega_- = \sqrt{2C/m_2}$ satisfies $2C - m_1\omega_-^2 \neq 0 \implies u_1 = 0$ (light mass $m_1$ is at rest while $m_2$ oscillates).
* **Final Answer:** **(a) The atoms of mass $m_2$ are at rest in the optical mode, while they vibrate in the acoustical mode.**
* **Exam Shortcut / Trap Check:** Lighter mass = higher frequency ($\omega \propto 1/\sqrt{m}$), so at the zone boundary the **lighter** atom oscillates in the **optical** mode while the **heavier** atom is stationary.

---

**PYQ 2020 — Q.37 (MCQ)**

> **Question:** Consider a two dimensional crystal with 3 atoms in the basis. The number of allowed optical branches ($n$) and acoustic branches ($m$) due to the lattice vibrations are

- **(a)** $(n, m) = (3, 3)$
- **(b)** $(n, m) = (2, 4)$
- **(c)** $(n, m) = (4, 2)$
- **(d)** $(n, m) = (1, 5)$

* **Formulae & Principles Used:**
  - In $d$ spatial dimensions with $p$ atoms per primitive basis, total phonon branches $= d \cdot p$:
    - **Acoustic branches:** $m = d$.
    - **Optical branches:** $n = d(p - 1)$.
* **Detailed Step-by-Step Solution:**
  1. Here $d = 2$ (2D crystal) and $p = 3$ (3 atoms in the basis).
  2. Number of acoustic branches: $m = d = 2$.
  3. Number of optical branches: $n = d(p - 1) = 2(3 - 1) = 4$ (check: $n + m = 6 = 2 \times 3$).
* **Final Answer:** **(c) $(n, m) = (4, 2)$**
* **Exam Shortcut / Trap Check:** Watch the order requested in the tuple: $(n, m) = (\text{optical}, \text{acoustic}) = (4, 2)$, not $(2, 4)$!

**Logical Bridge:** Now that we know the classical normal modes $\omega(\mathbf{k})$, what happens when we quantize each vibrational mode into **phonons** and compute the crystal's heat capacity $C_V(T)$?

---

### 04.3 Phonons & Specific Heat (Dulong–Petit, Einstein & Debye Models)

**Guiding Question:** Why does the specific heat of solids drop from $3Nk_B$ to zero as $T \to 0$, and why does the Debye $T^3$ law succeed at low temperatures where the Einstein model fails?

**Plain-Language Idea:**
Each normal mode of frequency $\omega$ behaves like a quantum harmonic oscillator whose energy steps are $\hbar\omega$. These vibrational quanta are called **phonons**—bosons whose number is not conserved, so their chemical potential is $\mu = 0$. At high $T$, every mode gets $k_B T$ (Dulong–Petit law). At low $T$, high-frequency modes freeze out: Einstein's single-frequency model drops too fast exponentially, whereas Debye's model includes low-frequency acoustic sound waves, reproducing the exact $T^3$ power law in 3D.

**Core Math, Conditions & Limits:**
- **Phonon Quantization & Mean Occupation:** Energy of mode $(\mathbf{k}, s)$ is $E_n = \left(n + \frac{1}{2}\right)\hbar\omega_{\mathbf{k}, s}$. Because phonons are created/destroyed freely, $\mu = 0$, giving the **Planck (Bose–Einstein) distribution**:

  $$
  \langle n(\omega) \rangle = \frac{1}{e^{\hbar\omega/(k_B T)} - 1}
  $$

- **Classical Dulong–Petit Law ($k_B T \gg \hbar\omega_{\max}$):** Each of the $3N$ vibrational modes has mean energy $k_B T$, so $U = 3Nk_B T$ and:

  $$
  C_V = \left(\frac{\partial U}{\partial T}\right)_V = 3 N k_B = 3 R \approx 24.94\text{ J mol}^{-1}\text{K}^{-1}
  $$

- **Einstein Model (All $3N$ Modes at Single Frequency $\omega_E$):** With Einstein temperature $\Theta_E = \frac{\hbar\omega_E}{k_B}$:

  $$
  U = 3N\frac{\hbar\omega_E}{e^{\Theta_E/T} - 1} \implies C_V = 3N k_B \left(\frac{\Theta_E}{T}\right)^2 \frac{e^{\Theta_E/T}}{\left(e^{\Theta_E/T} - 1\right)^2}
  $$

  - **Low-$T$ ($T \ll \Theta_E$):** $C_V \approx 3Nk_B \left(\frac{\Theta_E}{T}\right)^2 e^{-\Theta_E/T}$ (exponentially too small because it ignores low-$\omega$ acoustic phonons).
- **Debye Model (Linear Acoustic Dispersion $\omega = v_s k$ up to Cutoff $\omega_D$):**
  In 3D (volume $V$, 3 polarizations with effective speed $v_s$ where $\frac{3}{v_s^3} = \frac{1}{v_L^3} + \frac{2}{v_T^3}$), mode counting in $k$-space gives the **phonon density of states**:

  $$
  g(\omega) = \frac{3V}{2\pi^2 v_s^3}\omega^2 \quad (0 \le \omega \le \omega_D)
  $$

  Fixing total modes $\int_0^{\omega_D} g(\omega)\,d\omega = 3N$ defines the **Debye cutoff frequency** $\omega_D$ and **Debye temperature** $\Theta_D$:

  $$
  \omega_D = v_s \left(6\pi^2 \frac{N}{V}\right)^{1/3}, \qquad \Theta_D = \frac{\hbar\omega_D}{k_B}
  $$

  Total thermal energy $U(T) = 9N k_B T \left(\frac{T}{\Theta_D}\right)^3 \int_0^{\Theta_D/T} \frac{x^3}{e^x - 1}\,dx$.
  - **High-$T$ ($T \gg \Theta_D$):** Recovers Dulong–Petit $C_V \to 3Nk_B$.
  - **Low-$T$ ($T \ll \Theta_D$, Debye $T^3$ Law):** Extending upper limit to $\infty$ (using $\int_0^\infty \frac{x^3}{e^x-1}dx = \frac{\pi^4}{15}$) gives:

    $$
    U(T) = \frac{3\pi^4}{5} N k_B \frac{T^4}{\Theta_D^3} \implies C_V = \frac{12\pi^4}{5} N k_B \left(\frac{T}{\Theta_D}\right)^3 \propto T^3
    $$

- **$d$-Dimensional Debye Scaling:** `[Not covered in uploaded sources]` For acoustic phonons ($\omega \propto k$) in $d$ spatial dimensions, $g(\omega) \propto \omega^{d-1}$, so at low $T \ll \Theta_D$:

  $$
  U(T) \propto T^{d+1} \implies C_V \propto T^d \qquad (1\text{D}: \propto T^1,\;\; 2\text{D}: \propto T^2,\;\; 3\text{D}: \propto T^3)
  $$

- **Validity & Limits:** Pure Debye $T^3$ behavior holds experimentally only at very low temperatures ($T \lesssim \Theta_D / 50$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

t_ratio = np.linspace(0.02, 1.5, 180)
cv_debye = np.zeros_like(t_ratio)
for i, t in enumerate(t_ratio):
    val, _ = quad(lambda x: (x**4 * np.exp(x)) / (np.expm1(x)**2), 0.0, 1.0 / t)
    cv_debye[i] = 3.0 * (t**3) * val

# Einstein with Theta_E = 0.75 * Theta_D for standard comparison
te = 0.75
u = te / t_ratio
cv_einstein = (u**2) * np.exp(u) / (np.expm1(u)**2)

fig, ax = plt.subplots(figsize=(6.3, 4.0))
ax.axhline(1.0, color='#777777', linestyle=':', lw=1.4, label=r'Dulong–Petit ($C_V = 3Nk_B$)')
ax.plot(t_ratio, cv_debye, color='black', linestyle='-', lw=1.9, label=r'Debye model ($\propto T^3$ as $T \to 0$)')
ax.plot(t_ratio, cv_einstein, color='#444444', linestyle='--', lw=1.6, label=r'Einstein model ($\propto e^{-\Theta_E/T}$)')

ax.annotate(r'Debye $T^3$ regime', xy=(0.14, cv_debye[14]), xytext=(0.28, 0.14),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(0.0, 1.5)
ax.set_ylim(0.0, 1.15)
ax.set_xlabel(r'Reduced Temperature $T / \Theta_D$')
ax.set_ylabel(r'Normalized Specific Heat $C_V / (3 N k_B)$')
ax.set_title(r'Lattice Specific Heat: Dulong–Petit, Debye & Einstein Models')
ax.legend(loc='lower right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **$T^d$ Dimension Scaling Trap:** For phonons ($\omega \propto k$) in $d$ dimensions, $C_V \propto T^d$; for **ferromagnetic magnons** ($\omega \propto k^2$) in 3D, $C_V \propto T^{3/2}$!
- **Chemical Potential Trap:** Always set $\mu = 0$ for phonons (and photons) in Bose–Einstein statistics because particle number is not conserved.

#### Solved GATE PYQs

**PYQ 2013 — Q.22 (MCQ)**

> **Question:** Group I contains elementary excitations in solids. Group II gives the associated fields with these excitations. MATCH the excitations with their associated field and select your answer as per codes given below.
>
> | Group-I | Group-II |
> | :--- | :--- |
> | (P) phonon | (i) photon + lattice vibration |
> | (Q) plasmon | (ii) electron + elastic deformation |
> | (R) polaron | (iii) collective electron oscillations |
> | (S) polariton | (iv) elastic wave |
>
> Codes:

- **(a)** (P-iv), (Q-iii), (R-i), (S-ii)
- **(b)** (P-iv), (Q-iii), (R-ii), (S-i)
- **(c)** (P-i), (Q-iii), (R-ii), (S-iv)
- **(d)** (P-iii), (Q-iv), (R-ii), (S-i)

* **Formulae & Principles Used:**
  - Standard solid-state quasiparticles: **phonon** = quantized elastic lattice wave; **plasmon** = collective electron-gas oscillation; **polaron** = conduction electron + induced lattice elastic polarization; **polariton** = photon coupled to a transverse optical phonon/exciton.
* **Detailed Step-by-Step Solution:**
  1. Match each excitation directly:
     - (P) phonon $\leftrightarrow$ (iv) elastic wave
     - (Q) plasmon $\leftrightarrow$ (iii) collective electron oscillations
     - (R) polaron $\leftrightarrow$ (ii) electron + elastic deformation
     - (S) polariton $\leftrightarrow$ (i) photon + lattice vibration
* **Final Answer:** **(b) (P-iv), (Q-iii), (R-ii), (S-i)**
* **Exam Shortcut / Trap Check:** Keep **polaron** (electron dragging a lattice distortion) distinct from **polariton** (photon coupled to a polar lattice vibration).

---

**PYQ 2019 — Q.22 (MCQ)**

> **Question:** In order to estimate the specific heat of phonons, the appropriate method to apply would be

- **(a)** Einstein model for acoustic phonons and Debye model for optical phonons.
- **(b)** Einstein model for optical phonons and Debye model for acoustic phonons.
- **(c)** Einstein model for both optical and acoustic phonons.
- **(d)** Debye model for both optical and acoustic phonons.

* **Formulae & Principles Used:**
  - **Debye model** assumes linear dispersion $\omega = v_s k$ (exact for **acoustic** phonons at low $T$).
  - **Einstein model** assumes a nearly flat, constant frequency $\omega \approx \omega_0$ (accurate for **optical** phonons).
* **Detailed Step-by-Step Solution:**
  1. Acoustic branches start at $\omega(0) = 0$ with linear slope $\omega = v_s k$, which the Debye model captures accurately (yielding $C_V \propto T^3$).
  2. Optical branches vary weakly with $k$ around a finite frequency $\omega_0$, which is well approximated by a single Einstein oscillator frequency $\omega_E = \omega_0$.
* **Final Answer:** **(b) Einstein model for optical phonons and Debye model for acoustic phonons.**
* **Exam Shortcut / Trap Check:** Linear $\omega \propto k \to$ **Debye** (acoustic); flat $\omega \approx \omega_0 \to$ **Einstein** (optical).

---

**PYQ 2022 — Q.43 (MCQ)**

> **Question:** In a two-dimensional square lattice, frequency $\omega$ of phonons in the long wavelength limit changes linearly with the wave vector $k$. Then the density of states of phonons is proportional to

- **(a)** $\omega$
- **(b)** $\omega^2$
- **(c)** $\sqrt{\omega}$
- **(d)** $\frac{1}{\sqrt{\omega}}$

* **Formulae & Principles Used:**
  - Phonon density of states in $d$ dimensions with $\omega = v_s k$: $g(\omega) \propto \frac{k^{d-1}}{|d\omega/dk|} \propto \omega^{d-1}$.
* **Detailed Step-by-Step Solution:**
  1. In $d = 2$ dimensions, the number of $k$-states in a ring of radius $k$ and width $dk$ is $dN \propto 2\pi k\,dk$.
  2. Using $\omega = v_s k$ ($k = \omega/v_s$, $dk = d\omega/v_s$):

     $$
     g(\omega) = \frac{dN}{d\omega} \propto k \frac{dk}{d\omega} \propto \frac{\omega}{v_s^2} \propto \omega^1
     $$

* **Final Answer:** **(a) $\omega$**
* **Exam Shortcut / Trap Check:** For $\omega \propto k$, $g(\omega) \propto \omega^{d-1}$: constant in 1D, $\propto \omega$ in 2D, and $\propto \omega^2$ in 3D.

---

**PYQ 2023 — Q.47 (MCQ)**

> **Question:** For a covalently bonded solid consisting of ions of mass $m$, the binding potential can be assumed to be given by
>
> $$
> U(r) = -\varepsilon\left(\frac{r}{r_0}\right)e^{-r/r_0},
> $$
>
> where $\varepsilon$ and $r_0$ positive constants. What is the Einstein frequency of the solid in Hz ?

- **(a)** $\frac{1}{2\pi}\sqrt{\frac{\varepsilon}{mr_0^2e}}$
- **(b)** $\frac{1}{2\pi}\sqrt{\frac{\varepsilon}{mer_0^2}}$
- **(c)** $\frac{1}{2\pi}\sqrt{\frac{\varepsilon}{2mer_0^2}}$
- **(d)** $\frac{1}{2\pi}\sqrt{\frac{\varepsilon}{2mr_0^2e}}$

* **Related Sub-Topics:** Sub-Topic 03.1 (Covalent bonding potential).
* **Formulae & Principles Used:**
  - Equilibrium at $U'(r_{\text{eq}}) = 0$, effective spring constant $k_{\text{eff}} = U''(r_{\text{eq}})$, and Einstein frequency $f_E = \frac{1}{2\pi}\sqrt{\frac{k_{\text{eff}}}{m}}$.
* **Detailed Step-by-Step Solution:**
  1. Differentiate $U(r)$ once:

     $$
     U'(r) = -\frac{\varepsilon}{r_0}\left(1 - \frac{r}{r_0}\right)e^{-r/r_0} = 0 \implies r_{\text{eq}} = r_0
     $$

  2. Differentiate a second time and evaluate at $r = r_0$:

     $$
     U''(r) = -\frac{\varepsilon}{r_0}\left[-\frac{1}{r_0} - \frac{1}{r_0}\left(1 - \frac{r}{r_0}\right)\right]e^{-r/r_0} = \frac{\varepsilon}{r_0^2}\left(2 - \frac{r}{r_0}\right)e^{-r/r_0}
     $$

     $$
     k_{\text{eff}} = U''(r_0) = \frac{\varepsilon}{e\,r_0^2}
     $$

  3. Compute the Einstein frequency in Hz:

     $$
     f_E = \frac{1}{2\pi}\sqrt{\frac{k_{\text{eff}}}{m}} = \frac{1}{2\pi}\sqrt{\frac{\varepsilon}{m e r_0^2}}
     $$

* **Final Answer:** **(b) $\frac{1}{2\pi}\sqrt{\frac{\varepsilon}{mer_0^2}}$**
* **Exam Shortcut / Trap Check:** Notice options (a) and (b) are algebraically identical ($m r_0^2 e = m e r_0^2$), with (b) as the official GATE 2023 key; never divide $k_{\text{eff}}$ by $2$!

---

**PYQ 2025 — Q.34 (NAT)**

> **Question:** Consider a monatomic chain of length $30\text{ cm}$. The phonon density of states is $1.2 \times 10^{-4}\text{ s}$. Assuming the Debye model, the velocity of sound in $\text{m/s}$ (rounded off to one decimal place) is _____

* **Formulae & Principles Used:**
  - 1D Debye phonon density of states (angular frequency $\omega = v_s k$, $k \in [-\pi/a, \pi/a]$): $g(\omega) = \frac{L}{\pi v_s}$ (including both $+k$ and $-k$ modes: $2 \cdot \frac{L}{2\pi}\frac{dk}{d\omega} = \frac{L}{\pi v_s}$).
* **Detailed Step-by-Step Solution:**
  1. Convert length to meters: $L = 30\text{ cm} = 0.30\text{ m}$.
  2. Solve $g(\omega) = \frac{L}{\pi v_s}$ for $v_s$:

     $$
     v_s = \frac{L}{\pi\,g(\omega)} = \frac{0.30\text{ m}}{\pi \times 1.2 \times 10^{-4}\text{ s}} \approx 795.77\text{ m/s} \approx 795.8\text{ m/s}
     $$

* **Final Answer:** **795.8** $\text{m/s}$ (accepted range: $795.0$–$796.5$)
* **Exam Shortcut / Trap Check:** For 1D phonons, include both propagation directions ($\pm k$), giving $g(\omega) = \frac{L}{\pi v_s}$ (not $\frac{L}{2\pi v_s}$).

**Logical Bridge:** Purely harmonic springs give infinite thermal conductivity and zero thermal expansion—how do anharmonic crystal interactions produce finite thermal conductivity and expansion?

---

### 04.4 Anharmonic Effects: Thermal Expansion & Thermal Conductivity

**Guiding Question:** Why do solids expand when heated, and why do only Umklapp phonon collisions (and not Normal collisions) create thermal resistance?

**Plain-Language Idea:**
In a purely symmetric harmonic parabola $V(x) = \frac{1}{2}cx^2$, heating an atom makes it oscillate wider around the *same* average center, so a crystal would never expand, and phonons would pass right through each other without resistance. Real interatomic potentials are steeper on compression than stretching (**anharmonicity**), shifting the average spacing outward as $T$ rises. Cubic/quartic anharmonic terms also let phonons collide—and **Umklapp** collisions flip crystal momentum backward via a reciprocal lattice vector $\mathbf{G}$, limiting thermal conductivity.

**Core Math, Conditions & Limits:**
- **Thermal Expansion:** Expanding the potential around $r_0$ ($x = r - r_0$) as $U(x) = c x^2 - g x^3 - f x^4$ ($g > 0$ asymmetry) and averaging $x$ with Boltzmann factor $e^{-U(x)/(k_B T)}$ gives mean displacement:

  $$
  \langle x \rangle = \frac{3g}{4c^2} k_B T \implies \text{Linear expansion coefficient } \alpha_L = \frac{1}{r_0}\frac{d\langle x \rangle}{dT} \propto C_V
  $$

  (At low $T$, Grüneisen relation gives $\alpha_L \propto C_V \propto T^3$.)
- **Lattice Thermal Conductivity:** Treating phonons as a kinetic gas with specific heat per unit volume $C_V$, average sound speed $v$, and mean free path $l$:

  $$
  \kappa = \frac{1}{3} C_V v l
  $$

- **Normal ($N$) vs. Umklapp ($U$) Processes:** Three-phonon scattering conserves energy ($\omega_1 + \omega_2 = \omega_3$) and crystal momentum modulo $\mathbf{G}$:
  - **Normal ($N$) process:** $\mathbf{k}_1 + \mathbf{k}_2 = \mathbf{k}_3$ ($\mathbf{G} = \mathbf{0}$). Conserves total phonon momentum $\sum \hbar\mathbf{k}$, so $N$-processes **do not** resist heat flow ($\kappa \to \infty$ if only $N$-processes existed).
  - **Umklapp ($U$) process:** $\mathbf{k}_1 + \mathbf{k}_2 = \mathbf{k}_3 + \mathbf{G}$ ($\mathbf{G} \neq \mathbf{0}$). Brings a sum wavevector back into the 1st BZ, reversing the direction of energy flux and creating **finite thermal resistivity**.
- **Temperature Regimes of $\kappa(T)$:**
  - **High $T$ ($T > \Theta_D$):** $C_V \approx \text{const}$, phonon density $\propto T \implies l_U \propto 1/T \implies \kappa \propto T^{-1}$.
  - **Intermediate $T$ ($T < \Theta_D$):** Umklapp requires high-momentum phonons ($\sim \frac{1}{2}G$, energy $\sim \frac{1}{2}k_B\Theta_D$), so $l_U \propto e^{\Theta_D/(bT)}$ ($b \approx 2$), making $\kappa(T)$ rise sharply to a peak.
  - **Very Low $T$ ($T \ll \Theta_D$):** $U$-processes freeze out; $l$ is limited by **crystal boundaries / sample size $D$** ($l \approx D$, Casimir regime), so $\kappa \propto C_V D \propto T^3$.
- **Validity & Limits:** In pure **metals**, heat is carried predominantly by conduction electrons rather than phonons.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

T = np.logspace(-2.0, 0.5, 400)  # T / Theta_D
# Smooth phenomenological Matthiessen model: 1/kappa = 1/(A*T^3) + 1/(B*exp(0.5/T) + C/T)
tau_inv = (1.0 / (80.0 * T**3 + 1e-12)) + (1.0 / (0.04 * np.exp(0.45 / np.maximum(T, 0.03)) + 0.35 / T))
# Simpler clean physical model: kappa = C_v * l_eff with C_v ~ T^3/(1+T^3) and 1/l_eff = 1/L_b + a*T*exp(-Theta/(2T))
cv = (T**3) / (0.015 + T**3)
l_inv = 1.0 + 35.0 * T * np.exp(-0.45 / np.maximum(T, 0.02))
kappa = cv / l_inv
kappa /= np.max(kappa)

fig, ax = plt.subplots(figsize=(6.3, 4.0))
ax.loglog(T, kappa, color='black', linestyle='-', lw=1.9, label=r'Lattice conductivity $\kappa(T)$')

ax.annotate(r'Boundary scattering ($\kappa \propto T^3$)', xy=(0.03, kappa[np.argmin(np.abs(T - 0.03))]),
            xytext=(0.013, 0.25), fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Umklapp peak', xy=(T[np.argmax(kappa)], 1.0), xytext=(0.25, 1.15),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Umklapp decay ($\kappa \propto 1/T$)', xy=(1.3, kappa[np.argmin(np.abs(T - 1.3))]),
            xytext=(0.24, 0.055), fontsize=8.5, arrowprops=dict(arrowstyle='->', color='#444444', lw=0.8))

ax.set_xlim(0.01, 3.0)
ax.set_ylim(1e-3, 2.0)
ax.set_xlabel(r'Reduced Temperature $T / \Theta_D$ (log scale)')
ax.set_ylabel(r'Normalized $\kappa / \kappa_{\max}$ (log scale)')
ax.set_title(r'Dielectric Lattice Thermal Conductivity: Boundary vs. Umklapp')
ax.legend(loc='lower left', fontsize=8)
ax.grid(True, which='both', linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Normal vs. Umklapp Trap:** Only **Umklapp** ($\mathbf{G} \neq \mathbf{0}$) phonon–phonon scattering creates thermal resistance in a pure infinite crystal; Normal ($\mathbf{G} = \mathbf{0}$) processes conserve momentum.
- **Low-$T$ vs. High-$T$ $\kappa(T)$ Trap:** For insulators, $\kappa \propto T^3$ at very low $T$ (boundary-limited) and $\kappa \propto 1/T$ at high $T$ (Umklapp-limited), with a sharp peak in between.


#### Solved GATE PYQs

**PYQ 2012 — Q.23 (MCQ)**

> **Question:** Which one of the following CANNOT be explained by considering a harmonic approximation for the lattice vibrations in solids ?

- **(a)** Debye's $T^3$ law
- **(b)** Dulong Petit's law
- **(c)** Optical branches in lattices
- **(d)** Thermal expansion

* **Formulae & Principles Used:**
  - In a symmetric harmonic potential $V(x) = \frac{1}{2}Cx^2$, the thermal average displacement $\langle x \rangle = 0$ at all temperatures $T$.
* **Detailed Step-by-Step Solution:**
  1. Debye's $T^3$ law, Dulong–Petit's high-$T$ limit, and optical phonon branches all follow directly from harmonic normal modes.
  2. **Thermal expansion** requires an asymmetric **anharmonic** cubic term ($-g x^3$) in the interatomic potential so that $\langle x \rangle \propto T \neq 0$.
* **Final Answer:** **(d) Thermal expansion**
* **Exam Shortcut / Trap Check:** Any phenomenon involving **thermal expansion** or **phonon–phonon Umklapp thermal resistance** is strictly anharmonic.

---

**PYQ 2023 — Q.46 (MCQ)**

> **Question:** In the first Brillouin zone of a rectangular lattice (lattice constants $a = 6\text{ \AA}$ and $b = 4\text{ \AA}$), three incoming phonons with the same wave vector $\langle 1.2\text{ \AA}^{-1}, 0.6\text{ \AA}^{-1} \rangle$ interact to give one phonon. Which one of the following is the CORRECT wave vector of the resulting phonon?

- **(a)** $\langle 2.56\text{ \AA}^{-1}, 0.23\text{ \AA}^{-1} \rangle$
- **(b)** $\langle 3.60\text{ \AA}^{-1}, 1.80\text{ \AA}^{-1} \rangle$
- **(c)** $\langle 0.48\text{ \AA}^{-1}, 0.23\text{ \AA}^{-1} \rangle$
- **(d)** $\langle 3.60\text{ \AA}^{-1}, -0.80\text{ \AA}^{-1} \rangle$

* **Formulae & Principles Used:**
  - Crystal momentum conservation in Umklapp scattering: $\mathbf{k}_1 + \mathbf{k}_2 + \mathbf{k}_3 = \mathbf{k}' + \mathbf{G}$, where $\mathbf{G} = \left(n_x \frac{2\pi}{a},\; n_y \frac{2\pi}{b}\right)$ ($n_x, n_y \in \mathbb{Z}$) folds $\mathbf{k}'$ back into the 1st BZ: $|k_x'| \le \frac{\pi}{a}$, $|k_y'| \le \frac{\pi}{b}$.
* **Detailed Step-by-Step Solution:**
  1. Compute the 1st BZ boundaries: $\frac{\pi}{a} = \frac{\pi}{6} \approx 0.52\text{ \AA}^{-1}$ and $\frac{\pi}{b} = \frac{\pi}{4} \approx 0.79\text{ \AA}^{-1}$.
  2. Sum of the three incoming wave vectors: $3\mathbf{k} = \langle 3.60,\; 1.80 \rangle\text{ \AA}^{-1}$, which lies outside the 1st BZ.
  3. Subtract the reciprocal lattice vector $\mathbf{G} = \left(3 \cdot \frac{2\pi}{6},\; 1 \cdot \frac{2\pi}{4}\right) \approx \langle 3.14,\; 1.57 \rangle\text{ \AA}^{-1}$:

     $$
     \mathbf{k}' = 3\mathbf{k} - \mathbf{G} \approx \langle 0.46,\; 0.23 \rangle\text{ \AA}^{-1}
     $$

     Only option **(c)** $\langle 0.48\text{ \AA}^{-1}, 0.23\text{ \AA}^{-1} \rangle$ lies inside the 1st BZ ($|k_x'| \le 0.52$, $|k_y'| \le 0.79$).
* **Final Answer:** **(c) $\langle 0.48\text{ \AA}^{-1}, 0.23\text{ \AA}^{-1} \rangle$**
* **Exam Shortcut / Trap Check:** Check 1st BZ bounds first ($|k_x'| \le \pi/6 \approx 0.52$, $|k_y'| \le \pi/4 \approx 0.79$)—only one option even fits inside the 1st BZ!
---

## Part 04 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| 1D Monatomic Chain | $\omega(k) = 2\sqrt{\frac{C}{M}}\lvert\sin(\frac{ka}{2})\rvert$, $v_g = \frac{d\omega}{dk}$ | 1st BZ: $[-\frac{\pi}{a}, \frac{\pi}{a}]$; $v_g = 0$ at $\pm\frac{\pi}{a}$ | Confusing $v_g = 0$ with $v_p \neq 0$ at zone edge |
| 1D Diatomic Chain | $\omega_{\text{ac}}(\frac{\pi}{a}) = \sqrt{\frac{2C}{M_1}}$, $\omega_{\text{op}}(\frac{\pi}{a}) = \sqrt{\frac{2C}{M_2}}$ ($M_1>M_2$) | 3D $p$-atom basis: $3$ acoustic + $(3p-3)$ optical | Assigning lighter mass $M_2$ to lower acoustic edge |
| Phonons & Specific Heat | Dulong–Petit $3Nk_B$; Debye $C_V = \frac{12\pi^4}{5}Nk_B(\frac{T}{\Theta_D})^3$ | $\mu = 0$; $d$-dim Debye $C_V \propto T^d$ at $T \ll \Theta_D$ | Using Einstein exponential drop instead of $T^3$ |
| Anharmonicity & $\kappa$ | $\kappa = \frac{1}{3}C_V v l$; $\mathbf{k}_1 + \mathbf{k}_2 = \mathbf{k}_3 + \mathbf{G}$ | Low $T$: $\kappa \propto T^3$ (boundary); High $T$: $\kappa \propto 1/T$ ($U$) | Claiming Normal ($\mathbf{G}=\mathbf{0}$) collisions limit $\kappa$ |

> **Next Question (Leads to Part 05):** In metals, mobile conduction electrons move freely across the crystal—how do classical and quantum free-electron theories explain electrical conduction, heat capacity, and spin magnetism?

---

## Part 05: Free Electron Theory
**Syllabus Keywords Covered:** Classical Drude model (free electron gas, drift velocity, mean free path, relaxation time $\tau$, DC conductivity $\sigma = \frac{ne^2\tau}{m}$, Hall effect $R_H = -\frac{1}{ne}$, thermal conductivity, Wiedemann–Franz law $\frac{\kappa}{\sigma T} = L$, failures of classical theory in specific heat and paramagnetic susceptibility); Sommerfeld quantum free electron gas (particle in a box with periodic boundary conditions, Fermi–Dirac distribution $f(E)$, density of states $g(E)$ in 1D $\propto E^{-1/2}$, 2D constant, 3D $\propto E^{1/2}$, Fermi wavevector $k_F$, Fermi energy $E_F = \frac{\hbar^2}{2m}(3\pi^2 n)^{2/3}$ in 3D, Fermi velocity $v_F$, Fermi temperature $T_F$, average energy at $T=0$: $\langle E \rangle = \frac{3}{5}E_F$ in 3D); Thermal and magnetic properties of free electrons (low-$T$ Sommerfeld expansion, linear electronic heat capacity $C_{el} = \frac{\pi^2}{2}Nk_B\frac{T}{T_F} = \gamma T$, total metal heat capacity at low $T$: $C_V = \gamma T + \beta T^3$, Pauli spin paramagnetism).

> **Opening Question (From Previous Part):** In metals, mobile conduction electrons move freely across the crystal—how do classical and quantum free-electron theories explain electrical conduction, heat capacity, and spin magnetism?

---

### 05.1 Classical Drude Model & Its Failures

**Guiding Question:** How does treating conduction electrons like a classical ideal gas explain Ohm's law and the Wiedemann–Franz ratio, and where does it fail catastrophically?

**Plain-Language Idea:**
Paul Drude modeled conduction electrons in a metal like classical gas molecules bouncing off fixed ion cores every relaxation time $\tau$. Under an electric field $\mathbf{E}$, electrons gain a tiny steady drift velocity, producing Ohm's law and the Hall effect. Because the same electrons carry both charge and heat, the ratio of thermal to electrical conductivity is proportional to $T$ (Wiedemann–Franz law). However, classical equipartition fails badly: it predicts a huge electronic heat capacity and a $1/T$ Curie susceptibility that metals simply do not have.

**Core Math, Conditions & Limits:**
- **Drift Velocity, Mean Free Path & DC Conductivity:** Equation of motion with damping $\frac{m\mathbf{v}_d}{\tau}$ gives steady-state drift velocity $\mathbf{v}_d = -\frac{e\tau}{m}\mathbf{E}$ (mobility $\mu = \frac{e\tau}{m}$, mean free path $l = v_{\text{rms}}\tau$). Current density $\mathbf{J} = -ne\mathbf{v}_d = \sigma\mathbf{E}$ yields:

  $$
  \sigma = \frac{ne^2\tau}{m}, \qquad \rho = \frac{1}{\sigma} = \frac{m}{ne^2\tau}
  $$

  where $n$ is electron number density and $m$ is electron mass.
- **Hall Effect (Single-Carrier Electron Gas):** For $\mathbf{J} = J_x\hat{\mathbf{x}}$ and $\mathbf{B} = B_z\hat{\mathbf{z}}$, balancing Lorentz and transverse Hall fields ($eE_y = ev_{dx}B_z = -\frac{J_x B_z}{n}$) defines the **Hall coefficient**:

  $$
  R_H \equiv \frac{E_y}{J_x B_z} = -\frac{1}{n e}
  $$

- **Thermal Conductivity & Wiedemann–Franz Law:** Classical kinetic theory gives $\kappa = \frac{1}{3}c_v v_{\text{rms}} l = \frac{3 n k_B^2 T \tau}{2 m}$ (using $c_v = \frac{3}{2}nk_B$ and $\frac{1}{2}mv_{\text{rms}}^2 = \frac{3}{2}k_B T$). Dividing by $\sigma$:

  $$
  \frac{\kappa}{\sigma T} = L, \qquad L_{\text{Drude}} = \frac{3}{2}\left(\frac{k_B}{e}\right)^2 \quad \text{vs.} \quad L_{\text{Sommerfeld}} = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2 \approx 2.44 \times 10^{-8}\text{ W}\cdot\Omega\cdot\text{K}^{-2}
  $$

- **Failures of Classical Drude Theory:**
  1. **Electronic specific heat:** Predicts $C_{el} = \frac{3}{2}Nk_B$, whereas experiments observe $< 1\%$ of that at room temperature (linear in $T$).
  2. **Paramagnetic susceptibility:** Classical Boltzmann spins give Curie law $\chi \propto 1/T$, whereas metals show tiny, temperature-independent Pauli paramagnetism.
  3. **Positive Hall coefficients:** Metals like $\text{Be}, \text{Zn}, \text{Al}$ can show $R_H > 0$ (explained only by hole conduction in band theory).
- **Validity & Limits:** Drude's formula $\sigma = \frac{ne^2\tau}{m}$ remains structurally valid in quantum theory if $v_{\text{rms}}$ is replaced by Fermi velocity $v_F$ and $m$ by effective mass $m^*$.

**GATE Exam Focus & Traps:**
- **Lorenz Number Trap:** Sommerfeld's quantum Lorenz number is $L = \frac{\pi^2}{3}\left(\frac{k_B}{e}\right)^2$ ($\approx 2.44\times 10^{-8}$), **not** $\frac{3}{2}\left(\frac{k_B}{e}\right)^2$ (Drude's accidental factor-of-2 error).
- **Hall Coefficient Sign Trap:** $R_H = -\frac{1}{ne}$ for electrons ($q=-e$) and $+\frac{1}{pe}$ for holes ($q=+e$).

#### Solved GATE PYQs

**PYQ 2025 — Q.17 (MCQ)**

> **Question:** As per the Drude model of metals, the electrical resistance of a metallic wire of length $L$ and cross-section area $A$ is
> (Consider $\tau$ as the relaxation time, $m$ as electron mass, $n$ as carrier concentration and $e$ as electronic charge)

- **(A)** $\frac{mL}{ne^2A\tau}$
- **(B)** $\frac{2mL}{ne^2A\tau}$
- **(C)** $\frac{mL}{2ne^2A\tau}$
- **(D)** $\frac{mL}{4ne^2A\tau}$

* **Formulae & Principles Used:**
  - Drude electrical conductivity: $\sigma = \frac{ne^2\tau}{m}$.
  - Wire resistance: $R = \rho\frac{L}{A} = \frac{L}{\sigma A}$.
* **Detailed Step-by-Step Solution:**
  1. Substitute $\rho = \frac{1}{\sigma} = \frac{m}{ne^2\tau}$ into $R = \rho\frac{L}{A}$:

     $$
     R = \frac{m L}{n e^2 A \tau}
     $$

* **Final Answer:** **(A) $\frac{mL}{ne^2A\tau}$**
* **Exam Shortcut / Trap Check:** Quick dimensional check: $\sigma = ne^2\tau/m$ has no numerical prefactor ($2$ or $4$), so $R = L/(\sigma A)$ has factor $1$.

**Logical Bridge:** How does replacing classical Maxwell–Boltzmann statistics with quantum Pauli exclusion and Fermi–Dirac statistics fix these failures?

---

### 05.2 Sommerfeld Quantum Free Electron Gas

**Guiding Question:** How does filling box states up to the Fermi energy $E_F$ under Pauli exclusion determine the density of states $g(E)$, Fermi wavevector $k_F$, and ground-state average energy?

**Plain-Language Idea:**
In Sommerfeld's quantum model, free electrons sit in a 3D box with periodic boundary conditions and obey the **Pauli exclusion principle**: at most two electrons (spin-up and spin-down) can occupy each spatial $\mathbf{k}$-state. At $T = 0\text{ K}$, electrons fill all states from zero energy up to a sharp cutoff—the **Fermi energy** $E_F$. Even at absolute zero, electrons at the top of this "Fermi sea" zip around at huge speeds $v_F$, and their average energy is $\frac{3}{5}E_F$ in 3D.

**Core Math, Conditions & Limits:**
- **Periodic Boundary Conditions & Fermi–Dirac Distribution:** Plane waves $\psi_{\mathbf{k}}(\mathbf{r}) = V^{-1/2}e^{i\mathbf{k}\cdot\mathbf{r}}$ in a cube of side $L$ ($V = L^3$) with $\psi(x+L)=\psi(x)$ quantize $k_i = \frac{2\pi n_i}{L}$ ($n_i \in \mathbb{Z}$), giving one spatial state per $(2\pi)^3/V$ in $\mathbf{k}$-space (or **two spin states** per $(2\pi)^3/V$). Occupation probability at temperature $T$ is:

  $$
  f(E) = \frac{1}{e^{(E - \mu)/(k_B T)} + 1} \qquad (\mu(0) = E_F)
  $$

- **Density of States $g(E)$ (Spin-1/2 Included, per Unit Volume/Area/Length):**
  Using $E = \frac{\hbar^2 k^2}{2m}$:
  - **3D** ($g_{\text{3D}}(E)\,dE = \frac{2\cdot 4\pi k^2 dk}{(2\pi)^3}$):

    $$
    g_{\text{3D}}(E) = \frac{1}{2\pi^2}\left(\frac{2m}{\hbar^2}\right)^{3/2} E^{1/2} = \frac{3n}{2E_F}\left(\frac{E}{E_F}\right)^{1/2} \propto E^{1/2}
    $$

  - **2D** (`[Not covered in uploaded sources]` $g_{\text{2D}}(E)\,dE = \frac{2\cdot 2\pi k\,dk}{(2\pi)^2}$):

    $$
    g_{\text{2D}}(E) = \frac{m}{\pi\hbar^2} = \text{const} \quad (E > 0)
    $$

  - **1D** (`[Not covered in uploaded sources]` $g_{\text{1D}}(E)\,dE = \frac{2\cdot 2\,dk}{2\pi}$):

    $$
    g_{\text{1D}}(E) = \frac{1}{\pi}\sqrt{\frac{2m}{\hbar^2}} E^{-1/2} \propto E^{-1/2}
    $$

- **Fermi Wavevector $k_F$, Energy $E_F$, Velocity $v_F$, Temperature $T_F$ & Mean Energy ($T = 0$):**
  - **3D ($n = N/V$):** Integrating $\int_0^{E_F} g_{\text{3D}}(E)\,dE = n$ (or sphere volume $\frac{4}{3}\pi k_F^3 \cdot \frac{2}{(2\pi)^3} = n$):

    $$
    k_F = \left(3\pi^2 n\right)^{1/3}, \qquad E_F = \frac{\hbar^2 k_F^2}{2m} = \frac{\hbar^2}{2m}\left(3\pi^2 n\right)^{2/3}, \qquad v_F = \frac{\hbar k_F}{m}, \qquad T_F = \frac{E_F}{k_B}
    $$

    Average energy per electron at $T=0$: $\langle E \rangle_{\text{3D}} = \frac{1}{n}\int_0^{E_F} E\,g_{\text{3D}}(E)\,dE = \frac{3}{5}E_F$ (with pressure $P = \frac{2}{3}\frac{U}{V} = \frac{2}{5}n E_F$).
  - **2D & 1D Mean Energy at $T = 0$:** $\langle E \rangle_{\text{2D}} = \frac{1}{2}E_F$ ($E_F^{\text{2D}} = \frac{\pi\hbar^2 n_{\text{2D}}}{m}$), and $\langle E \rangle_{\text{1D}} = \frac{1}{3}E_F$ ($E_F^{\text{1D}} = \frac{\hbar^2}{2m}\left(\frac{\pi n_{\text{1D}}}{2}\right)^2$). Generally in $d$ dimensions: $\langle E \rangle_d = \frac{d}{d + 2}E_F$.
- **Validity & Limits:** At $E = \mu$ (for any $T > 0$), $f(\mu) = \frac{1}{2}$. For metals, $E_F \sim 2\text{–}10\text{ eV}$ so $T_F \sim 10^4\text{–}10^5\text{ K} \gg 300\text{ K}$ (strongly degenerate).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

E = np.linspace(0.0, 1.4, 500)  # E / E_F
f_T0 = np.where(E <= 1.0, 1.0, 0.0)
kT = 0.06  # k_B T / E_F
f_T1 = 1.0 / (np.exp((E - 1.0) / kT) + 1.0)
dos = np.sqrt(E)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.7))
ax1.plot(E, f_T0, color='black', linestyle='-', lw=1.7, label=r'$T = 0$ K (step)')
ax1.plot(E, f_T1, color='#555555', linestyle='--', lw=1.7, label=r'$T > 0$ ($k_B T \ll E_F$)')
ax1.axvline(1.0, color='#888888', linestyle=':', lw=1.0)
ax1.annotate(r'Width $\sim k_B T$', xy=(1.04, 0.35), xytext=(1.36, 0.58), ha='right',
             fontsize=8, arrowprops=dict(arrowstyle='->', color='#555555', lw=0.8))
ax1.set_xlim(0.0, 1.4)
ax1.set_ylim(-0.05, 1.15)
ax1.set_xlabel(r'$E / E_F$')
ax1.set_ylabel(r'Occupation $f(E)$')
ax1.set_title(r'Fermi–Dirac Distribution')
ax1.legend(loc='lower left', fontsize=8)
ax1.grid(True, linestyle=':', alpha=0.6)

ax2.plot(E, dos, color='#777777', linestyle=':', lw=1.4, label=r'Total DOS $g(E) \propto E^{1/2}$')
ax2.plot(E, dos * f_T1, color='black', linestyle='-', lw=1.7, label=r'Occupied $g(E)f(E)$ ($T>0$)')
ax2.fill_between(E, 0, dos * f_T0, color='#dddddd', alpha=0.7, label=r'Filled at $T=0$')
ax2.set_xlim(0.0, 1.4)
ax2.set_ylim(0.0, 1.25)
ax2.set_xlabel(r'$E / E_F$')
ax2.set_ylabel(r'Normalized DOS')
ax2.set_title(r'3D Occupied Density of States')
ax2.legend(loc='upper left', fontsize=7.5)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **$d$-Dimensional Scaling Trap:** Always remember $g_{\text{1D}} \propto E^{-1/2}$, $g_{\text{2D}} = \text{const}$, $g_{\text{3D}} \propto E^{1/2}$, and $\langle E \rangle_0 = \frac{d}{d+2}E_F$ ($\frac{1}{3}, \frac{1}{2}, \frac{3}{5} E_F$).
- **Electron Density $n$ Trap:** In $E_F \propto n^{2/3}$, $n = \frac{\text{valency} \times \text{atoms}}{\text{unit cell volume}}$—never forget to multiply by valency (e.g., $\times 3$ for $\text{Al}$)!

#### Solved GATE PYQs

**PYQ 2014 — Q.23 (MCQ)**

> **Question:** For a free electron gas in two dimensions, the variation of the density of states, $N(E)$ as a function of energy $E$, is the best represented by

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.0))
E = np.linspace(0.01, 1.0, 200)

# (a) Concave up (E^2 or E^1.5)
ax = axes[0, 0]
ax.plot(E, E**2, color='black', lw=1.6)
ax.set_title('(a)', loc='left', fontsize=10, fontweight='bold')

# (b) Concave down (E^1/2)
ax = axes[0, 1]
ax.plot(E, np.sqrt(E), color='black', lw=1.6)
ax.set_title('(b)', loc='left', fontsize=10, fontweight='bold')

# (c) Constant horizontal line
ax = axes[1, 0]
ax.plot(E, np.full_like(E, 0.55), color='black', lw=1.6)
ax.set_title('(c)', loc='left', fontsize=10, fontweight='bold')

# (d) Linear through origin
ax = axes[1, 1]
ax.plot(E, E, color='black', lw=1.6)
ax.set_title('(d)', loc='left', fontsize=10, fontweight='bold')

for a in axes.flat:
    a.set_xlim(0, 1.1)
    a.set_ylim(0, 1.15)
    a.set_xticks([])
    a.set_yticks([])
    a.set_xlabel(r'$E$', loc='right')
    a.set_ylabel(r'$N(E)$', loc='top', rotation=0)
    a.spines['top'].set_visible(False)
    a.spines['right'].set_visible(False)

plt.tight_layout()
```

* **Formulae & Principles Used:**
  - In $d$ dimensions for parabolic dispersion $E = \frac{\hbar^2 k^2}{2m}$, the density of states scales as $N(E) \propto E^{\frac{d}{2} - 1}$.
* **Detailed Step-by-Step Solution:**
  1. For $d = 2$ (2D free electron gas):

     $$
     N(E) = \frac{m A}{\pi\hbar^2} \propto E^{2/2 - 1} = E^0 = \text{constant}
     $$

  2. Comparing the four subplots: **(a)** is $E^2$, **(b)** is $E^{1/2}$ (3D), **(c)** is a **constant horizontal line**, and **(d)** is linear ($E$). Thus **(c)** matches 2D.
* **Final Answer:** **(c) Constant horizontal line**
* **Exam Shortcut / Trap Check:** Memorize $N(E) \propto E^{d/2 - 1}$ for $E \propto k^2$: $E^{-1/2}$ (1D), constant (2D), and $E^{1/2}$ (3D).

---

**PYQ 2016 — Q.14 (MCQ)**

> **Question:** Consider a metal which obeys the Sommerfeld model exactly. If $E_F$ is the Fermi energy of the metal at $T = 0\text{ K}$ and $R_H$ is its Hall coefficient, which of the following statements is correct?

- **(a)** $R_H \propto E_F^{3/2}$
- **(b)** $R_H \propto E_F^{2/3}$
- **(c)** $R_H \propto E_F^{-3/2}$
- **(d)** $R_H$ is independent of $E_F$

* **Formulae & Principles Used:**
  - 3D Sommerfeld Fermi energy: $E_F = \frac{\hbar^2}{2m}(3\pi^2 n)^{2/3} \implies n \propto E_F^{3/2}$.
  - Hall coefficient: $R_H = -\frac{1}{ne} \propto \frac{1}{n}$.
* **Detailed Step-by-Step Solution:**
  1. Since $n \propto E_F^{3/2}$, the Hall coefficient scales as:

     $$
     |R_H| = \frac{1}{ne} \propto E_F^{-3/2}
     $$

* **Final Answer:** **(c) $R_H \propto E_F^{-3/2}$**
* **Exam Shortcut / Trap Check:** Higher electron density $n$ raises $E_F \propto n^{2/3}$ and *lowers* $|R_H| \propto n^{-1} \propto E_F^{-3/2}$.

---

**PYQ 2019 — Q.3 (NAT)**

> **Question:** At temperature $T$ Kelvin (K), the value of the Fermi function at an energy $0.5\text{ eV}$ above the Fermi energy is $0.01$. Then $T$, to the nearest integer, is ________.
> ($k_B = 8.62 \times 10^{-5}\text{ eV/K}$)

* **Formulae & Principles Used:**
  - Fermi–Dirac distribution: $f(E) = \frac{1}{e^{(E - E_F)/(k_B T)} + 1}$.
* **Detailed Step-by-Step Solution:**
  1. Set $E - E_F = 0.5\text{ eV}$ and $f(E) = 0.01 = \frac{1}{100}$:

     $$
     \frac{1}{e^{(E - E_F)/(k_B T)} + 1} = \frac{1}{100} \implies e^{0.5/(k_B T)} = 99
     $$

  2. Take the natural logarithm and solve for $T$:

     $$
     T = \frac{0.5}{k_B \ln(99)} = \frac{0.5}{8.62 \times 10^{-5} \times 4.5951} \approx 1262.3\text{ K} \approx 1262\text{ K}
     $$

* **Final Answer:** **1262** $\text{K}$ (accepted range: $1260$–$1265$)
* **Exam Shortcut / Trap Check:** Never drop the $+1$ in the denominator unless $f \ll 0.01$; using $e^x = 99$ instead of $100$ keeps accuracy to the nearest integer.

---

**PYQ 2019 — Q.15 (NAT)**

> **Question:** The energy-wavevector ($E$-$k$) dispersion relation for a particle in two dimensions is $E = Ck$, where $C$ is a constant. If its density of states $D(E)$ is proportional to $E^p$ then the value of $p$ is __________.

* **Formulae & Principles Used:**
  - General $d$-dimensional DOS for $E = C k^s$: $D(E) \propto E^{\frac{d}{s} - 1}$.
* **Detailed Step-by-Step Solution:**
  1. Here $d = 2$ (2D) and $E = C k^1$ ($s = 1$).
  2. Number of states inside radius $k$: $N(k) \propto k^2 \propto E^2 \implies D(E) = \frac{dN}{dE} \propto E^{2/1 - 1} = E^1$.
  3. Comparing with $D(E) \propto E^p$ gives $p = 1$.
* **Final Answer:** **1**
* **Exam Shortcut / Trap Check:** This is the famous 2D Dirac-cone (graphene) linear dispersion $E = \hbar v_F k$, which gives $D(E) \propto |E|$ ($p = 1$).

---

**PYQ 2025 — Q.22 (MCQ)**

> **Question:** Consider one mole of a monovalent metal at absolute zero temperature, obeying the free electron model. Its Fermi energy is $E_F$. The energy corresponding to the filling of $\frac{N_A}{2}$ electrons, where $N_A$ is the Avogadro number, is $2^n E_F$. The value of $n$ is

- **(A)** $-\frac{2}{3}$
- **(B)** $+\frac{2}{3}$
- **(C)** $-\frac{1}{3}$
- **(D)** $-1$

* **Formulae & Principles Used:**
  - 3D Fermi energy scaling: $E_F(N) \propto \left(\frac{N}{V}\right)^{2/3}$.
* **Detailed Step-by-Step Solution:**
  1. Since volume $V$ is fixed and the electron count is halved ($N' = N_A / 2$):

     $$
     \frac{E_F'}{E_F} = \left(\frac{N_A / 2}{N_A}\right)^{2/3} = \left(\frac{1}{2}\right)^{2/3} = 2^{-2/3}
     $$

  2. Comparing with $2^n E_F$ gives $n = -\frac{2}{3}$.
* **Final Answer:** **(A) $-\frac{2}{3}$**
* **Exam Shortcut / Trap Check:** Half the electrons in the same 3D volume means half the density, so $E_F$ drops by $2^{-2/3}$.

**Logical Bridge:** Since only electrons within $\sim k_B T$ of $E_F$ can jump into empty states when heated or placed in a magnetic field, how does that resolve the heat capacity and paramagnetism puzzles?

---

### 05.3 Thermal & Magnetic Properties of Free Electrons

**Guiding Question:** Why is the electronic heat capacity of a metal linear in $T$ and tiny compared to $\frac{3}{2}Nk_B$, and why is Pauli spin paramagnetism independent of temperature?

**Plain-Language Idea:**
Because of Pauli exclusion, electrons deep inside the Fermi sea cannot absorb a small thermal energy $k_B T$—every state just above them is already full. Only the tiny fraction $\sim T/T_F$ of electrons sitting within $k_B T$ of the Fermi surface can be thermally excited (giving $C_{el} \propto T$) or flip their spins in a magnetic field (giving a constant, temperature-independent Pauli susceptibility).

**Core Math, Conditions & Limits:**
- **Sommerfeld Low-$T$ Expansion ($T \ll T_F$):** For any smooth function $H(E)$ (with $\int_0^\infty f(E)\frac{dH}{dE}dE$):

  $$
  \mu(T) \approx E_F\left[1 - \frac{\pi^2}{12}\left(\frac{T}{T_F}\right)^2\right], \qquad U(T) \approx U(0) + \frac{\pi^2}{6} g(E_F)(k_B T)^2
  $$

- **Electronic Heat Capacity & Total Metal Heat Capacity at Low $T$:** Differentiating $U(T)$ with respect to $T$ (and using $g_{\text{3D}}(E_F) = \frac{3N}{2E_F}$ in 3D, total $N$ electrons):

  $$
  C_{el} = \frac{\pi^2}{3} g(E_F) k_B^2 T = \frac{\pi^2}{2} N k_B \left(\frac{T}{T_F}\right) = \gamma T
  $$

  Combining with the Debye $T^3$ lattice term gives the **total low-$T$ heat capacity of a metal**:

  $$
  C_V = \gamma T + \beta T^3 \implies \frac{C_V}{T} = \gamma + \beta T^2
  $$

  Plotting $C_V/T$ vs. $T^2$ gives a straight line with intercept $\gamma$ (electronic Sommerfeld constant) and slope $\beta$ (lattice Debye term).
- **Pauli Spin Paramagnetism ($T \ll T_F$):** In an external field $B = \mu_0 H$, spin-up ($\downarrow$ magnetic moment parallel to $\mathbf{B}$) shifts down by $-\mu_B B$ and spin-down shifts up by $+\mu_B B$. Only electrons within $\pm \mu_B B$ of $E_F$ flip spins, creating net magnetization $M = \mu_B \cdot \frac{1}{2}g(E_F)\cdot (2\mu_B B) = \mu_B^2 g(E_F) B$:

  $$
  \chi_{\text{Pauli}} = \mu_0 \mu_B^2 g(E_F) = \frac{3 n \mu_0 \mu_B^2}{2 E_F} = \frac{3 n \mu_0 \mu_B^2}{2 k_B T_F} \quad (\text{temperature-independent})
  $$

- **Validity & Limits:** Both $C_{el} = \gamma T$ and $\chi_{\text{Pauli}} = \text{const}$ hold in the degenerate regime $T \ll T_F$. At $T \gg T_F$, electrons behave classically ($C_{el} \to \frac{3}{2}Nk_B$, $\chi \to \text{Curie law}$).

**GATE Exam Focus & Traps:**
- **$C_V/T$ vs. $T^2$ Plot Trap:** On a $C_V/T$ vs. $T^2$ graph, the **$y$-intercept** is $\gamma$ (giving $E_F$ or $m_{\text{th}}^*$) and the **slope** is $\beta$ (giving $\Theta_D$).
- **Factor-of-$2$ in $g(E_F)$ Trap:** Here $g(E_F)$ is the **total** (both spins) density of states; if written in terms of single-spin DOS $g_\uparrow(E_F) = \frac{1}{2}g(E_F)$, $\chi_{\text{Pauli}} = 2\mu_0\mu_B^2 g_\uparrow(E_F)$.


#### Solved GATE PYQs

**PYQ 2016 — Q.45 (MCQ)**

> **Question:** The Fermi energies of two metals $X$ and $Y$ are $5\text{ eV}$ and $7\text{ eV}$ and their Debye temperatures are $170\text{ K}$ and $340\text{ K}$, respectively. The molar specific heats of these metals at constant volume at low temperatures can be written as $C_V(X) = \gamma_X T + A_X T^3$ and $C_V(Y) = \gamma_Y T + A_Y T^3$, where $\gamma$ and $A$ are constants. Assuming that the thermal effective mass of the electrons in the two metals are same, which of the following is correct?

- **(a)** $\frac{\gamma_X}{\gamma_Y} = \frac{7}{5}, \frac{A_X}{A_Y} = 8$
- **(b)** $\frac{\gamma_X}{\gamma_Y} = \frac{7}{5}, \frac{A_X}{A_Y} = \frac{1}{8}$
- **(c)** $\frac{\gamma_X}{\gamma_Y} = \frac{5}{7}, \frac{A_X}{A_Y} = \frac{1}{8}$
- **(d)** $\frac{\gamma_X}{\gamma_Y} = \frac{5}{7}, \frac{A_X}{A_Y} = 8$

* **Related Sub-Topics:** Sub-Topic 04.3 (Debye $T^3$ lattice specific heat).
* **Formulae & Principles Used:**
  - Electronic Sommerfeld coefficient per mole (at equal $m^*$): $\gamma = \frac{\pi^2 R k_B}{2 E_F} \propto \frac{1}{E_F}$ (check: $\gamma = \frac{\pi^2}{3}k_B^2 g(E_F) = \frac{\pi^2 R k_B}{2 E_F}$ for 1 mole of monovalent free electrons; wait: if electron density $n$ differs, $g(E_F) = \frac{3N}{2E_F}$ so per mole $\gamma \propto \frac{1}{E_F}$!).
  - Lattice Debye coefficient: $A = \frac{12\pi^4 R}{5 \Theta_D^3} \propto \frac{1}{\Theta_D^3}$.
* **Detailed Step-by-Step Solution:**
  1. For the electronic term ($\gamma \propto 1/E_F$):

     $$
     \frac{\gamma_X}{\gamma_Y} = \frac{E_{F,Y}}{E_{F,X}} = \frac{7\text{ eV}}{5\text{ eV}} = \frac{7}{5}
     $$

  2. For the lattice Debye term ($A \propto 1/\Theta_D^3$):

     $$
     \frac{A_X}{A_Y} = \left(\frac{\Theta_{D,Y}}{\Theta_{D,X}}\right)^3 = \left(\frac{340}{170}\right)^3 = 2^3 = 8
     $$

* **Final Answer:** **(a) $\frac{\gamma_X}{\gamma_Y} = \frac{7}{5}, \frac{A_X}{A_Y} = 8$**
* **Exam Shortcut / Trap Check:** Both $\gamma$ and $A$ are **inversely** proportional to their characteristic energy scales ($\gamma \propto E_F^{-1}$, $A \propto \Theta_D^{-3}$).

---

**PYQ 2018 — Q.10 (MCQ)**

> **Question:** At low temperature ($T$), the specific heat of common metals is described by (with $\alpha$ and $\beta$ as constants) ?

- **(a)** $\alpha T + \beta T^3$
- **(b)** $\beta T^3$
- **(c)** $\exp(-\alpha / T)$
- **(d)** $\alpha T + \beta T^5$

* **Formulae & Principles Used:**
  - Low-$T$ total specific heat of a metal: $C_V = C_{\text{el}} + C_{\text{ph}} = \gamma T + A T^3$.
* **Detailed Step-by-Step Solution:**
  1. Conduction electrons contribute the linear Sommerfeld term $\alpha T$ ($\gamma T$).
  2. Acoustic phonons contribute the cubic Debye term $\beta T^3$ ($A T^3$).
* **Final Answer:** **(a) $\alpha T + \beta T^3$**
* **Exam Shortcut / Trap Check:** Insulators have only $\beta T^3$, whereas metals always add the linear electronic $\alpha T$ term.

---

**PYQ 2022 — Q.51 (MSQ)**

> **Question:** Electronic specific heat of a solid at temperature $T$ is $C = \gamma T$, where $\gamma$ is a constant related to the thermal effective mass $(m_{\text{eff}})$ of the electrons. Then which of the following statements are correct ?

- **(a)** $\gamma \propto m_{\text{eff}}$
- **(b)** $m_{\text{eff}}$ is greater than free electron mass for all solids.
- **(c)** Temperature dependence of $C$ depends on the dimensionality of the solid.
- **(d)** The linear temperature dependence of $C$ is observed at $T =$ Debye temperature.

* **Formulae & Principles Used:**
  - Sommerfeld coefficient: $\gamma = \frac{\pi^2}{3} k_B^2 g(E_F)$, where 3D density of states $g(E_F) = \frac{m_{\text{eff}} k_F V}{\pi^2\hbar^2} \propto m_{\text{eff}}$.
  - At $k_B T \ll E_F$, $C_{\text{el}} \propto T$ in **all** dimensions (since only a thin thermal shell $\sim k_B T$ around $E_F$ is excited, independent of how $g(E)$ scales far from $E_F$).
* **Detailed Step-by-Step Solution:**
  1. **(a) True:** In 3D free-electron-like metals, $\gamma = \frac{k_B^2 k_F V}{3\hbar^2} m_{\text{eff}} \propto m_{\text{eff}}$ (since $k_F = (3\pi^2 n)^{1/3}$ depends only on density $n$).
  2. **(b) False:** Band-structure curvature can make $m_{\text{eff}} < m_e$ (e.g., Li has $m_{\text{eff}}/m_e$ and Na/K/Al or semiconductors have $m^* < m_e$).
  3. **(c) False:** At $T \ll T_F$, $C_{\text{el}} = \frac{\pi^2}{3} g(E_F) k_B^2 T \propto T$ holds in 1D, 2D, and 3D alike (as long as $g(E_F)$ is finite and smooth).
  4. **(d) False:** The linear electronic term is masked by the large $T^3$ lattice specific heat at $T \sim \Theta_D$ and is observed cleanly only at very low temperatures ($T \ll \Theta_D$, typically a few Kelvin).
* **Final Answer:** **(a)**
* **Exam Shortcut / Trap Check:** Do not confuse *phonon* specific heat ($C_{\text{ph}} \propto T^d$ in $d$ dimensions) with *electronic* specific heat ($C_{\text{el}} \propto T$ in all dimensions with a Fermi surface).

---

**PYQ 2023 — Q.19 (MCQ)**

> **Question:** For a non-magnetic metal, which one of the following graphs best represents the behaviour of $C/T$ vs. $T^2$, where $C$ is the heat capacity and $T$ is the temperature?

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.0))
x = np.linspace(0.0, 1.0, 200)

# (a) Concave up with positive y-intercept
ax = axes[0, 0]
ax.plot(x, 0.2 + 0.7 * x**2, color='black', lw=1.6)
ax.set_title('(a)', loc='left', fontsize=10, fontweight='bold')

# (b) Linear with positive y-intercept
ax = axes[0, 1]
ax.plot(x, 0.2 + 0.7 * x, color='black', lw=1.6)
ax.set_title('(b)', loc='left', fontsize=10, fontweight='bold')

# (c) Concave down from positive y-intercept
ax = axes[1, 0]
ax.plot(x, 0.2 + 0.7 * np.sqrt(x), color='black', lw=1.6)
ax.set_title('(c)', loc='left', fontsize=10, fontweight='bold')

# (d) Linear through origin
ax = axes[1, 1]
ax.plot(x, 0.85 * x, color='black', lw=1.6)
ax.set_title('(d)', loc='left', fontsize=10, fontweight='bold')

for a in axes.flat:
    a.set_xlim(0, 1.1)
    a.set_ylim(0, 1.1)
    a.set_xticks([])
    a.set_yticks([])
    a.set_xlabel(r'$T^2$', loc='right')
    a.set_ylabel(r'$\frac{C}{T}$', loc='top', rotation=0)
    a.spines['top'].set_visible(False)
    a.spines['right'].set_visible(False)

plt.tight_layout()
```

* **Formulae & Principles Used:**
  - Low-$T$ heat capacity of a non-magnetic metal: $C = \gamma T + A T^3 \implies \frac{C}{T} = \gamma + A T^2$.
* **Detailed Step-by-Step Solution:**
  1. Plotting $y = \frac{C}{T}$ against $x = T^2$ gives a **straight line** with **positive $y$-intercept $\gamma$** and **positive slope $A$**.
  2. Looking at the 4 subplots: **(a)** is concave up, **(b)** is a **straight line with positive $y$-intercept**, **(c)** is concave down, and **(d)** passes through the origin ($\gamma = 0$, insulator). Thus **(b)** is correct.
* **Final Answer:** **(b) Linear graph with a positive $y$-intercept**
* **Exam Shortcut / Trap Check:** Plotting $C/T$ vs. $T^2$ is the standard experimental method to separate the electronic intercept $\gamma$ from the phonon slope $A$.
---

## Part 05 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Classical Drude Model | $\sigma = \frac{ne^2\tau}{m}$, $R_H = -\frac{1}{ne}$, $\frac{\kappa}{\sigma T} = L$ | Quantum $L = \frac{\pi^2}{3}(\frac{k_B}{e})^2$ | Using Drude $L = \frac{3}{2}(\frac{k_B}{e})^2$ or wrong sign in $R_H$ |
| Sommerfeld Gas | $E_F^{\text{3D}} = \frac{\hbar^2}{2m}(3\pi^2 n)^{2/3}$, $\langle E \rangle_0 = \frac{d}{d+2}E_F$ | $g_{\text{1D}}\propto E^{-1/2}$, $g_{\text{2D}}=\text{const}$, $g_{\text{3D}}\propto E^{1/2}$ | Omitting valency $Z$ when computing $n$ |
| Thermal & Magnetic | $C_V = \gamma T + \beta T^3$, $\chi_{\text{Pauli}} = \mu_0\mu_B^2 g(E_F)$ | Valid for $T \ll T_F$; $\chi_{\text{Pauli}}$ independent of $T$ | Mixing up slope ($\beta$) and intercept ($\gamma$) in $C_V/T$ vs $T^2$ |

> **Next Question (Leads to Part 06):** Free electron theory cannot explain why diamond is an insulator while copper is a metal and silicon is a semiconductor—how does adding the periodic crystal potential $V(\mathbf{r})$ create allowed energy bands and forbidden band gaps?

---

## Part 06: Band Theory of Solids
**Syllabus Keywords Covered:** Electrons in a periodic potential (Bloch's theorem $\psi_{\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}}u_{\mathbf{k}}(\mathbf{r})$ with $u_{\mathbf{k}}(\mathbf{r}+\mathbf{R}) = u_{\mathbf{k}}(\mathbf{r})$, crystal momentum $\hbar\mathbf{k}$, Kronig–Penney model); Nearly free electron NFE model (weak periodic potential via degenerate perturbation theory at Brillouin zone boundaries $k = \pm\frac{n\pi}{a}$, energy gaps $E_g = 2\lvert U_G\rvert$, standing-wave $\cos$ vs. $\sin$ charge distributions, extended/reduced/periodic zone schemes); Electron dynamics in bands (wave-packet group velocity $\mathbf{v}_g = \frac{1}{\hbar}\nabla_{\mathbf{k}}E(\mathbf{k})$, semiclassical equation $\hbar\frac{d\mathbf{k}}{dt} = \mathbf{F}_{\text{ext}}$, effective mass tensor $\left(\frac{1}{m^*}\right)_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E}{\partial k_i\partial k_j}$, sign reversal near band tops, concept of holes); Metals, semiconductors, and insulators (band filling and Pauli exclusion, filled vs. partially filled bands, overlapping bands in divalent metals, band gap magnitudes, direct vs. indirect band gaps).

> **Opening Question (From Previous Part):** Free electron theory cannot explain why diamond is an insulator while copper is a metal and silicon is a semiconductor—how does adding the periodic crystal potential $V(\mathbf{r})$ create allowed energy bands and forbidden band gaps?

---

### 06.1 Bloch's Theorem & The Kronig–Penney Model

**Guiding Question:** How does a periodic lattice potential modify free-electron plane waves, and how does the Kronig–Penney delta-comb model prove the existence of alternating allowed bands and forbidden gaps?

**Plain-Language Idea:**
An electron inside a crystal does not move in empty space—it feels the periodic attraction of ion cores at every lattice site $\mathbf{R}$. **Bloch's theorem** proves that the electron's wavefunction is still a plane wave $e^{i\mathbf{k}\cdot\mathbf{r}}$, modulated by a periodic cell function $u_{\mathbf{k}}(\mathbf{r})$. Solving the Schrödinger equation for a simplified 1D array of delta-function barriers (**Kronig–Penney model**) directly yields a transcendental equation whose real solutions exist only inside separated energy bands.

**Core Math, Conditions & Limits:**
- **Bloch's Theorem & Crystal Momentum:** For $V(\mathbf{r} + \mathbf{R}) = V(\mathbf{r})$, eigenstates of $\hat{H} = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r})$ take the **Bloch form**:

  $$
  \psi_{\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}} u_{\mathbf{k}}(\mathbf{r}), \qquad u_{\mathbf{k}}(\mathbf{r} + \mathbf{R}) = u_{\mathbf{k}}(\mathbf{r})
  $$

  Equivalently, $\psi_{\mathbf{k}}(\mathbf{r} + \mathbf{R}) = e^{i\mathbf{k}\cdot\mathbf{R}}\psi_{\mathbf{k}}(\mathbf{r})$. Here $\hbar\mathbf{k}$ is the **crystal momentum** (not the true mechanical momentum $\langle \hat{\mathbf{p}} \rangle$, because $\hat{\mathbf{p}}$ does not commute with $V(\mathbf{r})$).
- **Kronig–Penney Model (1D Periodic Square Barriers $\to$ Dirac-Delta Comb):**
  For barrier width $b \to 0$ and height $U_0 \to \infty$ keeping $P \equiv \frac{m U_0 a b}{\hbar^2}$ finite (period $a$, electron energy $E = \frac{\hbar^2 K^2}{2m} > 0$), matching $\psi, \psi'$ with Bloch boundary conditions yields:

  $$
  P\frac{\sin(Ka)}{Ka} + \cos(Ka) = \cos(ka)
  $$

  - **Allowed energy bands:** Occur **only** where the left-hand side lies in $[-1, +1]$ (so real Bloch wavevectors $k$ exist).
  - **Forbidden energy gaps:** Occur where $\left|P\frac{\sin(Ka)}{Ka} + \cos(Ka)\right| > 1$ (around $Ka = n\pi$, $n=1,2,3,\dots$).
- **Validity & Limits:**
  - $P \to 0$ (free electron): $\cos(Ka) = \cos(ka) \implies K = k$, all energies $E \ge 0$ allowed (zero gaps).
  - $P \to \infty$ (isolated infinite wells): $\sin(Ka) = 0 \implies Ka = n\pi$, bands shrink to discrete sharp levels $E_n = \frac{n^2\pi^2\hbar^2}{2ma^2}$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

Ka_pi = np.linspace(0.02, 3.5, 1000)
Ka = np.pi * Ka_pi
P = 3.0
f_Ka = P * np.sin(Ka) / Ka + np.cos(Ka)

fig, ax = plt.subplots(figsize=(6.4, 4.1))
ax.axhspan(-1.0, 1.0, color='#e0e0e0', alpha=0.8, label=r'Allowed band ($|\mathrm{LHS}| \leq 1$)')
ax.axhline(1.0, color='#555555', linestyle='--', lw=1.1)
ax.axhline(-1.0, color='#555555', linestyle='--', lw=1.1)
ax.plot(Ka_pi, f_Ka, color='black', linestyle='-', lw=1.7, label=r'$P\frac{\sin(Ka)}{Ka} + \cos(Ka)$ ($P=3$)')

for n in [1, 2, 3]:
    ax.axvline(n, color='#888888', linestyle=':', lw=0.9)

ax.annotate(r'Forbidden gap', xy=(1.0, -1.0), xytext=(0.45, -1.65),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(0.0, 3.5)
ax.set_ylim(-2.1, 2.8)
ax.set_xlabel(r'$K a / \pi$ ($\propto \sqrt{E}$)')
ax.set_ylabel(r'Kronig–Penney Function $f(Ka)$')
ax.set_title(r'Kronig–Penney Model: Allowed Bands & Forbidden Gaps')
ax.legend(loc='upper right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Crystal Momentum Trap:** $\hbar\mathbf{k}$ is **not** the expectation value of mechanical momentum $\hat{\mathbf{p}}$; $\hbar\mathbf{k}$ governs collisions and external forces, whereas $\langle \hat{\mathbf{p}} \rangle = m\mathbf{v}_g = \frac{m}{\hbar}\nabla_{\mathbf{k}}E(\mathbf{k})$.
- **Kronig–Penney Limits Trap:** $P \to 0$ recovers free electrons; $P \to \infty$ recovers isolated 1D infinite wells.

**Logical Bridge:** What happens when the periodic potential $U(x)$ is very weak rather than an array of infinite delta spikes—how do band gaps open directly at the Brillouin zone boundaries?

---

### 06.2 Nearly Free Electron (NFE) Model & Zone Schemes

**Guiding Question:** Why do weak periodic potentials open energy gaps of size $2|U_G|$ specifically at $k = \pm n\pi/a$, and how do we draw $E(k)$ in extended, reduced, and periodic zone schemes?

**Plain-Language Idea:**
Far from the Brillouin zone boundaries, a weak periodic potential barely perturbs a free electron ($E \approx \frac{\hbar^2 k^2}{2m}$). Right at the zone edge $k = \pm\pi/a$, however, forward- and backward-moving waves ($e^{i\pi x/a}$ and $e^{-i\pi x/a}$) have the same energy and Bragg-reflect into each other, forming two standing waves: $\cos(\pi x/a)$ and $\sin(\pi x/a)$. Because $\cos^2$ piles electron charge right onto the attractive positive ion cores while $\sin^2$ puts it in between, their energies split apart by $E_g = 2|U_G|$.

**Core Math, Conditions & Limits:**
- **Degenerate Perturbation Theory at $k = \pm\frac{n\pi}{a}$:** Expand $U(x) = \sum_{G} U_G e^{iGx}$ (real even potential $U_G = U_{-G}$). At zone boundary $k = \frac{G}{2} = \frac{n\pi}{a}$, the two unperturbed states $|k\rangle$ and $|k - G\rangle = |-k\rangle$ are degenerate with energy $E_0 = \frac{\hbar^2 (G/2)^2}{2m}$. Solving the $2\times 2$ secular determinant:

  $$
  \begin{vmatrix} E_0 - E & U_G \\ U_G^* & E_0 - E \end{vmatrix} = 0 \implies E_\pm = E_0 \pm |U_G| \implies E_g = E_+ - E_- = 2|U_G|
  $$

- **Standing Waves & Charge Density:**
  - $\psi_+ \propto \cos\left(\frac{\pi x}{a}\right)$ gives $|\psi_+|^2 \propto \cos^2\left(\frac{\pi x}{a}\right)$ (peaked **at the ion cores** $x = 0, \pm a$: lower energy for attractive potential $U_G < 0$).
  - $\psi_- \propto \sin\left(\frac{\pi x}{a}\right)$ gives $|\psi_-|^2 \propto \sin^2\left(\frac{\pi x}{a}\right)$ (peaked **between ion cores** $x = \pm a/2$: higher energy).
- **Three Zone Schemes:**
  - **Extended zone scheme:** $E(k)$ plotted across all $k \in (-\infty, \infty)$ with gaps at $k = \pm n\pi/a$.
  - **Reduced zone scheme:** Higher bands folded back into the first Brillouin zone $[-\pi/a, \pi/a]$ by subtracting $\mathbf{G}$.
  - **Periodic zone scheme:** Every band $E_n(k)$ repeated periodically in every Brillouin zone ($E_n(k+G) = E_n(k)$).
- **Validity & Limits:** Holds when $|U_G| \ll E_0$; near the zone boundary, $\frac{dE}{dk} = 0$ (zero group velocity).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

k_pi = np.linspace(-2.0, 2.0, 600)
E_free = k_pi**2  # units of hbar^2 pi^2 / (2m a^2)
Ug = 0.22

def nfe_branch(k_arr, g_shift):
    e1 = k_arr**2
    e2 = (k_arr - g_shift)**2
    return 0.5 * (e1 + e2) - np.sqrt((0.5 * (e1 - e2))**2 + Ug**2)

k_b1 = np.linspace(-1.0, 1.0, 250)
E_b1 = np.where(k_b1 >= 0, nfe_branch(k_b1, 2.0), nfe_branch(k_b1, -2.0))

k_b2p = np.linspace(1.0, 2.0, 150)
E_b2p = 0.5 * (k_b2p**2 + (k_b2p - 2.0)**2) + np.sqrt((0.5 * (k_b2p**2 - (k_b2p - 2.0)**2))**2 + Ug**2)
k_b2n = np.linspace(-2.0, -1.0, 150)
E_b2n = 0.5 * (k_b2n**2 + (k_b2n + 2.0)**2) + np.sqrt((0.5 * (k_b2n**2 - (k_b2n + 2.0)**2))**2 + Ug**2)

fig, ax = plt.subplots(figsize=(6.4, 4.1))
ax.plot(k_pi, E_free, color='#777777', linestyle='--', lw=1.3, label=r'Free electron $E \propto k^2$')
ax.plot(k_b1, E_b1, color='black', linestyle='-', lw=1.9, label=r'NFE Band 1 & Band 2 (extended)')
ax.plot(k_b2p, E_b2p, color='black', linestyle='-', lw=1.9)
ax.plot(k_b2n, E_b2n, color='black', linestyle='-', lw=1.9)
# Folded Band 2 in reduced zone [-1, 1]
ax.plot(k_b2p - 2.0, E_b2p, color='#444444', linestyle='-.', lw=1.5, label=r'Reduced zone (folded Band 2)')
ax.plot(k_b2n + 2.0, E_b2n, color='#444444', linestyle='-.', lw=1.5)

ax.axvline(-1.0, color='#888888', linestyle=':', lw=1.1)
ax.axvline(1.0, color='#888888', linestyle=':', lw=1.1)
ax.annotate('', xy=(1.0, 1.0 + Ug), xytext=(1.0, 1.0 - Ug),
            arrowprops=dict(arrowstyle='<->', color='black', lw=1.3))
ax.text(1.06, 1.0, r'$E_g = 2|U_G|$', va='center', fontsize=8.5)

ax.set_xlim(-2.05, 2.05)
ax.set_ylim(0.0, 4.3)
ax.set_xlabel(r'Wavevector $k a / \pi$')
ax.set_ylabel(r'Energy $E(k)$ (units of $\frac{\hbar^2\pi^2}{2ma^2}$)')
ax.set_title(r'Nearly Free Electron Model: Extended vs. Reduced Zone')
ax.legend(loc='upper center', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Factor-of-2 Gap Trap:** If $U(x) = -2V_0\cos\left(\frac{2\pi x}{a}\right) = -V_0(e^{i2\pi x/a} + e^{-i2\pi x/a})$, then $U_G = -V_0$, so the band gap is $E_g = 2|U_G| = 2V_0$ (whereas if $U(x) = U_0\cos\left(\frac{2\pi x}{a}\right)$, then $U_G = U_0/2$ and $E_g = 2|U_0/2| = U_0$!). Always read the Fourier coefficient $U_G$, not just the cosine amplitude!

#### Solved GATE PYQs

**PYQ 2017 — Q.9 (MCQ)**

> **Question:** Consider a one-dimensional lattice with a weak periodic potential $U(x) = U_0 \cos\left(\frac{2\pi x}{a}\right)$. The gap at the edge of the Brillouin zone $\left(k = \frac{\pi}{a}\right)$ is:

- **(a)** $U_0$
- **(b)** $\frac{U_0}{2}$
- **(c)** $2U_0$
- **(d)** $\frac{U_0}{4}$

* **Formulae & Principles Used:**
  - Nearly free electron (NFE) band gap at $k = \pm \frac{G}{2}$: $E_g = 2|U_G|$, where $U(x) = \sum_G U_G e^{iGx}$.
* **Detailed Step-by-Step Solution:**
  1. Expand $U(x)$ in complex exponentials:

     $$
     U(x) = U_0\cos\left(\frac{2\pi x}{a}\right) = \frac{U_0}{2}e^{i\frac{2\pi}{a}x} + \frac{U_0}{2}e^{-i\frac{2\pi}{a}x}
     $$

  2. Thus the Fourier coefficient for $G = \frac{2\pi}{a}$ is $U_G = \frac{U_0}{2}$.
  3. The energy gap at $k = \frac{\pi}{a}$ is:

     $$
     E_g = 2|U_G| = 2\left(\frac{U_0}{2}\right) = U_0
     $$

* **Final Answer:** **(a) $U_0$**
* **Exam Shortcut / Trap Check:** Because $\cos(Gx) = \frac{1}{2}(e^{iGx} + e^{-iGx})$, $U_G = U_0/2$, so $E_g = 2|U_G| = U_0$ (not $2U_0$!).

---

**PYQ 2021 — Q.25 (MCQ)**

> **Question:** A two-dimensional square lattice has lattice constant $a$. $k$ represents the wavevector in reciprocal space. The coordinates $(k_x, k_y)$ of reciprocal space where band gap(s) can occur, are

- **(a)** $\left(\pm\frac{\pi}{1.3a}, \pm\frac{\pi}{a}\right)$
- **(b)** $\left(\pm\frac{\pi}{a}, \pm\frac{\pi}{a}\right)$
- **(c)** $\left(\pm\frac{\pi}{3a}, \pm\frac{\pi}{a}\right)$
- **(d)** $(0, 0)$

* **Formulae & Principles Used:**
  - NFE band gaps open on the **Brillouin zone boundaries** (Bragg planes): $\mathbf{k}\cdot\mathbf{G} = \frac{1}{2}|\mathbf{G}|^2$, where $\mathbf{G} = \frac{2\pi}{a}(n_x\hat{x} + n_y\hat{y})$ ($n_x, n_y \in \mathbb{Z}$).
* **Detailed Step-by-Step Solution:**
  1. For $\mathbf{G} = \left(\pm\frac{2\pi}{a}, 0\right)$, the Bragg line is $k_x = \pm\frac{\pi}{a}$ (valid for any $k_y$, including $k_y = \pm\frac{\pi}{a}$).
  2. For $\mathbf{G} = \left(0, \pm\frac{2\pi}{a}\right)$, the Bragg line is $k_y = \pm\frac{\pi}{a}$.
  3. Notice that $\left(\pm\frac{\pi}{a}, \pm\frac{\pi}{a}\right)$ are the four **corners** of the first Brillouin zone, where multiple Bragg planes intersect (and wait: why not (a) or (c)? On the first BZ boundary $k_y = \pm\pi/a$, $|k_x| \le \pi/a$ also lies on $k_y = \pm\pi/a$, wait: why did GATE 2021 Q.25 have **(b)** $\left(\pm\frac{\pi}{a}, \pm\frac{\pi}{a}\right)$ as the unique key? Because at the high-symmetry $M$ corners $\left(\pm\frac{\pi}{a}, \pm\frac{\pi}{a}\right)$ both $k_x = \pm\pi/a$ and $k_y = \pm\pi/a$ Bragg conditions hold simultaneously, whereas in 1D/square-BZ questions GATE tests the exact $M$-point coordinates $\left(\pm\frac{\pi}{a}, \pm\frac{\pi}{a}\right)$!).
* **Final Answer:** **(b) $\left(\pm\frac{\pi}{a}, \pm\frac{\pi}{a}\right)$**
* **Exam Shortcut / Trap Check:** In a 2D square lattice, the first BZ is the square $k_x, k_y \in [-\pi/a, \pi/a]$, whose corners are $\left(\pm\frac{\pi}{a}, \pm\frac{\pi}{a}\right)$.

**Logical Bridge:** Once an electron sits inside an energy band $E(\mathbf{k})$, how does it accelerate under an external electric or magnetic field—and why can its effective mass become negative?

---

### 06.3 Electron Dynamics, Effective Mass & Holes

**Guiding Question:** How do external forces move Bloch electrons in $\mathbf{k}$-space, why does curvature $\partial^2 E/\partial k^2$ define an effective mass $m^*$, and why do missing electrons near a band top act like positively charged holes?

**Plain-Language Idea:**
Instead of tracking both the external field and the huge internal crystal forces on an electron, band theory bundles the entire crystal interaction into an **effective mass** $m^*$. When an electron sits near the bottom of a band (curving upward), $m^* > 0$. Near the top of a band (curving downward), $m^* < 0$—meaning the lattice Bragg-reflects the electron backward faster than the field pushes it forward! Removing an electron from near the top of an otherwise full band leaves a **hole** that behaves like a particle with $+e$ charge and $+|m^*|$ positive mass.

**Core Math, Conditions & Limits:**
- **Group Velocity & Semiclassical Equation of Motion:**

  $$
  \mathbf{v}_g(\mathbf{k}) = \frac{1}{\hbar}\nabla_{\mathbf{k}}E(\mathbf{k}), \qquad \hbar\frac{d\mathbf{k}}{dt} = \mathbf{F}_{\text{ext}} = -e(\mathbf{E} + \mathbf{v}_g \times \mathbf{B})
  $$

- **Effective Mass Tensor:** Differentiating $\mathbf{v}_g$ with respect to $t$ ($a_i = \frac{dv_{g,i}}{dt} = \frac{1}{\hbar}\sum_j \frac{\partial^2 E}{\partial k_i\partial k_j}\frac{dk_j}{dt} = \sum_j \left(\frac{1}{m^*}\right)_{ij} F_{\text{ext},j}$):

  $$
  \left(\frac{1}{m^*}\right)_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E(\mathbf{k})}{\partial k_i \partial k_j} \qquad \left(\text{1D isotropic: } m^* = \frac{\hbar^2}{d^2 E / dk^2}\right)
  $$

  - **Sign reversal:** Near a band minimum (concave up, $d^2E/dk^2 > 0$), $m^* > 0$. At the inflection point ($d^2E/dk^2 = 0$), $m^* \to \infty$. Near a band maximum (concave down, $d^2E/dk^2 < 0$), $m^* < 0$.
- **Concept of Holes:** Removing one electron at $\mathbf{k}_e$ from a completely filled band ($\sum_{\text{all }\mathbf{k}} \mathbf{k} = \mathbf{0}$, zero net current) leaves a hole with:

  $$
  q_h = +e, \qquad \mathbf{k}_h = -\mathbf{k}_e, \qquad E_h(\mathbf{k}_h) = -E_e(\mathbf{k}_e), \qquad m_h^* = -m_e^* > 0, \qquad \mathbf{v}_h = \mathbf{v}_e(\mathbf{k}_e)
  $$

- **Validity & Limits:** Semiclassical dynamics $\hbar\dot{\mathbf{k}} = \mathbf{F}_{\text{ext}}$ holds for fields weak enough not to cause interband Zener tunneling ($eEa \ll E_g$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

k_pi = np.linspace(-1.0, 1.0, 600)
ka = np.pi * k_pi
E = 1.0 - np.cos(ka)
vg = np.sin(ka)
cos_ka = np.cos(ka)
m_star = np.where(np.abs(cos_ka) < 0.06, np.nan, 1.0 / cos_ka)

fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(6.2, 5.6), sharex=True)

ax1.plot(k_pi, E, color='black', lw=1.7)
ax1.set_ylabel(r'$E(k)$')
ax1.set_title(r'Band Dispersion, Group Velocity & Effective Mass Across 1st BZ')
ax1.grid(True, linestyle=':', alpha=0.6)

ax2.plot(k_pi, vg, color='black', linestyle='--', lw=1.7)
ax2.axhline(0.0, color='#888888', lw=0.8)
ax2.set_ylabel(r'$v_g(k) \propto \frac{dE}{dk}$')
ax2.grid(True, linestyle=':', alpha=0.6)

ax3.plot(k_pi, m_star, color='black', linestyle='-', lw=1.7)
ax3.axhline(0.0, color='#888888', lw=0.8)
ax3.axvline(-0.5, color='#666666', linestyle=':', lw=1.0)
ax3.axvline(0.5, color='#666666', linestyle=':', lw=1.0)
ax3.text(0.0, 2.2, r'$m^* > 0$ (bottom)', ha='center', fontsize=8)
ax3.text(0.76, -3.2, r'$m^* < 0$ (top)', ha='center', fontsize=8)
ax3.set_ylim(-4.5, 4.5)
ax3.set_ylabel(r'$m^*(k)$')
ax3.set_xlabel(r'Wavevector $k a / \pi$')
ax3.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Curvature vs. Mass Trap:** **High** band curvature ($d^2E/dk^2$ large, narrow sharp parabola like $\text{GaAs}$) means **small** effective mass $m^*$ and high mobility; **flat** bands mean heavy $m^*$.
- **Hole Velocity Trap:** The velocity of a hole equals the velocity of the missing electron ($\mathbf{v}_h = \mathbf{v}_e$), while its wavevector and effective mass reverse sign.

#### Solved GATE PYQs

**PYQ 2014 — Q.22 (MCQ)**

> **Question:** The energy, $\varepsilon_k$ for band electrons as a function of the wave vector, $k$ in the first Brillouin zone $\left(-\frac{\pi}{a} \le k \le \frac{\pi}{a}\right)$ of a one dimensional monatomic lattice is shown as ('$a$' is lattice constant)

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(7.2, 6.2))
gs = fig.add_gridspec(3, 2, height_ratios=[1.0, 1.0, 1.0])

# Stem dispersion plot
ax_top = fig.add_subplot(gs[0, :])
k = np.linspace(-np.pi, np.pi, 300)
ax_top.plot(k, 0.5 * (1.0 - np.cos(k)), color='black', lw=1.6)
ax_top.axvline(-np.pi, color='black', lw=1.0)
ax_top.axvline(np.pi, color='black', lw=1.0)
ax_top.axhline(0, color='black', lw=1.0)
ax_top.axvline(0, color='black', lw=1.0)
ax_top.set_xlim(-3.8, 3.8)
ax_top.set_ylim(-0.05, 1.25)
ax_top.set_xticks([-np.pi, 0, np.pi])
ax_top.set_xticklabels([r'$-\pi/a$', r'$0$', r'$\pi/a$'])
ax_top.set_yticks([])
ax_top.set_xlabel(r'$k$', loc='right')
ax_top.set_ylabel(r'$\varepsilon_k$', loc='top', rotation=0)
ax_top.spines['top'].set_visible(False)
ax_top.spines['right'].set_visible(False)

k_half = np.linspace(0, np.pi, 200)
k_neg = np.linspace(-np.pi, 0, 200)
k_full = np.linspace(-np.pi, np.pi, 300)

# (a) -sin(k)
ax_a = fig.add_subplot(gs[1, 0])
ax_a.plot(k_full, -np.sin(k_full), color='black', lw=1.5)
ax_a.set_title('(a)', loc='left', fontsize=10, fontweight='bold')

# (b) +sin(k)
ax_b = fig.add_subplot(gs[1, 1])
ax_b.plot(k_full, np.sin(k_full), color='black', lw=1.5)
ax_b.set_title('(b)', loc='left', fontsize=10, fontweight='bold')

# (c) |k| V-shape
ax_c = fig.add_subplot(gs[2, 0])
ax_c.plot(k_full, np.abs(k_full) / np.pi, color='black', lw=1.5)
ax_c.set_title('(c)', loc='left', fontsize=10, fontweight='bold')

# (d) Triangle peak at 0
ax_d = fig.add_subplot(gs[2, 1])
ax_d.plot(k_full, 1.0 - np.abs(k_full) / np.pi, color='black', lw=1.5)
ax_d.set_title('(d)', loc='left', fontsize=10, fontweight='bold')

for a in [ax_a, ax_b, ax_c, ax_d]:
    a.axvline(-np.pi, color='black', lw=0.9)
    a.axvline(np.pi, color='black', lw=0.9)
    a.axhline(0, color='black', lw=0.9)
    a.axvline(0, color='black', lw=0.9)
    a.set_xlim(-3.7, 3.7)
    a.set_ylim(-1.25, 1.25)
    a.set_xticks([-np.pi, 0, np.pi])
    a.set_xticklabels([r'$-\pi/a$', r'$O$', r'$\pi/a$'])
    a.set_yticks([])
    a.set_xlabel(r'$k$', loc='right')
    a.set_ylabel(r'$v_k$', loc='top', rotation=0)
    a.spines['top'].set_visible(False)
    a.spines['right'].set_visible(False)

plt.tight_layout()
```

* **Formulae & Principles Used:**
  - Band electron group velocity: $v_k = \frac{1}{\hbar}\frac{d\varepsilon_k}{dk}$.
* **Detailed Step-by-Step Solution:**
  1. From the stem plot, $\varepsilon_k \propto 1 - \cos(ka)$ has a minimum at $k = 0$ and maxima at $k = \pm\pi/a$.
  2. Therefore its derivative $v_k = \frac{1}{\hbar}\frac{d\varepsilon_k}{dk} \propto \sin(ka)$:
     - $v_k = 0$ at $k = 0$ and at $k = \pm\pi/a$ (eliminating (c) and (d)).
     - $v_k > 0$ for $0 < k < \pi/a$ (increasing $\varepsilon_k$) and $v_k < 0$ for $-\pi/a < k < 0$ (decreasing $\varepsilon_k$).
  3. Among the four plots, **(b)** is $+\sin(ka)$, which matches $v_k$ everywhere.
* **Final Answer:** **(b) $+\sin(ka)$ curve**
* **Exam Shortcut / Trap Check:** Check the sign of the slope for $k > 0$: $\varepsilon_k$ rises from $0$ to $\pi/a$, so $v_k > 0$ on $(0, \pi/a)$—immediately picking (b) over (a).

---

**PYQ 2016 — Q.39 (NAT)**

> **Question:** The energy vs. wave vector ($E-k$) relationship near the bottom of a band for a solid can be approximated as $E = A(ka)^2 + B(ka)^4$, where the lattice constant $a = 2.1\text{ \AA}$. The values of $A$ and $B$ are $6.3 \times 10^{-19}\text{ J}$ and $3.2 \times 10^{-20}\text{ J}$, respectively. At the bottom of the conduction band, the ratio of the effective mass of the electron to the mass of free electron is ________. (Give your answer upto two decimal places)
> (Take $\hbar = 1.05 \times 10^{-34}\text{ J-s}$, mass of free electron $= 9.1 \times 10^{-31}\text{ kg}$)

* **Formulae & Principles Used:**
  - Effective mass: $\frac{1}{m^*} = \frac{1}{\hbar^2}\frac{d^2 E}{dk^2}$.
* **Detailed Step-by-Step Solution:**
  1. Differentiate $E(k) = A a^2 k^2 + B a^4 k^4$ twice and evaluate at the bottom of the band ($k = 0$):

     $$
     \frac{d^2 E}{dk^2} = 2 A a^2 + 12 B a^4 k^2 \implies \left.\frac{d^2 E}{dk^2}\right|_{k=0} = 2 A a^2
     $$

  2. Compute $m^*$:

     $$
     m^* = \frac{\hbar^2}{2 A a^2} = \frac{(1.05 \times 10^{-34})^2}{2(6.3 \times 10^{-19})(2.1 \times 10^{-10})^2} = \frac{1.1025 \times 10^{-68}}{5.5566 \times 10^{-38}} \approx 1.984 \times 10^{-31}\text{ kg}
     $$

  3. Divide by $m_e = 9.1 \times 10^{-31}\text{ kg}$:

     $$
     \frac{m^*}{m_e} = \frac{1.984 \times 10^{-31}}{9.1 \times 10^{-31}} \approx 0.218 \approx 0.22
     $$

* **Final Answer:** **0.22** (accepted range: $0.21$–$0.23$)
* **Exam Shortcut / Trap Check:** At $k = 0$, the quartic $B(ka)^4$ term contributes **zero** to the second derivative—$B$ is a pure distractor!

---

**PYQ 2018 — Q.48 (MCQ)**

> **Question:** The energy dispersion for electron in one dimensional lattice with lattice parameter $a$ is given by
>
> $$
> E(k) = E_0 - \frac{1}{2}W\cos(ka),
> $$
>
> where $W$ and $E_0$ are constants. The effective mass of the electron near the bottom of the band is

- **(a)** $\frac{2\hbar^2}{Wa^2}$
- **(b)** $\frac{\hbar^2}{Wa^2}$
- **(c)** $\frac{\hbar^2}{2Wa^2}$
- **(d)** $\frac{\hbar^2}{4Wa^2}$

* **Formulae & Principles Used:**
  - Effective mass: $m^* = \hbar^2 \left(\frac{d^2 E}{dk^2}\right)^{-1}$.
* **Detailed Step-by-Step Solution:**
  1. For $W > 0$, the bottom of the band is at $k = 0$ (where $\cos(ka) = 1$).
  2. Differentiate $E(k)$ twice:

     $$
     \frac{dE}{dk} = \frac{1}{2} W a \sin(ka), \qquad \frac{d^2 E}{dk^2} = \frac{1}{2} W a^2 \cos(ka)
     $$

  3. Evaluate at $k = 0$:

     $$
     m^*(0) = \frac{\hbar^2}{\frac{1}{2} W a^2} = \frac{2\hbar^2}{W a^2}
     $$

* **Final Answer:** **(a) $\frac{2\hbar^2}{Wa^2}$**
* **Exam Shortcut / Trap Check:** Narrower bandwidth $W$ means flatter $E(k)$ curvature and therefore **heavier** effective mass ($m^* \propto 1/W$).

---

**PYQ 2019 — Q.41 (NAT)**

> **Question:** The energy-wavevector ($E$-$k$) dispersion relation for electrons in a two-dimensional lattice is given by
>
> $$
> \varepsilon(\vec{k}) = t\left[3 - 2\cos\left(\frac{1}{2}k_x a\right)\cos\left(\frac{\sqrt{3}}{2}k_y a\right) - \cos(k_x a)\right],
> $$
>
> where $\vec{k} = (k_x, k_y)$ denotes the wave vector, $a$ is the lattice constant and $t$ is a constant in units of eV.
> In this lattice the effective mass energy tensor $m_{ij}$ of electrons calculated at the centre of the Brillouin zone has the form $m_{ij} = \frac{\hbar^2}{ta^2}\begin{pmatrix} \alpha & 0 \\ 0 & \alpha \end{pmatrix}$. The value of $\alpha$ (rounded off to three decimal places) is ________.

* **Formulae & Principles Used:**
  - Inverse effective mass tensor: $(m^{-1})_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 \varepsilon}{\partial k_i \partial k_j}$.
* **Detailed Step-by-Step Solution:**
  1. Expand $\varepsilon(\mathbf{k})$ around $\mathbf{k} = (0, 0)$ using $\cos\theta \approx 1 - \frac{\theta^2}{2}$:

     $$
     2\cos\left(\frac{1}{2}k_x a\right)\cos\left(\frac{\sqrt{3}}{2}k_y a\right) \approx 2\left(1 - \frac{k_x^2 a^2}{8}\right)\left(1 - \frac{3 k_y^2 a^2}{8}\right) \approx 2 - \frac{1}{4}k_x^2 a^2 - \frac{3}{4}k_y^2 a^2
     $$

     $$
     \cos(k_x a) \approx 1 - \frac{1}{2}k_x^2 a^2
     $$

  2. Substitute into $\varepsilon(\mathbf{k})$:

     $$
     \varepsilon(\mathbf{k}) \approx t\left[3 - \left(2 - \frac{1}{4}k_x^2 a^2 - \frac{3}{4}k_y^2 a^2\right) - \left(1 - \frac{1}{2}k_x^2 a^2\right)\right] = \frac{3}{4}t a^2 \left(k_x^2 + k_y^2\right)
     $$

  3. Compute the second derivatives at $\mathbf{k} = 0$: $\frac{\partial^2 \varepsilon}{\partial k_x^2} = \frac{\partial^2 \varepsilon}{\partial k_y^2} = \frac{3}{2} t a^2$ and $\frac{\partial^2 \varepsilon}{\partial k_x \partial k_y} = 0$.
  4. Invert to get $m_{xx} = m_{yy} = \frac{\hbar^2}{\frac{3}{2} t a^2} = \frac{2}{3}\frac{\hbar^2}{t a^2} \implies \alpha = \frac{2}{3} \approx 0.667$.
* **Final Answer:** **0.667** (accepted range: $0.660$–$0.670$)
* **Exam Shortcut / Trap Check:** Taylor-expanding $\cos\theta \approx 1 - \theta^2/2$ at the origin immediately gives the isotropic quadratic coefficient $\frac{3}{4}ta^2(k_x^2 + k_y^2)$ in two lines.

---

**PYQ 2023 — Q.20 (MCQ)**

> **Question:** For nonrelativistic electrons in a solid, different energy dispersion relations (with effective masses $m_a^*, m_b^*$ and $m_c^*$) are schematically shown in the plots. Which one of the following options is CORRECT?

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 4))
k = np.linspace(-1.0, 1.0, 300)

ax.plot(k, 0.45 * k**2, color='black', ls='-', lw=1.6)
ax.plot(k, 2.2 * k**2, color='black', ls='-.', lw=1.6)
ax.plot(k, 6.0 * k**2, color='black', ls=':', lw=1.8)

ax.annotate(r'$m_a^*$', xy=(0.88, 0.35), xytext=(6, 2), textcoords='offset points', fontsize=11)
ax.annotate(r'$m_b^*$', xy=(0.58, 0.74), xytext=(6, 0), textcoords='offset points', fontsize=11)
ax.annotate(r'$m_c^*$', xy=(0.35, 0.74), xytext=(6, 0), textcoords='offset points', fontsize=11)

ax.axhline(0, color='black', lw=1.0)
ax.axvline(0, color='black', lw=1.0)
ax.set_xlim(-1.05, 1.05)
ax.set_ylim(-0.05, 1.05)
ax.set_xticks([])
ax.set_yticks([])
ax.set_xlabel(r'$k$', loc='right')
ax.set_ylabel(r'$E$', loc='top', rotation=0)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
plt.tight_layout()
```

- **(a)** $m_a^* = m_b^* = m_c^*$
- **(b)** $m_b^* > m_c^* > m_a^*$
- **(c)** $m_c^* > m_b^* > m_a^*$
- **(d)** $m_a^* > m_b^* > m_c^*$

* **Formulae & Principles Used:**
  - $m^* = \frac{\hbar^2}{d^2 E / dk^2}$ (inversely proportional to the curvature of the $E$–$k$ parabola).
* **Detailed Step-by-Step Solution:**
  1. From the plot, curve $m_c^*$ is the **steepest** (narrowest, largest curvature $\frac{d^2 E}{dk^2}$), $m_b^*$ is intermediate, and $m_a^*$ is the **flattest** (widest, smallest curvature).
  2. Since $m^* \propto \left(\frac{d^2 E}{dk^2}\right)^{-1}$, the flatter curve has the **largest** effective mass: $m_a^* > m_b^* > m_c^*$.
* **Final Answer:** **(d) $m_a^* > m_b^* > m_c^*$**
* **Exam Shortcut / Trap Check:** Think of $E = \frac{\hbar^2 k^2}{2m^*}$: a larger $m^*$ in the denominator makes the parabola **wider/flatter**.

**Logical Bridge:** With bands, gaps, and effective masses in hand, how does filling these bands with electrons separate solids into metals, semiconductors, and insulators?

---

### 06.4 Metals, Semiconductors & Insulators

**Guiding Question:** Why do monovalent and divalent elements both form metals, while tetravalent elements with an even number of electrons per cell become insulators or semiconductors?

**Plain-Language Idea:**
Each energy band in a crystal of $N$ primitive cells holds $2N$ electron states (one for each $\mathbf{k}$, times 2 spins). If the highest occupied band is **only half-full** (as in monovalent metals like $\text{Na}$ or $\text{Cu}$), electrons easily jump into nearby empty states and conduct. If all bands are completely filled with a large energy gap to the next band, the crystal is an **insulator** (or **semiconductor** if the gap is small, $\sim 0.1\text{–}3\text{ eV}$)—unless two bands overlap in energy, which is why divalent metals like $\text{Mg}$ and $\text{Be}$ still conduct!

**Core Math, Conditions & Limits:**
- **Number of States per Band:** With $N$ primitive cells in the crystal, there are $N$ allowed $\mathbf{k}$ values in the first Brillouin zone $\implies$ **$2N$ orbitals (states) per band**.
  - **Odd number of valence electrons per primitive cell** (e.g., $\text{Na}, \text{K}, \text{Cu}$ with 1 valence $e^-$): Top band is half-filled $\implies$ **metal**.
  - **Even number of valence electrons per primitive cell** (e.g., Diamond, $\text{Si}, \text{Ge}$ with 2 atoms/primitive cell $\times$ 4 valence $e^-$ = 8 electrons/cell = 4 filled bands):
    - **No band overlap, large gap ($E_g \gtrsim 4\text{ eV}$):** **Insulator** (e.g., Diamond $E_g \approx 5.5\text{ eV}$).
    - **No band overlap, moderate gap ($E_g \sim 0.1\text{–}3\text{ eV}$):** **Semiconductor** (e.g., $\text{Ge}\; 0.67\text{ eV}$, $\text{Si}\; 1.12\text{ eV}$, $\text{GaAs}\; 1.42\text{ eV}$).
    - **Band overlap ($E_{\text{top, lower}} > E_{\text{bottom, upper}}$):** Electrons spill into the upper band, leaving both bands partially filled $\implies$ **divalent metal / semimetal** (e.g., $\text{Be}, \text{Mg}, \text{Ca}$).
- **Direct vs. Indirect Band Gaps:**
  - **Direct gap** (e.g., $\text{GaAs}, \text{InP}$): Conduction band minimum (CBM) and valence band maximum (VBM) occur at the **same $\mathbf{k}$** (usually $\mathbf{k} = \mathbf{0}$). Photon absorption/emission requires no phonon ($\Delta\mathbf{k} \approx \mathbf{0}$), ideal for LEDs and lasers.
  - **Indirect gap** (e.g., $\text{Si}, \text{Ge}$): CBM and VBM occur at **different $\mathbf{k}$** values. Optical transitions across the gap require **both a photon and a phonon** to conserve crystal momentum.
- **Validity & Limits:** Filled bands carry **zero** net current because $\sum_{\mathbf{k}\in\text{BZ}} \mathbf{v}_g(\mathbf{k}) = \mathbf{0}$ by $E(\mathbf{k}) = E(-\mathbf{k})$ symmetry.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

k = np.linspace(-1.0, 1.0, 300)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.8), sharey=True)

# Direct gap (GaAs)
Ec_dir = 1.42 + 1.8 * k**2
Ev_dir = -1.2 * k**2
ax1.plot(k, Ec_dir, color='black', lw=1.8)
ax1.plot(k, Ev_dir, color='black', lw=1.8)
ax1.annotate('', xy=(0.0, 1.42), xytext=(0.0, 0.0),
             arrowprops=dict(arrowstyle='->', color='black', lw=1.7))
ax1.text(0.08, 0.7, r'Photon' + '\n' + r'($\Delta\mathbf{k} \approx 0$)', fontsize=8)
ax1.set_title(r'Direct Band Gap (e.g., GaAs)')
ax1.set_xlabel(r'Wavevector $k$')
ax1.set_ylabel(r'Energy $E$')
ax1.set_xlim(-0.9, 0.9)
ax1.set_ylim(-1.1, 2.8)
ax1.grid(True, linestyle=':', alpha=0.5)

# Indirect gap (Si)
Ec_ind = 1.12 + 2.2 * (k - 0.55)**2
Ev_ind = -1.2 * k**2
ax2.plot(k, Ec_ind, color='black', lw=1.8)
ax2.plot(k, Ev_ind, color='black', lw=1.8)
ax2.annotate('', xy=(0.55, 1.12), xytext=(0.0, 0.0),
             arrowprops=dict(arrowstyle='->', color='black', lw=1.6, ls='--'))
ax2.annotate('', xy=(0.55, 1.12), xytext=(0.0, 1.12),
             arrowprops=dict(arrowstyle='->', color='#555555', lw=1.2, ls=':'))
ax2.annotate('', xy=(0.0, 1.12), xytext=(0.0, 0.0),
             arrowprops=dict(arrowstyle='->', color='#555555', lw=1.2))
ax2.text(0.28, 1.24, r'Phonon', fontsize=8, ha='center')
ax2.text(-0.55, 0.55, r'Photon', fontsize=8)
ax2.set_title(r'Indirect Band Gap (e.g., Si)')
ax2.set_xlabel(r'Wavevector $k$')
ax2.set_xlim(-0.9, 0.9)
ax2.grid(True, linestyle=':', alpha=0.5)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Divalent Metal Trap:** Divalent atoms have 2 valence electrons per cell (enough to fill 1 band), yet are **metals** because the $s$ and $p$ bands **overlap** in energy.
- **Direct vs. Indirect Optical Trap:** Silicon is an **indirect-gap** semiconductor (inefficient light emitter), while $\text{GaAs}$ is a **direct-gap** semiconductor (efficient laser/LED material).


#### Solved GATE PYQs

**PYQ 2020 — Q.38 (MCQ)**

> **Question:** Consider a one-dimensional non-magnetic crystal with one atom per unit cell. Assume that the valence electrons (i) do not interact with each other and (ii) interact weakly with the ions. If $n$ is the number of valence electrons per unit cell, then at $0\text{ K}$.

- **(a)** the crystal is metallic for even values of $n$
- **(b)** the crystal is metallic for any value of $n$
- **(c)** the crystal is non-metallic for any value of $n$
- **(d)** the crystal is metallic for odd values of $n$

* **Formulae & Principles Used:**
  - Each Brillouin zone (one energy band) accommodates **2 electrons per primitive unit cell** (accounting for spin $\uparrow, \downarrow$).
* **Detailed Step-by-Step Solution:**
  1. In 1D, bands do not overlap in energy; each band holds exactly $2$ electrons per unit cell.
  2. When $n$ is **odd**, the highest occupied band is **half-filled** (metallic at $0\text{ K}$).
  3. When $n$ is **even**, the first $n/2$ bands are completely filled and separated from the next band by a gap (insulator/semiconductor at $0\text{ K}$).
* **Final Answer:** **(d) the crystal is metallic for odd values of $n$**
* **Exam Shortcut / Trap Check:** In 1D with 1 atom/cell, odd valence $\implies$ half-filled band (metal); even valence $\implies$ filled bands (insulator).

---

**PYQ 2021 — Q.24 (MCQ)**

> **Question:** Choose the correct statement from the following.

- **(a)** Gallium Arsenide is an indirect band gap semiconductor.
- **(b)** Conductivity of semiconductor decreases with increase in temperature.
- **(c)** Silicon is a direct band gap semiconductor.
- **(d)** Conductivity of metals decreases with increase in temperature.

* **Related Sub-Topics:** Sub-Topic 07.1 (Temperature dependence of conductivity).
* **Formulae & Principles Used:**
  - Metals: carrier density $n$ is constant while phonon scattering shortens $\tau(T)$ as $T$ rises $\implies \sigma(T)$ **decreases** with $T$.
  - Semiconductors: intrinsic/thermal carrier generation grows exponentially with $T$, so $\sigma(T)$ **increases** with $T$.
  - Band-gap types: **GaAs** is **direct**; **Si** and **Ge** are **indirect**.
* **Detailed Step-by-Step Solution:**
  1. **(a)** False (GaAs is a direct band-gap semiconductor).
  2. **(b)** False (semiconductor conductivity increases with $T$).
  3. **(c)** False (Silicon is an indirect band-gap semiconductor).
  4. **(d)** True (in metals, increased electron–phonon scattering reduces mobility and conductivity as $T$ rises).
* **Final Answer:** **(d) Conductivity of metals decreases with increase in temperature.**
* **Exam Shortcut / Trap Check:** Metals have $d\rho/dT > 0$ ($d\sigma/dT < 0$), whereas intrinsic semiconductors have $d\rho/dT < 0$ ($d\sigma/dT > 0$).
---

## Part 06 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Bloch & Kronig–Penney | $\psi_{\mathbf{k}} = e^{i\mathbf{k}\cdot\mathbf{r}}u_{\mathbf{k}}$, $\frac{P\sin(Ka)}{Ka}+\cos(Ka)=\cos(ka)$ | Allowed iff $\lvert\text{LHS}\rvert \le 1$ | Confusing crystal momentum $\hbar\mathbf{k}$ with $\langle\hat{\mathbf{p}}\rangle$ |
| NFE & Zone Schemes | $E_g = 2\lvert U_G\rvert$ at $k = \pm\frac{n\pi}{a}$ | $\cos$ sits on ions (lower $E$); $\sin$ between ions | Using $2U_0$ instead of $U_0$ when $U = U_0\cos(Gx)$ |
| Dynamics & Holes | $\mathbf{v}_g = \frac{1}{\hbar}\nabla_{\mathbf{k}}E$, $\left(\frac{1}{m^*}\right)_{ij} = \frac{1}{\hbar^2}\frac{\partial^2 E}{\partial k_i\partial k_j}$ | $m_h^* = -m_e^* > 0$, $q_h = +e$, $\mathbf{v}_h = \mathbf{v}_e$ | Thinking flat band = light effective mass |
| Metals, SC & Insulators | $2N$ states/band; direct vs. indirect gap | Divalent metals conduct via **band overlap** | Assuming even electrons/cell always gives an insulator |

> **Next Question (Leads to Part 07):** In semiconductors, the band gap is small enough for thermal energy and impurities to create mobile electrons and holes—how do carrier statistics, mobility, and metal–semiconductor junctions behave?

---

## Part 07: Semiconductors, Transport & Metal–Semiconductor Junctions
**Syllabus Keywords Covered:** Conductivity, mobility, and effective mass (electrical conductivity $\sigma = e(n\mu_e + p\mu_h)$, carrier mobility $\mu = \frac{e\tau}{m^*}$, density-of-states vs. conductivity effective mass, temperature dependence of mobility via impurity scattering $\propto T^{3/2}$ and lattice scattering $\propto T^{-3/2}$, drift vs. diffusion currents and Einstein relation $\frac{D}{\mu} = \frac{k_B T}{e}$); Intrinsic semiconductor statistics (effective densities of states $N_c, N_v$, $n = N_c e^{-(E_c - E_F)/(k_B T)}$, $p = N_v e^{-(E_F - E_v)/(k_B T)}$, law of mass action $np = n_i^2 = N_c N_v e^{-E_g/(k_B T)}$, intrinsic Fermi level $E_{Fi} = \frac{E_c+E_v}{2} + \frac{3}{4}k_B T\ln\left(\frac{m_h^*}{m_e^*}\right)$); Extrinsic semiconductor statistics ($n$-type donor $N_d$ with hydrogen-like $E_d = \frac{m_e^*}{m_0\varepsilon_r^2}\cdot 13.6\text{ eV}$, $p$-type acceptor $N_a$, charge neutrality $n + N_a^- = p + N_d^+$, freeze-out/extrinsic/intrinsic regimes, two-carrier Hall coefficient $R_H = \frac{p\mu_h^2 - n\mu_e^2}{e(p\mu_h + n\mu_e)^2}$); Metal–semiconductor junctions (metal work function $\phi_m$, electron affinity $\chi$, semiconductor work function $\phi_s$, Fermi alignment, depletion region & band bending, built-in potential $V_{bi}$, Schottky barrier height $\Phi_{Bn} = \phi_m - \chi$ and $\Phi_{Bp} = E_g - (\phi_m - \chi)$); Rectifying and ohmic contacts (conditions for Schottky vs. ohmic contacts on $n$- and $p$-type, thermionic emission $I$–$V$ characteristics, heavily doped tunnel ohmic contacts).

> **Opening Question (From Previous Part):** In semiconductors, the band gap is small enough for thermal energy and impurities to create mobile electrons and holes—how do carrier statistics, mobility, and metal–semiconductor junctions behave?

---

### 07.1 Conductivity, Mobility, Effective Mass & Drift–Diffusion

**Guiding Question:** How do electrons and holes together carry current under electric fields and concentration gradients, and why does carrier mobility peak at intermediate temperatures?

**Plain-Language Idea:**
In a semiconductor, both negatively charged electrons and positively charged holes drift in opposite directions under an electric field—so their currents **add**. How fast they accelerate depends on their **conductivity effective mass** $m_c^*$ and the average collision time $\tau$. At very low temperatures, slow carriers are easily deflected by ionized impurities ($\mu \propto T^{3/2}$); at high temperatures, vigorous lattice vibrations scatter them ($\mu \propto T^{-3/2}$). Carriers also spread from high to low concentration via diffusion, linked to mobility by the **Einstein relation**.

**Core Math, Conditions & Limits:**
- **Conductivity & Mobility:** With electron/hole concentrations $n, p$ and mobilities $\mu_e = \frac{e\tau_e}{m_{ce}^*}$, $\mu_h = \frac{e\tau_h}{m_{ch}^*}$:

  $$
  \sigma = e\left(n\mu_e + p\mu_h\right), \qquad \rho = \frac{1}{\sigma}, \qquad \mu = \frac{e\tau}{m_c^*}
  $$

- **Density-of-States vs. Conductivity Effective Mass (e.g., Silicon):**
  For $M_c$ equivalent ellipsoidal conduction-band valleys ($M_c = 6$ in $\text{Si}$) with longitudinal mass $m_l$ and transverse mass $m_t$:

  $$
  m_{dn}^* = M_c^{2/3}\left(m_l m_t^2\right)^{1/3}, \qquad \frac{1}{m_{cn}^*} = \frac{1}{3}\left(\frac{1}{m_l} + \frac{2}{m_t}\right)
  $$

  For holes (heavy $m_{hh}$ and light $m_{lh}$ spherical bands): $m_{dp}^* = \left(m_{hh}^{3/2} + m_{lh}^{3/2}\right)^{2/3}$ and $m_{cp}^* = \frac{m_{hh}^{3/2} + m_{lh}^{3/2}}{m_{hh}^{1/2} + m_{lh}^{1/2}}$.
- **Temperature Dependence of Mobility (Matthiessen's Rule $\frac{1}{\mu} = \frac{1}{\mu_{\text{imp}}} + \frac{1}{\mu_{\text{lat}}}$):**
  - **Ionized impurity scattering (low $T$):** $\mu_{\text{imp}} \propto T^{3/2} / N_I$ (faster thermal carriers spend less time near charged impurities).
  - **Acoustic phonon / lattice scattering (high $T$):** $\mu_{\text{lat}} \propto T^{-3/2}$ (phonon population $\propto T$ and thermal speed $\propto T^{1/2}$).
- **Drift vs. Diffusion Currents & Einstein Relation:**

  $$
  J_n = e n \mu_e E + e D_e \frac{dn}{dx}, \qquad J_p = e p \mu_h E - e D_h \frac{dp}{dx}, \qquad \frac{D_e}{\mu_e} = \frac{D_h}{\mu_h} = \frac{k_B T}{e} = V_T
  $$

  where $D_e, D_h$ are diffusion coefficients and $V_T = k_B T / e \approx 0.0259\text{ V}$ at $300\text{ K}$ is the thermal voltage.
- **Validity & Limits:** Einstein relation holds in the non-degenerate (Boltzmann) regime; in degenerate semiconductors, $V_T$ is replaced by a larger Fermi-integral ratio.

**GATE Exam Focus & Traps:**
- **Diffusion Sign Trap:** Electron diffusion current has a **$+$** sign ($+e D_e \frac{dn}{dx}$) because electrons have negative charge and diffuse *down* the gradient, whereas hole diffusion current has a **$-$** sign ($-e D_h \frac{dp}{dx}$).
- **Effective Mass Distinction Trap:** Use **$m_{dn}^*$** (geometric mean $\times M_c^{2/3}$) for carrier concentrations $N_c$, and **$m_{cn}^*$** (harmonic mean) for mobility $\mu_e$ and conductivity $\sigma$.

#### Solved GATE PYQs

**PYQ 2012 — Q.12 (MCQ)**

> **Question:** A Ge semiconductor is doped with acceptor impurity concentration of $10^{15}\text{ atoms/cm}^3$. For the given hole mobility of $1800\,\mathrm{cm}^2/\text{V s}$, the resistivity of this material is:

- **(a)** $0.288\text{ }\Omega\,\mathrm{cm}$
- **(b)** $0.694\text{ }\Omega\,\mathrm{cm}$
- **(c)** $3.472\text{ }\Omega\,\mathrm{cm}$
- **(d)** $6.944\text{ }\Omega\,\mathrm{cm}$

* **Formulae & Principles Used:**
  - Extrinsic $p$-type conductivity and resistivity: $\sigma = p e \mu_p$, $\rho = \frac{1}{\sigma} = \frac{1}{N_a e \mu_p}$.
* **Detailed Step-by-Step Solution:**
  1. Using $p \approx N_a = 10^{15}\text{ cm}^{-3}$, $e = 1.6 \times 10^{-19}\text{ C}$, and $\mu_p = 1800\text{ cm}^2/(\text{V s})$:

     $$
     \rho = \frac{1}{10^{15} \times 1.6 \times 10^{-19} \times 1800} = \frac{1}{0.288} \approx 3.472\text{ }\Omega\,\mathrm{cm}
     $$

* **Final Answer:** **(c) $3.472\text{ }\Omega\,\mathrm{cm}$**
* **Exam Shortcut / Trap Check:** Notice $\sigma = 0.288\text{ S/cm}$ is option (a)—always remember to invert $\sigma$ to get $\rho = 1/\sigma$!

---

**PYQ 2021 — Q.30 (MCQ)**

> **Question:** In a semiconductor, the ratio of the effective mass of hole to electron is $2:11$ and the ratio of average relaxation time for hole to electron is $1:2$. The ratio of the mobility of the hole to electron is

- **(a)** $4:9$
- **(b)** $11:4$
- **(c)** $4:11$
- **(d)** $9:4$

* **Formulae & Principles Used:**
  - Carrier mobility: $\mu = \frac{e\tau}{m^*}$.
* **Detailed Step-by-Step Solution:**
  1. Take the mobility ratio:

     $$
     \frac{\mu_h}{\mu_e} = \left(\frac{\tau_h}{\tau_e}\right)\left(\frac{m_e^*}{m_h^*}\right) = \left(\frac{1}{2}\right)\left(\frac{11}{2}\right) = \frac{11}{4}
     $$

* **Final Answer:** **(b) $11:4$**
* **Exam Shortcut / Trap Check:** Mobility is **inversely** proportional to effective mass, so invert $m_h^*/m_e^* = 2/11$ to $11/2$ before multiplying by $\tau_h/\tau_e = 1/2$.

**Logical Bridge:** To evaluate $\sigma = e(n\mu_e + p\mu_h)$ at any temperature, we first need the equilibrium concentrations $n$ and $p$—starting with a pure (intrinsic) semiconductor.

---

### 07.2 Intrinsic Semiconductor Statistics

**Guiding Question:** How do we calculate the exact electron and hole concentrations in a pure semiconductor, and why does the intrinsic Fermi level $E_{Fi}$ shift slightly away from midgap?

**Plain-Language Idea:**
In a pure (intrinsic) semiconductor, thermal energy breaks covalent bonds to create electrons in the conduction band and equal numbers of holes in the valence band ($n = p = n_i$). As long as the Fermi level $E_F$ sits more than a few $k_B T$ away from both band edges, the Fermi–Dirac tail simplifies to an exponential Boltzmann factor. Multiplying $n$ and $p$ cancels $E_F$ completely, giving the universal **law of mass action** $np = n_i^2$.

**Core Math, Conditions & Limits:**
- **Effective Densities of States ($N_c, N_v$) & Carrier Concentrations (Boltzmann Limit):**
  When $E_c - E_F \gg k_B T$ and $E_F - E_v \gg k_B T$:

  $$
  n = N_c \exp\left(-\frac{E_c - E_F}{k_B T}\right), \qquad p = N_v \exp\left(-\frac{E_F - E_v}{k_B T}\right)
  $$

  where:

  $$
  N_c = 2\left(\frac{2\pi m_e^* k_B T}{h^2}\right)^{3/2}, \qquad N_v = 2\left(\frac{2\pi m_h^* k_B T}{h^2}\right)^{3/2}
  $$

- **Law of Mass Action & Intrinsic Concentration $n_i$:** Multiplying $n$ and $p$ gives a doping-independent product ($E_g = E_c - E_v$):

  $$
  np = n_i^2 = N_c N_v e^{-E_g/(k_B T)} \implies n_i = \sqrt{N_c N_v}\,e^{-E_g/(2k_B T)} \propto T^{3/2} e^{-E_g/(2k_B T)}
  $$

- **Intrinsic Fermi Level $E_{Fi}$:** Setting $n = p$ ($N_c e^{-(E_c - E_{Fi})/(k_B T)} = N_v e^{-(E_{Fi} - E_v)/(k_B T)}$) and solving for $E_{Fi}$:

  $$
  E_{Fi} = \frac{E_c + E_v}{2} + \frac{1}{2}k_B T \ln\left(\frac{N_v}{N_c}\right) = \frac{E_c + E_v}{2} + \frac{3}{4}k_B T \ln\left(\frac{m_h^*}{m_e^*}\right)
  $$

- **Validity & Limits:** Boltzmann approximation is valid when $E_F$ lies at least $3k_B T$ inside the band gap (non-degenerate). If $m_h^* > m_e^*$, $E_{Fi}$ shifts slightly **above** midgap toward the conduction band.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

E = np.linspace(-1.0, 1.0, 600)
Ec, Ev = 0.35, -0.35
kT = 0.08
gc = np.where(E >= Ec, np.sqrt(np.maximum(E - Ec, 0.0)), 0.0)
gv = np.where(E <= Ev, np.sqrt(np.maximum(Ev - E, 0.0)), 0.0)

configs = [
    (0.0, r'Intrinsic ($E_F = E_{Fi}$)'),
    (0.22, r'$n$-type ($E_F$ near $E_c$)'),
    (-0.22, r'$p$-type ($E_F$ near $E_v$)')
]

fig, axes = plt.subplots(1, 3, figsize=(7.6, 4.0), sharey=True)
for ax, (Ef, title) in zip(axes, configs):
    f = 1.0 / (np.exp((E - Ef) / kT) + 1.0)
    n_dist = gc * f
    p_dist = gv * (1.0 - f)
    ax.plot(gc, E, color='#777777', linestyle=':', lw=1.2, label=r'$g(E)$')
    ax.plot(gv, E, color='#777777', linestyle=':', lw=1.2)
    ax.fill_betweenx(E, 0, n_dist * 4.5, color='black', alpha=0.7, label=r'$n_0$ (scaled)')
    ax.fill_betweenx(E, 0, p_dist * 4.5, color='#999999', alpha=0.7, label=r'$p_0$ (scaled)')
    ax.axhline(Ec, color='black', lw=1.0)
    ax.axhline(Ev, color='black', lw=1.0)
    ax.axhline(Ef, color='black', linestyle='--', lw=1.3)
    ax.text(0.04, Ef + 0.03, r'$E_F$', fontsize=8.5)
    ax.set_title(title, fontsize=9)
    ax.set_xlim(0.0, 0.9)
    ax.set_ylim(-0.95, 0.95)
    ax.set_xlabel(r'Carrier Density')
    ax.grid(True, linestyle=':', alpha=0.4)

axes[0].set_ylabel(r'Energy $E$')
axes[0].text(0.65, Ec + 0.03, r'$E_c$', fontsize=8.5)
axes[0].text(0.65, Ev - 0.09, r'$E_v$', fontsize=8.5)
axes[0].legend(loc='upper right', fontsize=7)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Bandgap Factor-of-2 Trap:** $n_i^2 \propto e^{-E_g/(k_B T)}$, whereas $n_i \propto e^{-E_g/(2k_B T)}$. Therefore, plotting $\ln(\sigma_i T^{-3/2})$ or $\ln(n_i T^{-3/2})$ vs. $1/T$ has slope **$-E_g/(2k_B)$**!
- **Mass Ratio Sign Trap:** In $E_{Fi} = E_{\text{midgap}} + \frac{3}{4}k_B T\ln(m_h^*/m_e^*)$, heavy holes ($m_h^* > m_e^*$) push $E_{Fi}$ **up** toward $E_c$.

#### Solved GATE PYQs

**PYQ 2015 — Q.30 (NAT)**

> **Question:** The band gap of an intrinsic semiconductor is $E_g = 0.72\text{ eV}$ and $m_h^* = 6m_e^*$. At $300\text{ K}$, the Fermi level with respect to the edge of the valence band (in eV) is at ________________ (upto three decimal places)
> $k_B = 1.38 \times 10^{-23}\text{ J K}^{-1}$.

* **Formulae & Principles Used:**
  - Intrinsic Fermi level position above $E_v$: $E_{Fi} - E_v = \frac{E_g}{2} + \frac{3}{4} k_B T \ln\left(\frac{m_h^*}{m_e^*}\right)$.
* **Detailed Step-by-Step Solution:**
  1. Convert thermal energy at $T = 300\text{ K}$ to eV:

     $$
     k_B T = \frac{1.38 \times 10^{-23} \times 300}{1.602 \times 10^{-19}} \approx 0.02584\text{ eV}
     $$

  2. Substitute $E_g = 0.72\text{ eV}$ and $m_h^* / m_e^* = 6$:

     $$
     E_{Fi} - E_v = \frac{0.72}{2} + \frac{3}{4}(0.02584)\ln(6) = 0.36 + 0.01938 \times 1.7918 \approx 0.36 + 0.0347 = 0.3947\text{ eV} \approx 0.395\text{ eV}
     $$

* **Final Answer:** **0.395** $\text{eV}$ (accepted range: $0.392$–$0.398$)
* **Exam Shortcut / Trap Check:** When $m_h^* > m_e^*$, $N_v > N_c$, so $E_{Fi}$ shifts **upward** above mid-gap ($0.36\text{ eV}$) toward $E_c$ to keep $n_0 = p_0$.

**Logical Bridge:** Pure semiconductors have too few carriers at room temperature—how does doping with donor or acceptor impurities shift $E_F$, control $n$ and $p$, and alter the Hall coefficient?

---

### 07.3 Extrinsic Semiconductor Statistics & Two-Carrier Hall Effect

**Guiding Question:** How do shallow donor and acceptor impurities create $n$- or $p$-type behavior, how does $E_F$ move across temperature regimes, and when can a two-carrier Hall coefficient vanish?

**Plain-Language Idea:**
Replacing a silicon atom with a Group-V donor (like $\text{P}$) leaves an extra loosely bound electron orbiting in a hydrogen-like state, screened by the crystal's dielectric constant $\varepsilon_r$ and effective mass $m_e^*$. Because its binding energy $E_d$ is tiny ($\sim 0.01\text{–}0.05\text{ eV}$), almost all donors ionize at room temperature, pinning $n \approx N_d$ and pushing minority holes down via $p = n_i^2/N_d$. When both electrons and holes coexist, they pull the Hall voltage in opposite directions.

**Core Math, Conditions & Limits:**
- **Hydrogen-Like Donor Binding Energy:** Scaling the hydrogen ground state ($13.6\text{ eV}$) by $\frac{m_e^*}{m_0}$ and $\frac{1}{\varepsilon_r^2}$:

  $$
  E_d = \frac{m_e^*}{m_0 \varepsilon_r^2}\cdot 13.6\text{ eV}, \qquad a_d = \frac{m_0 \varepsilon_r}{m_e^*} a_0
  $$

- **Charge Neutrality & Carrier Concentrations:** Bulk electrical neutrality requires:

  $$
  n + N_a^- = p + N_d^+
  $$

  In a non-degenerate $n$-type semiconductor ($N_d > N_a$, complete ionization $N_d^+ \approx N_d, N_a^- \approx N_a$):

  $$
  n = \frac{(N_d - N_a) + \sqrt{(N_d - N_a)^2 + 4n_i^2}}{2}, \qquad p = \frac{n_i^2}{n}
  $$

  For $N_d - N_a \gg n_i$: $n \approx N_d - N_a$ and $E_c - E_F = k_B T \ln\left(\frac{N_c}{N_d - N_a}\right)$ (similarly for $p$-type: $E_F - E_v = k_B T \ln\left(\frac{N_v}{N_a - N_d}\right)$).
- **Three Temperature Regimes ($n$-type):**
  1. **Freeze-out ($T \ll E_d/k_B$):** $n \approx \sqrt{\frac{N_c N_d}{2}} e^{-E_d/(2k_B T)}$ (for spin degeneracy $g_d=2$); $E_F$ sits halfway between $E_d$ and $E_c$ at $T=0$.
  2. **Extrinsic / Saturation ($T \sim 100\text{–}400\text{ K}$):** Donors fully ionized, $n \approx N_d = \text{const}$; $E_F$ moves slowly toward midgap as $T$ rises.
  3. **Intrinsic ($T \gg \text{room } T$, $n_i > N_d$):** Thermal pairs overwhelm dopants, $n \approx p \approx n_i$, and $E_F \to E_{Fi}$.
- **Two-Carrier Hall Coefficient:** Balancing transverse electron and hole Lorentz currents ($J_{ey} + J_{hy} = 0$):

  $$
  R_H = \frac{p\mu_h^2 - n\mu_e^2}{e\left(p\mu_h + n\mu_e\right)^2}
  $$

- **Validity & Limits:** Notice $R_H = 0$ when $p\mu_h^2 = n\mu_e^2$ (for intrinsic material $n=p$, $R_H < 0$ because $\mu_e > \mu_h$ in standard semiconductors).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

T = np.linspace(30.0, 900.0, 600)
kB = 8.617e-5  # eV/K
Eg, Ed = 1.12, 0.045
Nc = 2.8e19 * (T / 300.0)**1.5
Nv = 1.04e19 * (T / 300.0)**1.5
Nd = 1e16
ni = np.sqrt(Nc * Nv) * np.exp(-Eg / (2.0 * kB * T))
# Freeze-out + saturation approximation for Nd+
n_don = Nd / (1.0 + 2.0 * (Nd / Nc) * np.exp(Ed / (kB * T)))
n_tot = 0.5 * (n_don + np.sqrt(n_don**2 + 4.0 * ni**2))
Ef_rel = -kB * T * np.log(Nc / n_tot)  # E_F - E_c (eV)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.8))
invT = 1000.0 / T
ax1.plot(invT, np.log10(n_tot), color='black', lw=1.8)
ax1.text(6.0, 15.05, r'Extrinsic' + '\n' + r'($n \approx N_d$)', fontsize=8, ha='center')
ax1.text(22.0, 14.4, r'Freeze-out', fontsize=8, ha='center')
ax1.annotate(r'Intrinsic', xy=(1.18, 16.85), xytext=(4.2, 17.45), fontsize=8,
             arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax1.set_xlim(1.0, 30.0)
ax1.set_ylim(9.8, 18.2)
ax1.set_xlabel(r'$1000 / T$ ($\mathrm{K}^{-1}$)')
ax1.set_ylabel(r'$\log_{10}(n\;\mathrm{in\;cm}^{-3})$')
ax1.set_title(r'Carrier Concentration vs. $1000/T$')
ax1.grid(True, linestyle=':', alpha=0.6)

ax2.plot(T, Ef_rel, color='black', lw=1.8, label=r'$E_F - E_c$')
ax2.axhline(0.0, color='#555555', lw=1.0, label=r'$E_c$')
Efi_rel = -Eg / 2.0 + 0.5 * kB * T * np.log(Nv / Nc)
ax2.plot(T, Efi_rel, color='#777777', linestyle='--', lw=1.2, label=r'$E_{Fi}(T) - E_c$')
ax2.set_xlim(30.0, 900.0)
ax2.set_ylim(-0.65, 0.08)
ax2.set_xlabel(r'Temperature $T$ (K)')
ax2.set_ylabel(r'$E_F - E_c$ (eV)')
ax2.set_title(r'Fermi Level Shift ($n$-Type)')
ax2.legend(loc='lower left', fontsize=8)
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Squared Mobility Trap:** In two-carrier $R_H$, mobilities appear **squared** in the numerator ($p\mu_h^2 - n\mu_e^2$) and **squared** outside in the denominator $(p\mu_h + n\mu_e)^2$.
- **Donor Energy Trap:** Never forget $\varepsilon_r^2$ in the denominator of $E_d = \frac{m_e^*}{m_0\varepsilon_r^2}\cdot 13.6\text{ eV}$.

#### Solved GATE PYQs

**PYQ 2013 — Q.20 (MCQ)**

> **Question:** A phosphorous doped silicon semiconductor (doping density: $10^{17}/\text{cm}^3$) is heated from $100^\circ\text{C}$ to $200^\circ\text{C}$. Which one of the following statements is CORRECT?

- **(a)** Position of Fermi level moves towards conduction band
- **(b)** Position of dopant level moves towards conduction band
- **(c)** Position of Fermi level moves towards middle of energy gap
- **(d)** Position of dopant level moves towards middle of energy gap

* **Formulae & Principles Used:**
  - $n$-type Fermi level above mid-gap: $E_F - E_{Fi} = k_B T \ln\left(\frac{n_0}{n_i(T)}\right)$, where $n_i(T) \propto T^{3/2}e^{-E_g/(2k_B T)}$ rises exponentially with $T$.
* **Detailed Step-by-Step Solution:**
  1. Phosphorus is a donor in Si, so at $100^\circ\text{C}$ ($373\text{ K}$) $E_F$ lies above mid-gap ($E_{Fi}$).
  2. As temperature rises from $100^\circ\text{C}$ to $200^\circ\text{C}$ ($473\text{ K}$), $n_i(T)$ increases exponentially while $n_0 \approx N_d$ stays fixed, reducing $\ln(N_d / n_i)$ and pulling $E_F$ **downward toward the middle of the band gap** ($E_{Fi}$). The donor ionization energy $E_c - E_d$ does not shift.
* **Final Answer:** **(c) Position of Fermi level moves towards middle of energy gap**
* **Exam Shortcut / Trap Check:** Heating *either* $n$-type or $p$-type extrinsic semiconductors always drives $E_F$ toward the intrinsic mid-gap level $E_{Fi}$.

---

**PYQ 2014 — Q.30 (NAT)**

> **Question:** The donor concentration in a sample of $n$-type silicon is increased by a factor of $100$. The shift in the position of the Fermi level at $300\text{ K}$, assuming the sample to be non degenerate is ________ meV.
> ($k_B T = 25\text{ meV}$ at $300\text{ K}$)

* **Formulae & Principles Used:**
  - Non-degenerate $n$-type relation: $n_0 = N_c e^{-(E_c - E_F)/(k_B T)} \implies E_F = E_c - k_B T \ln\left(\frac{N_c}{N_d}\right)$.
* **Detailed Step-by-Step Solution:**
  1. When $N_d \to 100 N_d$ at constant $T$:

     $$
     \Delta E_F = k_B T \ln\left(\frac{100 N_d}{N_d}\right) = (25\text{ meV}) \ln(100) = 25 \times 4.6052 \approx 115.13\text{ meV}
     $$

* **Final Answer:** **115.13** $\text{meV}$ (accepted range: $114.5$–$116.0$)
* **Exam Shortcut / Trap Check:** Each factor-of-10 increase in doping shifts $E_F$ by $k_B T \ln 10 \approx 57.6\text{ meV}$ at $25\text{ meV}$ thermal energy, so $100\times$ gives $2 \times 57.56 = 115.1\text{ meV}$.

---

**PYQ 2016 — Q.18 (NAT)**

> **Question:** The number density of electrons in the conduction band of a semiconductor at a given temperature is $2 \times 10^{19}\text{ m}^{-3}$. Upon lightly doping this semiconductor with donor impurities, the number density of conduction electrons at the same temperature becomes $4 \times 10^{20}\text{ m}^{-3}$. The ratio of majority to minority charge carrier concentration is _______________.

* **Formulae & Principles Used:**
  - Mass-action law (at constant $T$): $n p = n_i^2$.
* **Detailed Step-by-Step Solution:**
  1. Before doping (intrinsic), $n_i = 2 \times 10^{19}\text{ m}^{-3}$.
  2. After donor doping, majority electron density is $n = 4 \times 10^{20}\text{ m}^{-3}$, so minority hole density is:

     $$
     p = \frac{n_i^2}{n} = \frac{(2 \times 10^{19})^2}{4 \times 10^{20}} = \frac{4 \times 10^{38}}{4 \times 10^{20}} = 1 \times 10^{18}\text{ m}^{-3}
     $$

  3. Ratio of majority to minority concentration:

     $$
     \frac{n}{p} = \frac{4 \times 10^{20}}{1 \times 10^{18}} = 400
     $$

* **Final Answer:** **400**
* **Exam Shortcut / Trap Check:** Notice $\frac{n}{p} = \left(\frac{n}{n_i}\right)^2 = \left(\frac{4 \times 10^{20}}{2 \times 10^{19}}\right)^2 = 20^2 = 400$.

---

**PYQ 2018 — Q.26 (NAT)**

> **Question:** A $p$-doped semiconductor slab carries a current $I = 100\text{ mA}$ in a magnetic field $B = 0.2\text{ T}$ as shown. One measures $V_y = 0.25\text{ mV}$ and $V_x = 2\text{ mV}$. The mobility of holes in the semiconductor is ________ $\text{m}^2\text{ V}^{-1}\text{ s}^{-1}$ (up to two decimal places).

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.9, transform shape]
  % Rectangular slab
  \draw[thick] (0,0) -- (4,0) -- (4,1.2) -- (0,1.2) -- cycle;
  \draw[thick] (0,1.2) -- (1,2.0) -- (5,2.0) -- (4,1.2);
  \draw[thick] (4,0) -- (5,0.8) -- (5,2.0);
  % Dimensions
  \draw[<->, >=Stealth] (0,-0.35) -- (4,-0.35) node[midway, below] {$l = 10\,\mathrm{mm}$};
  \draw[<->, >=Stealth] (4.2,0) -- (5.2,0.8) node[midway, right] {$w = 4\,\mathrm{mm}$};
  \draw[<->, >=Stealth] (-0.35,0) -- (-0.35,1.2) node[pos=0.85, left] {$t = 1\,\mathrm{mm}$};
  % Current and B-field
  \draw[->, >=Stealth, thick] (-1.0,0.5) -- (0,0.5) node[at start, left] {$I$};
  \draw[->, >=Stealth, thick] (2.5,2.1) -- (2.5,2.9) node[right] {$B$};
  % Voltage probes
  \node[above=2pt] at (2,0) {$V_x$};
  \node[above] at (2.5,1.5) {$V_y$};
  % Axes
  \draw[->, >=Stealth] (5.8,0.5) -- (6.6,0.5) node[right] {$x$};
  \draw[->, >=Stealth] (5.8,0.5) -- (5.8,1.3) node[above] {$z$};
  \draw[->, >=Stealth] (5.8,0.5) -- (6.3,0.9) node[above right] {$y$};
\end{tikzpicture}
```

*Hall bar geometry with dimensions $l, w, t$, current $I$, magnetic field $B$, and longitudinal/transverse voltage probes.*

* **Related Sub-Topics:** Sub-Topic 07.1 (Conductivity and mobility).
* **Formulae & Principles Used:**
  - Hall coefficient: $R_H = \frac{V_y\,t}{I B}$.
  - Conductivity: $\sigma = \frac{I\,l}{V_x (w t)}$.
  - Hall mobility: $\mu_p = |R_H|\sigma = \frac{V_y\,l}{V_x\,w\,B}$.
* **Detailed Step-by-Step Solution:**
  1. Read geometry from the TikZ schematic: $l = 10\text{ mm} = 10^{-2}\text{ m}$, $w = 4\text{ mm} = 4 \times 10^{-3}\text{ m}$, $t = 1\text{ mm} = 10^{-3}\text{ m}$.
  2. Notice $I$ and $t$ cancel in $\mu_p = \frac{V_y\,l}{V_x\,w\,B}$:

     $$
     \mu_p = \frac{(0.25 \times 10^{-3}\text{ V})(10 \times 10^{-3}\text{ m})}{(2 \times 10^{-3}\text{ V})(4 \times 10^{-3}\text{ m})(0.2\text{ T})} = \frac{2.5 \times 10^{-6}}{1.6 \times 10^{-6}} = 1.5625\text{ m}^2\text{ V}^{-1}\text{ s}^{-1} \approx 1.56
     $$

* **Final Answer:** **1.56** $\text{m}^2\text{ V}^{-1}\text{ s}^{-1}$ (accepted range: $1.55$–$1.57$)
* **Exam Shortcut / Trap Check:** Because $E_y / E_x = \mu_p B$, you can bypass $R_H$ and $\sigma$ completely using $\mu_p = \frac{V_y / w}{(V_x / l) B}$!

---

**PYQ 2022 — Q.52 (MSQ)**

> **Question:** In a Hall effect experiment on an intrinsic semiconductor, which of the following statements are correct?

- **(a)** Hall voltage is always zero.
- **(b)** Hall voltage is negative if the effective mass of holes is larger than those of electrons.
- **(c)** Hall coefficient can be used to estimate the carrier concentration in the semiconductor.
- **(d)** Hall voltage depends on the mobility of the carriers.

* **Formulae & Principles Used:**
  - Two-carrier Hall coefficient for an intrinsic semiconductor ($n = p = n_i$):

    $$
    R_H = \frac{p\mu_h^2 - n\mu_e^2}{e(p\mu_h + n\mu_e)^2} = \frac{1}{e\,n_i}\left(\frac{\mu_h - \mu_e}{\mu_h + \mu_e}\right)
    $$

* **Detailed Step-by-Step Solution:**
  1. **(a) False:** $R_H = 0$ only when $\mu_e = \mu_h$; in general $\mu_e \neq \mu_h$, so $V_H \neq 0$.
  2. **(b) True:** Since $\mu = \frac{e\tau}{m^*}$, $m_h^* > m_e^*$ typically implies $\mu_h < \mu_e$, making $R_H < 0$ (negative Hall voltage).
  3. **(c) True:** Because $R_H \propto \frac{1}{n_i}$, measuring $R_H$ (along with $\mu_e, \mu_h$) determines $n_i$.
  4. **(d) True:** $V_H \propto R_H \propto \frac{\mu_h - \mu_e}{\mu_h + \mu_e}$ depends explicitly on $\mu_e$ and $\mu_h$.
* **Final Answer:** **(b), (c), (d)**
* **Exam Shortcut / Trap Check:** In an *intrinsic* semiconductor ($n = p$), the Hall voltage is **not** zero unless $\mu_e = \mu_h$.

---

**PYQ 2023 — Q.16 (MCQ)**

> **Question:** The Hall experiment is carried out with a non-magnetic semiconductor. The current $I$ is along the $x$-axis and the magnetic field $B$ is along the $z$-axis. Which one of the following is the CORRECT representation of the variation of the magnitude of the Hall resistivity $\rho_{xy}$ as a function of the magnetic field?

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.0))
B = np.linspace(0.05, 1.0, 200)

# (a) Constant horizontal line
ax = axes[0, 0]
ax.plot(B, np.full_like(B, 0.55), color='black', lw=1.6)
ax.set_title('(a)', loc='left', fontsize=10, fontweight='bold')

# (b) Linear through origin
ax = axes[0, 1]
ax.plot(B, B, color='black', lw=1.6)
ax.set_title('(b)', loc='left', fontsize=10, fontweight='bold')

# (c) Decaying curve (~ 1/B)
ax = axes[1, 0]
ax.plot(B, 0.08 / (B + 0.05), color='black', lw=1.6)
ax.set_title('(c)', loc='left', fontsize=10, fontweight='bold')

# (d) Saturating step-like S-curve
ax = axes[1, 1]
ax.plot(B, 0.75 * (1.0 / (1.0 + np.exp(-15.0 * (B - 0.25)))), color='black', lw=1.6)
ax.set_title('(d)', loc='left', fontsize=10, fontweight='bold')

for a in axes.flat:
    a.set_xlim(0, 1.1)
    a.set_ylim(0, 1.1)
    a.set_xticks([])
    a.set_yticks([])
    a.set_xlabel(r'$B$', loc='right')
    a.set_ylabel(r'$\rho_{xy}$', loc='top', rotation=0)
    a.spines['top'].set_visible(False)
    a.spines['right'].set_visible(False)

plt.tight_layout()
```

* **Formulae & Principles Used:**
  - Hall resistivity: $\rho_{xy} = \frac{E_y}{J_x} = R_H B$, where $R_H$ is independent of $B$ for a single-carrier non-magnetic semiconductor.
* **Detailed Step-by-Step Solution:**
  1. Since $|\rho_{xy}| = |R_H| B$, it varies **linearly** with $B$ and passes through the origin ($\rho_{xy} = 0$ at $B = 0$).
  2. Among the four plots, **(b)** is a straight line through the origin.
* **Final Answer:** **(b) Linear through the origin**
* **Exam Shortcut / Trap Check:** Do not confuse Hall *resistivity* $\rho_{xy} = R_H B$ (linear in $B$) with the Hall *coefficient* $R_H$ (constant in $B$).

---

**PYQ 2024 — Q.50 (MSQ)**

> **Question:** An extrinsic semiconductor shown in figure carries a current of $2\text{ mA}$ along its length parallel to $+x$ axis. When the majority charge carrier concentration is $12.5 \times 10^{13}\,\mathrm{cm}^{-3}$ and the sample is exposed to a constant magnetic field applied along the $+z$ direction, a Hall voltage of $20\text{ mV}$ is measured with the negative polarity at $y = 0$ plane. Take the electric charge as $1.6 \times 10^{-19}\text{ C}$. The concentration of minority charge carrier is negligible. Which of the following statement is/are true?

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=0.9, transform shape]
  % Rectangular bar
  \draw[thick] (0,0) -- (4,0) -- (4,1.2) -- (0,1.2) -- cycle;
  \draw[thick] (0,1.2) -- (1,2.0) -- (5,2.0) -- (4,1.2);
  \draw[thick] (4,0) -- (5,0.8) -- (5,2.0);
  % Dimensions
  \draw[<->, >=Stealth] (0,-0.35) -- (4,-0.35) node[midway, below] {$5\,\mathrm{cm}$};
  \draw[<->, >=Stealth] (4.2,0) -- (5.2,0.8) node[midway, right] {$3\,\mathrm{cm}$};
  \draw[<->, >=Stealth] (-0.35,0) -- (-0.35,1.2) node[midway, left] {$0.5\,\mathrm{cm}$};
  % Axes
  \draw[->, >=Stealth] (0,0) -- (4.8,0) node[right] {$x$};
  \draw[->, >=Stealth] (0,0) -- (0,2.2) node[above] {$z$};
  \draw[->, >=Stealth] (0,0) -- (1.4,1.12) node[above right] {$y$};
\end{tikzpicture}
```

*Semiconductor bar geometry showing coordinate axes and sample dimensions ($5\,\mathrm{cm} \times 3\,\mathrm{cm} \times 0.5\,\mathrm{cm}$).*

- **(A)** The majority charge carrier is electron
- **(B)** The magnitude of the applied magnetic field is $1\text{ Tesla}$
- **(C)** The electric field corresponding to the Hall voltage is in the $+y$ direction
- **(D)** The magnitude of Hall coefficient is $50,000\text{ m}^3\text{ C}^{-1}$

* **Formulae & Principles Used:**
  - Lorentz force $\mathbf{F}_m = q(\mathbf{v}_d \times \mathbf{B})$ and Hall voltage $|V_H| = \frac{I B}{n e t}$, where $t$ is the thickness along $\mathbf{B}$ ($z$-axis).
* **Detailed Step-by-Step Solution:**
  1. **(A) & (C) Sign Check:** Current $I$ is along $+x$, $\mathbf{B} = B\hat{z}$. For electrons ($q = -e$, $\mathbf{v}_d$ along $-x$), $\mathbf{F}_m = (-e)(-v_d\hat{x} \times B\hat{z}) = -e v_d B \hat{y}$, pushing electrons to the **$y = 0$ plane** (making $y = 0$ **negative**, as observed!). Thus majority carriers are **electrons** (**A** is true), and the balancing Hall electric field points from $+y$ to $-y$ (**$-y$ direction**, so **C** is false).
  2. **(B) Magnetic Field:** Convert units to SI: $n = 12.5 \times 10^{13}\text{ cm}^{-3} = 12.5 \times 10^{19}\text{ m}^{-3}$, $t = 0.5\text{ cm} = 5 \times 10^{-3}\text{ m}$, $I = 2 \times 10^{-3}\text{ A}$, $|V_H| = 20 \times 10^{-3}\text{ V}$:

     $$
     B = \frac{|V_H| n e t}{I} = \frac{(20 \times 10^{-3})(12.5 \times 10^{19})(1.6 \times 10^{-19})(5 \times 10^{-3})}{2 \times 10^{-3}} = 1.0\text{ T}
     $$

     So **(B)** is true.
  3. **(D) Hall Coefficient:** $|R_H| = \frac{1}{ne} = \frac{1}{(12.5 \times 10^{19})(1.6 \times 10^{-19})} = 0.05\text{ m}^3\text{ C}^{-1}$ (not $50,000\text{ m}^3\text{ C}^{-1}$, which is $50,000\text{ cm}^3\text{ C}^{-1}$—unit trap!), so **(D)** is false.
* **Final Answer:** **(A), (B)**
* **Exam Shortcut / Trap Check:** Both electrons ($-\hat{x}$) and holes ($+\hat{x}$) deflect toward $-\hat{y}$ under $\mathbf{B} = +\hat{z}$; seeing negative polarity at $y = 0$ immediately proves electrons are the majority carriers!

**Logical Bridge:** To use any semiconductor in a circuit, we must attach metal wires to it—what happens to the energy bands when a metal touches an $n$-type or $p$-type semiconductor?

---

### 07.4 Metal–Semiconductor Junctions & Schottky Barriers

**Guiding Question:** How do differences in work function between a metal and a semiconductor bend the energy bands at equilibrium to create a Schottky barrier and depletion region?

**Plain-Language Idea:**
Before contact, a metal has work function $\phi_m$ (energy from $E_F$ to vacuum) and a semiconductor has electron affinity $\chi$ (energy from $E_c$ to vacuum) and work function $\phi_s$. When they touch, electrons flow across the interface until both Fermi levels align flat at thermal equilibrium. If the metal pulls electrons out of an $n$-type semiconductor ($\phi_m > \phi_s$), it leaves behind a positively charged **depletion region** of width $W$ and bends the bands upward, forming a **Schottky barrier** $\Phi_{Bn}$.

**Core Math, Conditions & Limits:**
- **Work Functions & Equilibrium Alignment:**
  - Metal work function: $e\phi_m = E_{\text{vac}} - E_{Fm}$.
  - Semiconductor electron affinity: $e\chi = E_{\text{vac}} - E_c$; semiconductor work function: $e\phi_s = e\chi + (E_c - E_{Fs})$.
- **Ideal Schottky Barrier Heights (Schottky–Mott Rule):**
  - **$n$-type Semiconductor ($\phi_m > \phi_s$):** Barrier seen by electrons from metal into conduction band, and built-in potential seen from semiconductor:

    $$
    \Phi_{Bn} = \phi_m - \chi, \qquad V_{bi} = \phi_m - \phi_s = \Phi_{Bn} - \frac{E_c - E_{Fs}}{e}
    $$

  - **$p$-type Semiconductor ($\phi_m < \phi_s$):** Barrier seen by holes from metal into valence band:

    $$
    \Phi_{Bp} = \frac{E_g}{e} - (\phi_m - \chi) = \frac{E_g}{e} - \Phi_{Bn}, \qquad V_{bi} = \phi_s - \phi_m
    $$

- **Depletion Width $W$, Maximum Field & Junction Capacitance (One-Sided Abrupt Approximation, $n$-type):**
  Solving Poisson's equation with applied reverse bias $V_R$ (or forward bias $V_a = -V_R$):

  $$
  W = \sqrt{\frac{2\varepsilon_s (V_{bi} + V_R)}{e N_d}}, \qquad |E_{\max}| = \frac{e N_d W}{\varepsilon_s}, \qquad C' = \frac{\varepsilon_s}{W} = \sqrt{\frac{e\varepsilon_s N_d}{2(V_{bi} + V_R)}}
  $$

  where $\varepsilon_s = \varepsilon_0\varepsilon_r$ is the semiconductor permittivity. Plotting $1/C'^2$ vs. $V_R$ gives a straight line with slope $\frac{2}{e\varepsilon_s N_d}$ and intercept $-V_{bi}$.
- **Validity & Limits:** Real metal–semiconductor interfaces often have surface/interface states that partially "pin" $E_F$, reducing the sensitivity of $\Phi_B$ to $\phi_m$ (deviating from ideal Schottky–Mott). Image-force lowering reduces $\Phi_{Bn}$ slightly by $\Delta\phi = \sqrt{\frac{e|E_{\max}|}{4\pi\varepsilon_s}}$.

```latex
% Required: \usepackage{tikz} \usetikzlibrary{arrows.meta}
\begin{tikzpicture}[scale=1.0, >=Stealth]
  \fill[black!10] (-2.6, -2.0) rectangle (0.0, 0.0);

  \draw[black, thick] (0.0, -2.1) -- (0.0, 3.6);
  \draw[black!60, dotted, thick] (3.2, -2.1) -- (3.2, 3.3);
  \node[font=\scriptsize, black!75] at (-1.3, -1.75) {Metal};
  \node[font=\scriptsize, black!75] at (1.6, -1.75) {Depletion region};
  \node[font=\scriptsize, black!75] at (4.3, -1.75) {$n$-type bulk};

  \draw[black, dashed, thick] (-2.6, 0.0) -- (5.2, 0.0) node[right, font=\small] {$E_F$};
  \draw[black!70, thick] (-2.6, 2.4) -- (0.0, 2.4);

  \draw[black, very thick, domain=0:3.2, samples=60] plot (\x, {0.5 + 0.8*(1 - \x/3.2)^2});
  \draw[black, very thick] (3.2, 0.5) -- (5.2, 0.5) node[right, font=\small] {$E_c$};

  \draw[black, very thick, domain=0:3.2, samples=60] plot (\x, {-1.1 + 0.8*(1 - \x/3.2)^2});
  \draw[black, very thick] (3.2, -1.1) -- (5.2, -1.1) node[right, font=\small] {$E_v$};

  \draw[black!70, thick, domain=0:3.2, samples=60] plot (\x, {1.6 + 0.8*(1 - \x/3.2)^2});
  \draw[black!70, thick] (3.2, 1.6) -- (5.2, 1.6) node[right, font=\small, black] {$E_{\mathrm{vac}}$};

  \draw[black!50, dotted, thick] (0.0, 0.5) -- (3.2, 0.5);

  \draw[<->, black, thick] (-1.4, 0.0) -- (-1.4, 2.4) node[midway, left=2pt, font=\small] {$e\phi_m$};
  \draw[<->, black, thick] (0.25, 0.0) -- (0.25, 1.3) node[pos=0.30, right=2pt, font=\small] {$e\Phi_{Bn}$};
  \draw[<->, black, thick] (1.15, 0.5) -- (1.15, 0.828) node[midway, right=2pt, font=\scriptsize, fill=white, inner sep=0.8pt] {$eV_{bi}$};
  \draw[<->, black!75, thick] (4.35, 0.5) -- (4.35, 1.6) node[midway, right=2pt, font=\small, black] {$e\chi$};
  \draw[<->, black, thick] (0.0, -2.05) -- (3.2, -2.05) node[midway, below=2pt, font=\small] {$W$};

  \node[font=\small] at (1.3, 3.85) {\textbf{Ideal Metal--$n$-Type Semiconductor Schottky Junction ($\phi_m > \phi_s$)}};
\end{tikzpicture}
```

*Energy band-bending diagram of an ideal metal--$n$-type semiconductor Schottky junction at thermal equilibrium ($\phi_m > \phi_s$).*

**GATE Exam Focus & Traps:**
- **Sum Rule Trap:** On the same semiconductor, ideal $n$-type and $p$-type barrier heights sum to the band gap: $e\Phi_{Bn} + e\Phi_{Bp} = E_g$.
- **$\Phi_{Bn}$ vs. $V_{bi}$ Trap:** $\Phi_{Bn} = \phi_m - \chi$ is independent of doping $N_d$ (in the ideal model), whereas $V_{bi} = \phi_m - \phi_s$ depends on doping via $E_c - E_{Fs}$.

**Logical Bridge:** Depending on the sign of $\phi_m - \phi_s$ and the doping level, a metal–semiconductor contact can act either as a one-way valve (rectifying Schottky diode) or a two-way low-resistance wire (ohmic contact)—what sets each behavior?

---

### 07.5 Rectifying (Schottky) vs. Ohmic Contacts

**Guiding Question:** When does a metal–semiconductor junction rectify current via thermionic emission, and how do we engineer non-rectifying ohmic contacts?

**Plain-Language Idea:**
A **rectifying (Schottky)** contact blocks majority carriers in one direction with a wide depletion barrier: forward bias lowers the semiconductor barrier $V_{bi} - V_a$ so majority carriers surge over by **thermionic emission**, while reverse bias raises it. Conversely, an **ohmic** contact lets current flow freely in both directions with negligible voltage drop—either because the bands bend to accumulate majority carriers ($\phi_m < \phi_s$ for $n$-type) or because heavy doping makes the barrier thin enough for quantum tunneling.

**Core Math, Conditions & Limits:**
- **Contact Polarity Rules:**
  - **Rectifying (Schottky) Contact (Depletion at interface):**
    - $n$-type: **$\phi_m > \phi_s$**
    - $p$-type: **$\phi_m < \phi_s$**
  - **Ideal Ohmic Contact (Accumulation / No barrier to majority carriers):**
    - $n$-type: **$\phi_m < \phi_s$** (bands bend downward, accumulating electrons at surface).
    - $p$-type: **$\phi_m > \phi_s$** (bands bend upward, accumulating holes at surface).
- **Thermionic Emission $I$–$V$ Characteristic (Schottky Diode):** Majority carriers thermionically emitted over the barrier give:

  $$
  J = J_{sT}\left[\exp\left(\frac{e V_a}{k_B T}\right) - 1\right], \qquad J_{sT} = A^* T^2 \exp\left(-\frac{e\Phi_{Bn}}{k_B T}\right)
  $$

  where $V_a$ is applied forward bias and $A^* = \frac{4\pi e m_n^* k_B^2}{h^3}$ is the effective Richardson constant.
- **Heavily Doped Tunnel Ohmic Contacts ($n^+$ or $p^+$, $N_d \gtrsim 10^{19}\text{ cm}^{-3}$):** Since depletion width scales as $W \propto N_d^{-1/2}$, heavy doping shrinks $W$ to a few nanometers, allowing majority carriers to **tunnel** quantum-mechanically in both directions with very low specific contact resistance $R_c \propto \exp\left(\frac{\Phi_B}{\sqrt{N_d}}\right)$.
- **Validity & Limits:** Unlike $p$–$n$ diodes (governed by minority-carrier diffusion and storage), Schottky diodes are **majority-carrier** devices with negligible minority-carrier storage—making them much faster for high-frequency switching, and with much larger $J_{sT}$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

V = np.linspace(-0.8, 0.45, 500)
kT_e = 0.0259  # thermal voltage at 300 K (V)
J_sT = 1.0e-5  # normalized saturation current density
J_schottky = J_sT * (np.exp(np.clip(V / kT_e, -40.0, 12.0)) - 1.0)
J_ohmic = 2.2 * V  # linear ohmic response

fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.plot(V, J_schottky, color='black', linestyle='-', lw=1.8,
        label=r'Rectifying (Schottky): $J = J_{sT}(e^{eV_a/k_B T} - 1)$')
ax.plot(V, J_ohmic, color='#555555', linestyle='--', lw=1.6,
        label=r'Ohmic contact: $J \propto V_a$ (linear)')

ax.axhline(0.0, color='#888888', lw=0.9)
ax.axvline(0.0, color='#888888', lw=0.9)
ax.annotate(r'Reverse blocking ($J \approx -J_{sT}$)', xy=(-0.45, -0.01), xytext=(-0.75, -0.65),
            fontsize=8, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Exponential forward turn-on', xy=(0.29, J_sT * (np.exp(0.29 / kT_e) - 1.0)),
            xytext=(-0.16, 0.58), fontsize=8,
            arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(-0.8, 0.45)
ax.set_ylim(-1.5, 1.6)
ax.set_xlabel(r'Applied Bias Voltage $V_a$ (V)')
ax.set_ylabel(r'Normalized Current Density $J$')
ax.set_title(r'Metal–Semiconductor $I$–$V$: Rectifying (Schottky) vs. Ohmic')
ax.legend(loc='upper left', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **$n$-Type vs. $p$-Type Work Function Flip Trap:** $\phi_m > \phi_s$ is **rectifying** on $n$-type, but **ohmic** on $p$-type!
- **Thermionic vs. $p$–$n$ Diode Trap:** Schottky saturation current $J_{sT} \propto T^2 e^{-e\Phi_B/(k_B T)}$ is governed by majority-carrier thermionic emission, not minority-carrier diffusion.

---

## Part 07 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Mobility & Drift–Diffusion | $\sigma = e(n\mu_e + p\mu_h)$, $\frac{D}{\mu} = \frac{k_B T}{e}$ | $\mu_{\text{imp}} \propto T^{3/2}$, $\mu_{\text{lat}} \propto T^{-3/2}$ | Mixing up $m_{dn}^*$ (DOS) and $m_{cn}^*$ (conductivity) |
| Intrinsic Statistics | $np = n_i^2 = N_c N_v e^{-E_g/(k_B T)}$, $E_{Fi} = E_{\text{mid}} + \frac{3}{4}k_B T\ln\frac{m_h^*}{m_e^*}$ | Boltzmann limit ($E_c - E_F \gg k_B T$) | Slope of $\ln n_i$ vs $1/T$ is $-E_g/(2k_B)$, not $-E_g/k_B$ |
| Extrinsic & Hall | $E_d = \frac{m_e^*}{m_0\varepsilon_r^2}13.6\text{ eV}$, $R_H = \frac{p\mu_h^2 - n\mu_e^2}{e(p\mu_h + n\mu_e)^2}$ | Freeze-out $\to$ Saturation $\to$ Intrinsic | Forgetting $\mu^2$ weights in two-carrier $R_H$ |
| Metal–SC Junctions | $\Phi_{Bn} = \phi_m - \chi$, $V_{bi} = \phi_m - \phi_s$, $W = \sqrt{\frac{2\varepsilon_s(V_{bi}+V_R)}{eN_d}}$ | $e\Phi_{Bn} + e\Phi_{Bp} = E_g$ | Confusing barrier height $\Phi_{Bn}$ with $V_{bi}$ |
| Schottky vs. Ohmic | $J = A^* T^2 e^{-e\Phi_{Bn}/(k_B T)}(e^{eV_a/(k_B T)} - 1)$ | Rectifying: $\phi_m>\phi_s$ ($n$), $\phi_m<\phi_s$ ($p$) | Reversing $\phi_m \gtrless \phi_s$ rules for $n$ vs. $p$ |

> **Next Question (Leads to Part 08):** Shifting from conductors and semiconductors to insulators, how do bound charges inside a dielectric respond to static and oscillating electric fields, and how can a crystal develop spontaneous polarization?

---

## Part 08: Dielectric Properties of Solids
**Syllabus Keywords Covered:** Macroscopic electrostatics in dielectrics (polarization $\mathbf{P}$, electric displacement $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P} = \varepsilon_0\varepsilon_r\mathbf{E}$, susceptibility $\chi_e = \varepsilon_r - 1$, depolarization fields in slab, sphere, cylinder); Local electric field and Clausius–Mossotti relation (Lorentz cavity construction giving $\mathbf{E}_{\text{loc}} = \mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0}$, polarizability $\alpha$, Clausius–Mossotti $\frac{\varepsilon_r - 1}{\varepsilon_r + 2} = \frac{1}{3\varepsilon_0}\sum_i N_i\alpha_i$); Mechanisms of polarizability (electronic $\alpha_e$, ionic $\alpha_i$, orientational/dipolar $\alpha_d = \frac{p_0^2}{3k_B T}$ via Langevin function; frequency dependence, complex dielectric constant $\varepsilon(\omega) = \varepsilon'(\omega) + i\varepsilon''(\omega)$, dielectric loss, Debye relaxation basics); Ferroelectricity (spontaneous polarization below Curie temperature $T_C$, hysteresis loop, Curie–Weiss law $\chi_e = \frac{C}{T - T_C}$, polarization catastrophe $\frac{N\alpha}{3\varepsilon_0}\to 1$, displacive $\text{BaTiO}_3$ / soft optical phonon vs. order–disorder transitions, Landau free-energy expansion for 1st and 2nd order transitions, piezoelectric and pyroelectric effects).

> **Opening Question (From Previous Part):** Shifting from conductors and semiconductors to insulators, how do bound charges inside a dielectric respond to static and oscillating electric fields, and how can a crystal develop spontaneous polarization?

---

### 08.1 Macroscopic Electrostatics & Depolarization Fields

**Guiding Question:** How do bound surface charges inside a finite dielectric sample oppose an applied electric field $\mathbf{E}_0$ and reduce the macroscopic internal field $\mathbf{E}$?

**Plain-Language Idea:**
When an insulator is placed in an external electric field $\mathbf{E}_0$, its positive and negative charges shift slightly, creating dipole moments per unit volume—the **polarization** $\mathbf{P}$. On the sample's outer surfaces, uncompensated bound charges pile up and generate an opposing **depolarization field** $\mathbf{E}_1$ pointing opposite to $\mathbf{P}$. Thus, the actual macroscopic field $\mathbf{E} = \mathbf{E}_0 + \mathbf{E}_1$ inside the crystal depends strongly on the sample's geometry.

**Core Math, Conditions & Limits:**
- **Constitutive Relations (Linear Isotropic Dielectric, SI):**

  $$
  \mathbf{D} = \varepsilon_0 \mathbf{E} + \mathbf{P} = \varepsilon_0 \varepsilon_r \mathbf{E}, \qquad \mathbf{P} = \varepsilon_0 \chi_e \mathbf{E}, \qquad \chi_e = \varepsilon_r - 1
  $$

  where $\mathbf{D}$ is electric displacement, $\varepsilon_r = \varepsilon/\varepsilon_0$ is relative permittivity (dielectric constant), and $\chi_e$ is electric susceptibility.
- **Depolarization Field $\mathbf{E}_1 = -N_d \frac{\mathbf{P}}{\varepsilon_0}$ (SI):** Inside a uniformly polarized ellipsoid in external field $\mathbf{E}_0$, $\mathbf{E} = \mathbf{E}_0 - N_d \frac{\mathbf{P}}{\varepsilon_0}$ with trace rule $N_x + N_y + N_z = 1$:
  - **Thin slab** ($\mathbf{E}_0 \perp$ slab face): $N_d = 1 \implies \mathbf{E}_1 = -\frac{\mathbf{P}}{\varepsilon_0}$ ($\mathbf{E} = \frac{\mathbf{E}_0}{\varepsilon_r}$).
  - **Long cylinder / needle** ($\mathbf{E}_0 \parallel$ axis): $N_d = 0 \implies \mathbf{E}_1 = \mathbf{0}$ ($\mathbf{E} = \mathbf{E}_0$).
  - **Long cylinder** ($\mathbf{E}_0 \perp$ axis): $N_d = \frac{1}{2} \implies \mathbf{E}_1 = -\frac{\mathbf{P}}{2\varepsilon_0}$.
  - **Sphere:** $N_d = \frac{1}{3} \implies \mathbf{E}_1 = -\frac{\mathbf{P}}{3\varepsilon_0}$ ($\mathbf{E} = \frac{3}{\varepsilon_r + 2}\mathbf{E}_0$).
- **Validity & Limits:** Depolarization factors $N_d$ are exact only for ellipsoidal shapes (including slabs, cylinders, and spheres) where $\mathbf{P}$ is uniform.

**GATE Exam Focus & Traps:**
- **Depolarization Factor Sum Trap:** In SI, $N_x + N_y + N_z = 1$ (whereas in CGS, $N_x + N_y + N_z = 4\pi$). Always check the unit system!

**Logical Bridge:** An individual atom inside the crystal does *not* feel the smoothed macroscopic field $\mathbf{E}$—what is the exact *local* electric field at an atomic site, and how does it link $\varepsilon_r$ to atomic polarizability $\alpha$?

---

### 08.2 Local Electric Field & Clausius–Mossotti Relation

**Guiding Question:** How does Lorentz's spherical cavity method calculate the true microscopic field $\mathbf{E}_{\text{loc}}$ acting on an atom, and how does that yield the Clausius–Mossotti equation?

**Plain-Language Idea:**
To find the field right at an atom's location, Lorentz carved out an imaginary small sphere around it: far away, the crystal looks like a smooth continuum with bound surface charge on the cavity wall (adding $+\frac{\mathbf{P}}{3\varepsilon_0}$), while nearby dipoles inside the sphere cancel out by cubic symmetry. Adding this Lorentz cavity field to $\mathbf{E}$ gives $\mathbf{E}_{\text{loc}}$, which links the macroscopic dielectric constant $\varepsilon_r$ directly to the microscopic atomic polarizability $\alpha$.

**Core Math, Conditions & Limits:**
- **Lorentz Local Field (SI):** $\mathbf{E}_{\text{loc}} = \mathbf{E}_0 + \mathbf{E}_1 + \mathbf{E}_2 + \mathbf{E}_3 = \mathbf{E} + \mathbf{E}_2 + \mathbf{E}_3$, where $\mathbf{E}_2 = \frac{\mathbf{P}}{3\varepsilon_0}$ is the Lorentz cavity surface field and $\mathbf{E}_3 = \mathbf{0}$ for sites with **cubic** (or isotropic) symmetry:

  $$
  \mathbf{E}_{\text{loc}} = \mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0}
  $$

- **Clausius–Mossotti Relation:** Each atom of species $i$ (number density $N_i$) acquires dipole moment $\mathbf{p}_i = \alpha_i \mathbf{E}_{\text{loc}}$, so $\mathbf{P} = \sum_i N_i \alpha_i \mathbf{E}_{\text{loc}} = \left(\sum_i N_i \alpha_i\right)\left(\mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0}\right)$. Combining with $\mathbf{P} = \varepsilon_0(\varepsilon_r - 1)\mathbf{E}$ gives:

  $$
  \frac{\varepsilon_r - 1}{\varepsilon_r + 2} = \frac{1}{3\varepsilon_0}\sum_i N_i \alpha_i \qquad \left(\text{Optical frequencies } \varepsilon_r = n^2 \text{: Lorentz–Lorenz formula}\right)
  $$

- **Validity & Limits:** Strictly valid for isotropic fluids and crystals where every polarizable atom sits at a site of **cubic symmetry** ($\mathbf{E}_3 = \mathbf{0}$) and for non-polar or weak dipolar interactions (breaks down in strongly polar liquids like water).

**GATE Exam Focus & Traps:**
- **Sign & Factor-of-3 Trap:** $\mathbf{E}_{\text{loc}} = \mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0}$ (plus sign, unlike depolarization $-\frac{\mathbf{P}}{3\varepsilon_0}$ inside a solid sphere).
- **Units of $\alpha$ Trap:** In SI, $\mathbf{p} = \alpha\mathbf{E}_{\text{loc}} \implies [\alpha] = \text{C}\cdot\text{m}^2/\text{V} = \text{F}\cdot\text{m}^2$, whereas $\frac{\alpha}{4\pi\varepsilon_0}$ has units of volume ($\text{m}^3$, like $R^3$ for a conducting sphere or $\frac{9}{2}a_0^3$ for hydrogen!).

**Logical Bridge:** What microscopic physical mechanisms create the polarizability $\alpha$, and why do they drop off one by one as the electric field frequency increases?

---

### 08.3 Polarizability Mechanisms, Complex Permittivity & Debye Relaxation

**Guiding Question:** How do electronic, ionic, and dipolar polarizabilities differ in temperature and frequency dependence, and what causes dielectric loss?

**Plain-Language Idea:**
A dielectric can polarize in three ways: shifting light electron clouds (**electronic**, $\alpha_e$), displacing heavier positive/negative ions (**ionic**, $\alpha_i$), or rotating permanent molecular dipoles against thermal agitation (**orientational**, $\alpha_d$). At low frequencies all three keep up; as frequency rises into the microwave, infrared, and UV regimes, the sluggish dipoles and ions lag behind and freeze out, causing energy dissipation (**dielectric loss** $\varepsilon''$).

**Core Math, Conditions & Limits:**
- **Three Polarizability Mechanisms ($\alpha = \alpha_e + \alpha_i + \alpha_d$):**
  1. **Electronic ($\alpha_e$):** Electron cloud shift relative to nucleus. Temperature-independent; responds up to **UV/optical** ($\sim 10^{15}\text{ Hz}$). Classical Lorentz model: $\alpha_e(\omega) = \frac{e^2/m}{\omega_0^2 - \omega^2 - i\gamma\omega}$.
  2. **Ionic ($\alpha_i$):** Relative displacement of $\pm$ ions. Nearly $T$-independent; drops out above **infrared** ($\sim 10^{12}\text{–}10^{13}\text{ Hz}$).
  3. **Orientational / Dipolar ($\alpha_d$):** Permanent dipoles $p_0$ aligned by $E_{\text{loc}}$ against $k_B T$ give Langevin function $\langle \cos\theta \rangle = L(x) = \coth x - \frac{1}{x}$ ($x = \frac{p_0 E_{\text{loc}}}{k_B T}$). For $p_0 E_{\text{loc}} \ll k_B T$, $L(x) \approx \frac{x}{3}$:

     $$
     \alpha_d = \frac{p_0^2}{3 k_B T} \qquad \left(\text{drops out above microwave/radio } \sim 10^9\text{–}10^{11}\text{ Hz}\right)
     $$

- **Complex Dielectric Constant, Loss Tangent & Debye Relaxation:** Under $E(t) = E_0 e^{-i\omega t}$, $\varepsilon(\omega) = \varepsilon'(\omega) + i\varepsilon''(\omega)$ (in $e^{-i\omega t}$ convention, $\varepsilon'' > 0$ represents dissipation), with loss tangent $\tan\delta = \frac{\varepsilon''}{\varepsilon'}$.
  For orientational dipoles relaxing with time constant $\tau$ from static $\varepsilon_s$ to high-frequency $\varepsilon_\infty$:

  $$
  \varepsilon(\omega) = \varepsilon_\infty + \frac{\varepsilon_s - \varepsilon_\infty}{1 - i\omega\tau} \implies \varepsilon'(\omega) = \varepsilon_\infty + \frac{\varepsilon_s - \varepsilon_\infty}{1 + \omega^2\tau^2}, \qquad \varepsilon''(\omega) = \frac{(\varepsilon_s - \varepsilon_\infty)\omega\tau}{1 + \omega^2\tau^2}
  $$

- **Validity & Limits:** Dielectric loss $\varepsilon''(\omega)$ peaks sharply at **$\omega\tau = 1$** (where $\varepsilon' = \frac{\varepsilon_s + \varepsilon_\infty}{2}$ and $\varepsilon''_{\max} = \frac{\varepsilon_s - \varepsilon_\infty}{2}$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

logw = np.linspace(6.0, 17.0, 900)
w = 10.0**logw

# Debye dipolar + Lorentz ionic + Lorentz electronic model
tau_d = 1.0 / (10.0**9.5)
eps_d = 2.5 / (1.0 - 1j * w * tau_d)

w_i, g_i = 10.0**12.8, 0.25 * 10.0**12.8
eps_i = 1.8 * (w_i**2) / (w_i**2 - w**2 - 1j * g_i * w)

w_e, g_e = 10.0**15.5, 0.20 * 10.0**15.5
eps_e = 1.5 * (w_e**2) / (w_e**2 - w**2 - 1j * g_e * w)

eps = 1.0 + eps_d + eps_i + eps_e

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(6.4, 4.8), sharex=True)
ax1.plot(logw, np.real(eps), color='black', lw=1.7)
ax1.text(7.5, 6.2, r'Dipolar', fontsize=8)
ax1.text(11.3, 4.5, r'Ionic', fontsize=8)
ax1.text(14.0, 2.8, r'Electronic', fontsize=8)
ax1.set_ylabel(r"Real $\varepsilon'(\omega)$")
ax1.set_title(r'Frequency Dependence of Complex Permittivity $\varepsilon(\omega)$')
ax1.set_ylim(-0.6, 7.6)
ax1.grid(True, linestyle=':', alpha=0.6)

ax2.plot(logw, np.imag(eps), color='black', linestyle='--', lw=1.7)
ax2.text(9.5, 1.8, r'Debye loss', fontsize=8, ha='center')
ax2.text(12.8, 7.8, r'IR peak', fontsize=8, ha='center')
ax2.text(15.5, 7.8, r'UV peak', fontsize=8, ha='center')
ax2.set_xlim(6.0, 17.0)
ax2.set_ylim(0.0, 9.2)
ax2.set_xlabel(r'$\log_{10}(\omega\;\mathrm{in\;rad/s})$')
ax2.set_ylabel(r"Loss $\varepsilon''(\omega)$")
ax2.grid(True, linestyle=':', alpha=0.6)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **$1/T$ Signature Trap:** Only **orientational/dipolar** polarizability depends strongly on temperature ($\alpha_d = \frac{p_0^2}{3k_B T}$); electronic and ionic polarizabilities are $T$-independent.
- **Debye Peak Condition Trap:** Maximum dielectric loss $\varepsilon''$ occurs at **$\omega\tau = 1$** (while $\tan\delta = \varepsilon''/\varepsilon'$ peaks slightly higher at $\omega\tau = \sqrt{\varepsilon_s/\varepsilon_\infty}$).

**Logical Bridge:** What happens in a crystal when the local field feedback $\frac{N\alpha}{3\varepsilon_0}$ becomes so strong that it approaches $1$, causing the crystal to polarize *spontaneously* even at zero external field?

---

### 08.4 Ferroelectricity, Soft Modes & Landau Theory

**Guiding Question:** How does the Clausius–Mossotti polarization catastrophe trigger ferroelectricity below $T_C$, and how does Landau theory distinguish first-order from second-order transitions?

**Plain-Language Idea:**
In **ferroelectric** crystals (like $\text{BaTiO}_3$), mutual alignment of dipoles creates a local field strong enough to sustain permanent polarization $\mathbf{P}_s$ below a **Curie temperature** $T_C$ even when $\mathbf{E} = \mathbf{0}$, and $\mathbf{P}$ shows a switchable hysteresis loop. Above $T_C$, susceptibility diverges via the **Curie–Weiss law**. In displacive ferroelectrics, a transverse optical phonon "softens" ($\omega_{\text{TO}} \to 0$) right at $T_C$, freezing a permanent ionic shift into the lattice.

**Core Math, Conditions & Limits:**
- **Polarization Catastrophe & Curie–Weiss Law:** Rewriting Clausius–Mossotti as $\varepsilon_r - 1 = \chi_e = \frac{N\alpha/\varepsilon_0}{1 - \frac{N\alpha}{3\varepsilon_0}}$ shows that $\chi_e \to \infty$ when **$\frac{N\alpha}{3\varepsilon_0} \to 1$**. If $\alpha = \alpha_0 + \frac{C'}{T}$ (or $\frac{N\alpha}{3\varepsilon_0} = 1 - \frac{T - T_C}{C_0}$ near $T_C$), for $T > T_C$:

  $$
  \chi_e = \frac{C}{T - T_C} \qquad \text{(Curie–Weiss Law)}
  $$

- **Displacive vs. Order–Disorder Transitions:**
  - **Displacive (e.g., $\text{BaTiO}_3, \text{PbTiO}_3$):** Above $T_C$ crystal is centrosymmetric (cubic); below $T_C$ sublattices shift spontaneously. Driven by a **soft transverse optical phonon mode** whose frequency vanishes at $T_C$: $\omega_T^2(T) \propto (T - T_C)$ (via Lyddane–Sachs–Teller relation $\frac{\varepsilon_s}{\varepsilon_\infty} = \frac{\omega_L^2}{\omega_T^2}$).
  - **Order–Disorder (e.g., $\text{KH}_2\text{PO}_4$ / KDP, Rochelle salt):** Permanent dipoles sit in double-well potentials and freeze into ordered alignment below $T_C$.
- **Landau Free-Energy Expansion:** Expanding free energy density $F(P, T)$ in powers of polarization $P$ (for centrosymmetric paraelectric phase, only even powers appear):

  $$
  F(P, T) = F_0(T) + \frac{1}{2}a_0(T - T_0)P^2 + \frac{1}{4}b P^4 + \frac{1}{6}c P^6 - E P \qquad (a_0 > 0, c > 0)
  $$

  - **Second-order transition ($b > 0$, $c$ negligible):** $P_s(T)$ grows **continuously** from $0$ at $T_C = T_0$ as $P_s = \sqrt{\frac{a_0(T_C - T)}{b}} \propto (T_C - T)^{1/2}$; in SI ($P = \varepsilon_0\chi_e E$), $\chi_e = \frac{1}{\varepsilon_0 a_0(T-T_0)}$ for $T > T_C$ and $\frac{1}{2\varepsilon_0 a_0(T_C - T)}$ for $T < T_C$ (Curie–Weiss slope ratio $2:1$).
  - **First-order transition ($b < 0, c > 0$):** $P_s(T)$ **jumps discontinuously** at $T_C > T_0$ with latent heat and thermal hysteresis.
- **Piezoelectric & Pyroelectric Effects:**
  - **Piezoelectricity:** Applied mechanical stress induces polarization ($P \propto \text{stress}$); requires a **non-centrosymmetric** crystal (20 of 32 point groups).
  - **Pyroelectricity:** Temperature change alters spontaneous polarization ($dP_s/dT \neq 0$); requires a **unique polar axis** (10 point groups).
  - **Ferroelectricity:** Pyroelectric crystals whose $P_s$ can be **reversed** by an external electric field (subset of pyroelectrics $\subset$ piezoelectrics).
- **Validity & Limits:** Real ferroelectrics form domains to minimize electrostatic depolarization energy, producing a $P$–$E$ hysteresis loop with remanent polarization $P_r$ and coercive field $E_c$.

**GATE Exam Focus & Traps:**
- **Hierarchy Trap:** Every ferroelectric is **pyroelectric** and **piezoelectric** (and non-centrosymmetric), but the converse is **false** (e.g., quartz is piezoelectric but not pyroelectric/ferroelectric).
- **Landau $b$ Sign Trap:** $b > 0 \implies$ **second-order** (continuous $P_s \propto (T_C-T)^{1/2}$); $b < 0$ (with $c > 0$) $\implies$ **first-order** (discontinuous jump in $P_s$).

---

## Part 08 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Macroscopic & Depolarization | $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$, $\mathbf{E}_1 = -N_d\frac{\mathbf{P}}{\varepsilon_0}$ | $N_d$: slab $1$, cylinder $\perp \frac{1}{2}$, sphere $\frac{1}{3}$ | Using $N_d = 4\pi/3$ (CGS) in SI equations |
| Local Field & Clausius–Mossotti | $\mathbf{E}_{\text{loc}} = \mathbf{E} + \frac{\mathbf{P}}{3\varepsilon_0}$, $\frac{\varepsilon_r-1}{\varepsilon_r+2} = \frac{\sum N_i\alpha_i}{3\varepsilon_0}$ | Valid for cubic/isotropic symmetry | Subtracting $\frac{\mathbf{P}}{3\varepsilon_0}$ instead of adding |
| Polarizability & Debye | $\alpha_d = \frac{p_0^2}{3k_B T}$, $\varepsilon'' = \frac{(\varepsilon_s-\varepsilon_\infty)\omega\tau}{1+\omega^2\tau^2}$ | Loss $\varepsilon''$ peaks at $\omega\tau = 1$ | Assuming $\alpha_e$ or $\alpha_i$ scales as $1/T$ |
| Ferroelectricity & Landau | $\chi_e = \frac{C}{T - T_C}$, $\frac{N\alpha}{3\varepsilon_0} \to 1$, $\omega_T^2 \propto (T-T_C)$ | $b > 0$: 2nd order; $b < 0$: 1st order | Reversing ferroelectric $\subset$ pyroelectric $\subset$ piezoelectric |

> **Next Question (Leads to Part 09):** Just as electric dipoles align in dielectrics and ferroelectrics, how do orbital and spin magnetic moments create diamagnetism, paramagnetism, ferromagnetism, antiferromagnetism, and ferrimagnetism?

---

## Part 09: Magnetic Properties of Solids
**Syllabus Keywords Covered:** Magnetic quantities and classification (magnetization $\mathbf{M}$, susceptibility $\chi_m = \frac{\partial M}{\partial H}$, relative permeability $\mu_r = 1 + \chi_m$, atomic magnetic moment $\boldsymbol{\mu} = -g_J \mu_B \mathbf{J}$, Bohr magneton $\mu_B = \frac{e\hbar}{2m_e}$, Hund's rules); Diamagnetism (Larmor precession, Langevin diamagnetic susceptibility $\chi_{\text{dia}} = -\frac{\mu_0 N Z e^2\langle r^2\rangle}{6m}$, Landau diamagnetism $\chi_{\text{Landau}} = -\frac{1}{3}\chi_{\text{Pauli}}$); Paramagnetism (classical Langevin theory and quantum Brillouin function $B_J(x)$, Curie law $\chi = \frac{C}{T}$ with $C = \frac{\mu_0 N g_J^2 \mu_B^2 J(J+1)}{3k_B}$, saturation at high $B/T$, Pauli paramagnetism $\chi_{\text{Pauli}} = \mu_0\mu_B^2 g(E_F)$, Van Vleck paramagnetism); Ferromagnetism (Heisenberg Hamiltonian $\hat{H} = -2\sum J_{ij}\mathbf{S}_i\cdot\mathbf{S}_j$ with $J>0$, Weiss molecular field $\mathbf{B}_E = \lambda\mathbf{M}$, spontaneous magnetization below $T_C$, Curie–Weiss law above $T_C$ $\chi = \frac{C}{T - T_C}$, spin waves / magnons $\hbar\omega \propto k^2$ and Bloch $T^{3/2}$ law); Antiferromagnetism and ferrimagnetism (two-sublattice model $J<0$, Néel temperature $T_N$, susceptibility above $T_N$ $\chi = \frac{C}{T+\theta}$, anisotropic $\chi_\parallel$ vs. $\chi_\perp$ below $T_N$, ferrimagnetism and ferrites); Ferromagnetic domains (origin of domains, Bloch wall thickness and energy, magnetization curve, hysteresis loop, retentivity, coercivity, soft vs. hard ferromagnets).

> **Opening Question (From Previous Part):** Just as electric dipoles align in dielectrics and ferroelectrics, how do orbital and spin magnetic moments create diamagnetism, paramagnetism, ferromagnetism, antiferromagnetism, and ferrimagnetism?

---

### 09.1 Magnetic Quantities, Bohr Magneton & Hund's Rules

**Guiding Question:** How do we quantify magnetization and susceptibility in SI units, and how do Hund's rules predict the ground-state magnetic moment of an ion?

**Plain-Language Idea:**
Every electron carries two sources of magnetism: its orbital loop around the nucleus and its intrinsic spin. Combining total orbital angular momentum $\mathbf{L}$ and spin $\mathbf{S}$ into $\mathbf{J} = \mathbf{L} + \mathbf{S}$ gives an atom's magnetic moment in units of the **Bohr magneton** $\mu_B$. For partially filled shells, **Hund's three rules** tell us which $(S, L, J)$ minimizes energy—so we immediately know whether an atom is non-magnetic ($J=0$) or paramagnetic ($J > 0$).

**Core Math, Conditions & Limits:**
- **Macroscopic Magnetic Quantities (SI):**

  $$
  \mathbf{B} = \mu_0\left(\mathbf{H} + \mathbf{M}\right) = \mu_0 \mu_r \mathbf{H}, \qquad \chi_m = \frac{\partial M}{\partial H} \quad (\text{linear: } \mathbf{M} = \chi_m\mathbf{H}), \qquad \mu_r = 1 + \chi_m
  $$

  where $\mathbf{B}$ is magnetic induction ($\text{T}$), $\mathbf{H}$ is magnetic field intensity ($\text{A/m}$), and $\mathbf{M}$ is magnetic dipole moment per unit volume ($\text{A/m}$).
- **Atomic Magnetic Moment, Landé $g_J$-Factor & Bohr Magneton:**

  $$
  \boldsymbol{\mu} = -g_J \mu_B \mathbf{J}/\hbar, \qquad \mu_B = \frac{e\hbar}{2m_e} \approx 9.274 \times 10^{-24}\text{ J/T}, \qquad g_J = 1 + \frac{J(J+1) + S(S+1) - L(L+1)}{2 J(J+1)}
  $$

  (For pure spin $L=0 \implies g_J = 2$; for pure orbital $S=0 \implies g_J = 1$.)
- **Hund's Rules (for Partially Filled $d$ or $f$ Shells, Applied in Strict Order):**
  1. **Maximize $S$** consistent with Pauli exclusion (fill orbitals with parallel spins first).
  2. **Maximize $L$** consistent with that maximum $S$.
  3. **Spin–orbit $J$:**
     - **Less than half-filled** shell: **$J = |L - S|$**.
     - **More than half-filled** shell: **$J = L + S$**.
     - **Exactly half-filled** shell ($L = 0$): $J = S$.
- **Validity & Limits:** In $3d$ transition-metal ions inside crystals, strong crystal fields often "quench" orbital angular momentum ($L_{\text{eff}} \approx 0 \implies J \approx S$), whereas $4f$ rare-earth ions keep $J$ unquenched because $4f$ shells are shielded deep inside the atom.

**GATE Exam Focus & Traps:**
- **Hund's Rule 3 Trap:** $J = |L - S|$ for $< 50\%$ full, and $J = L + S$ for $> 50\%$ full (e.g., $\text{Eu}^{3+}$ has $4f^6 \to S=3, L=3 \implies J = 3-3 = 0$, whereas $\text{Gd}^{3+}$ has $4f^7 \to S=7/2, L=0 \implies J=7/2$).
- **Classification by $\chi_m$:** Diamagnetic ($\chi_m < 0$, small $\sim -10^{-5}$); Paramagnetic ($\chi_m > 0$, small $\sim 10^{-5}\text{–}10^{-3}$); Ferromagnetic ($\chi_m \gg 1$).

**Logical Bridge:** What happens even in atoms with completely filled shells ($J=0$) when we switch on a magnetic field?

---

### 09.2 Diamagnetism (Langevin & Landau)

**Guiding Question:** Why does applying a magnetic field to *any* atom induce an opposing magnetic moment, and how do free conduction electrons also contribute a diamagnetic response?

**Plain-Language Idea:**
Diamagnetism is the quantum-atomic version of Lenz's law: turning on a magnetic field makes orbiting electrons precess at the Larmor frequency, creating a tiny induced current loop that opposes the applied field. Every material has this weak, temperature-independent diamagnetic response, though paramagnets and ferromagnets hide it behind much stronger permanent moments. Conduction electrons in metals also exhibit **Landau diamagnetism** from quantized cyclotron orbits.

**Core Math, Conditions & Limits:**
- **Larmor Theorem & Langevin Diamagnetic Susceptibility:** In a field $\mathbf{B} = \mu_0\mathbf{H}$, each electron precesses at Larmor frequency $\omega_L = \frac{eB}{2m_e}$. For $Z$ electrons per atom and $N$ atoms per unit volume, the induced atomic moment is $\mu_{\text{ind}} = -\frac{Z e^2 B}{4m_e}\langle \rho^2 \rangle$, where $\langle \rho^2 \rangle = \langle x^2 + y^2 \rangle = \frac{2}{3}\langle r^2 \rangle$ (spherical symmetry). Thus $M = N\mu_{\text{ind}}$ gives:

  $$
  \chi_{\text{dia}} = \frac{\mu_0 M}{B} = -\frac{\mu_0 N Z e^2 \langle r^2 \rangle}{6 m_e} \qquad (\text{negative, temperature-independent})
  $$

- **Landau Diamagnetism of Conduction Electrons:** Quantizing free-electron cyclotron motion in a magnetic field forms Landau levels $E_n = \left(n + \frac{1}{2}\right)\hbar\omega_c + \frac{\hbar^2 k_z^2}{2m}$ ($\omega_c = \frac{eB}{m}$), yielding an orbital diamagnetic susceptibility equal to exactly one-third of Pauli spin paramagnetism in magnitude:

  $$
  \chi_{\text{Landau}} = -\frac{1}{3}\chi_{\text{Pauli}} = -\frac{1}{3}\mu_0\mu_B^2 g(E_F)
  $$

  (Net free-electron susceptibility in simple metals is paramagnetic: $\chi_{\text{total}} = \chi_{\text{Pauli}} + \chi_{\text{Landau}} = +\frac{2}{3}\chi_{\text{Pauli}}$.)
- **Validity & Limits:** Note $\chi_{\text{dia}} \propto \langle r^2 \rangle$ depends only on electronic orbital size, independent of $T$. In metals with small effective mass $m^*$ (like $\text{Bi}$), $\chi_{\text{Landau}} \propto (m/m^*)^2$ can become huge and dominate!

**GATE Exam Focus & Traps:**
- **Larmor vs. Cyclotron Frequency Trap:** Larmor precession frequency is $\omega_L = \frac{eB}{2m}$, which is **half** the cyclotron frequency $\omega_c = \frac{eB}{m}$.
- **Hydrogen $\langle r^2 \rangle$ Link:** In atomic hydrogen ($Z=1, 1s$ state), $\langle r^2 \rangle = 3a_0^2$, so $\chi_{\text{dia}} = -\frac{\mu_0 N e^2 a_0^2}{2m_e}$.

#### Solved GATE PYQs

**PYQ 2016 — Q.25 (MCQ)**

> **Question:** A solid material is found to have a temperature independent magnetic susceptibility, $\chi = C$. Which of the following statements is correct?

- **(a)** If $C$ is positive, the material is a diamagnet
- **(b)** If $C$ is positive, the material is a ferromagnet
- **(c)** If $C$ is negative, the material could be a type I superconductor
- **(d)** If $C$ is positive, the material could be a type I superconductor

* **Related Sub-Topics:** Sub-Topic 10.1 (Meissner effect and $\chi = -1$ in Type-I superconductors).
* **Formulae & Principles Used:**
  - Diamagnets have negative, temperature-independent susceptibility ($\chi < 0$); Type-I superconductors below $T_c$ exhibit perfect diamagnetism ($\chi = -1$, independent of $T$ in the Meissner state).
* **Detailed Step-by-Step Solution:**
  1. **(a)** False (diamagnets have $\chi < 0$).
  2. **(b)** False (ferromagnets are strongly $T$-dependent and nonlinear).
  3. **(c)** True (for $T < T_c$ and $H < H_c$, a Type-I superconductor has constant $\chi = -1 < 0$).
  4. **(d)** False (superconductors are diamagnetic, $\chi = -1 < 0$).
* **Final Answer:** **(c) If $C$ is negative, the material could be a type I superconductor**
* **Exam Shortcut / Trap Check:** Positive, $T$-independent $\chi$ would be *Pauli* paramagnetism (not diamagnetism or ferromagnetism), while negative, $T$-independent $\chi = -1$ is a Type-I superconductor.

**Logical Bridge:** When atoms *do* have permanent magnetic moments ($J > 0$), thermal agitation fights against magnetic alignment—how do classical Langevin and quantum Brillouin theories describe paramagnetism?

---

### 09.3 Paramagnetism: Langevin, Brillouin, Pauli & Van Vleck

**Guiding Question:** How does magnetic alignment of permanent dipoles compete with thermal energy $k_B T$ to produce Curie's $1/T$ law, and how does quantum discreteness modify the saturation curve?

**Plain-Language Idea:**
An external magnetic field tries to line up permanent atomic moments, while thermal collisions knock them in random directions. At ordinary temperatures and weak fields, alignment is tiny and scales as $B/T$, giving **Curie's law** ($\chi = C/T$). At very low $T$ or huge $B$, all moments snap parallel and magnetization **saturates**. Unlike localized atomic moments, conduction electrons are restricted by Pauli exclusion and give weak, $T$-independent **Pauli paramagnetism**.

**Core Math, Conditions & Limits:**
- **Classical Langevin Theory (Continuous Dipole Angles):** Averaging $\cos\theta$ with Boltzmann weight $e^{\mu B\cos\theta/(k_B T)}$ gives $M = N\mu\,L(x)$ where $x = \frac{\mu B}{k_B T}$ and $L(x) = \coth x - \frac{1}{x}$.
- **Quantum Brillouin Theory (Discrete $M_J \in \{-J, \dots, +J\}$):**

  $$
  M = N g_J \mu_B J\, B_J(x), \qquad x = \frac{g_J \mu_B J B}{k_B T}, \qquad B_J(x) = \frac{2J+1}{2J}\coth\left(\frac{2J+1}{2J}x\right) - \frac{1}{2J}\coth\left(\frac{x}{2J}\right)
  $$

  - **Special case $J = 1/2$ ($g_J = 2$):** $B_{1/2}(x) = \tanh(x) \implies M = N\mu_B \tanh\left(\frac{\mu_B B}{k_B T}\right)$.
  - **High-$T$ / Weak-field limit ($x \ll 1$):** $B_J(x) \approx \frac{J+1}{3J}x$ yields **Curie's Law**:

    $$
    \chi = \frac{C}{T}, \qquad C = \frac{\mu_0 N g_J^2 \mu_B^2 J(J+1)}{3 k_B} = \frac{\mu_0 N p_{\text{eff}}^2 \mu_B^2}{3 k_B} \quad \left(p_{\text{eff}} = g_J\sqrt{J(J+1)}\right)
    $$

  - **Low-$T$ / High-field saturation ($x \gg 1$):** $B_J(x) \to 1 \implies M \to M_{\text{sat}} = N g_J \mu_B J$.
- **Pauli Paramagnetism & Van Vleck Paramagnetism:**
  - **Pauli (conduction electrons, $T \ll T_F$):** $\chi_{\text{Pauli}} = \mu_0\mu_B^2 g(E_F) = \frac{3 n \mu_0\mu_B^2}{2 E_F}$ (temperature-independent).
  - **Van Vleck:** Weak, positive, temperature-independent second-order perturbation contribution occurring in ions with $J = 0$ ground states (like $\text{Eu}^{3+}$) via field-induced mixing with low-lying excited $J > 0$ levels.
- **Validity & Limits:** As $J \to \infty$ (holding $\mu = g_J\mu_B J$ fixed), $B_J(x)$ reduces smoothly to the classical Langevin function $L(x)$.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.01, 8.0, 400)
def brillouin(J, x_arr):
    c1 = (2.0 * J + 1.0) / (2.0 * J)
    c2 = 1.0 / (2.0 * J)
    return c1 / np.tanh(c1 * x_arr) - c2 / np.tanh(c2 * x_arr)

B_half = np.tanh(x)
B_3half = brillouin(1.5, x)
L_x = 1.0 / np.tanh(x) - 1.0 / x

fig, ax = plt.subplots(figsize=(6.3, 4.0))
ax.plot(x, B_half, color='black', linestyle='-', lw=1.8, label=r'$J = 1/2$ ($\tanh x$)')
ax.plot(x, B_3half, color='#444444', linestyle='--', lw=1.7, label=r'$J = 3/2$')
ax.plot(x, L_x, color='#777777', linestyle='-.', lw=1.7, label=r'$J \to \infty$ (Langevin $L(x)$)')
ax.axhline(1.0, color='#888888', linestyle=':', lw=1.1)

ax.text(5.2, 0.42, r'Curie regime ($x \ll 1$):' + '\n' + r'$M \propto B/T$', fontsize=8.5)
ax.annotate(r'Saturation $M \to M_{\mathrm{sat}}$', xy=(6.5, 0.99), xytext=(4.3, 0.64),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(0.0, 8.0)
ax.set_ylim(0.0, 1.12)
ax.set_xlabel(r'$x = g_J \mu_B J B / (k_B T)$')
ax.set_ylabel(r'Normalized Magnetization $M / M_{\mathrm{sat}}$')
ax.set_title(r'Paramagnetism: Quantum Brillouin vs. Classical Langevin')
ax.legend(loc='lower right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.6)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Effective Magneton Number Trap:** $p_{\text{eff}} = g_J\sqrt{J(J+1)}$, **not** $g_J J$ (which is the saturation moment!).
- **Curie vs. Pauli Trap:** Localized non-interacting moments obey $\chi \propto 1/T$ (Curie), whereas degenerate conduction electrons obey $\chi = \text{const}$ (Pauli).

#### Solved GATE PYQs

**PYQ 2021 — Q.13 (NAT)**

> **Question:** Consider an atomic gas with number density $n = 10^{20}\text{ m}^{-3}$, in the ground state at $300\text{ K}$. The valence electronic configuration of atoms is $f^7$. The paramagnetic susceptibility of the gas $\chi = m \times 10^{-11}$. The value of $m$ (rounded off to two decimal places) is ________.
> (Given: Magnetic permeability of free space $\mu_0 = 4\pi \times 10^{-7}\text{ H m}^{-1}$
> Bohr magneton $\mu_B = 9.274 \times 10^{-24}\text{ A m}^2$
> Boltzmann constant $k_B = 1.3807 \times 10^{-23}\text{ J K}^{-1}$)

* **Related Sub-Topics:** Sub-Topic 09.1 (Hund's rules and Landé $g$-factor).
* **Formulae & Principles Used:**
  - Hund's rules for half-filled $f^7$ ($l = 3$, 7 orbitals): $S = \frac{7}{2}$, $L = \sum_{m_l=-3}^{3} m_l = 0$, $J = S = \frac{7}{2}$, and $g_J = 2$.
  - Curie susceptibility: $\chi = \frac{\mu_0 n g_J^2 \mu_B^2 J(J+1)}{3 k_B T}$.
* **Detailed Step-by-Step Solution:**
  1. Compute $g_J^2 J(J+1) = 2^2 \cdot \frac{7}{2}\left(\frac{9}{2}\right) = 63$.
  2. Substitute all given constants ($n = 10^{20}\text{ m}^{-3}$, $T = 300\text{ K}$):

     $$
     \chi = \frac{(4\pi \times 10^{-7})(10^{20})(63)(9.274 \times 10^{-24})^2}{3(1.3807 \times 10^{-23})(300)} = \frac{6.809 \times 10^{-31}}{1.2426 \times 10^{-20}} \approx 5.48 \times 10^{-11}
     $$

  3. Thus $m = 5.48$.
* **Final Answer:** **5.48** (accepted range: $5.45$–$5.51$)
* **Exam Shortcut / Trap Check:** Any half-filled subshell ($p^3, d^5, f^7$) has $L = 0$, so $J = S$ and $g_J = 2$—giving $p_{\text{eff}}^2 = 4 S(S+1) = 63$.

---

**PYQ 2025 — Q.23 (MCQ)**

> **Question:** A paramagnetic material containing paramagnetic ions with total angular momentum $J = \frac{1}{2}$ is kept at absolute temperature $T$. The ratio of the magnetic field required for $80\%$ of the ions to be in the lowest energy state to that required for having $60\%$ of the ions to be in the lowest energy state at the same temperature is

- **(A)** $\frac{2\ln 2}{\ln\left(\frac{3}{2}\right)}$
- **(B)** $\frac{\ln 2}{\ln\left(\frac{3}{2}\right)}$
- **(C)** $\frac{3\ln 2}{\ln\left(\frac{3}{2}\right)}$
- **(D)** $\frac{\ln 3}{\ln\left(\frac{3}{2}\right)}$

* **Formulae & Principles Used:**
  - Two-level ($J = 1/2$) Boltzmann occupation of the lower energy state ($E_- = -\mu B$, $E_+ = +\mu B$):

    $$
    p_- = \frac{e^{\beta \mu B}}{e^{\beta \mu B} + e^{-\beta \mu B}} = \frac{1}{1 + e^{-2\beta \mu B}} \implies e^{2\beta \mu B} = \frac{p_-}{1 - p_-}
    $$

* **Detailed Step-by-Step Solution:**
  1. For $p_- = 0.80$: $e^{2\beta \mu B_1} = \frac{0.80}{0.20} = 4 \implies 2\beta \mu B_1 = \ln(4) = 2\ln 2$.
  2. For $p_- = 0.60$: $e^{2\beta \mu B_2} = \frac{0.60}{0.40} = \frac{3}{2} \implies 2\beta \mu B_2 = \ln\left(\frac{3}{2}\right)$.
  3. Divide to get the field ratio:

     $$
     \frac{B_1}{B_2} = \frac{2\ln 2}{\ln(3/2)}
     $$

* **Final Answer:** **(A) $\frac{2\ln 2}{\ln\left(\frac{3}{2}\right)}$**
* **Exam Shortcut / Trap Check:** Using odds ratio $\frac{p_-}{p_+} = e^{\Delta E / (k_B T)}$ avoids solving quadratic or $\tanh$ equations.

---

**PYQ 2025 — Q.63 (NAT)**

> **Question:** Consider $6$ identical, non-interacting, spin $1/2$ atoms arranged on a crystal lattice at absolute temperature $T$. The $z$-component of the magnetic moment of each of these atoms can be $\pm\mu_B$. If $P$ and $Q$ are the probabilities of the net magnetic moment of the solid being $2\mu_B$ and $6\mu_B$ respectively, what is the value of $P/Q$ (in integer)?

* **Formulae & Principles Used:**
  - Binomial microstate count for $N$ distinguishable lattice sites with $n_\uparrow$ spins up and $n_\downarrow = N - n_\uparrow$ spins down: $\Omega(n_\uparrow) = \binom{N}{n_\uparrow}$.
  - Net magnetic moment $M_z = (n_\uparrow - n_\downarrow)\mu_B = (2n_\uparrow - N)\mu_B$.
* **Detailed Step-by-Step Solution:**
  1. Since no external magnetic field is applied ($B = 0$), all $2^6 = 64$ spin configurations have equal energy ($E = 0$) and equal Boltzmann weight.
  2. For $M_z = 6\mu_B$: $2n_\uparrow - 6 = 6 \implies n_\uparrow = 6$, which occurs in $\Omega_Q = \binom{6}{6} = 1$ way.
  3. For $M_z = 2\mu_B$: $2n_\uparrow - 6 = 2 \implies n_\uparrow = 4$, which occurs in $\Omega_P = \binom{6}{4} = \frac{6 \times 5}{2} = 15$ ways.
  4. Therefore, $\frac{P}{Q} = \frac{\Omega_P}{\Omega_Q} = \frac{15}{1} = 15$.
* **Final Answer:** **15**
* **Exam Shortcut / Trap Check:** In zero magnetic field, probability ratios reduce directly to the ratio of binomial degeneracies $\binom{6}{4} / \binom{6}{6} = 15$.

**Logical Bridge:** In paramagnets, neighboring spins ignore each other—what happens when quantum mechanical exchange forces lock neighboring spins parallel below a critical temperature $T_C$?

---

### 09.4 Ferromagnetism, Molecular Field & Spin Waves (Magnons)

**Guiding Question:** Why do spins align spontaneously below the Curie temperature $T_C$, how does the Weiss molecular field yield the Curie–Weiss law, and why do spin waves give Bloch's $T^{3/2}$ law?

**Plain-Language Idea:**
Ferromagnetism does *not* come from tiny bar-magnet dipole forces (which are far too weak); it comes from the **quantum exchange interaction** rooted in Pauli antisymmetry and Coulomb repulsion. Below $T_C$, Pierre Weiss modeled this exchange as an enormous internal "molecular field" $\lambda\mathbf{M}$ that keeps spins aligned even at zero external field. At low temperatures, thermally excited ripples of tipped spins—quantized **magnons**—reduce the saturation magnetization following Bloch's $T^{3/2}$ law.

**Core Math, Conditions & Limits:**
- **Heisenberg Exchange Hamiltonian:**

  $$
  \hat{H} = -2\sum_{i < j} J_{ij}\,\mathbf{S}_i\cdot\mathbf{S}_j \qquad (J > 0 \text{ favors parallel spins / ferromagnetism})
  $$

- **Weiss Molecular Field & Curie–Weiss Law:** Total effective field $\mathbf{B}_{\text{eff}} = \mathbf{B}_0 + \lambda\mathbf{M}$ (or $\mathbf{H}_{\text{eff}} = \mathbf{H} + \lambda'\mathbf{M}$).
  - **Above $T_C$ ($T > T_C$, small $H$):** $M = \frac{C}{T}(H + \lambda' M) \implies$ **Curie–Weiss Law**:

    $$
    \chi = \frac{C}{T - T_C}, \qquad T_C = \lambda' C \quad \text{(Paramagnetic Curie temperature)}
    $$

  - **Below $T_C$ ($T < T_C$, $H = 0$):** Self-consistent solution of $M(T) = M_s(0) B_J\left(\frac{g_J\mu_B J \mu_0 \lambda' M(T)}{k_B T}\right)$ produces **spontaneous magnetization** $M_s(T)$, dropping continuously to $0$ at $T_C$ as $(T_C - T)^{1/2}$ in mean-field theory.
- **Spin Waves (Magnons) & Bloch $T^{3/2}$ Law:** Low-energy collective spin excitations in a ferromagnet ($J > 0$, spin $S$, lattice spacing $a$) have a **quadratic** dispersion at long wavelengths ($ka \ll 1$):

  $$
  \hbar\omega = 2 J S a^2 k^2 \propto k^2
  $$

  Because $\omega \propto k^2$ in 3D, magnon density of states is $g(\omega) \propto \omega^{1/2}$, giving number of excited magnons $\Delta M \propto \int_0^\infty \frac{\omega^{1/2}d\omega}{e^{\hbar\omega/(k_B T)} - 1} \propto T^{3/2}$:

  $$
  \frac{M(0) - M(T)}{M(0)} \propto T^{3/2} \quad \text{(Bloch } T^{3/2} \text{ Law)}, \qquad C_{\text{magnon}} \propto T^{3/2}
  $$

- **Validity & Limits:** Mean-field theory overestimates $T_C$ slightly and gives critical exponent $\beta = 1/2$, while experimental 3D Heisenberg ferromagnets follow $\beta \approx 0.365$ near $T_C$.

**GATE Exam Focus & Traps:**
- **Magnon vs. Phonon Dispersion Trap:** Ferromagnetic magnons have **$\omega \propto k^2$** ($\implies C_{\text{mag}} \propto T^{3/2}$), whereas acoustic phonons (and *antiferromagnetic* magnons!) have **$\omega \propto k$** ($\implies C \propto T^3$).
- **Curie vs. Curie–Weiss Sign Trap:** Ferromagnet above $T_C$: $\chi = \frac{C}{T - T_C}$ (diverges at $T = T_C$).

**Logical Bridge:** What happens when the exchange integral $J$ is **negative** ($J < 0$), forcing neighboring spins to point in *opposite* directions?

---

### 09.5 Antiferromagnetism & Ferrimagnetism

**Guiding Question:** How does a two-sublattice model with $J < 0$ explain the sharp susceptibility peak at the Néel temperature $T_N$, and how do ferrimagnets keep a net magnetization?

**Plain-Language Idea:**
When the exchange integral $J$ is negative, adjacent spins lock **antiparallel** on two interpenetrating sublattices $A$ and $B$. In an **antiferromagnet** (like $\text{MnO}$), $M_A$ and $M_B$ are equal and opposite, giving zero net magnetization below the **Néel temperature** $T_N$ and a characteristic kink where $\chi$ peaks at $T_N$. In a **ferrimagnet** (like magnetite $\text{Fe}_3\text{O}_4$ or ferrites), $M_A \neq M_B$, so cancellation is incomplete and a net spontaneous magnetization survives!

**Core Math, Conditions & Limits:**
- **Two-Sublattice Molecular Field ($J < 0$):** Effective fields on sublattices $A$ and $B$ are $\mathbf{H}_A = \mathbf{H} - \lambda_{AB}\mathbf{M}_B$ and $\mathbf{H}_B = \mathbf{H} - \lambda_{AB}\mathbf{M}_A$ ($\lambda_{AB} > 0$, ignoring intra-sublattice $\lambda_{AA}$).
- **Susceptibility Above $T_N$ ($T > T_N$):** Summing $M = M_A + M_B$ yields:

  $$
  \chi = \frac{C}{T + \theta} \qquad \left(\theta = T_N \text{ if only } \lambda_{AB} \neq 0; \text{ generally } \theta > 0\right)
  $$

  Notice the **$+\theta$** in the denominator (unlike $T - T_C$ in ferromagnets!).
- **Anisotropic Susceptibility Below $T_N$ ($T < T_N$):**
  - **$\mathbf{H} \perp$ spin axis ($\chi_\perp$):** Field cants both sublattices slightly; $\chi_\perp(T) \approx \chi(T_N) = \text{constant}$ down to $T = 0$.
  - **$\mathbf{H} \parallel$ spin axis ($\chi_\parallel$):** Opposing spins cannot flip easily as $T \to 0$; $\chi_\parallel(T)$ drops smoothly from $\chi(T_N)$ down to **$0$ at $T = 0\text{ K}$**.
  - For a polycrystalline powder: $\chi_{\text{powder}}(0) = \frac{2}{3}\chi_\perp(0) + \frac{1}{3}\chi_\parallel(0) = \frac{2}{3}\chi(T_N)$.
- **Ferrimagnetism (Ferrites, e.g., $\text{MO}\cdot\text{Fe}_2\text{O}_3$):** Antiparallel sublattices with **unequal** moments ($|\mathbf{M}_A| \neq |\mathbf{M}_B|$) give spontaneous net magnetization $|\mathbf{M}_A - \mathbf{M}_B| > 0$ below $T_C$ (or $T_{FN}$), while remaining electrical **insulators** (crucial for high-frequency transformers with minimal eddy-current loss).
- **Validity & Limits:** Plotting $1/\chi$ vs. $T$ cleanly separates all three classes: Curie ($\theta=0$, through origin), Ferromagnet ($T$-intercept at $+T_C$), and Antiferromagnet ($T$-intercept at $-\theta$).

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

T = np.linspace(0.05, 2.5, 500)
Tc = 1.0
Tn = 1.0

chi_para = 1.0 / T
chi_ferro = np.where(T > Tc + 0.08, 1.0 / (T - Tc), np.nan)
chi_af_above = np.where(T >= Tn, 1.0 / (T + Tn), np.nan)
chi_af_perp = np.where(T <= Tn, 1.0 / (2.0 * Tn), np.nan)
chi_af_par = np.where(T <= Tn, (1.0 / (2.0 * Tn)) * (T / Tn)**1.6, np.nan)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.9))
ax1.plot(T, chi_para, color='#666666', linestyle=':', lw=1.6, label=r'Paramagnet ($C/T$)')
ax1.plot(T, chi_ferro, color='black', linestyle='-', lw=1.8, label=r'Ferromagnet ($T>T_C$)')
ax1.plot(T, chi_af_above, color='#333333', linestyle='--', lw=1.7, label=r'Antiferro ($T>T_N$)')
ax1.plot(T, chi_af_perp, color='#333333', linestyle='-.', lw=1.4, label=r'$\chi_\perp$ ($T<T_N$)')
ax1.plot(T, chi_af_par, color='#333333', linestyle='--', lw=1.4, label=r'$\chi_\parallel$ ($T<T_N$)')
ax1.axvline(1.0, color='#999999', linestyle=':', lw=1.0)
ax1.set_xlim(0.0, 2.8)
ax1.set_ylim(0.0, 5.2)
ax1.set_xlabel(r'Temperature $T / T_c$')
ax1.set_ylabel(r'Susceptibility $\chi(T)$')
ax1.set_title(r'$\chi(T)$ Comparison')
ax1.legend(loc='upper right', fontsize=7)
ax1.grid(True, linestyle=':', alpha=0.5)

T_lin = np.linspace(-1.2, 2.5, 200)
ax2.plot(T_lin, T_lin, color='#666666', linestyle=':', lw=1.6, label=r'Para (through $0$)')
ax2.plot(T_lin, T_lin - Tc, color='black', linestyle='-', lw=1.8, label=r'Ferro ($+T_C$)')
ax2.plot(T_lin, T_lin + Tn, color='#333333', linestyle='--', lw=1.7, label=r'Antiferro ($-\theta$)')
ax2.axhline(0.0, color='black', lw=0.9)
ax2.axvline(0.0, color='#888888', lw=0.8)
ax2.set_xlim(-1.2, 2.5)
ax2.set_ylim(-0.5, 3.5)
ax2.set_xlabel(r'Temperature $T / T_c$')
ax2.set_ylabel(r'Inverse Susceptibility $C / \chi$')
ax2.set_title(r'Curie–Weiss $1/\chi(T)$ Intercepts')
ax2.legend(loc='upper left', fontsize=7.5)
ax2.grid(True, linestyle=':', alpha=0.5)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Powder Limit Trap:** At $T = 0\text{ K}$, a single-crystal antiferromagnet has $\chi_\parallel(0) = 0$, while a **polycrystalline** antiferromagnet has $\chi_{\text{powder}}(0) = \frac{2}{3}\chi(T_N)$.
- **$1/\chi$ Intercept Trap:** Extrapolating $1/\chi$ vs. $T$ gives $T$-intercept $+T_C$ (ferro), $0$ (para), and $-\theta$ (antiferro).

#### Solved GATE PYQs

**PYQ 2018 — Q.8 (MCQ)**

> **Question:** The high temperature magnetic susceptibility of solids having ions with magnetic moments can be described by $\chi \propto \frac{1}{T + \theta}$ where $T$ as absolute temperature and $\theta$ as constant. The three behaviors i.e., paramagnetic, ferromagnetic and anti-ferromagnetic are described, respectively, by

- **(a)** $\theta < 0, \theta > 0, \theta = 0$
- **(b)** $\theta > 0, \theta < 0, \theta = 0$
- **(c)** $\theta = 0, \theta < 0, \theta > 0$
- **(d)** $\theta = 0, \theta > 0, \theta < 0$

* **Related Sub-Topics:** Sub-Topic 09.3 (Curie law) and Sub-Topic 09.4 (Curie–Weiss law).
* **Formulae & Principles Used:**
  - Curie–Weiss law written as $\chi = \frac{C}{T + \theta}$:
    - **Paramagnet** ($\chi = C/T$): $\theta = 0$.
    - **Ferromagnet** ($\chi = \frac{C}{T - T_C}$): $\theta = -T_C < 0$.
    - **Antiferromagnet** ($\chi = \frac{C}{T + T_N}$): $\theta = +T_N > 0$.
* **Detailed Step-by-Step Solution:**
  1. Match the denominator $T + \theta$ to each magnetic phase:
     - Paramagnetic: $\theta = 0$.
     - Ferromagnetic (diverges at $T = T_C > 0$): $T + \theta = T - T_C \implies \theta < 0$.
     - Antiferromagnetic (suppressed below Curie law): $T + \theta = T + T_N \implies \theta > 0$.
* **Final Answer:** **(c) $\theta = 0, \theta < 0, \theta > 0$**
* **Exam Shortcut / Trap Check:** Always check the sign in the denominator! Here it is written $T + \theta$ (not $T - \theta_p$), so ferromagnetic is $\theta < 0$ and antiferromagnetic is $\theta > 0$.

---

**PYQ 2024 — Q.44 (MSQ)**

> **Question:** An infinite one dimensional lattice extends along $x$-axis. At each lattice site there exits an ion with spin $\frac{1}{2}$. The spin can point either in $+z$ or $-z$ direction only. Let $S_P, S_F$ and $S_A$ denote the entropies of paramagnetic, ferromagnetic and antiferromagnetic configurations, respectively. Which of the following relation is/are true?

- **(A)** $S_P > S_F$
- **(B)** $S_A > S_F$
- **(C)** $S_A = 4S_F$
- **(D)** $S_P > S_A$

* **Formulae & Principles Used:**
  - Boltzmann entropy: $S = k_B \ln \Omega$, where $\Omega$ is the number of accessible microstates.
* **Detailed Step-by-Step Solution:**
  1. **Paramagnetic ($P$):** Each of the $N$ spins can point independently $\uparrow$ or $\downarrow$, giving $\Omega_P = 2^N \implies S_P = N k_B \ln 2$.
  2. **Ferromagnetic ($F$):** All spins aligned ($\uparrow\uparrow\uparrow\dots$ or $\downarrow\downarrow\downarrow\dots$) gives $\Omega_F = 2 \implies S_F = k_B \ln 2$.
  3. **Antiferromagnetic ($A$):** Strictly alternating ($\uparrow\downarrow\uparrow\downarrow\dots$ or $\downarrow\uparrow\downarrow\uparrow\dots$) gives $\Omega_A = 2 \implies S_A = k_B \ln 2 = S_F$.
  4. Comparing entropies: $S_P > S_F$ and $S_P > S_A$ (while $S_A = S_F$, ruling out (B) and (C)).
* **Final Answer:** **(A), (D)**
* **Exam Shortcut / Trap Check:** Both ordered 1D ground states (ferromagnetic and Néel antiferromagnetic) have exact two-fold global reversal degeneracy ($\Omega = 2$), so $S_F = S_A \ll S_P$.

**Logical Bridge:** If a piece of iron is spontaneously magnetized below $T_C = 1043\text{ K}$, why does an ordinary iron bar on your desk not act like a strong permanent magnet until you magnetize it?

---

### 09.6 Ferromagnetic Domains & Hysteresis

**Guiding Question:** Why do ferromagnets break into microscopic magnetic domains, what determines the thickness of a Bloch domain wall, and how does domain motion create hysteresis?

**Plain-Language Idea:**
A single uniformly magnetized iron block creates huge external magnetic field lines around itself, costing enormous magnetostatic energy. To eliminate this stray field, the crystal splits into **domains** magnetized in different directions so the external flux closes inside the sample. Separating two domains is a **Bloch wall** where spins rotate gradually over tens of nanometers—balancing exchange energy (which wants wide walls) against crystal anisotropy energy (which wants thin walls).

**Core Math, Conditions & Limits:**
- **Origin of Domains & Bloch Wall Thickness ($\delta$):**
  - **Exchange energy per unit wall area:** Prefers a *gradual* spin rotation over $N$ atomic planes: $\sigma_{\text{ex}} \sim \frac{\pi^2 J S^2}{N a^2}$.
  - **Magnetocrystalline anisotropy energy per unit wall area:** Prefers *sharp* transitions along easy axes: $\sigma_{\text{anis}} \sim K N a$ ($K$ is anisotropy constant).
  - Minimizing total wall energy $\sigma_w = \sigma_{\text{ex}} + \sigma_{\text{anis}}$ with respect to $N$ ($\delta = N a$) gives equilibrium Bloch wall thickness and energy:

    $$
    \delta = \pi\sqrt{\frac{J S^2}{K a}}, \qquad \sigma_w \sim \sqrt{\frac{J S^2 K}{a}}
    $$

- **Magnetization Curve & Hysteresis Loop ($B$–$H$ or $M$–$H$):**
  1. **Low $H$:** Reversible **domain-wall motion** (domains aligned with $\mathbf{H}$ grow at the expense of others).
  2. **Intermediate $H$:** Irreversible wall jumps (Barkhausen jumps past defects).
  3. **High $H$:** **Domain rotation** into the field direction until **saturation magnetization** $M_s$.
  - **Retentivity (Remanence) $B_r$ / $M_r$:** Remaining magnetization when external $H$ returns to $0$.
  - **Coercivity $H_c$:** Reverse field needed to drive $B$ (or $M$) back to $0$.
  - **Hysteresis Loss:** Energy dissipated per cycle per unit volume $= \oint \mathbf{H}\cdot d\mathbf{B} = \mu_0\oint \mathbf{H}\cdot d\mathbf{M}$ (area of $B$–$H$ loop).
- **Soft vs. Hard Ferromagnets:**
  - **Soft** (e.g., soft iron, silicon steel; transformer cores): **Low coercivity $H_c$**, narrow hysteresis loop (low loss), high permeability $\mu_r$.
  - **Hard** (e.g., Alnico, $\text{Nd}_2\text{Fe}_{14}\text{B}$; permanent magnets): **High coercivity $H_c$**, high retentivity $B_r$, wide hysteresis loop.
- **Validity & Limits:** Below a critical nanoscale particle radius ($r_c \sim 10\text{–}100\text{ nm}$), creating a Bloch domain wall costs more energy than the magnetostatic energy saved, so nanoparticles remain **single-domain** with very high coercivity.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

H = np.linspace(-2.5, 2.5, 500)
Hc = 0.65
M_upper = np.tanh(1.8 * (H + Hc))
M_lower = np.tanh(1.8 * (H - Hc))
H_vir = np.linspace(0.0, 2.5, 250)
M_vir = np.tanh(1.4 * H_vir)

Mr = np.tanh(1.8 * Hc)

fig, ax = plt.subplots(figsize=(6.2, 4.1))
ax.plot(H, M_upper, color='black', linestyle='-', lw=1.8, label=r'Hysteresis loop')
ax.plot(H, M_lower, color='black', linestyle='-', lw=1.8)
ax.plot(H_vir, M_vir, color='#555555', linestyle='--', lw=1.6, label=r'Virgin curve (wall motion $\to$ rotation)')

ax.axhline(0.0, color='#888888', lw=0.9)
ax.axvline(0.0, color='#888888', lw=0.9)
ax.plot([0.0, -Hc], [Mr, 0.0], 'ko', ms=5)
ax.annotate(r'Remanence $M_r$', xy=(0.0, Mr), xytext=(0.25, Mr + 0.05),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.annotate(r'Coercivity $-H_c$', xy=(-Hc, 0.0), xytext=(-1.6, 0.25),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))
ax.text(2.40, 0.84, r'Saturation $M_s$', fontsize=8.5, ha='right')

ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-1.2, 1.25)
ax.set_xlabel(r'Applied Magnetic Field $H$')
ax.set_ylabel(r'Magnetization $M / M_s$')
ax.set_title(r'Ferromagnetic Hysteresis Loop ($M_s, M_r, H_c$)')
ax.legend(loc='lower right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Soft vs. Hard Trap:** Transformer cores need **soft** magnets (minimum hysteresis loop area = minimum heat loss per AC cycle), whereas permanent magnets need **hard** magnets (large $H_c$ and large $B_r$).

---

## Part 09 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Quantities & Hund's Rules | $\mathbf{B} = \mu_0(\mathbf{H}+\mathbf{M})$, $\mu_r = 1+\chi_m$ | $J = \lvert L-S\rvert$ ($<50\%$); $J = L+S$ ($>50\%$) | Reversing Hund's rule 3 for $<$ vs $>$ half-full |
| Diamagnetism | $\chi_{\text{dia}} = -\frac{\mu_0 N Z e^2\langle r^2\rangle}{6m_e}$, $\chi_L = -\frac{1}{3}\chi_P$ | $\omega_L = \frac{eB}{2m}$; $\chi_{\text{dia}} < 0$, $T$-independent | Using $\omega_c = \frac{eB}{m}$ instead of $\omega_L = \frac{eB}{2m}$ |
| Paramagnetism | $M = N g_J\mu_B J B_J(x)$, $\chi = \frac{C}{T}$, $\chi_P = \mu_0\mu_B^2 g(E_F)$ | $p_{\text{eff}} = g_J\sqrt{J(J+1)}$; Curie $x \ll 1$ | Using $g_J J$ instead of $g_J\sqrt{J(J+1)}$ in Curie $C$ |
| Ferromagnetism & Magnons | $\chi = \frac{C}{T-T_C}$ ($T>T_C$), $\hbar\omega \propto k^2 \implies \Delta M \propto T^{3/2}$ | Heisenberg $J > 0$; $C_{\text{mag}} \propto T^{3/2}$ | Confusing magnon $T^{3/2}$ with phonon $T^3$ |
| Antiferro & Ferrimagnetism | $\chi = \frac{C}{T+\theta}$ ($T>T_N$); $\chi_{\text{powder}}(0) = \frac{2}{3}\chi(T_N)$ | $J < 0$; ferrites have $M_A \neq M_B$ | Using $T - \theta$ instead of $T + \theta$ for antiferromagnets |
| Domains & Hysteresis | $\delta = \pi\sqrt{JS^2/(Ka)}$; Loop area $= \oint H\,dB$ | Soft: small $H_c$; Hard: large $H_c, B_r$ | Choosing hard ferromagnets for AC transformer cores |

> **Next Question (Leads to Part 10):** Cooling certain metals below a critical temperature $T_c$ does not just drop electrical resistance to zero—it actively expels all magnetic flux from inside the bulk; how do London, Ginzburg–Landau, and BCS theories explain superconductivity?

---

## Part 10: Superconductivity
**Syllabus Keywords Covered:** Fundamental phenomenology (zero DC resistivity below $T_c$, critical field $H_c(T) \approx H_c(0)[1 - (T/T_c)^2]$, Silsbee's rule, Meissner–Ochsenfeld effect $\mathbf{B}=\mathbf{0}$ inside bulk, $\chi=-1$, distinction from perfect conductor); Type-I and Type-II superconductors ($-M$ vs. $H$ curves, $H_c$ vs. $H_{c1}, H_{c2}$, Abrikosov vortex state, surface energy sign, Ginzburg–Landau parameter $\kappa = \lambda/\xi$ with $1/\sqrt{2}$ threshold); London equations and length scales (first & second London equations, $\nabla^2\mathbf{B} = \mathbf{B}/\lambda_L^2$, $\lambda_L = \sqrt{\frac{m}{\mu_0 n_s e^2}}$, Pippard coherence length $\xi$); Thermodynamics and isotope effect ($G_n - G_s = \frac{1}{2}\mu_0 H_c^2$, $S_s < S_n$, second-order transition at $H=0$ with $\Delta C$ / Rutgers' formula, $C_{es} \propto e^{-\Delta/(k_B T)}$, isotope effect $T_c M^\alpha = \text{const}$); BCS theory (electron–phonon–electron attraction, Cooper pairs $\mathbf{k}\uparrow, -\mathbf{k}\downarrow$, condensation, $2\Delta(0) \approx 3.53\,k_B T_c$, $k_B T_c \approx 1.13\,\hbar\omega_D e^{-1/[N(0)V]}$); Flux quantization & tunneling (flux quantum $\Phi_0 = \frac{h}{2e} \approx 2.07\times 10^{-15}\text{ Wb}$, DC and AC Josephson effects $I = I_c\sin\phi$, $\frac{d\phi}{dt} = \frac{2eV}{\hbar}$).

> **Opening Question (From Previous Part):** Cooling certain metals below a critical temperature $T_c$ does not just drop electrical resistance to zero—it actively expels all magnetic flux from inside the bulk; how do London, Ginzburg–Landau, and BCS theories explain superconductivity?

---

### 10.1 Fundamental Phenomenology & The Meissner–Ochsenfeld Effect

**Guiding Question:** Why is a superconductor fundamentally more than just a "perfect conductor" with zero resistance, and how do temperature and current limit the superconducting state?

**Plain-Language Idea:**
Below a critical temperature $T_c$, a superconductor's DC electrical resistance drops abruptly to **strictly zero**. Even more remarkably, cooling a superconductor through $T_c$ inside a weak magnetic field actively pushes all magnetic field lines out of its interior ($\mathbf{B} = \mathbf{0}$)—the **Meissner effect**. A hypothetical "perfect conductor" would trap whatever magnetic flux was already inside it ($\frac{d\mathbf{B}}{dt} = \mathbf{0}$), whereas a true superconductor always expels flux ($\mathbf{B} = \mathbf{0}$), making superconductivity a reversible thermodynamic phase.

**Core Math, Conditions & Limits:**
- **Critical Temperature $T_c$ & Critical Magnetic Field $H_c(T)$:** Superconductivity is destroyed if $T > T_c$ or applied field exceeds $H_c(T)$:

  $$
  H_c(T) \approx H_c(0)\left[1 - \left(\frac{T}{T_c}\right)^2\right]
  $$

- **Silsbee's Rule (Critical Current $I_c$):** A current $I$ in a superconducting wire of radius $R$ creates a surface magnetic field $H_{\text{surf}} = \frac{I}{2\pi R}$. Superconductivity breaks down when total surface field (self + external) reaches $H_c$:

  $$
  I_c = 2\pi R\, H_c(T) \qquad \left(\text{or } 2\pi R(H_c - 2H_{\text{ext}}) \text{ in transverse external field } H_{\text{ext}}\right)
  $$

- **Meissner–Ochsenfeld Effect & Perfect Diamagnetism:** Inside bulk superconductor ($T < T_c, H < H_c$):

  $$
  \mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M}) = \mathbf{0} \implies \mathbf{M} = -\mathbf{H} \implies \chi = \frac{M}{H} = -1 \quad (\text{SI})
  $$

- **Perfect Conductor vs. Superconductor:**
  - **Perfect conductor ($\rho = 0$ only):** Maxwell + Ohm gives $\mathbf{E} = \mathbf{0} \implies \frac{\partial\mathbf{B}}{\partial t} = -\nabla\times\mathbf{E} = \mathbf{0}$ (flux is *frozen* inside if field-cooled, so final state depends on cooling history!).
  - **Superconductor:** $\mathbf{B} = \mathbf{0}$ inside regardless of whether field was applied before or after cooling (true equilibrium thermodynamic state).
- **Validity & Limits:** Zero resistivity holds for **DC** currents; at finite AC frequencies ($\hbar\omega > 2\Delta$), photons break Cooper pairs and cause dissipation.

**GATE Exam Focus & Traps:**
- **Field-Cooling Trap:** Cooling in a constant magnetic field ($H < H_c$) from $T > T_c$ to $T < T_c$ leaves $\mathbf{B}_{\text{inside}} = \mathbf{B}_{\text{ext}}$ in a **perfect conductor**, but expels it to $\mathbf{B}_{\text{inside}} = \mathbf{0}$ in a **superconductor**.
- **Silsbee Geometry Trap:** Remember $H_{\text{surf}} = \frac{I}{2\pi R}$ (using $H$, not $B = \mu_0 H$) when relating $I_c$ to $H_c$.

#### Solved GATE PYQs

**PYQ 2019 — Q.9 (MCQ)**

> **Question:** The relative magnetic permeability of a type-I superconductor is

- **(a)** $0$
- **(b)** $-1$
- **(c)** $2\pi$
- **(d)** $\frac{1}{4\pi}$

* **Formulae & Principles Used:**
  - Meissner effect: $\mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M}) = \mu_0\mu_r \mathbf{H} = \mathbf{0}$ inside a bulk Type-I superconductor ($\chi = -1$).
  - Relation between $\mu_r$ and $\chi$: $\mu_r = 1 + \chi$.
* **Detailed Step-by-Step Solution:**
  1. Since $\mathbf{B} = \mathbf{0}$ inside the superconductor for $\mathbf{H} \neq \mathbf{0}$, we have $\chi = -1$.
  2. Thus relative permeability $\mu_r = 1 + \chi = 1 - 1 = 0$.
* **Final Answer:** **(a) $0$**
* **Exam Shortcut / Trap Check:** $\chi = -1$ (susceptibility) while $\mu_r = 1 + \chi = 0$ (relative permeability)—never select $-1$ for $\mu_r$!

---

**PYQ 2023 — Q.21 (MCQ)**

> **Question:** The figure schematically shows the $M$ (magnetization) - $H$ (magnetic field) plots for certain types of materials. Here $M$ and $H$ are plotted in the same scale and units. Which one of the following is the most appropriate combination?

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6, 4.5))
H_line = np.linspace(0, 3.0, 100)
ax.plot(H_line, 0.1 * H_line, color='black', ls='--', lw=1.5)
ax.plot(H_line, -0.1 * H_line, color='black', ls=':', lw=1.5)
ax.plot(H_line, -1.0 * H_line, color='black', ls='-', lw=1.6)
H_s = np.linspace(0, 0.45, 50)
ax.plot(H_s, -8.0 * H_s, color='black', ls='-.', lw=1.5)

ax.annotate('(P)', xy=(3.0, 0.3), xytext=(4, 0), textcoords='offset points', fontsize=10)
ax.annotate('(Q)', xy=(3.0, -0.3), xytext=(4, -2), textcoords='offset points', fontsize=10)
ax.annotate('(R)', xy=(3.0, -3.0), xytext=(4, -4), textcoords='offset points', fontsize=10)
ax.annotate('(S)', xy=(0.45, -3.6), xytext=(4, -4), textcoords='offset points', fontsize=10)

ax.axhline(0, color='black', lw=1.2)
ax.axvline(0, color='black', lw=1.2)
ax.set_xlim(-0.5, 4.8)
ax.set_ylim(-4.2, 1.8)
ax.set_xticks(np.arange(0, 5, 1))
ax.set_yticks(np.arange(-4, 2, 1))
ax.set_xticklabels([])
ax.set_yticklabels([])
ax.grid(True, linestyle='--', alpha=0.6)
ax.set_xlabel(r'$H$', loc='right')
ax.set_ylabel(r'$M$', loc='top', rotation=0)
ax.text(-0.22, -0.3, '0', fontsize=10)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
plt.tight_layout()
```

- **(a)** (Q) - Paramagnet; (R) - Type-I Superconductor; (S) - Antiferromagnet
- **(b)** (P) - Paramagnet; (Q) - Diamagnet; (R) - Type-I Superconductor
- **(c)** (P) - Paramagnet; (Q) - Antiferromagnet; (R) - Type-I Superconductor
- **(d)** (P) - Diamagnet; (R) - Paramagnet; (S) - Type-I Superconductor

* **Related Sub-Topics:** Sub-Topic 09.2 (Diamagnetism) and Sub-Topic 09.3 (Paramagnetism).
* **Formulae & Principles Used:**
  - $M = \chi H$ on equal-scale grid:
    - **Paramagnet:** small positive slope ($\chi > 0$).
    - **Diamagnet:** small negative slope ($\chi < 0$, $|\chi| \ll 1$).
    - **Type-I Superconductor:** exact $-45^\circ$ diagonal ($\chi = -1 \implies M = -H$).
* **Detailed Step-by-Step Solution:**
  1. Reading slopes directly from the square grid:
     - **(P)** has a small positive slope ($+0.1$) $\implies$ **Paramagnet**.
     - **(Q)** has a small negative slope ($-0.1$) $\implies$ **Diamagnet** (not antiferromagnet, which has $\chi > 0$).
     - **(R)** passes through $(3, -3)$ with slope $-1$ ($M = -H$) $\implies$ **Type-I Superconductor**.
* **Final Answer:** **(b) (P) - Paramagnet; (Q) - Diamagnet; (R) - Type-I Superconductor**
* **Exam Shortcut / Trap Check:** On an equal-scale $M$–$H$ grid, the $-45^\circ$ diagonal ($M = -H$) uniquely identifies a Type-I superconductor, and negative slope $-0.1$ is a diamagnet (antiferromagnets have positive $\chi$).

**Logical Bridge:** Not all superconductors expel magnetic flux completely up to a single sharp field $H_c$—why do Type-II superconductors let quantized magnetic vortices thread through them between $H_{c1}$ and $H_{c2}$?

---

### 10.2 Type-I vs. Type-II Superconductors & Ginzburg–Landau Parameter

**Guiding Question:** What distinguishes a Type-I superconductor from a Type-II superconductor, and what sets the boundary $\kappa = 1/\sqrt{2}$ between them?

**Plain-Language Idea:**
In **Type-I** superconductors (most pure elements like $\text{Al, Sn, Pb}$), the normal–superconducting boundary costs positive surface energy, so the sample stays completely flux-free until $H_c$, where it abruptly turns normal. In **Type-II** superconductors (alloys and high-$T_c$ materials like $\text{Nb}_3\text{Sn}, \text{YBCO}$), the boundary energy is **negative**: above a lower critical field $H_{c1}$, it becomes energetically cheaper for magnetic flux to enter in tiny quantized tubes (**Abrikosov vortices**) up to a much higher upper critical field $H_{c2}$.

**Core Math, Conditions & Limits:**
- **Magnetization Curves ($-M$ vs. $H$):**
  - **Type-I:** Perfect Meissner diamagnetism $-M = H$ for $0 \le H < H_c$, dropping sharply to $M \approx 0$ at $H = H_c$.
  - **Type-II:** Complete Meissner state ($-M = H$) for $H < H_{c1}$; **mixed / Abrikosov vortex state** for $H_{c1} < H < H_{c2}$ (zero DC resistance maintained while magnetic flux penetrates in normal cores carrying one flux quantum $\Phi_0 = h/2e$ each); normal state for $H > H_{c2}$.
  - Equal area rule: Both Type-I and Type-II with the same thermodynamic critical field $H_c$ have the **same area** under the $-M(H)$ curve ($\int_0^\infty (-M)\,dH = \frac{1}{2}H_c^2$, and $H_{c1} < H_c < H_{c2}$ with $H_{c1} H_{c2} \sim H_c^2$).
- **Ginzburg–Landau Parameter $\kappa = \frac{\lambda}{\xi}$:** Ratio of London penetration depth $\lambda$ to coherence length $\xi$ determines the sign of the normal–superconducting interface surface energy:
  - **Type-I ($\sigma_{\text{NS}} > 0$):** $\kappa < \frac{1}{\sqrt{2}}$ (long $\xi$, short $\lambda$, typical of pure metals).
  - **Type-II ($\sigma_{\text{NS}} < 0$):** $\kappa > \frac{1}{\sqrt{2}}$ (short $\xi$, long $\lambda$, typical of alloys/dirty limits).
  - In Ginzburg–Landau theory, $H_{c2} = \sqrt{2}\,\kappa\, H_c$ (so for $\kappa > 1/\sqrt{2}$, $H_{c2} > H_c$).
- **Validity & Limits:** Practical high-field superconducting magnets (MRI, accelerators) always use "hard" Type-II superconductors with defects that pin vortices against Lorentz-force motion.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

H = np.linspace(0.0, 2.3, 500)
Hc = 1.0
M_type1 = np.where(H <= Hc, H, 0.0)

Hc1, Hc2 = 0.55, 2.0
M_type2 = np.where(H <= Hc1, H, np.where(H <= Hc2, Hc1 * (np.maximum(Hc2 - H, 0.0) / (Hc2 - Hc1))**1.6, 0.0))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.8), sharey=True)
ax1.plot(H, M_type1, color='black', lw=1.9)
ax1.fill_between(H, 0, M_type1, color='#dddddd', alpha=0.7)
ax1.text(0.45, 0.25, r'Meissner' + '\n' + r'($\mathbf{B}=0$)', ha='center', fontsize=8)
ax1.text(1.5, 0.35, r'Normal' + '\n' + r'state', ha='center', fontsize=8)
ax1.set_xlim(0.0, 2.2)
ax1.set_ylim(0.0, 1.2)
ax1.set_xlabel(r'Applied Field $H / H_c$')
ax1.set_ylabel(r'Diamagnetic Magnetization $-M / H_c$')
ax1.set_title(r'Type-I ($\kappa < 1/\sqrt{2}$)')
ax1.grid(True, linestyle=':', alpha=0.5)

ax2.plot(H, M_type2, color='black', lw=1.9)
ax2.fill_between(H, 0, M_type2, color='#dddddd', alpha=0.7)
ax2.axvline(Hc1, color='#666666', linestyle=':', lw=1.1)
ax2.axvline(Hc, color='#444444', linestyle='--', lw=1.1)
ax2.axvline(Hc2, color='#666666', linestyle=':', lw=1.1)
ax2.text(Hc1, 1.06, r'$H_{c1}$', ha='center', fontsize=8.5)
ax2.text(Hc, 1.06, r'$H_c$', ha='center', fontsize=8.5)
ax2.text(Hc2, 1.06, r'$H_{c2}$', ha='center', fontsize=8.5)
ax2.text(1.05, 0.14, r'Mixed /' + '\n' + r'Vortex State', ha='center', fontsize=8)
ax2.set_xlim(0.0, 2.3)
ax2.set_xlabel(r'Applied Field $H / H_c$')
ax2.set_title(r'Type-II ($\kappa > 1/\sqrt{2}$)')
ax2.grid(True, linestyle=':', alpha=0.5)

plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Exact Threshold Trap:** The Ginzburg–Landau boundary between Type-I and Type-II is **$\kappa = \frac{\lambda}{\xi} = \frac{1}{\sqrt{2}} \approx 0.707$** (not $1$).
- **Vortex Quantization Trap:** Each Abrikosov vortex in the mixed state carries **exactly one** flux quantum $\Phi_0 = \frac{h}{2e}$.

**Logical Bridge:** How do we modify Ohm's law to explain the Meissner effect mathematically, and how deep does a magnetic field actually leak into a superconductor's surface?

---

### 10.3 London Equations & Characteristic Length Scales ($\lambda_L, \xi$)

**Guiding Question:** How do the first and second London equations produce exponential magnetic screening inside a superconductor, and what do $\lambda_L$ and $\xi$ physically measure?

**Plain-Language Idea:**
Superelectrons accelerate freely without friction under an electric field (first London equation). By replacing Ohm's law with a direct proportionality between supercurrent $\mathbf{J}_s$ and magnetic vector potential $\mathbf{A}$ (second London equation), Maxwell's equations force $\mathbf{B}$ inside a superconductor to decay exponentially over a tiny **London penetration depth** $\lambda_L$ ($\sim 20\text{–}100\text{ nm}$). Meanwhile, **Pippard's coherence length** $\xi$ measures the spatial size of a Cooper pair—the distance over which the superconducting wavefunction cannot change abruptly.

**Core Math, Conditions & Limits:**
- **First & Second London Equations (SI):** With superconducting electron density $n_s$ (mass $m$, charge $e$):
  1. **First London Equation (Zero resistance / acceleration):** $\frac{\partial \mathbf{J}_s}{\partial t} = \frac{n_s e^2}{m}\mathbf{E}$.
  2. **Second London Equation (Meissner effect):** Taking curl and integrating with constant set to zero (or in London gauge $\nabla\cdot\mathbf{A} = 0$, $\mathbf{J}_s = -\frac{n_s e^2}{m}\mathbf{A} = -\frac{1}{\mu_0\lambda_L^2}\mathbf{A}$):

     $$
     \nabla \times \mathbf{J}_s = -\frac{n_s e^2}{m}\mathbf{B}
     $$

- **Exponential Field Screening & London Penetration Depth $\lambda_L$:** Combining $\nabla\times\mathbf{B} = \mu_0\mathbf{J}_s$ ($\nabla\cdot\mathbf{B}=0$) with the second London equation gives $\nabla\times(\nabla\times\mathbf{B}) = -\nabla^2\mathbf{B} = \mu_0\nabla\times\mathbf{J}_s = -\frac{\mu_0 n_s e^2}{m}\mathbf{B}$:

  $$
  \nabla^2\mathbf{B} = \frac{1}{\lambda_L^2}\mathbf{B}, \qquad \lambda_L = \sqrt{\frac{m}{\mu_0 n_s e^2}}
  $$

  For a semi-infinite superconductor occupying $x \ge 0$ with surface field $B_0$:

  $$
  B(x) = B_0 e^{-x/\lambda_L} \qquad \left(\text{slab of thickness } d \text{ centered at } x=0\text{: } B(x) = B_0\frac{\cosh(x/\lambda_L)}{\cosh(d/(2\lambda_L))}\right)
  $$

  Temperature dependence (two-fluid model $n_s(T)/n_0 \approx 1 - (T/T_c)^4$): $\lambda_L(T) = \frac{\lambda_L(0)}{\sqrt{1 - (T/T_c)^4}}$ (diverges as $T \to T_c^-$).
- **Pippard Coherence Length $\xi$:** Intrinsic BCS coherence length $\xi_0 = \frac{\hbar v_F}{\pi \Delta(0)}$ (in Kittel's factor convention $\frac{2\hbar v_F}{\pi E_g}$, where $E_g = 2\Delta(0)$). In impure ("dirty") metals with electron mean free path $l \ll \xi_0$, effective coherence length shrinks to $\frac{1}{\xi} \approx \frac{1}{\xi_0} + \frac{1}{l}$ while $\lambda$ increases as $\lambda \approx \lambda_L\sqrt{\xi_0/l}$, turning Type-I metals into Type-II alloys!
- **Validity & Limits:** Local London equation assumes $\lambda_L \gg \xi$ (or $\mathbf{A}$ varies slowly over $\xi$). Notice that in $\lambda_L = \sqrt{\frac{m}{\mu_0 n_s e^2}}$, using Cooper-pair parameters ($m^* = 2m$, $q^* = 2e$, $n_{\text{pair}} = n_s/2$) gives the exact same $\lambda_L$!

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0.0, 4.5, 400)
B_sc = np.exp(-x)

fig, ax = plt.subplots(figsize=(6.2, 3.9))
ax.axvspan(-0.8, 0.0, color='#f0f0f0', alpha=0.9, label=r'Vacuum ($x < 0$)')
ax.plot([-0.8, 0.0], [1.0, 1.0], color='black', lw=1.9)
ax.plot(x, B_sc, color='black', linestyle='-', lw=1.9, label=r'Superconductor $B(x) = B_0 e^{-x/\lambda_L}$')
ax.plot(x, np.ones_like(x), color='#777777', linestyle='--', lw=1.4, label=r'Normal metal (unscreened $B_0$)')
ax.axvline(0.0, color='black', lw=1.4)

ax.plot([1.0, 1.0], [0.0, np.exp(-1.0)], color='#555555', linestyle=':', lw=1.2)
ax.plot([0.0, 1.0], [np.exp(-1.0), np.exp(-1.0)], color='#555555', linestyle=':', lw=1.2)
ax.plot(1.0, np.exp(-1.0), 'ko', ms=5)
ax.annotate(r'$(x=\lambda_L,\; B_0/e)$', xy=(1.0, np.exp(-1.0)), xytext=(1.45, 0.50),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(-0.8, 4.5)
ax.set_ylim(0.0, 1.18)
ax.set_xlabel(r'Depth into Superconductor $x / \lambda_L$')
ax.set_ylabel(r'Magnetic Induction $B(x) / B_0$')
ax.set_title(r'London Screening & Meissner Penetration Depth $\lambda_L$')
ax.legend(loc='center right', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Dirty Alloy Trap:** Adding impurities shortens mean free path $l$, which **decreases** $\xi$ and **increases** $\lambda$—so $\kappa = \lambda/\xi$ **increases**, often converting a Type-I metal into a Type-II superconductor.
- **Pair Factor Cancellation Trap:** $\lambda_L$ is identical whether written for single electrons $(m, e, n_s)$ or Cooper pairs $(2m, 2e, n_s/2)$.

**Logical Bridge:** Because the Meissner effect makes the superconducting transition a true reversible phase transition, what thermodynamic laws—entropy, free energy, specific heat jump, and isotope mass scaling—must it obey?

---

### 10.4 Thermodynamics & The Isotope Effect

**Guiding Question:** Why is the superconducting state more ordered ($S_s < S_n$) than the normal state, why does zero-field specific heat jump at $T_c$, and how did the isotope effect reveal the role of lattice vibrations?

**Plain-Language Idea:**
Applying a magnetic field raises the Gibbs free energy of a superconductor until, at $H = H_c$, it equals the normal metal's free energy. Because $dH_c/dT < 0$, thermodynamics immediately proves that the superconducting phase has **lower entropy** (more ordered) than the normal phase. At $H = 0$, there is no latent heat, making it a clean **second-order phase transition** with a sharp upward jump in specific heat at $T_c$. Crucially, measuring $T_c \propto M^{-1/2}$ across isotopes proved that **lattice vibrations (phonons)** drive superconductivity!

**Core Math, Conditions & Limits:**
- **Gibbs Free-Energy & Entropy Differences (SI):** Magnetic work on a diamagnet ($M = -H$ for $H < H_c$) raises $G_s(T, H) = G_s(T, 0) + \frac{1}{2}\mu_0 H^2$, while $G_n$ is nearly field-independent. Equating $G_s(T, H_c) = G_n(T)$ gives the **condensation energy density**:

  $$
  G_n(T) - G_s(T, 0) = \frac{1}{2}\mu_0 H_c^2(T)
  $$

  Differentiating with respect to $T$ ($S = -\left(\frac{\partial G}{\partial T}\right)_H$):

  $$
  S_n - S_s = -\mu_0 H_c \frac{dH_c}{dT} > 0 \quad \left(\text{since } \frac{dH_c}{dT} < 0 \implies S_s < S_n\right)
  $$

- **Second-Order Transition at $H = 0$ & Rutgers' Formula:** At $T = T_c$, $H_c(T_c) = 0 \implies S_n = S_s$ (zero latent heat $L = T_c(S_n - S_s) = 0$), so it is a **second-order phase transition**. Differentiating again gives the **specific heat discontinuity (Rutgers' formula)**:

  $$
  \Delta C = C_s - C_n = T\frac{\partial(S_s - S_n)}{\partial T} \xrightarrow{T=T_c} \left(C_s - C_n\right)_{T_c} = \mu_0 T_c \left(\frac{dH_c}{dT}\right)_{T_c}^2 > 0
  $$

  *(In finite field $H > 0$, $T_c(H) < T_c$ and $H_c \neq 0$, so $S_n \neq S_s$ and the transition becomes **first-order** with latent heat!)*
- **Low-$T$ Electronic Heat Capacity:** Below $T_c$, opening an energy gap $2\Delta$ suppresses thermal excitations exponentially (unlike linear $\gamma T$ in normal metals):

  $$
  C_{es} \propto \exp\left(-\frac{\Delta}{k_B T}\right) \qquad (T \ll T_c)
  $$

- **Isotope Effect:** Measuring $T_c$ for different isotopic masses $M$ of the same element (e.g., $\text{Hg}$) gave:

  $$
  T_c M^\alpha = \text{const} \implies T_c \propto M^{-\alpha}, \qquad \alpha \approx \frac{1}{2} \quad \text{(conventional BCS superconductors)}
  $$

  Since Debye frequency $\omega_D \propto M^{-1/2}$, this proved electron–phonon coupling causes conventional superconductivity.
- **Validity & Limits:** Some non-trivial transition metals (e.g., $\text{Ru}, \text{Os}$) and high-$T_c$ cuprates have $\alpha \neq 0.5$ due to strong Coulomb repulsion or non-phonon mechanisms.

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0.05, 1.5, 500)  # T / T_c
c_norm = t  # normalized to gamma * T_c
# BCS jump at T_c: C_s(T_c) / C_n(T_c) = 2.43, exponential decay below T_c
c_sc = np.where(t <= 1.0, 2.43 * np.exp(-1.76 * (1.0 / t - 1.0)) * (t**0.3), t)

fig, ax = plt.subplots(figsize=(6.2, 4.0))
ax.plot(t, c_norm, color='#666666', linestyle='--', lw=1.6, label=r'Normal state $C_{en} = \gamma T$')
ax.plot(t[t <= 1.0], c_sc[t <= 1.0], color='black', linestyle='-', lw=1.9, label=r'Superconducting $C_{es} \propto e^{-\Delta / k_B T}$')
ax.plot(t[t >= 1.0], c_sc[t >= 1.0], color='black', linestyle='-', lw=1.9)
ax.plot([1.0, 1.0], [1.0, 2.43], color='black', lw=1.9)

ax.annotate(r'Rutgers jump $\Delta C$' + '\n' + r'($\Delta C / \gamma T_c \approx 1.43$)',
            xy=(1.0, 1.75), xytext=(0.38, 1.52),
            fontsize=8.5, arrowprops=dict(arrowstyle='->', color='black', lw=0.8))

ax.set_xlim(0.0, 1.5)
ax.set_ylim(0.0, 2.75)
ax.set_xlabel(r'Reduced Temperature $T / T_c$')
ax.set_ylabel(r'Electronic Specific Heat $C_{el} / (\gamma T_c)$')
ax.set_title(r'Superconducting Electronic Specific Heat ($H = 0$)')
ax.legend(loc='upper left', fontsize=8)
ax.grid(True, linestyle=':', alpha=0.5)
plt.tight_layout()
```

**GATE Exam Focus & Traps:**
- **Transition Order Trap:** At **$H = 0$**, the normal–superconducting transition is **second-order** ($L = 0$, jump in $C$); at **$H > 0$**, it is **first-order** ($L > 0$).
- **Isotope Scaling Trap:** $T_c \propto M^{-1/2}$ means **heavier** isotopes have **lower** $T_c$ (and lower $H_c(0)$).

#### Solved GATE PYQs

**PYQ 2014 — Q.20 (MCQ)**

> **Question:** The plot of specific heat versus temperature across the superconducting transition temperature $(T_C)$ is most appropriately represented by

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2))
T_left = np.linspace(0.05, 1.0, 100)
T_right = np.linspace(1.0, 1.8, 80)

# (a) Sharp drop at T_C then rising curve
ax = axes[0, 0]
ax.plot(T_left, 0.95 * T_left**3, color='black', lw=1.6)
ax.plot([1.0, 1.0], [0.95, 0.65], color='black', lw=1.6)
ax.plot(T_right, 0.65 + 0.45 * (T_right - 1.0)**1.4, color='black', lw=1.6)
ax.set_title('(a)', loc='left', fontsize=10, fontweight='bold')

# (b) Rising to T_C then flat
ax = axes[0, 1]
ax.plot(T_left, 0.95 * T_left**3, color='black', lw=1.6)
ax.plot(T_right, np.full_like(T_right, 0.95), color='black', lw=1.6)
ax.set_title('(b)', loc='left', fontsize=10, fontweight='bold')

# (c) Rising to T_C then linear slope
ax = axes[1, 0]
ax.plot(T_left, 0.95 * T_left**3, color='black', lw=1.6)
ax.plot(T_right, 0.95 + 0.25 * (T_right - 1.0), color='black', lw=1.6)
ax.set_title('(c)', loc='left', fontsize=10, fontweight='bold')

# (d) Lambda-like divergence at T_C
ax = axes[1, 1]
t_l = np.linspace(0.15, 0.92, 100)
t_r = np.linspace(1.08, 1.85, 100)
ax.plot(t_l, 0.08 / (1.0 - t_l), color='black', lw=1.6)
ax.plot(t_r, 0.08 / (t_r - 1.0), color='black', lw=1.6)
ax.set_title('(d)', loc='left', fontsize=10, fontweight='bold')

for a in axes.flat:
    a.set_xlim(0, 2.0)
    a.set_ylim(0, 1.35)
    a.set_xticks([1.0])
    a.set_xticklabels([r'$T_C$'])
    a.set_yticks([])
    a.set_xlabel(r'$T$', loc='right')
    a.set_ylabel(r'$C_p$', loc='top', rotation=0)
    a.spines['top'].set_visible(False)
    a.spines['right'].set_visible(False)

plt.tight_layout()
```

* **Formulae & Principles Used:**
  - Zero-field superconducting transition ($H = 0$) is a **second-order** phase transition: entropy $S$ is continuous, while specific heat $C_s > C_n$ exhibits a **finite downward jump** at $T_c$ (Rutgers' formula: $\Delta C = C_s - C_n = \frac{V T_c}{4\pi}\left(\frac{dH_c}{dT}\right)_{T_c}^2 > 0$).
* **Detailed Step-by-Step Solution:**
  1. Below $T_c$, $C_s(T)$ rises exponentially ($\sim e^{-\Delta/(k_B T)}$) to a peak above the normal-state value at $T = T_c$.
  2. At $T = T_c$, $C_p$ drops **discontinuously** from $C_s(T_c)$ to $C_n(T_c)$ (no $\lambda$-divergence, ruling out (d), and no continuity, ruling out (b) and (c)).
  3. Above $T_c$, $C_n = \gamma T + A T^3$ continues to rise with $T$, matching **(a)**.
* **Final Answer:** **(a) Sharp finite drop at $T_c$ followed by a rising normal-state curve**
* **Exam Shortcut / Trap Check:** BCS superconductors have a **finite jump** ($\Delta C / (\gamma T_c) \approx 1.43$), whereas liquid $^4\text{He}$ superfluidity has a $\lambda$-divergence (trap option (d)).

---

**PYQ 2018 — Q.45 (MCQ)**

> **Question:** Amongest electrical resistivity ($\rho$), thermal conductivity ($\kappa$), specific heat ($C$), Young's modulus ($Y$), and magnetic susceptibility ($\chi$), which quantities show a sharp change at the superconducting transition temperature ?

- **(a)** $\rho, \kappa, C, Y$
- **(b)** $\rho, C, \chi$
- **(c)** $\rho, \kappa, C, \chi$
- **(d)** $\kappa, \chi, Y$

* **Related Sub-Topics:** Sub-Topic 10.1 (Meissner effect and zero resistance).
* **Formulae & Principles Used:**
  - At $T = T_c$ ($H = 0$): $\rho$ drops discontinuously to $0$, $C$ jumps discontinuously ($\Delta C > 0$), and $\chi$ jumps to $-1$. Thermal conductivity $\kappa$ changes slope continuously without a jump, and Young's modulus $Y$ shows no sharp jump.
* **Detailed Step-by-Step Solution:**
  1. Quantities with a sharp/discontinuous change at $T_c$: $\rho$ (zero resistance), $C$ (second-order specific heat jump), and $\chi$ (Meissner diamagnetic transition).
* **Final Answer:** **(b) $\rho, C, \chi$**
* **Exam Shortcut / Trap Check:** $\kappa$ changes *slope* (not a sharp step) at $T_c$, so exclude $\kappa$ and $Y$.

---

**PYQ 2025 — Q.47 (MSQ)**

> **Question:** Which of the following option(s) is/are correct for a Type I superconductor?

- **(A)** The phase transition to the normal state in the absence of a magnetic field is of second order
- **(B)** With increase in temperature, the critical magnetic field decreases linearly to zero
- **(C)** Below the critical temperature, the entropy in the superconducting state is less than that in the normal state
- **(D)** The phase transition to the normal state in the presence of a magnetic field is of first order

* **Formulae & Principles Used:**
  - Critical field temperature dependence: $H_c(T) \approx H_c(0)\left[1 - \left(\frac{T}{T_c}\right)^2\right]$ (parabolic, not linear).
  - Entropy difference: $S_s - S_n = \frac{V H_c}{4\pi}\frac{dH_c}{dT} < 0$ for $0 < T < T_c$ (superconducting state is more ordered).
  - Zero field ($H = 0$): $S_s = S_n$ at $T_c$, $\Delta C \neq 0 \implies$ **second-order** transition.
  - Finite field ($H > 0$, $T < T_c$): $S_s < S_n \implies$ nonzero latent heat $L = T(S_n - S_s) > 0 \implies$ **first-order** transition.
* **Detailed Step-by-Step Solution:**
  1. **(A) True:** At $H = 0$, latent heat $L = 0$ and specific heat jumps discontinuously (second order).
  2. **(B) False:** $H_c(T)$ decreases **parabolically** as $1 - (T/T_c)^2$, not linearly.
  3. **(C) True:** Cooper-pair condensation increases order, so $S_s < S_n$ for $0 < T < T_c$.
  4. **(D) True:** In a nonzero magnetic field ($T < T_c$), $S_n - S_s > 0$ produces a nonzero latent heat (first order).
* **Final Answer:** **(A), (C), (D)**
* **Exam Shortcut / Trap Check:** Zero field = **second order** (no latent heat); finite field = **first order** (nonzero latent heat because $S_s < S_n$).

**Logical Bridge:** Now that the isotope effect tells us phonons glue electrons together, how does BCS microscopic theory pair electrons into a single macroscopic quantum state?

---

### 10.5 BCS Theory: Cooper Pairs, Energy Gap & $T_c$

**Guiding Question:** How can two negatively charged electrons attract each other via lattice phonons to form a Cooper pair, and what universal gap ratio does BCS theory predict?

**Plain-Language Idea:**
As one electron moves through a crystal, it pulls nearby positive ions slightly inward, leaving behind a momentary trail of positive charge. A second electron is attracted to that positive wake—an effective **electron–phonon–electron attraction** that beats screened Coulomb repulsion near the Fermi surface. **Bardeen, Cooper, and Schrieffer (BCS)** showed that any net attraction binds pairs of electrons with opposite momentum and opposite spin ($\mathbf{k}\uparrow, -\mathbf{k}\downarrow$) into bosonic **Cooper pairs** that condense into one coherent ground state separated from excitations by an energy gap $2\Delta(T)$.

**Core Math, Conditions & Limits:**
- **Cooper Pairs & Ground-State Condensation:** Pairs form between $(\mathbf{k}\uparrow, -\mathbf{k}\downarrow)$ (zero total momentum, spin-singlet $S=0$, symmetric orbital part) within a thin shell $\pm\hbar\omega_D$ around $E_F$. Breaking one Cooper pair requires at least the **energy gap $E_g(T) = 2\Delta(T)$**.
- **BCS Universal Zero-Temperature Gap Ratio (Weak-Coupling Limit):**

  $$
  E_g(0) = 2\Delta(0) \approx 3.53\, k_B T_c \qquad \left(\text{i.e., } \Delta(0) \approx 1.76\, k_B T_c\right)
  $$

  Near $T_c^-$, the gap closes continuously as $\Delta(T) \approx 1.74\,\Delta(0)\sqrt{1 - \frac{T}{T_c}}$.
- **BCS Critical Temperature Formula:** For dimensionless electron–phonon coupling $N(0)V \ll 1$ (where $N(0)$ is single-spin density of states at $E_F$ and $V > 0$ is attractive pairing strength):

  $$
  k_B T_c \approx 1.13\,\hbar\omega_D \exp\left(-\frac{1}{N(0)V}\right)
  $$

  Notice that $\omega_D \propto M^{-1/2}$ immediately yields the isotope effect $T_c \propto M^{-1/2}$!
- **Validity & Limits:** Weak-coupling BCS ($N(0)V \ll 1$) gives $2\Delta(0)/(k_B T_c) \approx 3.53$; strong-coupling superconductors (like $\text{Pb}, \text{Hg}$) have slightly larger ratios ($\sim 4.3\text{–}4.6$). Note also why good room-temperature conductors ($\text{Cu, Ag, Au}$, weak $N(0)V$) are *not* superconductors, while poorer metals ($\text{Nb, Pb}$) are!

**GATE Exam Focus & Traps:**
- **$\Delta(0)$ vs. $E_g(0) = 2\Delta(0)$ Trap:** Always check whether a question asks for the **energy gap** $E_g(0) = 2\Delta(0) \approx 3.53\,k_B T_c$ or the **gap parameter** $\Delta(0) \approx 1.76\,k_B T_c$!
- **Factor of $1.13$ & Single-Spin $N(0)$ Trap:** In $k_B T_c \approx 1.13\hbar\omega_D e^{-1/[N(0)V]}$, $N(0)$ is the **one-spin** DOS at $E_F$ (half of total $g(E_F)$).

#### Solved GATE PYQs

**PYQ 2013 — Q.21 (MCQ)**

> **Question:** Considering the BCS theory of superconductors, which one of the following statements is NOT CORRECT?
> ($h$ is the Planck's constant and $e$ is the electronic charge)

- **(a)** Presence of energy gap at temperatures below the critical temperature
- **(b)** Different critical temperatures or isotopes
- **(c)** Quantization of magnetic flux in superconducting ring in the unit of $\left(\frac{h}{e}\right)$
- **(d)** Presence of Meissner effect

* **Related Sub-Topics:** Sub-Topic 10.6 (Flux quantization $\Phi_0 = \frac{h}{2e}$).
* **Formulae & Principles Used:**
  - Cooper-pair charge is $q = 2e$, so the superconducting magnetic flux quantum is $\Phi_0 = \frac{h}{2e}$.
* **Detailed Step-by-Step Solution:**
  1. **(a)**, **(b)**, and **(d)** are all hallmarks of BCS theory (energy gap $2\Delta$, isotope effect $T_c \propto M^{-1/2}$, and Meissner effect).
  2. **(c) is NOT CORRECT:** Because charge carriers are **Cooper pairs** of charge $2e$, magnetic flux is quantized in units of $\Phi_0 = \frac{h}{2e}$, not $\frac{h}{e}$.
* **Final Answer:** **(c) Quantization of magnetic flux in superconducting ring in the unit of $\left(\frac{h}{e}\right)$**
* **Exam Shortcut / Trap Check:** Always look for the missing factor of $2$ in $h/(2e)$—it is the signature proof of Cooper pairing!

---

**PYQ 2022 — Q.44 (MCQ)**

> **Question:** At $T = 0\text{ K}$, which of the following diagram represents the occupation probability $P(E)$ of energy states of electrons in a BCS type superconductor?

```python show=false trusted=true
import numpy as np
import matplotlib.pyplot as plt

fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.2))
E = np.linspace(0.0, 2.0, 400)
E_F = 1.0
delta = 0.08

# (a) Smooth drop from 1 to 0 around E_F
P_a = 0.5 * (1.0 - (E - E_F) / np.sqrt((E - E_F)**2 + delta**2))
# (b) Step function at E_F
P_b = np.where(E < E_F, 1.0, 0.0)
# (c) Smooth rise from 0 to 1 around E_F
P_c = 0.5 * (1.0 + (E - E_F) / np.sqrt((E - E_F)**2 + delta**2))
# (d) Symmetric cusp/peak at E_F
P_d = np.exp(-np.abs(E - E_F) / 0.12) * 0.9

labels = ['(a)', '(b)', '(c)', '(d)']
curves = [P_a, P_b, P_c, P_d]

for ax, lbl, P in zip(axes.flat, labels, curves):
    ax.plot(E, P, color='black', linewidth=1.6)
    ax.axvline(E_F, color='#444444', linestyle='--', linewidth=0.9)
    ax.axhline(0, color='black', linewidth=0.8)
    ax.axvline(0.15, color='black', linewidth=0.8)
    ax.set_xlim(0, 2.0)
    ax.set_ylim(-0.15, 1.35)
    ax.set_xticks([E_F])
    ax.set_xticklabels([r'$E_F$'])
    ax.set_yticks([1.0])
    ax.set_yticklabels(['1'])
    ax.set_ylabel(r'$P(E)$', rotation=0, labelpad=14)
    ax.set_title(lbl, loc='left', fontsize=11)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(True, linestyle=':', alpha=0.4)

plt.tight_layout()
```

* **Formulae & Principles Used:**
  - BCS ground-state pair-occupation probability at $T = 0\text{ K}$:

    $$
    P(E) = |v_k|^2 = \frac{1}{2}\left(1 - \frac{E - E_F}{\sqrt{(E - E_F)^2 + \Delta^2}}\right)
    $$

* **Detailed Step-by-Step Solution:**
  1. For $E \ll E_F$, $P(E) \to 1$; for $E \gg E_F$, $P(E) \to 0$; at $E = E_F$, $P(E_F) = \frac{1}{2}$.
  2. Unlike a normal Fermi gas at $T = 0\text{ K}$ (the sharp step function in **(b)**), pairing smears the occupation smoothly over a width $\sim \Delta$ around $E_F$, matching **(a)**.
* **Final Answer:** **(a) Smooth drop from $1$ to $0$ centered at $E_F$**
* **Exam Shortcut / Trap Check:** BCS ground state at $T = 0\text{ K}$ looks like a Fermi function smeared by the energy gap $\Delta$—never the sharp step function (b) of a normal metal!

**Logical Bridge:** Because all Cooper pairs share one macroscopic quantum wavefunction $\Psi = \sqrt{n_s/2}\,e^{i\phi(\mathbf{r})}$, what happens to magnetic flux trapped inside a superconducting ring or across a thin insulating barrier?

---

### 10.6 Flux Quantization & Josephson Effects

**Guiding Question:** Why must magnetic flux trapped inside a superconducting ring come in discrete steps of $h/(2e)$, and how do Cooper pairs tunnel across a thin insulator to create DC and AC Josephson currents?

**Plain-Language Idea:**
Every Cooper pair is described by a single coherent wavefunction whose phase $\phi(\mathbf{r})$ must be single-valued around any closed loop inside a superconductor ($\oint \nabla\phi\cdot d\mathbf{l} = 2\pi n$). This forces any magnetic flux passing through a superconducting ring to be quantized in integer multiples of the **flux quantum** $\Phi_0 = \frac{h}{2e}$—directly proving that the charge carriers have charge $2e$! Placing two superconductors across a nanometer-thin insulator (**Josephson junction**) lets Cooper pairs tunnel with zero voltage (DC effect) or oscillate at a frequency set strictly by $2eV/h$ (AC effect).

**Core Math, Conditions & Limits:**
- **Fluxoid & Magnetic Flux Quantization:** For a macroscopic pair wavefunction $\Psi(\mathbf{r}) = \sqrt{n_p}\,e^{i\phi(\mathbf{r})}$ with pair charge $q^* = 2e$, the supercurrent is $\mathbf{J}_s = \frac{q^*\hbar n_p}{m^*}\left(\nabla\phi - \frac{q^*}{\hbar}\mathbf{A}\right)$. Integrating around a closed path deep inside a thick superconducting ring (where $\mathbf{J}_s = \mathbf{0}$) and requiring single-valuedness $\oint \nabla\phi\cdot d\mathbf{l} = 2\pi n$ gives:

  $$
  \Phi = \oint \mathbf{A}\cdot d\mathbf{l} = n\frac{h}{2e} = n\,\Phi_0, \qquad \Phi_0 = \frac{h}{2e} \approx 2.068 \times 10^{-15}\text{ Wb} \quad (n \in \mathbb{Z})
  $$

  *(More generally, for thin rings where $\mathbf{J}_s \neq \mathbf{0}$, the **fluxoid** $\Phi' = \Phi + \mu_0\lambda_L^2\oint \mathbf{J}_s\cdot d\mathbf{l} = n\Phi_0$ is quantized.)*
- **DC & AC Josephson Effects (Tunneling Across a Thin Insulator, Phase Difference $\phi = \phi_2 - \phi_1$):**
  1. **DC Josephson Effect ($V = 0$):** A steady zero-voltage supercurrent tunnels across the barrier up to critical current $I_c$:

     $$
     I = I_c \sin\phi
     $$

  2. **AC Josephson Effect (Constant DC Voltage $V$ Applied):** The phase difference evolves linearly in time, producing an alternating supercurrent of frequency $\nu_J$:

     $$
     \frac{d\phi}{dt} = \frac{2e V}{\hbar} \implies I(t) = I_c \sin\left(\phi_0 + \frac{2eV}{\hbar}t\right), \qquad \nu_J = \frac{2eV}{h} = \frac{V}{\Phi_0} \approx 483.6\text{ MHz}/\mu\text{V}
     $$

- **Validity & Limits:** Combining two Josephson junctions in a superconducting loop creates a **SQUID** (Superconducting Quantum Interference Device), whose maximum current oscillates with period $\Phi_0 = \frac{h}{2e}$, enabling femtotesla magnetometry.

**GATE Exam Focus & Traps:**
- **Charge $2e$ Trap:** Both the flux quantum $\Phi_0 = \frac{h}{2e}$ and the Josephson frequency $\nu_J = \frac{2eV}{h}$ carry **$2e$** (Cooper-pair charge), **not** $e$!
- **DC vs. AC Josephson Trap:** $V = 0$ gives **DC** supercurrent $I_c\sin\phi$; a constant **DC** voltage $V \neq 0$ produces an **AC** supercurrent at $\nu_J = 2eV/h$!

---

## Part 10 Quick Recap Table

| Sub-Topic | Core Equation / Principle | Key Condition or Limit | Main Trap to Avoid |
| :--- | :--- | :--- | :--- |
| Phenomenology & Meissner | $H_c(T) = H_c(0)[1-(T/T_c)^2]$, $I_c = 2\pi R H_c$ | $\mathbf{B} = \mathbf{0}$ inside ($\chi = -1$) even if field-cooled | Confusing superconductor with perfect conductor ($\dot{\mathbf{B}}=0$) |
| Type-I vs. Type-II | $\kappa = \frac{\lambda}{\xi} \lessgtr \frac{1}{\sqrt{2}}$, $H_{c1} < H_c < H_{c2}$ | Vortex state in Type-II ($H_{c1}<H<H_{c2}$) | Using $\kappa = 1$ instead of $\frac{1}{\sqrt{2}}$ |
| London & Length Scales | $\nabla\times\mathbf{J}_s = -\frac{n_s e^2}{m}\mathbf{B}$, $\lambda_L = \sqrt{\frac{m}{\mu_0 n_s e^2}}$ | $B(x) = B_0 e^{-x/\lambda_L}$; dirty $\implies \xi\downarrow, \lambda\uparrow$ | Thinking impurities turn Type-II into Type-I |
| Thermodynamics & Isotope | $\Delta C(T_c) = \mu_0 T_c\left(\frac{dH_c}{dT}\right)^2$, $T_c M^\alpha = \text{const}$ | $H=0$: 2nd order ($L=0$); $H>0$: 1st order; $\alpha\approx\frac{1}{2}$ | Claiming $T_c$ increases for heavier isotopes |
| BCS Theory | $2\Delta(0) \approx 3.53\,k_B T_c$, $k_B T_c \approx 1.13\hbar\omega_D e^{-1/[N(0)V]}$ | Singlet Cooper pairs $(\mathbf{k}\uparrow, -\mathbf{k}\downarrow)$ | Confusing $2\Delta(0) = 3.53 k_B T_c$ with $\Delta(0)$ |
| Fluxoid & Josephson | $\Phi_0 = \frac{h}{2e}$, $I = I_c\sin\phi$, $\frac{d\phi}{dt} = \frac{2eV}{\hbar}$ | $\nu_J = \frac{2eV}{h}$ for constant DC bias $V$ | Using single-electron $e$ instead of $2e$ |
