# Arithmetic Polyhedral Complexes — Choice-Free Relation-Bearing Localization

## Post–Work-118 successor theory

## Abstract

This document is a versioned successor to `theory-4.md`.  It preserves the
completed Audit-7 free-groupoid functors and their proof-relevant
change-of-choice cocycle.  Audit 7 showed that, after selecting a tree--cotree
certificate `q` for every semantic sphere, the literal path groupoid maps to
the generated Morse path groupoid by the roof

```text
F_q(g) = contract(q(source)); transport; expand(q(target)).
```

Work 118 proved that different selections produce naturally isomorphic
functors.  That result still presented the family through selected
representatives.  Work 119 removes this last presentational dependency.

There is a canonical normal-coordinate functor

```text
N : LiteralPathGroupoid -> MorsePathGroupoid
```

which maps a literal object directly to the normal object indexed by its
exact realized Work-86 coefficient and maps a generator by equality
transport.  It does not choose a tree, a cotree, or an SDR term.  More
structurally, it factors as

```text
LiteralPathGroupoid
  -- K --> Discrete(ImageCoefficient)
  -- J --> MorsePathGroupoid.
```

For every selected section `q`, its chosen contraction is the component of a
canonical natural isomorphism

```text
theta_q : F_q ~= N.
```

The Work-118 comparison is exactly

```text
eta(q,r) = theta_q ; theta_r^(-1)
```

as an equality of bundled natural isomorphisms.  Therefore the entire
codiscrete diagram of selected functors is naturally isomorphic, without a
base-section choice, to the constant diagram at `N`.

The discrete coefficient spine has a further consequence: `N` maps every
two parallel literal paths to the same Morse arrow.  Conjugation by
`theta_q` proves the same statement for every `F_q`.  This does not equate
the source paths and does not make the whole Morse target thin.  It says that
the localization image is endpoint-only on each literal hom-set.  Hence any
future honestly declared relation between parallel literal paths satisfies
the required map-equality premise for every selected localization,
independently of choice.  Work 120 must still construct the typed relations,
their quotient, and the factorization through that quotient.

The actual categorical connected-component map induced by `N`, transported
through the proved Work-117 component equivalences, is again the frozen
comparison

```text
c : pi0(literal v3.1) -> pi0(generated certified SDR).
```

It remains surjective and, given a realized polynomial, is not injective
under the uniform residual stabilization.  Choice removal therefore does not
repair the residual literal moduli forgotten by the Morse coordinate.

## 1. Immutable predecessor boundary

The predecessor is commit `a1b223d` (`Work 118`).  The following remain
immutable inputs:

- `theory-4.md`, `theorem-ledger-4.json`, `audit-7.md`, and
  `audit-7-coverage.md`;
- Works 109--118 and experiments 124--133; and
- the exact selected presentation
  `M_total/post-audit5/defect-wallet-pilot/v3.1` with digest
  `9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de`.

Audit-8 results belong to this file, `theorem-ledger-5.json`, `audit-8.md`,
and `audit-8-coverage.md`.

## 2. The canonical coefficient spine

Fix one `LiteralArrowPresentation`, one family

```text
Choice : SemanticSphere -> Type,
choiceExists : forall sphere, Nonempty(Choice sphere),
```

and thus the one generated Morse target containing every contraction term in
that family.  No section of `Choice` is fixed.

For a literal object `B`, define

```text
K(B) = realizedCoefficient(U(B)).
```

For a typed literal generator `g : B -> B'`, Work 112's semantic preservation
and Work 113's exact coefficient-table characterization give equality of
these subtype-valued realized coefficients.  The prefunctor maps `g` to the
corresponding arrow in `Discrete(ImageCoefficient)`.  The free-groupoid
universal property extends this assignment to `K`.

The functor `J` sends a realized coefficient to the corresponding generated
Morse normal object and maps its equality arrows by `eqToHom`.  Work 119
constructs `N` directly as the free-groupoid lift of the normal-object
assignment and separately proves

```text
N = K ; J.
```

Thus canonicality is not obtained by hiding a default selection.  Neither
`K`, `J`, nor `N` mentions a selected choice term.

## 3. Selected contractions trivialize the family

For a section `q`, the object component

```text
theta_q(B) : original(U(B)) -> normal(realizedCoefficient(U(B)))
```

is the exact contraction generator carrying `q(U(B))`.  Its inverse is the
formal groupoid inverse of that same contraction.  On a literal generator,
the selected roof followed by the target contraction reduces to the source
contraction followed by the normal equality transport.  Free-groupoid lift
uniqueness extends this square to every path and yields

