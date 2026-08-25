# Work 117 — proof-relevant localization functor

Status: complete; the authoritative and isolated-cache gates pass, the Lean
module builds from an absent output with warnings as errors, and independent
semantic, formal, and red-team re-reviews approve the repaired result.

Work 117 promotes the frozen Work-116 object-component comparison to an
honest arrow-level functor.  It does not reopen or alter Audit 6.

## 1. Exact construction

For an explicit `LiteralArrowPresentation`, the source is the free groupoid
on its Type-valued exact literal generators.  The presentation proves both

```text
typed generator -> frozen Work-114 step,
frozen Work-114 step -> Nonempty typed generator.
```

The target is the free groupoid on Work-113's choice-carrying Morse
contractions.  For a fixed selection `q`, every literal generator
`g : B -> B'` maps to

```text
contract(q(B)); exact common-normal transport; contract(q(B'))^(-1).
```

The middle transport uses equality of the subtype-valued realized Work-86
coefficient tables derived from Work-112 semantic-`Phi` preservation.
`Quiver.FreeGroupoid.lift` extends this prefunctor to `literalToMorseFunctor`.
Its generator, identity, composition, and inverse equations are formal Lean
theorems.

Only category/groupoid laws and adjacent occurrences of the same generator
with opposite formal orientation are quotiented.  In particular, a separately
registered reverse move is not identified with a formal inverse.

## 2. The actual categorical `pi0` square

The final Lean module proves, for every typed quiver `V`,

```text
ConnectedComponents(FreeGroupoid(V))
  ~= Quotient(Relation.EqvGen(Nonempty typed generator)).
```

It specializes this equivalence on both sides: literal generator components
are identified with the frozen Work-114 literal quotient, and Morse generator
components are identified with the frozen Work-113 quotient.  The definition
of `literalFunctorPi0` is then literally the composite

```text
literal quotient
  -> ConnectedComponents(source free groupoid)
  ->[literalToMorseFunctor.mapConnectedComponents]
     ConnectedComponents(target free groupoid)
  -> Morse quotient.
```

The representative square is proved, and quotient induction gives

```text
literalFunctorPi0 = literalObjectAssignmentPi0 = c.
```

Thus `pi0 = c` is a theorem about the connected-components map actually
induced by the constructed functor; it is not merely an independently defined
object formula.

The frozen uniform stabilization result consequently proves that this map is
surjective but not injective or bijective.  This is exactly failure of
essential injectivity and equivalence on object components.  It is not a
hom-set statement.

## 3. Executable certificate layer

`apoly/proof_relevant_localization.py` implements signed literal and Morse
free words, exact endpoint replay, free reduction, the fixed selected-SDR
roof, functor-law certificates, and the component information-loss witness.

The 21 stored roofs form an exact nonvacuity panel in inventory order:

- four vertical roofs retain two raw edges and reduce to identity after
  semantic projection; and
- seventeen nonvertical roofs retain reduced length two.

Universality over every typed generator is the Lean theorem, not a conclusion
drawn from this finite panel.

## 4. Review-discovered blockers and repairs

The first review candidate had two substantive defects.

1. Its Python `_valid_step` checked raw admission and the Work-112 invariant
   predicate, but omitted the full Work-112 wrapper verifier.  An altered
   `step_digest` therefore entered a Work-117 generator and roof.  The repair
   requires `step.verifies(theorem)`, recursively exact H/P comparisons, exact
   lowercase SHA-256 cache keys, and fail-closed key access for steps, SDRs,
   and Morse edges.  Warmed stale-digest, `(5.0,5)` H/P alias, malformed-kind,
   and unhashable-digest attacks now fail.

2. Its first `literalFunctorPi0` was a separately descended object formula
   and did not formally mention the functor's categorical connected-components
   map.  The repair adds the generic and specialized component equivalences,
   defines `literalFunctorPi0` through `Functor.mapConnectedComponents`, and
   proves the commuting square before deriving equality with `c`.

All three review lanes replayed these repairs.  Their exact dispositions are
recorded in `audit-7-reviews.json`; no external-human independence is claimed.

## 5. Release evidence

Artifacts and commitments:

| artifact | SHA-256 |
|---|---|
| `apoly/proof_relevant_localization.py` | `8ff62d5da413db91187e27811300e752d513969e4c9d20bf8e176cc4da42e3a0` |
| `env-lean/EnvLean/ProofRelevantLocalizationFunctor.lean` | `3d032108a2361fec1ccaed394900e733e2f393fcebb0aa44808eac7051b185ed` |
| `experiments/exp132_proof_relevant_localization.py` | `d5b3f9fb3f262c23ac220e5f6333fef163f723a44112973b74ab179ccdf8c69f` |

Certificate digests:

```text
functor laws  34bbe893a71edaf2f200be7cb406a4a6444cb6406a548a2f2ac3702e314b457a
information   6525553f352f947149a19672ed0a8df1e53337af29d15b05c6c665d2a1376c26
report        5b863ae8062ec662cacff0864289012aa29a7f0a80efe977ba2e2e9ed1e05124
```

`exp132` completes with `88 PASS, 0 FAIL`.  It includes a fresh absent-target
Lean build and exact production commitments.  A second process runs with
fresh Python bytecode, XDG, and temporary roots and reproduces the same check
count and report digest.  A separate focused Lean invocation with
`-DwarningAsError=true` also passes.  Printed axioms are limited to
`propext`, `Classical.choice`, and `Quot.sound`.

## 6. Retained boundary

Work 117 does not prove faithfulness or nonfaithfulness, fullness,
conservativity, reflection, an adjunction, equality of registered reverses
with formal inverses, automorphism-natural choices, occurrence-complete
21-slot fillers, a primitive-shell three-cell, global double/globular
coherence, convergence, or finite derivation type.

The next coherent scope is Work 118: compare two fixed choice sections by
explicit target-groupoid cells and prove the strongest honest identity,
reversal, cocycle, naturality, and literal-functor compatibility laws.
