# Work 119 — canonical choice-free localization

Status: complete.  Experiment 134 passes all 106 checks in both ordinary and
fresh external-cache runs, and all three independent review lanes pass after
repair.

Work 119 begins Audit 8 by replacing the selected family of Work-117
functors with one canonical normal-coordinate object.  It proves more than
selection independence on connected components: every selected functor is
naturally isomorphic to the canonical functor, and every one of them maps all
parallel literal paths to the same target arrow.

The Work-119 artifacts are:

- `apoly/choice_free_localization.py` — exact finite normal-coordinate,
  selected-contraction, choice-diagram, and parallel-image certificates;
- `env-lean/EnvLean/ChoiceFreeLocalization.lean` — the universal canonical
  functor, factorization, natural trivialization, parallel-image, and
  categorical-component theorems;
- `experiments/exp134_choice_free_localization.py` — the focused release,
  mutation, source-pin, and isolated three-module Lean gate;
- `theory-5.md`, `theorem-ledger-5.json`, `audit-8.md`, and
  `audit-8-coverage.md` — the successor theorem and campaign surfaces; and
- this work log and the Work-119 row in `audit-8-reviews.json`.

## 1. Exact theorem

Fix one literal arrow presentation, one choice family

```text
Choice : SemanticSphere -> Type
```

and one witness that every fibre is nonempty.  This fixes the generated
Morse free groupoid containing every choice-carrying contraction, but it does
not fix a global section.

Work 119 constructs directly by the free-groupoid universal property

```text
N : LiteralPathGroupoid -> MorsePathGroupoid,
N(B) = normal(realizedCoefficient(U(B))),
N(g) = eqToHom(generator_normalObject_eq(g)).
```

It separately constructs

```text
K : LiteralPathGroupoid -> Discrete(ImageCoefficient),
J : Discrete(ImageCoefficient) -> MorsePathGroupoid
```

and proves the bundled functor equality

```text
N = K ; J.
```

The coefficient category is `Discrete`, so unequal coefficients receive no
invented arrow.  No selected SDR occurs in `K`, `J`, or `N`.

For every section `q`, the selected contraction is an object isomorphism

```text
theta_q(B) : F_q(B) ~= N(B).
```

The selected roof followed by the target contraction cancels to the source
contraction followed by normal transport.  Lift uniqueness proves naturality
for every source path and gives

```text
theta_q : F_q ~= N.
```

Work 119 then proves as an equality of bundled natural isomorphisms

```text
eta(q,r) = theta_q ; theta_r^(-1).
```

Thus the Work-118 family is not merely pairwise isomorphic.  It forms an
actual diagram

```text
D : Codiscrete (forall sphere, Choice sphere)
      -> (LiteralPathGroupoid -> MorsePathGroupoid)
```

whose unique `q -> r` arrow is `eta(q,r).hom`, and there is an actual natural
isomorphism

```text
D ~= const(N)
```

with component `theta_q`.  The definition makes no base-section choice.

## 2. Universal parallel-path image theorem

If `p,p' : B -> B'` are arbitrary parallel paths, their images under `K` lie
in one hom-set of a discrete category and hence are equal.  The proved
factorization yields

```text
N(p) = N(p').
```

Naturality of `theta_q` and cancellation of its target component give

```text
F_q(p) = F_q(p')
```

for every selected section.  These are universal Lean theorems, not finite
panel extrapolations.

This is an equality of target images only.  It does not equate `p` and `p'`,
construct a source two-cell, or make the entire Morse target thin.  Although
the executable panel contains distinct reduced source words with equal
images, Work 119 does not claim formal nonfaithfulness without a Lean bridge
proving a particular source pair distinct.

## 3. Actual categorical component map

`normalCoordinateFunctorPi0` is defined by transporting the actual

```text
N.mapConnectedComponents
```

map through Work 117's proved source and target component equivalences.  It
is not a separately descended object formula carrying a categorical name.
On representatives it lands at the normal object.  The generated
contraction connects that normal object to the original object used by the
Work-117 assignment, so quotient induction proves

```text
pi0(N) = c.
```

Consequently Work 119 also proves exact surjectivity and, given a realized
polynomial, uniform-stabilization noninjectivity and failure of bijectivity
for `pi0(N)`.  The residual literal moduli remain visible as the same
obstruction as in Works 114--118.

## 4. Executable certificate

The production report contains four exact panels.

1. Twenty-one normal-coordinate generator rows, in frozen inventory order.
   Each records the exact common critical normal and the zero-edge normal
   transport.  It verifies that the A, B, and C selections yield that same
   normal object.
