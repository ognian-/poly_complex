# Work 914 — the Cech nerve is a relative object-per-degree fold

Status: complete. Date: 2026-09-03.

The finite linear laboratory is
[apoly/cech_totalization_fold.py](apoly/cech_totalization_fold.py), with
evidence in
[evidence/cech-totalization-fold-v1.json](evidence/cech-totalization-fold-v1.json).

## 1. Exact finite Cech theorem

For a finite map `u:U->X`, let

\[
C_n=k[U\times_X\cdots\times_XU]
\]

with `n+1` factors and alternating face boundary.  Augment `C_0` to `k[X]`.
On every nonempty fibre, choose one point `s(x)`.  Inserting it at the front,

\[
h_n(u_0,\ldots,u_n)
=(s(u(u_0)),u_0,\ldots,u_n),
\]

satisfies

\[
\boxed{dh+hd=\operatorname{id}.}
\tag{914.1}
\]

Hence the augmented complex is contractible over represented targets.  Its
only homology is the degree `-1` free module on targets missing from the
image.  It is fully acyclic exactly when `u` is surjective.

The contraction is checked on 770 map/degree panels.  Independent matrix
calculations on 168 map/field panels over `F_2`, `F_3`, and `F_5` find zero
homology through degree three, apart from the declared augmentation void.

## 2. Truncation receipt

If the nerve is stopped at degree three, its top kernel is generally
nonzero.  Degree four kills those apparent classes.  Therefore a finite
observation of a hypercover must retain a

\[
\text{truncated-above-degree }n
\]

receipt.  An apparent top obstruction is not promoted until the next face
maps have been considered.

## 3. Unified interpretation

This gives object-per-dimension a canonical relative reading:

\[
0:\text{local data},\quad
1:\text{overlaps},\quad
2:\text{cocycle coherence},\quad
n:\text{higher descent coherence}.
\]

The totalization is a nested fold; a section is a proof witness; different
sections are different contraction paths even though they prove the same
acyclicity.  The persistent proof layer should retain them.

This finite chain theorem is a shadow of, not a proof of, completed-solid
`v`-hyperdescent on perfectoid spaces.  No historical Work is replayed.

> **Freeze evidence, not ontology.**
