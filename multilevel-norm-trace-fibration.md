# Norm and trace colours evolve differently across coefficient levels

Status: exact finite coefficient-fibration theorem. Date: 2026-09-07.

For the scalar `C3` quotient of `A1(m)`, quadratic norm is invariant at every
level `m=3,9,27`.  Its coefficient fibre is therefore always a singleton.
Relational trace has the profile

\[
\begin{array}{c|ccc}
m&3&9&27\\ \hline
\text{singleton trace fibres}&5&23&185\\
\text{cyclic triple fibres}&0&6&60.
\end{array}                                             \tag{1883.1}
\]

On every triple fibre, multiplication by `t` acts as a three-cycle on the
target trace shadows.  This is transported structure, not a set of three
unrelated answers.

Reduction changes the fibre type.  From modulus 27 to 9, 54 triple fibres
remain triple while six collapse to singleton.  From 9 to 3 all six remaining
cycles collapse.  The composite kills all 60:

\[
 (3\to3)^{54},\ (3\to1)^6
 \quad\text{then}\quad(3\to1)^6.                       \tag{1883.2}
\]

Norm shadows have respectively two, three, and four target classes, but no
monodromy.  Thus coefficient refinement does not merely add more values: it
can create a cyclic transport direction for one operation while another
operation stays invariant.

The collapse of a cycle under reduction is lossy.  A singleton at the lower
level cannot say whether its source was singleton or monodromic, so the
transition itself must carry a residual label.

Evidence: [fibration certificate](evidence/multilevel-norm-trace-fibration-v1.json).

> **Freeze evidence, not ontology.**
