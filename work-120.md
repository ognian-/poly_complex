# Work 120 — typed two-presentations and quotient descent

Status: complete.  The ordinary and externally cold-cache release gates each
finish `119 PASS, 0 FAIL`; the semantic, formal, and release-reliability
review lanes pass after the repairs recorded below.

Work 120 supplies the relation-bearing categorical foundation promised by
Audit 8.  It does not attach a geometric relation merely because two paths
have the same endpoints.  Instead it keeps primitive cells Type-valued with
separately stored parallel boundaries and applies the actual
`CategoryTheory.Quotient` construction only to the relation inhabited by
those cells.

The Work-120 artifacts are:

- `env-lean/EnvLean/TypedTwoQuotient.lean` — the generic quotient groupoid,
  generated-relation theorem, descent and natural-isomorphism APIs, and the
  Work-115 compiler;
- `apoly/typed_two_quotient.py` — finite typed-cell, generated-closure,
  descent, natural-isomorphism, and Work-115 seam certificates;
- `experiments/exp135_typed_two_quotient.py` — the focused release, mutation,
  source-pin, and isolated Lean-lineage gate;
- `theory-5.md`, `theorem-ledger-5.json`, `audit-8.md`,
  `audit-8-coverage.md`, and `audit-8-reviews.json` — the updated theorem and
  campaign surfaces; and
- this work log.

## 1. Exact typed presentation

For a groupoid `C`, Work 120 defines

```text
TypedTwoPresentation C:
  Cell          : C -> C -> Type
  leftBoundary  : Cell X Y -> (X -> Y)
  rightBoundary : Cell X Y -> (X -> Y).
```

Thus parallel typing is built into each declared cell, while its two arrows
remain separately stored data.  The raw relation submitted to the quotient
is exactly

```text
r(f,g) := exists cell,
  leftBoundary(cell) = f and rightBoundary(cell) = g.
```

It is not `True` on a hom-set and is not endpoint equality.  The empty typed
presentation formally has no raw relation between any two arrows, including
an arrow and itself.  Ordinary reflexive equality in the resulting category
comes from the categorical quotient closure, not from an invented primitive
cell.

## 2. Actual quotient groupoid

The relation-bearing source is the real mathlib category

```text
TwoQuotient(P) := CategoryTheory.Quotient(P.homRel).
```

Because `C` is a groupoid, the quotient inherits an actual `Groupoid`
instance.  The canonical functor

```text
Q_P : C -> TwoQuotient(P)
```

maps the two stored boundaries of every supplied cell to equal arrows.  The
stronger exact characterization is

```text
Q_P(f) = Q_P(g)
  iff EqvGen(CompClosure(P.homRel))(f,g).
```

This theorem identifies precisely where symmetry, transitivity, and left and
right whiskering enter.  It does not replace the primitive relation by a
congruence or by all parallel pairs.

## 3. Descent, uniqueness, and natural isomorphisms

A functor `F : C -> D` respects `P` when it maps the separately stored
boundaries of every supplied cell to equal arrows.  Work 120 constructs

```text
descend(P,F) : TwoQuotient(P) -> D
```

and proves on the nose

```text
Q_P ; descend(P,F) = F.
```

The factorization is unique.  More generally, two quotient functors are
equal when their precompositions with `Q_P` are equal, and two natural
transformations are equal when their whiskerings by `Q_P` are equal.
Natural isomorphisms after precomposition lift to quotient functors, with
both hom and inverse components preserved on original objects.  A natural
isomorphism between two cell-respecting source functors therefore descends
between their factorizations.

An endpoint-only functor respects every honestly supplied typed
presentation, because each cell already supplies parallel boundaries.  This
is the generic seam that Work 121 will use with Work 119's arbitrary
parallel-image theorem.  It does not supply the cells themselves.

## 4. Work-115 compiler

Work 115's `FilledPath` syntax is not silently given a category instance.
Units and association remain explicit syntax there.  Work 120 instead wraps
the vertices of one `FiniteReversibleGraph`, installs its dependent directed
edge family as a local quiver, and takes the free groupoid on all directed
edges.

The compiler is recursive:

```text
nil            |-> identity
single(edge)   |-> the positive free-groupoid generator edge
append(p,q)    |-> compile(p) ; compile(q).
```

In particular, `single(reverse(edge))` remains its own positive generator.
It is not definitionally replaced by the formal groupoid inverse of
`single(edge)`.

The derived Work-115 two-presentation has exactly three constructor families:

```text
inverseBigon(edge)
inverseBigonReverse(edge)
face(declaredFace).
```

The first two store the two directed registered-reverse loops against the
appropriate identity; the last stores the compiled left and right boundary
of one supplied `FiniteFacePresentation.Face`.  Reflexivity, symmetry,
vertical composition, horizontal congruence, units, and associativity do not
create extra primitive cells.

Induction over every constructor of `PathDerivation` proves equality of the
two compiled quotient arrows.  The old Work-115 relation
`Nonempty(PathDerivation)` is therefore sound, and its hom-wise
`FilledPathClass` quotient maps canonically to the corresponding hom-set of
the honest quotient category.

This last map is not claimed injective, surjective, or an equivalence.  In
particular, Work-115 bounded thinness is not transferred to the new quotient
without additional completeness or surjectivity input.

## 5. Executable certificate

The executable report uses a finite typed fixture to replay separately
stored cell boundaries, raw-cell lookup, generated closure under context,
all ten Work-115 derivation constructors, a cell-respecting descended map,
factorization and uniqueness data, and natural-isomorphism components.  It
also retains the exact Work-115 14-object, 42-directed-arrow,
21-registered-reverse-pair, three-square, and six-pentagon inventory as a
predecessor seam.