```text
theta_q : F_q ~= N.
```

The component of

```text
theta_q ; theta_r^(-1)
```

is `contract(q);expand(r)`, exactly the Work-118 word.  Extensionality proves
the bundled equality with `eta(q,r)`; this is stronger than equality only
after applying `pi0`.

Let

```text
Sec = forall sphere, Choice sphere.
```

Work 119 uses `Codiscrete Sec` only as the indexing category of selections.
Its unique arrow `q -> r` maps to `eta(q,r).hom`; Work 118's identity and
cocycle equalities prove the functor laws.  The objectwise `theta_q` then
forms

```text
D : Codiscrete Sec -> (LiteralPathGroupoid -> MorsePathGroupoid),
D ~= const(N).
```

The coefficient spine is deliberately `Discrete`, while the selection index
is deliberately `Codiscrete`.  Interchanging them would either invent
coefficient arrows or erase the nontrivial change-of-choice comparisons.

## 4. Endpoint-only image on hom-sets

For parallel source paths `p,p' : B -> B'`, the two arrows `K(p)` and
`K(p')` lie in one hom-set of a discrete category, hence are equal.  Applying
`J` gives

```text
N(p) = N(p').
```

Naturality of `theta_q` and cancellation of its target isomorphism then give

```text
F_q(p) = F_q(p')
```

for every selected section.  The theorem quantifies over arbitrary parallel
paths in the literal free groupoid; its proof does not enumerate a finite
panel.

This theorem has a sharp interpretation.  The Morse comparison cannot
detect literal loop or parallel-path information.  Future square, pentagon,
and higher relations therefore meet the map-equality premise once their
boundaries have been honestly constructed and typed; Work 120 must still
build the quotient and prove its universal factorization.  Conversely, the
theorem supplies no source two-cell, no equality of literal paths, and no
coherence among possible derivations.  A formal nonfaithfulness result would
additionally require a formally bridged pair of distinct source arrows;
finite reduced-word witnesses alone are not promoted to that claim.

## 5. Exact connected-component shadow

Work 119 defines `normalCoordinateFunctorPi0` from the actual
`N.mapConnectedComponents` map and transports it through Work 117's source
and target categorical-component equivalences.  On a representative it is
the component class of the corresponding normal object.  The certified
contraction connects that normal object to the original object used by the
Work-117 object assignment.  Quotient induction therefore proves

```text
pi0(N) = object-assignment pi0 = c.
```

The existing surjectivity and, for a supplied realized polynomial, the
uniform-stabilization obstruction transfer exactly:

```text
Surjective(pi0(N)),
not Injective(pi0(N)).
```

No injectivity, bijectivity, or recovery of the residual literal fibre is
created by passing to canonical normal coordinates.

## 6. Executable and formal seam

Lean proves the universal statements for arbitrary sections and arbitrary
parallel paths.  The executable Work-119 layer replays exact selected
certificates on finite panels only.  It records the zero-length normal
transport, selected-contraction factorization, recovery of the Work-118
change word, and genuinely distinct reduced registered-reverse/formal-inverse
source words whose Morse images coincide.  Those rows establish nonvacuity
and mutation resistance; they are not the universal proof and are not a
formal source-path inequality theorem.

The formal source contains no `sorry`, `admit`, custom axiom, or `unsafe`
declaration.  Its major theorem dependencies are the same standard
`propext`, `Classical.choice`, and `Quot.sound` dependencies already present
in the predecessor categorical quotient development.

## 7. Retained boundary and next stages

Work 119 does not construct a two-presentation or quotient any source paths.
It does not identify registered reverse generators with formal inverses,
attach Peiffer squares or overlap pentagons, or fill the Work-115 primitive
shell.  It does not prove uniqueness of `theta`, uniqueness of all natural
isomorphisms, target-hom contractibility, an automorphism-natural selector,
or comparison across different choice types, nonemptiness witnesses,
presentations, or target groupoids.

The next Audit-8 stages add only explicitly typed relations: generic quotient
descent in Work 120, universal inverse bigons in Work 121,
occurrence-complete all-zero collared Z22 square/pentagon schemas in Work 122,
and the one bounded primitive three-cell in Work 123.  Vertical, wallet,
structural, Z13, and Z31 occurrence completeness, global double or globular
coherence, convergence, and finite derivation type remain beyond Audit 8.
