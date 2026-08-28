# Work 315 — Multibranch EML, Root, and Factor Continuation

Status: complete. Date: 2026-08-29.

The inverse of `x=f(t)` is represented as a path-marked germ: a domain, a
regular basepoint, an ordering of its roots, and a continuation path.  The
same permutation acts on the occurrence-ordered linear factors of
`f(t)-x`.  Numerical continuation independently recovered all nine local
cycle types, including the double transpositions at colliding branch values
and the 3-cycle of `t^4+t^3`.

Explicit based monodromy tuples realize cyclic `C4`, cubic `S3`, both
quartic `D4` controls, and mixed `S4`; adjoining the inverse of their finite
product gives the infinity generator and the product-one relation.  A
disconnected control has the same kinds of local transpositions but two
sheet orbits.  Simultaneous conjugacy preserves the unpointed cover while
changing the ordered tuple.

For these degree-at-most-four fixtures, locally selected radical formulas are
elementary and therefore Exp-Minus-Log-decodable.  EML is thus a microscopic
chart for each inverse germ, not its missing branch-path semantics.  Resetting
principal values gives the identity action and fails on every one of the nine
nontrivial meridians; unordered factorization also forgets the action.

```text
report  Coh_poly/work315-multibranch-continuation/v1
digest  7d4d56b76051025f434d71d26dc3d91955fb00a841690776c1e6229484c826af
source  b8f5a10f024962a6d7cbd69c9943391a61c1e28009e0c34738287b68025234e8
```

**Freeze evidence, not ontology.**
