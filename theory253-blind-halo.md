# Theory 253 pre-frontier blind benchmark packet

Status: **advisory blind sentinel**, frozen against the clean Theory 252 closure
before any Theory 253 frontier delta, proposed conclusion, or new literature
packet was read. This packet uses only the repository baseline; it makes no
atlas, grammar, benchmark-registry, or theorem-authority change.

## Frozen baseline and scope

- Repository HEAD: `8573f5667dc0f54621b6f72e75a077221db72993` (clean at inspection).
- Atlas: `atlas-deltas/theory252/atlas/manifest.json`, target semantic digest
  `5b5b048439f02ea1dec006dfc889b83c7c3418ef3380fcf99cd08b46d9544990`;
  manifest file SHA-256 `6ad7d71ba6d1f308cff3a7828e9b081ec5f5d32a0b56ab8b6c9b057be2240ed3`.
- Grammar: `atlas-deltas/theory252/grammar-manifest.json`, target digest
  `f3ce52a7bbe3b3c5941432cb59fcf627db9b806f9d0b637b9e9e01c811ce380e`;
  manifest file SHA-256 `889fda52980e75cb8d5dd32c518678a03c0cac363a364db6de1ef0cbbdb0dc5f`.
- Standing-client registry: `benchmark-clients/manifest-v30.json`, semantic
  digest `3c07e33f32f3ebe3b311e15e3e70a906c49bcf996d78437d55b91ec4d09b7e57`;
  manifest file SHA-256 `ab22baec4c45132205df322ac15eb7849d75a926fc284825ae19f3549793a14f`.
  The four v30 spec digests are Hodge
  `b3b0da7d5fa645d6c58e740a4826ddb30ea0ecee28d3c729ff542f20e3b78b9c`,
  Kähler `c9654399441926dc61a82ab6b02b36787a5a975a378d1a84a150b2a4757d6741`,
  Discrete-Lie `e91eddbefce8975666942ada3ee9a17c930ea9f265f478e6cceef84b7e6529cf`,
  and condensed-perfectoid
  `5c2348d4f954b1323c715c3ad374dfab7f5cbc9d97a4e7e83081264b138a0036`.

This is a cheap specification/typed-interface sentinel, not a new deep route
search or a replay of prior computations. The comparison point is the
[v30 registry](benchmark-clients/manifest-v30.json) and the published
[Theory 252 conditioned halo](theory252-conditioned-halo.md).
No post-baseline construction is assumed. Consequently **all 15 hard
obligations are open** (`3+4+4+4`), with the v30 normalized residual
`missing-native-output` for each. `automatic_promotions=0`.

| Client and v30 digest-preserving receipt | Hard obligations at the blind baseline |
| --- | --- |
| [Classical Hodge](benchmark-clients/classical-hodge-v30.json): no new native output asserted | `HODGE-CYCLE-CLASS-PASSAGE` open; `HODGE-GLOBAL-CYCLE-SPAN` open; `HODGE-FILTERED-PERIOD` open. |
| [Categorical Kähler](benchmark-clients/categorical-kahler-v30.json): no new native output asserted | `KAHLER-OFF-DIAGONAL-RESPONSE` open; `KAHLER-NATIVE-GEOMETRIC-ARROW` open; `KAHLER-SAME-OBJECT-COMPARISON` open; `KAHLER-NONLINEAR-MOMENT` open. |
| [Discrete-Lie](benchmark-clients/discrete-lie-v30.json): scoped finite chain route inherited, global residual unchanged | `LIE-EQUIVARIANT-CHAIN-MAP` open; `LIE-MEASURABLE-BOUNDARY-MAP` open; `LIE-APARTMENT-GLOBALIZATION` open; `LIE-COVOLUME-ARITHMETICITY` open. |
| [Condensed-perfectoid](benchmark-clients/condensed-perfectoid-v30.json): no new native output asserted | `COND-FINITE-FREE-COMPARISON` open; `COND-SOLID-BASE-CHANGE` open; `COND-TENSOR-LIMIT-EXCHANGE` open; `COND-PERFECTOID-REALIZATION` open. |

## Already-visible routes, guards, and possible triggers

| Client | Typed baseline route or exact no-route qualification | Deep-attack trigger only if a future delta supplies it |
| --- | --- | --- |
| Hodge | Explicit fixed-Fermat/split-pencil rational-cycle instances and first-IVHS-killed orbit packets are **scoped**; the selected nonsplit two-parameter relift has an exact failure. None produces cycles spanning every targeted rational class or a coefficient-correct same-family filtered-period square ([Theory 249](theory249-conditioned-halo.md), [Theory 250](theory250-conditioned-halo.md)). Preserve the smooth-projective object, codimension/bidegree, rational coefficients, effectivity, and comparison variance. | A labelled native relative `CH^p_Q` family for a surviving class, a same-family second/higher period jet that strictly narrows a named residual, or an executable rational cycle-class/filtered comparison on its actual target. A local period match alone is not a global algebraic cycle. |
| Kähler | Response-jet and operational-diagram sorts are visible as interfaces, but v30 records no `OffDiagonalResponse`, native `GeometricMorphism`, same-carrier comparison, or nonlinear moment correspondence. Diagonal/finite-jet data cannot be coerced into these outputs. | A full off-diagonal response identity on the **same** categorical carrier, a native geometric arrow and naturality square, or a receiver-valid nonlinear lift with its branch, coefficient, grading, and functoriality guards. |
| Discrete-Lie | The [Theory 252 finite theorem](theory252-w33-normalizer.md) gives an integral `N`-equivariant chain inclusion for the 20-vertex, 24-edge `W(3,3)` overlap, with `|N|=32` and `rank H_1=5`. This is a completed **finite** chain-comparison subproblem, not the standing `EquivariantChainMap` on a named lattice action/building. The pointwise apartment kernel acts nontrivially on `H_1`; an apartment-only or `D_8` shadow erases required action data. No measurable-boundary, global-panel, or rigidity route is visible. | An explicitly named lattice-action complex/building receiver with stabilizers and incidence-preserving chain comparison for every registered action; or a panel-gluing map with overlap/opposition coherence. A boundary or arithmeticity attack additionally needs measurable equivariance or the exact lattice/field hypotheses, respectively. |
| Condensed-perfectoid | A finite rational-jet Hensel quotient exists in a separate receiver ([Theory 252](theory252-filtered-hensel.md)), but it is neither a finite-free condensed comparison nor a completed solid base-change map. No native solid/tower route is visible. Ordinary tensor, local sections, and finite-stage calculations do not supply completed tensor-limit exchange or effective descent. | A natural finite-free comparison under named source hypotheses, then a topology-preserving complete-solid coefficient map and exact tensor/limit square, or a perfectoid-tower realization with site, untilt/place, continuity, and descent coherences fixed. |

There is **no campaign delta to compare yet**: “no change” here means the
pre-frontier registry has not gained a hard output, not a prediction that a
future frontier cannot affect a client. The finite Discrete-Lie carrier is
the only present scoped action/chain route worth a targeted dependency check;
it is not, by itself, a deep-attack authorization. A changed output type,
strict residual reduction, exact obstruction, or hypothesis-matched primary
theorem would justify reopening under the [benchmark-halo protocol](benchmark-halo-protocol.md).
The first conditioned pass should compute the affected dependency closure and
leave genuinely unaffected spec digests unchanged. No source proximity, agent
agreement, search score, or terminology match may promote a claim.