2. Sixty-three selected-contraction rows (`3 x 21`).  For each section and
   generator, both

   ```text
   F_q(g); theta_q(target)
   theta_q(source); N(g)
   ```

   freely reduce to the exact one-edge source contraction.
3. The complete finite A/B/C diagram on the canonical zero tetrahedron: nine
   `eta` factorizations, three identities, twenty-seven compositions, and
   nine trivialization-naturality squares.
4. Seven exact registered-reverse/formal-inverse path pairs: two retained-v2
   pairs, Z22, Z13/Z31, and three wallet pairs.  The two paths in each row
   have exact common endpoints and distinct reduced source words, while all
   three sectioned Morse images agree.

The reverse-pair classifier requires both exact reversed endpoints and the
family's registered inverse metadata.  Endpoint reversal alone is rejected.
The finite rows establish nonvacuity and mutation resistance only; Lean owns
the arbitrary-section and arbitrary-path quantifiers.

## 5. Formal surface

`EnvLean/ChoiceFreeLocalization.lean` names the complete theorem chain:

```text
literalCoefficientPrefunctor / literalCoefficientFunctor
normalObjectEmbedding
normalCoordinatePrefunctor / normalCoordinateFunctor
normalCoordinateFunctor_eq_factorization
normalCoordinateFunctor_map_parallel
selectedContractionObjectIso
selectedNormalConjugateFunctor / selectedContraction_naturality
normalCoordinateNatIso
literalToMorseFunctor_map_parallel
choiceChangeNatIso_eq_normalCoordinate
choiceLocalizationDiagram
normalCoordinateConstantDiagram
choiceLocalizationTrivialization
normalCoordinateFunctorPi0 / normalCoordinateFunctorPi0_eq_c
normalCoordinateFunctorPi0_surjective
normalCoordinateFunctorPi0_not_injective
normalCoordinateFunctorPi0_not_bijective
```

The module compiles with warnings as errors.  There is no `sorry`, `admit`,
custom axiom, or `unsafe` declaration.  Printed dependencies of the major
endpoints are exactly `propext`, `Classical.choice`, and `Quot.sound`.

## 6. Release commitments

The production commitments are

```text
apoly/choice_free_localization.py
  916620f8fb35f1532b13999128f6acb9fc84287874645d00a84185bb9a5887dc

env-lean/EnvLean/ChoiceFreeLocalization.lean
  5f366e348fa5214fd0ad47f284707be5a4b499880261145d85425695ef008a0e

experiments/exp134_choice_free_localization.py
  2aadafafb94efb8f4cf7d7b7302d4c5c2817da8fc01108709b6d64e514fa15b7
```

The canonical report digest is

```text
2b3424d0808306533f5a48b776c4a4d67d2e68dcbe5b111950a776c041ac291c
```

Its first-row panel commitments are

```text
normal
  d91ff5ce8e1009fb979ae9faf4c1ea45c8eebb646229044ac64a32febf8d978d
theta
  09c0ed19188786f3114990bf514d84ce21c1ad1b1c3d69aaaa587bd47528aa17
diagram
  bf1ac04e5452b6047f55ce73ace4598d9a55ae9dbc5dd6f4087595be88911809
parallel
  809cc83bd85879da7d3d763f637f4c48f259f425079493ea3ad5cd5bcfe9c517
```

The authoritative ordinary run and a second run with fresh external Python
bytecode, XDG, and temporary roots both completed

```text
Experiment 134 complete: 106 PASS, 0 FAIL
```

Each run rebuilt Works 117, 118, and 119 into initially absent isolated Lean
targets with warnings as errors.  The semantic lane passed after clarifying
that noninjectivity requires a supplied realized polynomial and that Work 120,
not Work 119, constructs quotient descent.  The formal lane independently
compiled the complete theorem surface and confirmed only `propext`,
`Classical.choice`, and `Quot.sound` dependencies.  The release-reliability
lane passed after three executable repairs: two initially ineffective
substitution regressions were made genuinely unequal; source-pin `OSError`
now fails closed; and exact report and row classes are checked before cache
acceptance, with a re-signed non-certificate-row regression.  The structured
record is `audit-8-reviews.json`.

## 7. Exact boundary

Work 119 compares selections only within one fixed `Choice` family,
nonemptiness witness, literal presentation, and generated target.  It does
not prove equality of selected functors, uniqueness of `theta`, uniqueness or
contractibility of all natural isomorphisms, target-hom subsingletonness, or
an automorphism-natural selector.

It attaches no relation cells.  In particular, a registered reverse is not
yet equal to a formal inverse in the source, and no square, pentagon, or
three-cell is admitted.  Occurrence-complete inverse bigons, the Z22
critical-pair classifier, the Work-115 primitive shell, global
double/globular coherence, convergence, and finite derivation type remain
later stages.
