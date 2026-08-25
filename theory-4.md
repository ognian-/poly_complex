# Arithmetic Polyhedral Complexes — Proof-Relevant Categorical Promotion

## Post–Work-116 successor theory

## Abstract

This document is a versioned successor to `theory-3.md`.  It leaves the
completed Audit-6 theorem and all of its frozen evidence unchanged.  Audit 6
classified the object components of the generated certified-SDR relation by
`im(Phi)` and measured the residual literal moduli forgotten by that
classification.  It deliberately stopped before constructing categories,
arrow maps, or coherent comparisons of tree--cotree choices.

Work 117 performs the first proof-relevant promotion.  The exact selected
literal `v3.1` generators form a typed quiver, and Work 113's certified SDR
contractions form a second typed quiver.  Their free groupoids impose only
identity, associativity, and formal inverse cancellation.  A separately
registered reverse literal move remains a different generator from the
formal inverse of its mate.

After fixing one certified tree--cotree choice for every semantic sphere, a
literal generator `g : B -> B'` maps to the explicit roof

```text
original(U(B))
  -- contract using q(U(B)) --> normal(Phi(B))
  -- exact coefficient transport --> normal(Phi(B'))
  -- formal inverse of q(U(B')) --> original(U(B')).
```

Work 112 proves preservation of semantic `Phi`; Work 113 proves that equality
of semantic `Phi` is equivalent to equality of the exact Work-86 coefficient
tables.  Thus the middle transport is equality of realized critical-normal
objects, not equality accepted from a scalar evaluator.  The universal
property of the free groupoid extends the generator assignment uniquely to a
functor and supplies its identity, composition, and inverse laws.

The actual map on categorical `ConnectedComponents` induced by this functor
is transported through proved source and target equivalences with the
existing `Relation.EqvGen` component quotients.  That transported map is
proved—not defined—to equal the frozen Work-114 comparison

```text
c : pi0(literal v3.1) -> pi0(generated certified SDR).
```

It is surjective.  The uniform stabilization theorem supplies two distinct
literal components with the same image, and in fact a copy of `Nat` in every
realized comparison fibre.  Consequently the functor is not essentially
injective on object components and does not induce a component equivalence.
This exact obstruction does not by itself prove nonfaithfulness,
nonconservativity, failure of fullness, or failure of reflection on hom-sets;
none of those claims is made.

Work 118 is the next and final scope of this promotion.  It will hold the
choice type and target free groupoid fixed while varying the selected
tree--cotree element.  The expected comparison component is the explicit
choice word `contract(q); expand(r)`.  The task is to decide, in the actual
free groupoid rather than after `pi0`, whether these components assemble into
natural isomorphisms satisfying identity, reversal, cocycle, and literal
compatibility laws.  Any law not supported by free cancellation must be
replaced by its exact obstruction rather than silently truncated.

## 1. Immutable predecessor boundary

The predecessor is commit `3e90747` (`Work 116`) on the selected presentation

```text
M_total/post-audit5/defect-wallet-pilot/v3.1
9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de.
```

The following are immutable inputs:

- `theory-3.md`, `theorem-ledger-3.json`, `audit-6.md`, and
  `audit-6-coverage.md`;
- Works 109--116 and experiments 124--131; and
- the exact Work-112, Work-113, and Work-114 production and formal sources
  pinned by Work 117.

New results belong to `theory-4.md`, `theorem-ledger-4.json`, and Audit 7.

## 2. Exact path presentations

The literal arrow interface refines the frozen propositional relation with a
Type-valued generator family.  It carries both directions of adequacy:

```text
typed generator -> registered Work-114 step,
registered Work-114 step -> Nonempty typed generator.
```

Therefore its generator relation and the frozen relation have exactly the
same `Relation.EqvGen` object connectivity.  The free groupoid retains the
generator payloads and adds formal inverses.  It does not add a relation
identifying a registered reverse payload with a formal inverse.

