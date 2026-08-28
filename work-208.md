# Work 208 — interacting lazy indexed base change

Status: complete.

Date: 2026-08-28.

Fourth work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 208 replaces the old disjoint pointwise `Map_N` lift by one minimally
interacting cyclic family.  Block \(i\) has three source arms

\[
e_{i,a}:p_{i,a}\longrightarrow p_{i+1,0},
\qquad a\in\{0,1,2\},
\tag{208.1}
\]

and target edge

\[
t_i:s_i\longrightarrow s_{i+1}.
\tag{208.2}
\]

The release of block \(i\) is literally the primary input of block \(i+1\),
in both source and target.  This is shared chain incidence, not equality of
separately copied values.

Every observed family also carries the coarse-to-subdivided factor square of
Work 206.  Folds, subdivision, collapse, homotopy, and cyclic translation are
checked on finite boundary-closed observations without enumerating the
ambient family.

## 2. A constant-size schema

The ambient base is \(\mathbb Z/N\mathbb Z\), \(N\ge3\).  Twelve stored schema
records specify cell families, endpoints, fold images, subdivision, collapse,
homotopy, closure, and translation.  They do not instantiate \(N\) blocks.

For requested blocks \(J\), observation takes the incidence closure

\[
\operatorname{cl}(J)=J\cup(J+1).
\tag{208.3}
\]

Every requested edge therefore brings both boundary vertices.  Ten
observations were constructed, three with \(N=10^{12}\).  The largest request
contains six blocks and materializes only 164 cells across the four compared
complexes.  The ambient-iteration count is exactly zero.

## 3. Shared incidence changes topology

For two adjacent blocks, the coarse source and target ranks are

\[
(7,6),\qquad(3,2),
\tag{208.4}
\]

because one source state and one target state are shared.  Their common rows
occur directly in the boundary matrices.  With all three blocks of the
three-cycle observed, source and target ranks are

\[
(9,9),\qquad(3,3),
\tag{208.5}
\]

and both have \(H_1\cong\mathbb Z\).  Interaction is therefore visible as
global topology built from the local gluing rule.

## 4. Indexed resolution squares

Subdivide every source arm and target edge within each requested block.  The
source and target subdivision maps, their collapses, and their midpoint
homotopies satisfy all chain-map, left-inverse, and deformation identities.
The fold square commutes in both degrees before and after collapse.

Consequently Work 206's finite square extends coherently across shared block
interfaces.  The result is not obtained by taking a direct sum: adjacent
blocks use the same boundary rows before any homology is computed.

## 5. Translation naturality

Cyclic translations

\[
\tau_k(i)=i+k\pmod N
\tag{208.6}
\]

transport block cells, shared endpoints, folds, and subdivision.  Three
tests—including one at \(N=10^{12}\)—give four chain maps, four fold squares,
and four subdivision squares each, all exact.  Boundary closure itself
commutes with translation.

This admits incidence-preserving translations only.  An arbitrary bijection
of indices need not preserve adjacency and is not silently called a valid
reindexing.

## 6. Two sharp controls

Two separately copied local blocks retain identical pointwise semantics and
the same number of edges.  They instead have ranks

\[
(8,6),\qquad(4,2)
\tag{208.7}
\]

and \(H_0\cong\mathbb Z^2\), whereas the interacting adjacent pair has
\(H_0\cong\mathbb Z\).  Thus

\[
\boxed{\text{equal local maps do not determine shared incidence}.}
\tag{208.8}
\]

The second control observes blocks \(2,3\) but keeps only states \(2,3\).
State \(4\) is missing, so the last block boundary is not representable.  The
naive observation is not a subcomplex; applying (208.3) repairs it.

## 7. Scope and next question

This work constructs one virtual interacting family, not a global fibration
ontology or a generic indexed theorem.  It does not select a schedule,
hardware realization, arbitrary reindexing, or unique resolution.  The old
disjoint `Map_N` remains useful as the zero-interaction control.

The report identifier is

```text
Coh_poly/work208-interacting-indexed-base-change/v1
```

with digest

```text
77b23195b7a0778d4efa7ccb031047b95d4386ad3a588fc373e8bb6968a9f01e
```

Work 209 turns to the orthogonal analytic obstruction: whether diagonal EML
value and tangent transport are equivariant under root-sheet monodromy.
