# Work 121 — typed symmetric completion and inverse-bigon localization

Status: complete.  The ordinary and externally cold-cache release gates each
finish `168 PASS, 0 FAIL`; the semantic, formal, and
release-reliability lanes pass after the repairs recorded below.

Work 121 replaces the directed generator quiver of exact v3.1 by a typed
symmetric completion on the same history-sensitive objects.  For every
verified raw seed `g : X -> Y`, the completion has two positive tokens

```text
F(g) : X -> Y,
R(g) : Y -> X.
```

Registered reversal toggles `F(g)` and `R(g)` and is exactly involutive.  The
token `R(g)` is new syntax indexed by `g`: it is not a raw `V31TotalStep`, is
not a pre-existing inverse payload `F(h)`, and is not definitionally the
formal free-groupoid inverse of `F(g)`.  Two explicitly declared inverse
bigons prove only after the actual Work-120 quotient that

```text
Q(R(g)) = Q(F(g))^(-1).
```

The complete Work-119 coefficient spine, selected functors, natural
isomorphisms, Codiscrete choice diagram, and constant trivialization descend
through this quotient.  Its transported categorical component map is still
exactly the frozen comparison `c`.

The Work-121 artifacts are:

- `env-lean/EnvLean/RegisteredReverseLocalization.lean` — the universal
  typed symmetric completion, inverse-bigon quotient, complete descent, and
  component comparison;
- `apoly/registered_reverse_localization.py` — exact finite nonvacuity,
  history-obstruction, quotient-word, descent, pin, and scope certificates;
- `experiments/exp136_registered_reverse_localization.py` — the focused
  release, mutation, and strict isolated-lineage gate;
- `theory-5.md`, `theorem-ledger-5.json`, `audit-8.md`,
  `audit-8-coverage.md`, and `audit-8-reviews.json` — the updated campaign
  surfaces; and
- this work log.

## 1. Why raw reversal is impossible on the exact objects

The exact v3.1 object includes its certified vertical history.  On the frozen
vertical witness, applying a raw move and its raw inverse produces history
lengths

```text
0 -> 1 -> 2.
```

The current fibre state and the legacy object digest return to their initial
values, but the certified history and therefore the exact
`CertifiedGBallObject` do not.  Thus the raw inverse payload ends at a
different proof-relevant object.  Declaring raw `V31TotalStep` reversal to be
endpoint-exact and involutive would be false.

Work 121 does not quotient objects, erase histories, or weaken endpoint
typing to hide this obstruction.  It keeps the same objects and completes the
directed generator quiver syntactically.  The executable layer binds objects
and seeds by full typed certificate tokens, not by the colliding legacy
digest.  A further verified vertical seed outside the 21 representatives has
the same legacy admission digest as the first representative but a distinct
typed history token; it is accepted by the universal validator.  This proves
that the public constructor is not restricted to the finite panel, while the
panel itself remains explicitly nonuniversal evidence.

## 2. Universal typed symmetric completion

The generic Lean layer first supplies `HasRegisteredReverse` for a
presentation that already has honest reverse payloads.  It then gives every
directed presentation an unconditional symmetric completion:

```text
SymmetricLiteralGenerator.forward(g),
SymmetricLiteralGenerator.reverse(g).
```

The object type and semantic-sphere map are unchanged.  The semantic edge
relation gains the converse of each original edge.  Reversal swaps the two
constructors definitionally and double reversal is exact.  The forward
inclusion is a functor from the original literal free groupoid.

Adding converse edges does not merge semantic connected components.  Lean
proves the exact `EqvGen` equivalence between the original directed relation
and its symmetric completion and packages the induced component
equivalence.  This is a component theorem, not equality of raw edges or a
claim that the original presentation already had exact reverse payloads.

## 3. Exactly two inverse-bigon schemas

For a presentation with registered reversal, Work 121 declares exactly two
primitive cell-constructor schemas:

```text
F(g) ; R(g) => id_X,
R(g) ; F(g) => id_Y.
```

Both left boundaries use two positive generator terms.  The right boundaries
are typed identities.  Applying Work 120's actual
`CategoryTheory.Quotient` identifies these declared boundaries; the groupoid
laws then prove that mapped registered reversal is the formal inverse.  No
endpoint-only cell, square, pentagon, interaction, or higher cell is added.
The constructors are indexed by every symmetric generator, so applying them
to both `F(g)` and `R(g)` gives redundant proof-relevant inhabitants with the
same two boundary pairs.  Thus “two” counts constructor/boundary schemas, not
all inhabitants over one raw seed.

