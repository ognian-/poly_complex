# A Rees-style degeneration of the matrix response fibre

Status: exact homogenized ideal chart; global flatness not claimed. Date:
2026-09-07.

Give off-diagonal matrix coordinates weight one and homogenize the two
rank-one determinant equations:

\[
 p_{11}p_{22}-t^2p_{12}^2=0,qquad
 q_{11}q_{22}-t^2q_{12}^2=0.                               \tag{RMD.1}
\]

The physical matrices and their sum are

\[
 P_t=\begin{pmatrix}p_{11}&tp_{12}\\tp_{12}&p_{22}\end{pmatrix},\quad
 Q_t=\begin{pmatrix}q_{11}&tq_{12}\\tq_{12}&q_{22}\end{pmatrix},\quad
 S_t=P_t+Q_t.                                               \tag{RMD.2}
\]

At (t=1), this is the rank-one factorization chart.  At (t=0), the
initial equations become

\[
 p_{11}p_{22}=q_{11}q_{22}=0,\qquad s_{12}=0,               \tag{RMD.3}
\]

with four coordinate components.  Yet (p_{12}) and (q_{12}) remain as
tail coordinates.  The associated-graded shadow erases physical
off-diagonal entries; the relative Rees fibre remembers their leading
residues.

The exact path

\[
 P_t=\begin{pmatrix}1&t\\t&t^2\end{pmatrix},\qquad
 Q_t=\begin{pmatrix}4&-t\\-t&t^2/4\end{pmatrix}             \tag{RMD.4}
\]

specializes at (t=1) to Work 1752's noncommuting rank-one decomposition.
Its off-diagonal sum cancels identically, while the difference residue
(p_{12}-q_{12}=2) survives.  At (t=2), (S_t=5I) is a spectral collision,
but that residue is still present.

This yields two important guards.  Equal-exponent coefficients must be
collected before valuation: here (p_{12}+q_{12}=0).  And spectral collision
does not imply disappearance of the factorization residue.

The Work calls (RMD.1) a Rees-style homogenized chart and does not promote a
global flatness theorem.  All displayed ideal relations, fibres, components,
cancellation, and collision statements are exact rational checks.

> **Freeze evidence, not ontology.**
