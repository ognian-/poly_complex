# Work 110 — defect grading and strict Work-54 wallets

Status: complete and independently repair-reviewed.  This work adds a
pilot-scoped `v3.1` presentation without mutating any frozen v1, v2, or Work
109 artifact.

Artifacts:

- `apoly/defect_wallet.py` — the category certificate, typed defect edges,
  finite compound schemas, bounded source matcher, certified literal
  contexts, geometric wallets, inverse occurrences, cone-sector lifts, and
  the exact Work-54 path;
- `EnvLean/DefectWallet.lean` — general category-coboundary and wallet
  transport laws, finite-path telescoping, and exact Work-54 arithmetic;
- `experiments/exp125_defect_wallet.py` — the no-argument positive,
  adversarial, source-binding, context-regularity, source-hash, and focused
  Lean gate;
- `theory-3.md`, `theorem-ledger-3.json`, `audit-6-coverage.md`, and
  `audit-6-reviews.json` — versioned integration surfaces; and
- this Work log.

## 1. Version and exact scope

The frozen predecessor is the Work-109 presentation

```text
M_total/post-audit5/collared-zero-pachner/v3
presentation digest bdeb939ef14bd5889743ab37e9cbe432bc58e71758e6f88142f58de96172a2af
report digest       bea1da4e7579d3f3d0debb8484ac132d065085cd0cf1ed9f3a8e718f454939be.
```

Work 110 registers the fresh pilot presentation

```text
M_total/post-audit5/defect-wallet-pilot/v3.1
presentation digest 9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de.
```

Its geometric scope is exactly three Work-54 flip families and their
reverses.  It is not a generic geometric wallet compiler.

## 2. Category-level defect grading

For every already-given category `C`, object potential `Phi : C -> A`, and
additive commutative group `A`, Lean defines

```text
D(f)=Phi(source(f))-Phi(target(f))
transport_f(w)=w+D(f).
```

It proves identity grade zero, additivity under composition, negation under
isomorphism inverse, identity and composition laws for wallet transport, and
invariance of `Phi+w`.  The category certificate digest is

```text
65ba3c5cbec60da4e3c3aeae7445270ac3cc357bda0a44eaa7d73a18aaca0d59.
```

This is the canonical coboundary grading on any supplied category.  It does
not construct a Lean `Category` instance for the Python Pachner schemas.  The
six geometric cells below are separately executable and digest-bound.

## 3. Closed finite schemas and source-only matching

The families `e01`, `e13`, and `e39` have six directed
`audit4_contracts.LocalSchema` values.  Every endpoint is a closed
`FinitePatchPattern` containing semantic vertices, actual edges, faces, and
all incidences.  It has at most thirteen selected faces, derived finite
incidence bound `124`, and the common six-node interface

```text
v0, e0x10, v10, e5x10, v5, e0x5.
```

Raw two-to-two flips are typed `MoveClass.DEBT`; complete flip-plus-wallet
cells are typed `MoveClass.EXACT`.  These types cannot be replaced by an
evidence string or collapsed by presentation metadata.

The applicability matcher compares only the bounded selected source disk
with the registered source AST and checks the separately supplied unchanged
context certificate.  It runs successfully while `phi_semantic` is replaced
by a function that raises.  It accepts no requested target, evaluator guard,
global search, or unbounded-star metavariable.  The fixed schema target is
checked independently against the target AST; a different valid state with
the same augmented value fails.

## 4. Certified arbitrary context

A `LiteralWalletContext` is the reverse-collar disk glued to the selected
patch.  Certification requires:

- unique vertices and faces disjoint from every reserved selected identifier;
- the exact reverse boundary `(0,5,10)`;
- disk Euler, incidence, and connectedness data; and
- successful construction of the glued Work-80 semantic sphere, which
  enforces regular face intersections, opposite edge orientations, circular
  links, connectedness, and Euler characteristic two.

The gate replays one-face, three-face, five-face, and regular polygonal
four-face contexts.  It also freezes two reviewer counterexamples: a context
face identifier colliding with a selected face and a nonregular two-face disk
which passes Euler counting but violates the Work-80 face-intersection axiom.
Both now fail during context certification.

## 5. Literal wallet geometry

The exact Work-54 route and base potentials are

