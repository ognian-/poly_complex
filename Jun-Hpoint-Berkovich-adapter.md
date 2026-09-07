# Hyperfield points give three guarded topological receivers

Jun's [*Geometry of hyperfields*](https://arxiv.org/abs/1707.09348v3)
equips `X(H)` with the fine topology and proves three distinct
homeomorphism results:

- Krasner points recover the underlying space of a scheme `X`;
- sign-hyperfield points recover the underlying real scheme `X_r`;
- for `X` finite type over a complete non-Archimedean valued field, tropical
  points recover the underlying Berkovich analytification `X^an`.

The third statement uses the fixed structural valuation `k -> T`.  These
hypotheses are part of the adapter, not optional metadata.

On the affine-line Gauss skeleton, the bridge is explicit.  A point with
`v(T)=r` evaluates

\[
 \sum_i a_iT^i\longmapsto\min_i(v(a_i)+ir).
\]

For coefficient valuations `(4,1,0)`, the initial face has multiple terms
exactly at `r=1` and `r=3`, the two Newton walls found in Work 1792.  Thus
the tropical polynomial cell is an evaluation coordinate on a genuine
Berkovich receiver, and its tie strata carry the place where residue data
must enter.

The finite panel does not reprove Jun's theorem, turn every hyperfield point
functor into an analytification, or select an analytic zero from a Newton
tie.

Evidence: [source and Gauss packet](evidence/Jun-Hpoint-Berkovich-adapter-v1.json).

> **Freeze evidence, not ontology.**
