# Work 911 — profinite witness towers separate points from measures

Status: complete. Date: 2026-09-03.

The executable laboratory is
[apoly/profinite_witness_tower.py](apoly/profinite_witness_tower.py), with
evidence in
[evidence/profinite-witness-tower-v1.json](evidence/profinite-witness-tower-v1.json).

## 1. Cylinder theorem

Let `f:A->B` be a map of finite alphabets, with `a=|A|`, `b=|B|`, and
`c=|im(f)|`.  The coordinatewise map on words of length `n` has

\[
\boxed{
A_n=a^n-c^n,
\qquad
V_n=b^n-c^n.}
\tag{911.1}
\]

Indeed, there are `a^n` source words and `c^n` nonempty target fibres.  The
sum of `fibre size - 1` is their difference.  The map on infinite words is
injective exactly when `f` is injective and surjective exactly when `f` is
surjective.

The laboratory checks (911.1) on 2,964 complete finite-map/depth panels.  A
504-panel matrix calculation over `F_2`, `F_3`, and `F_5` independently
recovers `A_n` and `V_n` as kernel and cokernel dimensions of the basis
linearization.

## 2. Profinite counterexample

Consider multiplication by `p^r` on the tower

\[
\mathbf Z/p^n\longrightarrow\mathbf Z/p^n.
\]

At every level `n>=r`, each represented target has `p^r` preimages and

\[
A_n=V_n=p^n-p^{n-r}>0.
\tag{911.2}
\]

On the inverse limit, however,

\[
p^r:\mathbf Z_p\longrightarrow\mathbf Z_p
\]

is injective.  For a target in `p^r Z_p`, exactly one compatible sequence of
finite preimages survives.  Thus persistent finite point ambiguity can
disappear at the profinite point level.

This is not a paradox.  The solid free module on a profinite set is an
inverse limit of finite free modules and contains measure directions; it is
not the ordinary free module on the set of inverse-limit points.  Therefore

\[
\boxed{
\text{finite defect profiles}
\not\Rightarrow
\text{profinite point defect}
\not\Rightarrow
\text{solid-module defect}.}
\tag{911.3}
\]

Bonding maps and semantic species are load-bearing.  Work 911 does not
compute the homology of the solid defect object; it establishes why that
object is needed.

## 3. Consequences

- Theory 59 extends levelwise to every finite cylinder, but not by simply
  taking limits of the numbers `(A_n,V_n)`.
- The fold must retain the inverse system, not only its finite stages or
  inverse-limit point map.
- Object-per-dimension acquires a second relative coordinate: homological
  degree and tower depth are independent.
- The reflective grammar gains `ProfiniteLimit` only with a
  `LinearizationComparison` receipt.

No perfectoid or solid-homology theorem is inferred from the finite panels.
No historical Work is replayed.

> **Freeze evidence, not ontology.**
