# Categorical localization and cyclotomic observer resolution

Status: source-guarded theorem development. Date: 2026-09-10.

## 1. Toën graph bimodule and variance

For a ring or dg-algebra map `A -> B`, extension of scalars

\[
 -\otimes_A^{\mathbb L}B:\operatorname{Perf}(A)
 \longrightarrow\operatorname{Perf}(B)                 \tag{116.12}
\]

is represented in derived Morita theory by the **Toën graph bimodule**
`_A B_B`. It is right quasi-representable because a perfect `A`-module is
sent to a perfect `B`-module. This types a covariant map. It does not prove
conservativity, localization, or an unsupported covariant map on Hochschild
cohomology.

For composable maps `A -> B -> C`, derived bimodule composition is

\[
 {}_AB_B\otimes_B^{\mathbb L}{}_BC_C\simeq{}_AC_C.     \tag{116.13}
\]

This is the required associativity coherence for composing observer edges.
Restriction of scalars has the opposite direction and preserves perfect
objects only when the target algebra is perfect over the source.

For `K3 -> B`, extension on perfect modules is defined. Theory 115 proves it
is conservative and nonfull, with zero object kernel. Restriction does not
preserve the perfect denominator because `B` has infinite Tor amplitude over
the generic exterior algebra. These two facts remain distinct.

## 2. A genuine supported Perf localization

Let `R=Q[t]_(t)`, `F=Q(t)`, and `Z=V(t)`. The source-native exact sequence is

\[
 \operatorname{Perf}_Z(R)\longrightarrow
 \operatorname{Perf}(R)\longrightarrow
 \operatorname{Perf}(F).                              \tag{116.14}
\]

Each `R/(t^m)` is perfect over the regular DVR, by the two-term resolution

\[
 0\to R\xrightarrow{t^m}R\to R/(t^m)\to0.            \tag{116.15}
\]

Thus all higher-rank Smith quotients lie in the killed thick subcategory.
The quotient `Perf(R)/Perf_Z(R)` becomes `Perf(F)` after the source-prescribed
idempotent completion. This supplies the thick-kernel and **quotient
cofinality** gates required by Blumberg--Mandell.

## 3. Thick-kernel generation and the first surprise

Every nonzero `Q_m=R/(t^m)` thickly generates `Perf_Z(R)`. One direction
follows from its t-adic filtration by copies of `k=R/(t)`. Conversely, the
cone of multiplication by `t` on `Q_m` has homology `k` in two adjacent
degrees. Since a regular DVR has global dimension one, the possible
degree-two extension vanishes; the cone splits as `k` plus a shift of `k`,
and idempotent completion extracts `k`.

Consequently all positive Smith quotients, including `(1,3)` and `(2,2)`,
generate the *same* thick subcategory. This is **thick-kernel generation**,
but also an information-loss theorem: replacing a marked quotient by the
subcategory it generates erases its exponent and partition.

## 4. Blumberg--Mandell THH localization

Applying the source theorem to the supported pair gives the honest cofiber

\[
 \operatorname{THH}(\operatorname{Perf}_Z(R))
 \longrightarrow \operatorname{THH}(\operatorname{Perf}(R))
 \longrightarrow \operatorname{THH}(\operatorname{Perf}(F)). \tag{116.16}
\]

This is **Blumberg–Mandell THH localization** on a verified localization
pair. The source's cyclotomic construction gives the analogous **TR/TC
localization** sequences under the same localization-pair guards.

Tabuada Morita transport allows dg presentations to be replaced by
Morita-equivalent spectral models and supplies additivity. His additivity
result is not substituted for the stronger general localization theorem.
Neither source says that THH or TC is conservative.

## 5. Ambient-category blindness

The localization pair (116.14) is independent of the selected `Q_a`. Since
every positive `Q_a` generates the same left term, unpointed K, THH, TR, or
TC of that category has the same input for every Smith type. It therefore
cannot distinguish `(1,3)` from `(2,2)` or any power `m`.

This **ambient-category blindness** is stronger than a failed calculation:
no amount of resolution inside an invariant of the unchanged input category
can recover an object that was never supplied. A pointed coefficient,
filtered object, arrow category, exact history, or endomorphism construction
must enter before observation.

Thus “nontruncating” and “high-resolution” are orthogonal. THH may retain
spectral information of a category while remaining blind to which marked
object inside that category motivated the query.

## 6. Augmentation and Land--Tamme gates

The generic augmentation

\[
 B_F\otimes\Lambda(\zeta)\longrightarrow B_F          \tag{116.17}
\]

is not a Verdier localization on perfect modules. Theory 115 proves that
extension is conservative, its object kernel is zero, and it is not full. A
localization with zero kernel would be an equivalence after idempotent
completion, contradicting nonfullness. This is a definitive localization
obstruction, not merely a missing source.

For the nodal Land--Tamme repair `Q -> pi_0 Q=k`, the relative spectrum

\[
 \operatorname{fib}(\operatorname{THH}(Q)\to
                     \operatorname{THH}(k))            \tag{116.18}
\]

is a legitimate functorial object. Land--Tamme also supplies an excisive
stable-category square to which a localizing invariant may be applied. But
the repair map itself has not been shown to be a Blumberg--Mandell
localization pair, and no nonvanishing of (116.18) follows merely from the
positive Tor groups of the underlying repair.

This is the correct **localization redirection**: apply THH/TC to a verified
support or exact sequence; retain the relative repair value separately; do
not force the repair-to-truncation map or the augmentation into a
localization shape they have not earned.

## Theorem 116.B

The graph-bimodule variance and a genuine supported `Perf` localization give
a source-backed THH/TC cofiber. The same route cannot describe the
conservative nonfull augmentation, and it is not yet proved for the
Land--Tamme repair map itself. Moreover, every positive Smith quotient
generates the same supported kernel, so unpointed localizing invariants are
provably blind to the chosen Smith type. Categorical localization and marked
observer resolution are therefore separate axes; coefficients or exact
history must carry the marked defect into any cyclotomic refinement.

> **Freeze evidence, not ontology.**