```text
route       T0 -> T1 -> T3 -> T9
indices      0     1     3     9
Phi        P   P-(1-b) P-(1-a)  P
P          1+a+b+ab.
```

Every hexagon is capped by zero vertex `10`; context face `105` is replaced
by the arbitrary unchanged disk.  Stellar cap subdivisions realize three
fixed signed atoms:

```text
vertex 20, edge 3--4, label +1    contributes +1
vertex 21, edge 2--3, label -1    contributes -b
vertex 22, edge 0--1, label -1    contributes -a.
```

The wallet and defect profiles are therefore

```text
wallets   0, 1-b, 1-a, 0
defects      1-b, b-a, a-1
sum                         0.
```

Empty selected disks have semantic counts `(7,15,9)` and `27` cone-sector
tetrahedra.  The two nonempty profiles have counts `(9,21,13)` and `39`
sector tetrahedra.  The combined semantic value is identical at all four
states for every certified context.

## 6. Carrier lifts, inverses, and terminal discharge

For every directed cell, the selected source and target sector is the exact
Work-80 cone on its checked disk.  Both sector/complement intersections equal
the cone on the complete three-edge collar; the complement is literally
unchanged; replacing only the sector reconstructs the exact target carrier.
The public inverse constructor swaps the literal source and target snapshots,
negates the defect, and double-inverts to the original directed kind.

The final `e39` cell geometrically deletes wallet vertices `22` and `20` and
restores the five unsubdivided cap faces `100,...,104`.  The target contains
no wallet vertex and no metadata-only zero-valued substitute.  Thus this
specific path has a literal terminal empty-wallet discharge.

The compound cells are registered primitives.  No claim is made that their
stellar descriptions decompose into individually `Phi`-exact elementary
moves.

## 7. Verification and independent repairs

The final normal gate completes

```text
exp125                    123 PASS, 0 FAIL
report digest             0816ca7b5cc3c4bc34f72369cb781145054ba083a694bd8bdf80412620b301dd
canonical path digest     d7860e0e85ed5934d3e86011e53bf2f925bb4cf695d39bea87a97b5744e8ed66
atom-context path digest  01db0fb80a646a3e9333eee493cc4e28fadcbd526e9a67873328a83a956e2663.
```

It recompiles the focused Lean module and attacks finite interfaces, AST
endpoints, debt/exact typing, wallet arithmetic, source matching with `Phi`
disabled, same-total wrong targets, inverse replay, context identifiers and
regularity, disk collars, sector intersections, complement identity, target
replacement, terminal nonemptiness, category-law binding, path profiles, and
global-scope inflation.

The initial independent reviews found four acceptance blockers:

1. context face identifiers were not reserved from selected faces;
2. compound schema shape was prose metadata rather than a Work-79 finite AST,
   and source matching had no independently executable no-`Phi` phase;
3. the category certificate named laws which had not yet been formalized; and
4. disk Euler checks admitted a nonregular context which failed Work-80
   gluing.

The repaired version adds reserved identifiers, full AST endpoints, a bounded
source-only matcher, typed evidence classes, six compiled category laws, and
full semantic-sphere context gluing.  The geometry, theory, and no-circularity
lanes reran their attacks and returned PASS for the exact pilot scope.

Stable source commitments are

```text
production  16350e8f20e84f4db69a35da21906b7d54680bbaed121d7013555eb35ad70952
Lean        3780514cc5f2f5cb6f0894f6d4472b754104d65841ae3840a2db58251978524d
exp125      9733d54b8bf19a263f6d30afd6f5ad126f4deb5e82a273432395f6d817046803.
```

A separate replay from fresh external Python, XDG, and temporary cache roots,
with `PYTHONHASHSEED=0` and bytecode writes disabled, also completed
**123 PASS, 0 FAIL** and is recorded in the review ledger.

## 8. Exact retained boundary and next scope

Work 110 does not prove a uniform wallet compiler, collection-zero wallet
normalization, Work-86 occurrence lifts, arbitrary all-zero sphere
normalization, literal geometric-kernel completeness, Morse-localized
classification, component-map injectivity, coherence, or finite derivation
type.

Proceed to Work 111.  Lift factor swap, occurrence swap, opposite-pair
cancellation, and birth through the finite wallet/collar interface, then
prove a literal collection-zero-to-empty wallet reduction without invoking
the desired global kernel theorem.
