# Work 703 — Theory 48 publication and relative observer atlas

Status: complete. Date: 2026-09-01.

Works 687–702 have reached a coherent publication boundary.  The campaign
promotes the associahedron as a **relative observer carrier**: one incidence
complex can locate metric distortion, fold coherence, canonical residues,
analytic EML defects, coefficient syzygies, and proof shells without
identifying their notions of equality.

The published synthesis is
[theory-48.md](theory-48.md).  Its dependency structure is frozen in
[theorem-ledger-48.json](theorem-ledger-48.json), and its practical
observer/gate/residual map is
[distortion-associahedral-atlas.md](distortion-associahedral-atlas.md).
The result is integrated into [typed-complex.md](typed-complex.md) and
[operation-fold-geometry.md](operation-fold-geometry.md).

## The promoted spine

For typed metric maps,

\[
\Delta_J=J^{\mathsf T}G_BJ-G_A
\]

is a transported additive cocycle:

\[
\boxed{\Delta_{JK}=K^{\mathsf T}\Delta_JK+\Delta_K.}
\]

For fold-compatible maps it splits into effective, vertical, and
optimal-section mismatch data.  The mismatch composes by

\[
\boxed{C_{21}=Q_2C_1+C_2P_1.}
\]

These normal forms make square and pentagon fold-composition paths
semantically flat.  They do not fill the primitive \(K_5\) source shell and
do not make an unrelated binary operation associative.

At the coefficient level, the oriented Hodge operator supplies the missing
two-generator Koszul cell and intertwines generator changes with cofactor
changes:

\[
JA=\operatorname{cof}(A)J,
\qquad
\operatorname{cof}(BA)
=\operatorname{cof}(B)\operatorname{cof}(A),
\]

\[
\boxed{
\Delta_{\operatorname{cof}(A)}
=J\Delta_AJ^{-1}.}
\]

This is an exact compositional bridge among factorization, ETP/Koszul data,
object-per-dimension, orientation, and metric distortion.

## What the associahedral stress test revealed

The exact bounded facet filtration is

    84 combinatorial and canonical-residue products
    45 affine products
    15 isometric products.

Canonical boundary recursion survives all 39 nonaffine and 30
affine-but-nonisometric cases, and all nine facets survive the exact
symmetric near-Johnson obstruction.  Thus canonical factorization, affine
realization, and metric congruence are three separate gates.

Raw EML supplies the hostile control.  At a safe four-input point its five
parenthesizations are pairwise distinct in value, first jet, and pullback
Gram, although their edge differences telescope around the pentagon.
Closedness is therefore not semantic equivalence.

The campaign now separates five flatness notions:

1. fold semantic flatness;
2. potential closedness;
3. canonical boundary recursion;
4. Koszul exactness; and
5. proof filling.

## Object per dimension

The 15 adapters occupy relative degrees zero through three:

\[
0:\text{observable},\quad
1:\text{transport/defect},\quad
2:\text{relation among transports},\quad
3:\text{relation among relations}.
\]

This replaces the brittle idea that one operation must be assigned to every
absolute dimension.  Two exact cross-degree laws are now available:

\[
\Delta_{\rm energy}=\Delta_1+d^{\mathsf T}\Delta_0d
\]

for cellular metric transport, and

\[
d_2=Jg,\qquad d_1d_2=0
\]

for the oriented coefficient two-cell.

## Publication evidence

The read-only synthesis implementation
[apoly/distortion_associahedral_theorem.py](apoly/distortion_associahedral_theorem.py)
pins 16 predecessor archives and seven publication/formal artifacts.  It
imports no campaign implementation and replays no historical Work.

| frozen publication item | count |
|---|---:|
| predecessor evidence archives | 16 |
| Theory 48 ledger records | 36 |
| relative adapters | 15 |
| labelled facet comparisons | 84 |
| canonical facet residues | 30 |
| compatible nested residues | 82 |
| adversarial seam mutations detected | 30 |
| typechecked generic Lean theorems | 10 |
| publication checks | 25 / 25 |
| historical Work replays | 0 |

The canonical publication archive is
[evidence/distortion-associahedral-theorem-v1.json](evidence/distortion-associahedral-theorem-v1.json).

## Boundaries retained

Theory 48 does not promote:

- one universal residual;
- a scalar distortion norm as a cocycle;
- combinatorial products to affine or metric products;
- the bounded rooted five-facet window to all polygon sizes;
- a global Johnson-solid impossibility theorem;
- the numerical near-realization to a certified global optimum;
- canonical coefficient factorization to differential orientation;
- an amplituhedron equivalence;
- raw EML associativity or reassociation;
- Gram data to an orientation-complete observer; or
- semantic flatness to a proof filler.

## Reproduction

    python -c \
      'import sys; sys.path.insert(0, "apoly"); import distortion_associahedral_theorem as m; print(m.self_check())'

Frozen report digest:

    d1db83114541314db128cb265926678a6309b0ad4912d810008ccbe20b7c7790

> **Freeze evidence, not ontology.**
