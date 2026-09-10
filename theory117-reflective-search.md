# Theory 117 reflective search and native promotion

Status: answer-blind search completed; native adjudication completed.
Date: 2026-09-11.

## Prospective rule deck

The Theory 116 grammar is immutable input.  The Theory 117 deck adds typed
signatures for native lattice arrows, square-zero coefficients, cyclic words,
small DG quotients, coherent factorizations, bivariate pro/Tor grids, and
normal-crossing residual packets.  Every deck row is a signature only.  It
contains no evidence path, heldout disposition, native answer, or score.

The new signatures are deliberately more resolved than the eventual macros.
This lets search expose both successful and failed intermediate routes.  In
particular, a Campbell trace candidate is distinct from a presentation-
invariant pointed trace, and an inverse-limit candidate is distinct from a
proved limit/realization interchange.

## Answer-blind route enumeration

Bounded breadth-first search runs from the declared input sort of H1--H24 over
the reconstructed 1,804-rule parent grammar plus the frozen deck.  It retains
all bounded unary routes and type-compatible joins in canonical JSONL order.
A disposable in-memory SQLite index reproduces the route ledger and its
per-question counts.  Search sees only signatures, route depth, and target
sort.  It does not see evidence, native dispositions, or promoted schemas.

The route file therefore makes candidates visible; it does not decide them.
Open, negative, separating, and successful routes are all kept after native
adjudication.

## Native heldout dispositions

| heldout | disposition | native result |
|---|---|---|
| H1 | proved-scoped | ranks of powers of the canonical nilpotent action recover the Smith partition |
| H2 | refuted-at-trace-resolution | every positive power trace vanishes on both hostile controls |
| H3 | open-pointed-cyclotomic | Campbell supplies the right source type, but no invariant ghost separator was computed |
| H4 | refuted-noncanonical | an arrow admits independent source/target bases and does not canonically become an endomorphism |
| H5 | proved-scoped | the native arrow and its cokernel retain the selected presentation orbit |
| H6 | proved-scoped | the augmented square-zero algebra intrinsically recovers its augmentation ideal |
| H7 | proved-scoped | filtered relative HH0 and the derived coefficient word separate the hostile pair |
| H8 | open-pointed-cyclotomic | no genuine pointed THH/TR/TC separator has yet passed descent |
| H9 | proved-scoped | the finite DG microreceiver closes on the named objects and morphisms |
| H10 | proved-standard-pair | the perfect full DG subcategory is intrinsic in the selected finite model |
| H11 | separated-by-quotient | the marked multiplication cone is killed, while J, B3, and Ann survive as shifts |
| H12 | proved-scoped | coherent/Cauchy history retains the two exact sequences before quotienting |
| H13 | open-noncompact-history | the infinite bar belongs to a larger presentable/coderived receiver, not the finite compact probe |
| H14 | proved-source-guarded | `(Spec B2,W=y^3)` is a legal coherent coderived factorization input |
| H15 | separated-by-size | the finite factorization is compact; the possible gain is noncompact second-kind history |
| H16 | separated-by-observer | parity sees `x-ty`; formal support sees `t^2`; neither alone is complete |
| H17 | refuted-direct-comparison | nonregularity blocks a direct classical HMF identification at the wall |
| H18 | separated-axes | Rees and HKR degrees form a rectangular control, not one filtration |
| H19 | open-source-legal-p-adic | a BMS control is typed but no rational-DVR transport is licensed |
| H20 | proved-external-grid | the conductor residual and Tor pattern form an explicit external bivariate receiver |
| H21 | refuted-universally | a triangular ML tower shows inverse limit need not commute with unbounded realization |
| H22 | proved-scoped | the genuine bifiltration retains the codimension-two rectangle |
| H23 | refuted-universally/proved-family | Smith form fails in dimension two; a normal-crossing excess packet succeeds on the named family |
| H24 | proved-finite-contact | factorization parity and formal stage form a typed grid, though its Euler fold loses both towers |

## Guarded promotions

Native evidence licenses four compressions.

```text
DescendPointThroughPresentationGroupoid
  NativeLatticePresentation
    -> native arrow/cokernel or augmented square-zero ideal
    -> filtered HH0 and derived coefficient word
    -> PresentationInvariantSmithMemory.

ResolveWallByComplementaryReceivers
  NonregularWallPresentation
    -> coherent exact history
    -> explicit DG quotient and two-shift relation
    + coherent factorization parity
    -> ComplementaryWallPacket.

BuildSeparableResidualGrid
  NodalConductorTower + HomologicalTorPattern
    -> constant residual grid with explicit transitions
    -> SeparableBivariateResidual.

MaterializeNormalCrossingIntersectionResidual
  TwoParameterNormalCrossingDefect
    -> divisor/Fitting comparison
    -> canonical codimension-two residual and extension
    -> NormalCrossingExcessPacket.
```

The first macro stops before pointed cyclotomic recovery.  The second does not
identify coderived factorization with a classical singularity category.  The
third is restricted to the constant separable residual grid and is not a
general interchange theorem.  The fourth is a family theorem, not a
two-dimensional Smith classification.

The attractive routes `BuildPointedCyclotomicSmith`,
`InterchangeProLimitAndRealization`, and `ClassifyTwoDimensionalModules` stay
unpromoted.

## Theorem 117.E -- reflection preserves resolution boundaries

Answer-blind search over the global grammar can compress a successful native
route only after the route's presentation groupoid, observer resolution,
source hypotheses, and residual loss are attached.  On the Theory 117
laboratories this yields exactly the four guarded macros above.  Trace-only,
unbounded-interchange, and universal two-dimensional-classification routes
remain visible but unpromoted.

> **Freeze evidence, not ontology.**
