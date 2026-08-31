# Work 557 — An unseeded coarse-collision tournament

Status: complete. Date: 2026-08-31.

The frozen 296-class census was grouped by two deliberately coarse observers:
the integral Smith shadow at \(q=0\) and every rank over
\(\mathbb F_2,\mathbb F_3,\mathbb F_5\) at every field value of \(q\).
Eligible pairs had to disagree over dual numbers and admit reciprocal exact
ideal-separation witnesses.  A property-only score then favored prime
exchange, nontrivial ordinary torsion, arithmetic diversity, and monodromy
incidence.  No matrix identity occurs in the selection rule.

Five pairs passed.  The unique best pair has canonical representatives

\[
\begin{pmatrix}0&2&q\\3&q&0\end{pmatrix},
\qquad
\begin{pmatrix}0&2&q\\q&0&3\end{pmatrix}.
\]

After row and column permutations these are the more transparent pair

\[
H_{3,2}=\begin{pmatrix}3&q&0\\0&2&q\end{pmatrix},
\qquad
H_{2,3}=\begin{pmatrix}2&q&0\\0&3&q\end{pmatrix}.
\]

Neither class is the known \(H_{2,2}\) input.  Both have Smith shadow
\((1,6)\) and identical bounded field-rank profiles.  Yet their dual-number
cokernel dimensions at \((p,q)=(2,0),(3,0),(5,0)\) are respectively

\[
(1,2,0),\qquad(2,1,0).
\]

Moreover, one maximal-minor ideal vanishes in
\(\mathbb F_3[\varepsilon]/(\varepsilon^2)\) while the other does not, and
the direction reverses in characteristic two.  This is an actual unseeded
output of the typed observer geometry: coarse arithmetic and field points
collide, while first-order monodromy sees a prime-switched thickness.

The claim is still bounded at this stage.  Work 558 must prove the pattern
over the full Laurent ring and for all residue fields.

> **Freeze evidence, not ontology.**
