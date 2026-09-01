# Work 658 — The finite regular commutant is convolution

Status: complete. Date: 2026-09-01.

Let \(G\) be a finite group, let \(R\) be a commutative ring, and let
\(R[G]\) carry the left regular action. Evaluation on the identity basis
vector gives

\[
\boxed{
\operatorname{End}_{G}(R[G])\cong R[G]^{\mathrm{op}}.}
\tag{58.1}
\]

Indeed, if \(T\) commutes with left translation and
\(v=T\delta_e\), then

\[
T\delta_g=T L_g\delta_e=L_gv.
\]

Thus \(v\) uniquely determines \(T\). Conversely, the displayed formula
defines an equivariant operator for every \(v\in R[G]\). Composition is
opposite convolution under this convention. No division, inner product,
measure, abelian hypothesis, Fourier transform, or chosen kernel is used.

This proves the first genuine universality layer:

\[
\boxed{
\text{finite regular equivariant linear operator}
\iff
\text{unique convolution kernel}.}
\tag{58.2}
\]

It does **not** say that the source selects a preferred kernel. It also does
not imply a scalar character spectrum when \(G\) is nonabelian.

## Bounded reconstruction

The certificate generates all 54 finite abelian invariant-factor types of
order at most 32. Across 1,017 group elements it reconstructs:

- 1,017 delta-kernel convolution basis operators;
- 613,743 pointwise equivariance identities;
- 23,719 basis-composition identities;
- 270 nontrivial integral-kernel reconstructions and compositions.

Every kernel is recovered as the identity column of its operator and every
test passes exactly over the integers. The enumeration is evidence for the
implementation; equation (58.1) is proved by the two-line regular-action
argument above.

The result is consistent with the general classification of equivariant
linear maps by equivariant convolution kernels described in
[Cohen–Geiger–Weiler](https://arxiv.org/abs/1811.02017).

The executable certificate is
[`apoly/finite_regular_commutant.py`](apoly/finite_regular_commutant.py),
with evidence in
[`evidence/finite-regular-commutant-v1.json`](evidence/finite-regular-commutant-v1.json).

> **Freeze evidence, not ontology.**