The executable panel contains 21 exact raw seeds, 42 positive F/R tokens,
two cell kinds, 42 primitive bigons, and 21 quotient certificates.  Every
source word `R(g)` remains freely distinct from `F(g)^(-1)` before the
quotient, while their canonical quotient words agree.  Both bigon words
reduce to the identity.

## 4. Complete Work-119 descent

The coefficient functor, normal-coordinate functor, and every selected
localization functor already map arbitrary parallel paths equally.  Work 120
therefore proves that they respect every honestly supplied inverse-bigon
cell and descend uniquely.  Work 121 also descends both natural-isomorphism
families, recovers their hom and inverse components on original objects, and
reconstructs

```text
the Codiscrete selection diagram,
the constant diagram at the normal-coordinate functor,
the natural trivialization between them,
the coefficient/normal factorization,
the eta factorization through normal coordinates.
```

The executable seam replays all 21 Work-119 normal rows, 63 selected theta
rows, nine eta factorizations, three identities, 27 cocycles, and nine
trivialization-naturality laws.  Its 42 F/R descent rows retain the exact
Work-119 forward bases; an R image stores the same basis with typed formal
inverse polarity, swapped endpoints, and the sign-reversed freely reduced
word.  The 42 descended bigon rows replay the normal and all three selected
images.  Lean, rather than these finite rows, owns the universal theorem.

## 5. Honest categorical components and `pi0 = c`

The quotient is a same-object category and its canonical functor is full.
Work 121 proves that it preserves and reflects zigzags, yielding an actual
equivalence between quotient connected components and the symmetric
semantic components.  Transport through the raw-to-symmetric component
equivalence puts the public quotient map back on the original Work-119
component domain.

On that domain, Lean proves

```text
pi0(quotient normal-coordinate functor)
  = Work119 normalCoordinateFunctorPi0
  = c.
```

Surjectivity transfers unconditionally.  Noninjectivity and nonbijectivity
retain both exact hypotheses: `UniformResidualStabilization` and one supplied
realized `SemanticPhiImage`.  No injectivity, bijectivity, faithfulness, or
equivalence is inferred.

## 6. Formal theorem surface

The principal declarations are

```text
HasRegisteredReverse / registeredReverse
LiteralGeneratorOccurrence / LiteralGeneratorOccurrence.reverse
SymmetricLiteralGenerator / symmetricArrowPresentation
symmetricForwardFunctor
original_eqvGen_iff_symmetric / symmetricLiteralComponentEquiv
LiteralInverseBigonCell / literalInverseBigonPresentation
mapped_registeredReverse_eq_formalInverse
quotientLiteralCoefficientFunctor
quotientNormalCoordinateFunctor
quotientSelectedLocalizationFunctor
quotientChoiceChangeNatIso / quotientNormalCoordinateNatIso
quotientChoiceLocalizationDiagram
quotientNormalCoordinateConstantDiagram
quotientChoiceLocalizationTrivialization
twoQuotientConnectedComponentsEquiv
symmetricInverseBigonCategoricalComponentEquiv
symmetricQuotientNormalCoordinateFunctorPi0
symmetricQuotientNormalCoordinateFunctorPi0_eq_work119
symmetricQuotientNormalCoordinateFunctorPi0_eq_c
```

The strict isolated gate rebuilds Works 115, 117, 118, 119, 120, and 121 in
dependency order into initially absent targets, without falling back to the
repository's original artifacts.  The source has no `sorry`, `admit`, custom
axiom, `unsafe`, explicit `opaque`, or `partial` declaration.  All nine
printed major declarations depend only on `propext`, `Classical.choice`, and
`Quot.sound`.

## 7. Release commitments

The frozen source commitments are

```text
apoly/registered_reverse_localization.py
  70e0d26f83eb057c73d64c6a373efa6d7857daab479b627143b8fdef508c2483
env-lean/EnvLean/RegisteredReverseLocalization.lean
  14287da7a4f0fb914d12d619bfe16eaa297978b5b3e8c891286b810ca3d48986
experiments/exp136_registered_reverse_localization.py
  6020d1dc9f9c81e6e12bc9e70f94794f322b18b5e9218e3a52d25ee69bec2a77
```

