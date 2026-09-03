# Work 992 — completed-solid effectivity transports operators, not missing coefficients

Status: complete. Date: 2026-09-03.

The boundary audit is
[apoly/completed_solid_effectivity_boundary.py](apoly/completed_solid_effectivity_boundary.py),
with evidence in
[evidence/completed-solid-effectivity-boundary-v1.json](evidence/completed-solid-effectivity-boundary-v1.json).

## Adapter theorem

In the setup of Anschütz–Mann's hypercomplete `v`-sheaf of completed-solid
categories, a `v`-hypercover gives

\[
\mathcal C(X)\simeq \operatorname{Tot}\mathcal C(U_\bullet).
\]

If `L` is already a natural endomorphism of this sheaf, naturality supplies a
map of the whole hypercover diagram.  The displayed equivalence is therefore
`L`-equivariant and transports `L` through descent.  This short argument is
an adapter theorem on top of the cited effectivity theorem; it is not a new
proof of analytic hyperdescent.

## Sharp separation

Six cases expose three independent boundaries:

- the nonsplit `C2 × S3` cover is source-effective over integral completed-
  solid coefficients even though division by 12, and hence the integral
  Reynolds projector, is unavailable at `p=3`;
- a stabilizer Tate class is derived coefficient information, not a failure
  of categorical descent;
- levelwise effectivity does not remove a non-Mittag–Leffler `lim¹`; and
- hyperdescent cannot manufacture a Green morphism carrying a forbidden
  `p`-denominator.

Thus local contraction is sufficient in split or invertible-order panels,
but it is not the definition of effectivity.  Conversely, source effectivity
does not erase Tate, pro-limit, or coefficient residuals.  This resolves the
apparent tension between the Work 989 bad-characteristic boundary and the
completed-solid theorem.

The external input is the sourced
[completed-solid `v`-descent theorem](https://arxiv.org/abs/2403.01951).

> **Freeze evidence, not ontology.**
