# Theory 247 — Deligne–Beilinson formality obstruction is not a cyclic comparison

Wave 33's backward-bibliography O-09/O-06/O-12 route has a useful positive
statement and a decisive type separator. The [inherited Theory 230 finite
model](theory230-db-koszul-agent-report.md) has a nonzero *double*
Deligne–Beilinson product (r=\alpha\beta\) in the square-zero kernel, with
Connes boundary (B(r)=1|r\ne0) in relative Hochschild homology.

In the pinned [Magalhães DB source](https://arxiv.org/abs/2609.21034), a
nonzero double DB product is an evaluation of the first mixed-Hodge-formality
obstruction (θ_3) (source `DB-Massey.tex`, around lines 977–1004).
Vanishing of (θ_3) would split the DB square-zero extension (around
lines 910–924). Consequently, *for the source's own geometric example and
with the exact Theory 230 identification of its nonzero product*, the
contrapositive certifies a nonzero (θ_3): the double product is a
receiver-local detector of nonformality. This is stronger than merely
observing that the extension is nonsplit. The implication uses the source's
mixed-Hodge-diagram and coefficient hypotheses; it is not a theorem that
every abstract square-zero algebra has a corresponding geometric
(θ_3).

[Magalhães' earlier operadic obstruction construction](https://arxiv.org/abs/2607.21176)
provides a hierarchy (θ_k) and, under its simply-connected hypotheses,
a comparison of (θ_3) with a classical mixed-Hodge extension. That
explains the *obstruction target* but does not manufacture a chain map from
DB forms to the Theory 230 relative cyclic mixed complex. The latter still
needs a degree-one source companion for (r): a degree-zero-only map would
force (F(B_{\rm src}r)=0) while (B_{\rm tgt}F(r)=1|r\ne0).

An independent positive control is furnished by
[Placini–Stelzig–Zoller](https://arxiv.org/abs/2404.09867): nonzero *triple*
ABC products occur in compact Kähler examples, including a simply-connected
projective blow-up. The 2609.21034 source identifies the relevant triple DB
products with evaluations of a *second* formality obstruction in its setting.
These are useful examples for the operadic hierarchy, but they are not the
Theory 230 *double* AJ product and provide no Connes-(B) comparison.

[Pridham's (J^p) semiregularity receiver](https://arxiv.org/abs/1208.3111)
uses a homotopy fibre of derived de Rham pieces, modelled rationally by
negative/periodic cyclic homology. It is a well-typed target for a future
`DBToRelativeCyclicComparison`, not that map itself. Its rational target
cannot preserve the order-two Theory 235 AJ character. Likewise,
[Kerr–Lewis–Müller-Stach I](https://arxiv.org/abs/math/0409116) supplies an
integral Deligne-current regulator from higher Chow chains and
[Kerr–Lewis II](https://arxiv.org/abs/math/0611333) a relative/singular
absolute-Hodge setting, but neither supplies a native higher-Chow cycle on
our target blow-up. I is the natural torsion-sensitive target; II's
ℚ-linear comparison cannot by itself detect the order-two obstruction.

Thus the route has **two distinct discoveries**: a genuine, source-guarded
formality-obstruction reading of the existing double DB witness, and a
cleanly specified missing mixed-complex morphism. It does not close the
Hodge Chow gap or promote the cyclic comparison. Reopen when an explicit
filtered Tate-graded DB chain model, a degree-one companion of (r), and a
Koszul-signed mixed-complex map are constructed and checked against the
order-two hostile. `automatic_promotions=0`.