The canonical executable commitments are

```text
generator panel
  e0280ffa952b082026045206f4a8e19e79be9c6068298b36f85455ffd456ca58
inverse-bigon panel
  89fa22755d67ea5918ea4deefea4f1216e9fde9fdfbde252838893af21f4ccb1
quotient panel
  edcde4a5b4137c71d3574cce78a38dd90fcb447f0c74a0b0fccb36625edaae45
descent panel
  afc947f2bdbb7599987f33298683223450f19424fa4fec441f9b643eef4cf744
descended-bigon panel
  c7b2566c0b1c887cf4982ef6b2f0563d83b4aeb5f0d68a9ef364ae0368a22d88
Work119 diagram seam
  1269b0113f1028c8df29b5d50ec16b719c491bb7e273139d18ce8a9f548b2c56
report
  c61ef03e15c6a150c8c0d6764a325def6f6d65e653c9c3df437ac322a65b99da
```

The ordinary gate and a second run with fresh external Python-bytecode, XDG,
and temporary roots each complete `168 PASS, 0 FAIL`.  Each run
reconstructs the executable report and strictly rebuilds the six-module Lean
lineage with warnings as errors.

## 8. Review cycle and repaired blockers

Independent semantic, formal, and release-reliability lanes reconstruct the
result.  The formal lane separately rebuilt Works 117--121 before the release
gate existed and confirmed the universal completion, exactly two cell-
constructor schemas, complete descent, component equivalence, and conditional
`pi0` consequences.

The review cycle found and repaired the following pre-release blockers:

1. Raw vertical reversal is not exact on history-sensitive objects.  The
   construction was changed from a false raw involution to a typed symmetric
   completion on the unchanged objects.
2. The first executable validator admitted only the 21 representatives.  It
   now accepts every exact `V31TotalStep` satisfying the frozen universal
   invariant, with a nonrepresentative witness in the gate.
3. The first seed and endpoint commitments reused legacy digests that do not
   bind vertical history.  Full typed certificate tokens now bind exact
   histories and expose a deliberate legacy-digest collision.
4. Initial exact-token replay verified large endpoint objects before consulting
   identity caches.  Cache ordering and guarded exact-object caches were
   repaired without weakening the typed token.
5. Constructing formal-inverse `MorseFreePath` objects repeatedly revalidated
   large integral SDR certificates.  The final finite certificate instead
   stores the verified Work-119 basis, inverse polarity, swapped endpoints,
   and its exact sign-reversed reduced word; Lean remains the universal proof.
6. Generator, letter, and path digest verifiers initially accepted `str`
   subclasses.  Every digest-bearing class now enforces an exact lowercase
   SHA-256 string before cache access or comparison, and the gate attacks both
   subclasses and unhashable substitutes.
7. The first F21 endpoint mutation copied the target of an identity-loop
   normal image back into its equal source, so it changed nothing.  The final
   gate selects a valid localized object with a provably different digest and
   therefore exercises a genuine wrong-endpoint rejection.
8. The first G9 axiom audit expected Lean's pretty-printer to keep each axiom
   list on one line.  The final gate parses all nine printed lists across
   arbitrary whitespace and requires each exact ordered dependency tuple.
9. All nested fields and digest strings were exact-typed, but the thirteen
   digest-bearing verifier classes themselves still accepted no-extra-field
   subclasses on a cold path.  Every verifier now rejects a nonexact self
   type before cache access, and F56--F68 attack all thirteen surfaces.
10. The first G14 source check expected the computable component equivalence
    to be declared `noncomputable def`; Lean correctly declares it as `def`.
    The final static check binds the actual declaration form.

## 9. Retained boundary

Work 121 provides global inverse plumbing only.  It does not quotient all
parallel paths, prove thinness, attach Z22 squares or pentagons, compare
different choice families, or prove faithfulness or equivalence.  Vertical,
wallet, structural, Z13, and Z31 interaction completeness remains open.  So
do arbitrary-context three-coherence, global double or globular coherence,
convergence, and finite derivation type.  Work 122 is the first geometric
interaction stage and must retain its counterexamples if the proposed Z22
trichotomy fails.
