# Work 545 — Specialization and base-change defects

Status: complete. Date: 2026-08-31.

For a field representation in which (z) acts by an invertible operator
(T) on an (n)-dimensional space (V), put (A=p(T)).  The principal
matrix becomes

\[
(u,v,w)\longmapsto(A(u+w),A(v+w)).
\]

Its kernel contains the (n)-dimensional universal syzygy
((-t,-t,t)).  Before the (4)-cell,

\[
\dim H_3=n+2\dim\ker A.
\]

The actual (4)-cell removes precisely that universal copy of (V), leaving

\[
H_4=0,\qquad
H_3\cong(\ker p(T))^2,\qquad
H_2\cong(\operatorname{coker}p(T))^2.
\]

Unit, Jordan, and squared-Jordan probes verify the formula.  Thus the
resolution does not merely ask whether (p) vanishes: it measures the
generalized (p)-primary sector of the deck action.

The mixed matrix has a sharper base-change boundary.  Ordinary augmentation
(z=1) gives

\[
H=\begin{bmatrix}2&0&0\\0&2&0\end{bmatrix},qquad
d_4=(0,0,4)^T.
\]

Consequently

\[
H_4=0,\qquad H_3\cong\mathbb Z/4,
\qquad H_2\cong(\mathbb Z/2)^2,
\]

although (H_3) was zero over the Laurent ring.  This is an explicit
nonflat base-change defect.

Seven field fibers were checked.  Every fiber is exact in degrees (2)–(4)
except characteristic (2) with deck eigenvalue (1).  At that residue
point both (H) and (d_4) vanish, so

\[
(\dim H_4,\dim H_3,\dim H_2)=(1,3,2).
\]

The cells have not disappeared; their specialized boundaries have.  No
flatness or homology-commutation assumption is made.

> **Freeze evidence, not ontology.**