That seam remains finite predecessor evidence.  It does not construct the
Python atlas as a Lean `FiniteFacePresentation`, does not attach any new
v3.1 relation, and does not promote Work 115's nine bounded cells to
occurrence-complete schemas.

## 6. Formal surface

`EnvLean/TypedTwoQuotient.lean` names the theorem chain

```text
TypedTwoPresentation / TypedTwoPresentation.homRel
DeclaredTwoCell
TwoQuotient / twoQuotientGroupoid / twoQuotientFunctor
declaredCell_sound / quotient_map_eq_iff_generated
emptyTypedTwoPresentation_noCell
RespectsCells / RespectsCells.of_map_parallel
descend / descend_spec / descend_map / descend_unique
quotientFunctor_ext / quotientNatTrans_ext
quotientNatIsoLift / descendNatIso
FilledVertex / FilledPathGroupoid / compileFilledPath
Work115PrimitiveCell / work115TwoPresentation
Work115PathQuotient / work115PathQuotientFunctor
compileFilledPathToQuotient / compilePathDerivation_sound
pathEquivalent_sound / filledPathClassToQuotientHom
```

The module compiles with warnings as errors.  There is no `sorry`, `admit`,
custom axiom, `unsafe`, `opaque`, or `partial` declaration.  The printed
major dependencies are only the standard `propext`, `Classical.choice`, and
`Quot.sound` dependencies; the empty-presentation honesty theorem uses no
axioms.

## 7. Release commitments

The frozen source commitments are

```text
apoly/typed_two_quotient.py
  c0abbc8a5a2fcd0a21f739c86c2785cd0fc329dac1c129e4a8c94381bc704134
env-lean/EnvLean/TypedTwoQuotient.lean
  17c73c6f79875c0c2f807b11a38617f902b4c8beb634536869b42f440f5d5b60
experiments/exp135_typed_two_quotient.py
  f1caa6195d9b447a0042d0008de543e65986f6477eaaf8538e3e0de6096d149a
```

The canonical certificate commitments are

```text
generated closure
  f3f0313cc2b0c2b4ff433b36fbe215863e5a3a125999131d05fdb5cddffbf6c7
first derivation
  4be4357375cb57fb5e0b05019eb4d6c2c3f75e86f9d0f25c904e2e868b4f3c6c
descent
  b87f063eef9f0be84b54b0bccb779e9899da7d7fcb79ca28f22e8f9e4022c447
natural isomorphism
  e3e0c4d0da56acbd084ea6c47d97a3e96049d86574e38a907152f3c35906697b
Work-115 seam
  8cfb6639bf1aa9fde4236058c8e946a0c0eef9c1e37839617dc1da4c056a048a
report
  bae97ac159a33f23a51d716bd11454d86dafd4c4039765fd5899ca67de4cc5b0
```

The ordinary gate and a second run with fresh external Python-bytecode, XDG,
and temporary roots each complete `119 PASS, 0 FAIL`.  Each run rebuilds
Works 115, 117, 118, 119, and 120 into initially absent Lean targets with
warnings as errors and finds no `sorryAx`.

Three independent read-only lanes reconstruct the result.  The semantic lane
checks that cells, rather than endpoints, generate the relation and that the
compiler and prose retain the positive registered-reverse and one-way-map
boundaries.  The formal lane independently rebuilds the five-module lineage,
checks all ten induction cases and the quotient APIs, and confirms that only
`propext`, `Classical.choice`, and `Quot.sound` occur among the printed major
dependencies.  The reliability lane checks exact runtime types, generated
contexts, canonical digest coverage, live fail-closed source pins, cache
boundaries, and the effectiveness of the adversarial mutations.

The review cycle found and repaired four pre-release blockers:

1. The first executable draft used a nonexistent horizontal closure tag and
   conflated its two contextual generators.  The final certificate stores
   exact right and left contexts separately and constructs horizontal
   congruence as their vertical composite.
2. The first theory wording described `EqvGen` symmetry as path reversal and
   suggested an unproved inequality between a registered reverse and the
   formal inverse.  The final theory states only symmetry and records the two
   distinct compiled terms without asserting inequality.
3. The first gate draft missed one closing parenthesis in the descent panel.
   This was caught by `py_compile` before execution; the repaired frozen gate
   is the one run twice above.
4. The first executable report replayed its five direct pins but did not
   revalidate the complete predecessor chain on a warm cache.  The final
   report and its public Work-115 seam both fail closed unless the direct
   pins, the Work-114 Lean endpoint, and the Work-115, Work-119, Work-118,
   and Work-117 transitive pin chains all replay live.  Gate attacks cover
   warm and cold drift in every chain and injected direct and transitive I/O
   failures.

The machine-readable dispositions and the same exact commitments are in
`audit-8-reviews.json`.

## 8. Exact boundary

Work 120 is generic quotient plumbing.  It introduces no global v3.1
registered-reverse operation and does not yet identify every registered
reverse with a formal inverse; that is Work 121.  It introduces no new
geometric square or pentagon and proves no occurrence classifier; that is
Work 122.  It attaches no three-cell to the Work-115 primitive shell; that is
Work 123.

Quotient equality is proof-irrelevant equality of arrows, not a surviving
`PathDerivation` term and not uniqueness or contractibility of derivations.
There is no quotient thinness, source-path equality theorem, target-hom
subsingletonness, compiler completeness, termination, confluence,
convergence, finite derivation type, or global double/globular coherence.
