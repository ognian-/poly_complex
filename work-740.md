# Work 740 — Universal private phantom exactification

Status: complete. Date: 2026-09-02.

The executable construction is
[apoly/private_phantom_exactification.py](apoly/private_phantom_exactification.py),
with frozen evidence
[evidence/private-phantom-exactification-v1.json](evidence/private-phantom-exactification-v1.json).

## The paired-cylinder theorem

Let \(C_\bullet\) be a chain complex in an additive setting with finite
biproducts, and let a separately declared semantic incidence skip from
degree \(r\) to degree \(s\), where \(\delta=r-s\ge2\).  Adjoin:

- source and target copies \(\bar x,\bar y\);
- a private pair \(p_j^+,p_j^-\) in every missing degree
  \(s<j<r\); and
- the signed paired-cylinder boundary.

Then the original complex includes into the repair and has an explicit chain
retraction

\[
C\xrightarrow{i}\widetilde C\xrightarrow{q}C,
\qquad qi=\operatorname{id}_C.
\]

In relative coordinates

\[
X=\bar x-x,\qquad Y=y-\bar y,\qquad
U_j=p_j^++p_j^-,\qquad V_j=p_j^+,
\]

the boundary is

\[
\partial X=U_{r-1},\qquad
\partial V_j=U_{j-1},\qquad
\partial U_j=0,\qquad
\partial V_{s+1}=Y.
\]

It is visibly split exact.  The contraction sends

\[
Y\mapsto V_{s+1},\qquad
U_j\mapsto V_{j+1},\qquad
U_{r-1}\mapsto X,
\]

and vanishes on the \(V_j\).  With the sign convention used by the charter,
this gives

\[
iq-\operatorname{id}_{\widetilde C}
=\widetilde\partial h+h\widetilde\partial.
\]

Consequently

\[
H_*(\widetilde C,C)=0
\quad\text{and}\quad
H_*(\widetilde C)\cong H_*(C).
\]

The construction uses \(2\delta\) new coordinates: two copies and
\(\delta-1\) pairs.  It handles intermediate targets because
\(y-\bar y\) is closed even when \(\partial y\ne0\).

## Semantic boundary

The semantic skip is recovered along the distinguished unsigned path

\[
\bar x\to p_{r-1}^+\to\cdots\to p_{s+1}^+\to y.
\]

This path is not an iterated differential.  The chain deformation retract
and semantic readout are two explicitly different assertions.

## Exact panel

Depths two through seven were constructed for both terminal and intermediate
targets.  All twelve repairs have:

- square-zero adjacent boundaries;
- chain-map inclusion and collapse;
- \(qi=\operatorname{id}\);
- the full deformation-retract identity;
- zero relative Betti vector; and
- an identity semantic path.

The matrices have integral coefficients, so the displayed contraction is not
an artifact of rational division.  Private direct sums inherit the same
split contraction.

Four mutations detect a one-branch repair, an orphan intermediate target, a
square-zero but nonacyclic attachment, and identification of semantic
readout with a differential.

## Reproduction

    PYTHONPATH="$PWD/apoly" python3 -c \
      'import private_phantom_exactification as m; print(m.self_check())'

Frozen report digest:

    c995c3c6642095d1a0546c65c12cca17aeac5dc8d63c86bf8699fafb230908f0

> **Freeze evidence, not ontology.**