The target quiver has Work-113 objects

```text
original(sphere), normal(realized coefficient)
```

and one contraction generator for every exact choice term.  Its free
groupoid retains different choices as different letters.  An inverse edge is
formal; normal forms cancel only adjacent occurrences of the same certified
contraction with opposite traversal.

The executable 21-slot panel is a nonvacuity audit, not the universal proof.
It contains four vertical roofs whose semantic source and target are
literally the same sphere, so their two raw terms cancel.  The remaining
seventeen roofs retain two-letter reduced words.  All twenty-one continue to
store the unreduced, typed contraction/expansion roof.

## 3. Fixed-choice functor

For a selected choice function `q`, the graph-level assignment is

```text
F_q(B) = original(U(B)),
F_q(g) = rho_q(B) ; transport_g ; rho_q(B')^(-1).
```

Here `transport_g` comes from equality of subtype-valued realized Work-86
coefficients.  Mathlib's `Quiver.FreeGroupoid.lift` supplies the unique
functor extending this prefunctor.  Work 117 proves explicitly that the map
on included generators is the displayed roof and names the identity,
composition, and inverse equations.

The Python certificate layer uses the same presentation as reduced signed
words.  It stores raw and reduced paths separately, checks exact typed
endpoints, and rejects any proposed reduction other than adjacent
generator/inverse cancellation.  It is a replay layer for the selected exact
certificates; universality is the Lean theorem.

## 4. Exact component shadow

For every typed quiver, Work 117 first proves

```text
ConnectedComponents(FreeGroupoid(V))
  ~= Quotient(Relation.EqvGen(Nonempty typed generator)).
```

The literal specialization uses both directions of adequacy between typed
generators and the frozen Work-114 step relation.  The Morse specialization
uses the definitional identification of quiver edges with `MorseStep`.

Transporting the actual `Functor.mapConnectedComponents` map through these
equivalences gives

```text
pi0(F_q) : LiteralPresentationComponent -> MorseComponent.
```

On every literal representative it is the Work-113 component class of the
projected original semantic sphere.  Work 117 separately defines the direct
object-assignment quotient map, proves the categorical square with that map,
and then uses quotient induction and the frozen Work-114 representative
theorem to give

```text
pi0(F_q) = object-assignment pi0 = c.
```

Thus the theorem refers to the functor-induced categorical map, not merely a
parallel quotient formula.  It retains the exact dependence on
`LiteralSemanticPresentation`.  No Python object is claimed definitionally
equal to a Lean inhabitant.

## 5. Information loss and its precise force

Let `S(p,n)` be the Work-114 stabilized literal representative in a realized
`Phi` fibre.  Work 112 separates `S(p,0)` and `S(p,1)` by the preserved
long-active spectrum, while Work 114 sends both to the same generated Morse
component.  Hence

```text
not Injective(pi0(F_q)),
not Bijective(pi0(F_q)).
```

This is the exact component-level failure of essential injectivity and
equivalence.  The functor may collapse paths as well—for example all four
vertical representatives map to identity roofs after semantic projection—
but Work 117 does not promote that finite observation into a universal
hom-set theorem.

## 6. Retained boundary

Work 117 does not prove or construct:

- faithfulness, nonfaithfulness, fullness, nonfullness, conservativity,
  nonconservativity, a reflection, or an adjunction;
- equality of a separately registered reverse move with a formal inverse;
- a regular vertex-product realization of a critical normal;
- canonical or automorphism-natural tree--cotree choices;
- occurrence-complete fillers for all 21 literal slots;
- a three-cell for the primitive Work-115 shell;
- global double or globular coherence, convergence, or finite derivation
  type; or
- a global theory in the sense of a complete presentation of all homotopy
  levels.

The gain is nevertheless significant: the global object-component theorem
now has an honest proof-relevant arrow-level realization, and its information
loss is attached to that functor exactly.  Work 118 tests whether choice
dependence can be coherently controlled inside this category.
