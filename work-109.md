# Work 109 — full-collar zero-Pachner v3

Status: complete and independently repair-reviewed.  This work opens the
Audit-6 successor presentation without mutating any v1/v2 artifact.

Artifacts:

- `apoly/global_completion_contracts.py` and `audit-6.md` — the frozen
  Work-108 frontier and Work-109--116 campaign contract;
- `apoly/collared_zero_pachner.py` — full-edge relative schemas, exact ground
  occurrences and inverses, canonical-cone sector lifts, the registered
  tetrahedral structural family, and the all-`n` bipyramid compiler;
- `EnvLean/CollaredZeroPachner.lean` — sphere-count recurrence, symbolic exact
  budgets and lower bounds, and a deliberately conditional relative adapter;
- `experiments/exp124_collared_zero_pachner.py` — the no-argument 95-check
  positive, adversarial, source-binding, and focused-Lean gate;
- `theory-3.md`, `theorem-ledger-3.json`, and `audit-6-coverage.md` — the
  versioned successor theory surfaces; and
- this Work log.

## 1. Frozen boundary and fresh presentation

The exact predecessor remains commit `ec17ef5`, presentation

```text
M_total/post-audit4/tetra-zero/v2/candidate-0011
08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1.
```

All eight Work-108 frontier artifacts replay byte-exactly.  The new family is

```text
M_total/post-audit5/collared-zero-pachner/v3
presentation digest bdeb939ef14bd5889743ab37e9cbe432bc58e71758e6f88142f58de96172a2af.
```

It retains the four selected-v2 horizontal cells and the two frozen v2
structural equations.  Adding the cells below changes the version; it does not
reinterpret either predecessor no-path theorem.

## 2. Full oriented collars and literal inverses

The presentation has exactly two reversible zero-labelled families and four
directed schemas:

```text
Z22 forward/reverse      interface bound 8 = 4 vertices + 4 actual edges
Z13 and Z31              interface bound 6 = 3 vertices + 3 actual edges.
```

Every guard is computed from the source's bounded incidence data.  No
requested target, semantic evaluator, `Phi` oracle, global search, or
unbounded-star metavariable is admitted.  An occurrence retains its selected
faces, full oriented frontier, literal unchanged face set, and fresh/deleted
zero-labelled vertex data.

The first independent review found that the original `Z22` implementation
only restored its source by manually splicing stored faces: the public reverse
constructor swapped the two face identifiers.  It also found that duplicated
unchanged-face identifiers survived set comparison.  The repaired version:

- transports `Z22` face identifiers direction-sensitively;
- transports `Z13/Z31` face identifiers through an explicit three-sector
  bijection;
- exposes `instantiate_inverse`, which builds the declared inverse occurrence
  with its own schema digest and source guard;
- requires literal source/target snapshot composition; and
- requires the unchanged-face tuple to be sorted and duplicate-free.

All `Z22`, `Z13`, and `Z31` contextual samples now build verifying inverse
steps and return to the literal original macroball, including sparse fresh
vertex and face identifiers.

## 3. Exact relative canonical-cone lifts

`CollaredSemanticDisk` reconstructs each one-, two-, or three-face disk,
including its semantic and tagged-refinement Euler counts, connectedness,
edge incidences, exact oriented boundary chain, and all-zero decoration.

The canonical carrier is partitioned by semantic face-centre owner.  For both
endpoints the complete simplicial closure of the selected sector meets the
unchanged complement in exactly the cone on the full frontier.  Each sector
is literally the apex-cone on the checked tagged disk; replacing source
tetrahedra by target tetrahedra reconstructs the exact Work-80 canonical
target carrier.  A nonzero atom outside each sample patch remains unchanged,
so this is an arbitrary-literal-context result, not a globally all-zero test.

Lean's `relativeDiskConeReplacement` deliberately assumes an explicit
adapter containing the relative replacement implication.  It exposes all
seven boundary/collar/intersection premises but does not prove the executable
sectors are PL balls.  The latter claim is carried by the finite executable
cone identity and complete closure checks; no universal Lean PL theorem is
claimed.

## 4. Registered terminal structural equation

The first independent review also found an unregistered zero-cost bridge from
the terminal tetrahedron to exact `K0`.  Frozen v2 `E_geom` has only two ground
equations and does not quotient by arbitrary cellular isomorphism.

The repair adds exactly one declared v3 structural schema family:

```text
E_geom/v3/all-zero-oriented-tetrahedron-reindex
whole-sphere bound       (V,E,F)=(4,6,4)
labels                   four literal zeros
ground datum             explicit orientation-preserving vertex/face bijection
structural cost          0.
```

Every terminal bridge is a verified ground instance bound to this family's
identifier and digest.  A resealed bridge with a forged family digest now
fails, so no undeclared "up to isomorphism" step enters a path.

## 5. All-n bipyramid theorem and exact distance

For every integer `n>=3`, the input has exact profile

```text
(V,E,F,tau triangles,carrier tetrahedra)=(n+2,3n,2n,6n,6n).
```

At `n=3`, one `Z31` pole deletion reaches an all-zero tetrahedron.  At
`n>=4`, one `Z22` equator flip creates the pole edge, after which `n-2`
explicit `Z31` deletions leave an all-zero tetrahedron.  The registered
structural equation reaches exact `K0`, and the exact Work-105 suffix reaches
`G(empty)` in two relabel steps.

Measured modulo the declared structural equations, the constructed and lower
bound lengths agree:

```text
distance_v3(B_3,G(empty)) = 3
distance_v3(B_n,G(empty)) = n+1   for n>=4
maximum carrier tetrahedra = 6n.
```

The lower bound combines net vertex deletion, the lack of an initial
degree-three vertex for `n>=4`, and the inherited two-one-label bound.  The
compiler is symbolic in every integer `n>=3`; the fixed replay panel
`(3,4,5,8,16)` plus independent `n=10` are evidence, not the quantifier.

## 6. Verification, review attacks, and commitments

The repaired `exp124` completed

```text
95 PASS, 0 FAIL
report digest bea1da4e7579d3f3d0debb8484ac132d065085cd0cf1ed9f3a8e718f454939be.
```

It binds the production and Lean sources externally, recompiles the focused
Lean file, checks every declared inverse through the public constructor, and
fails closed under mutations of interfaces, guards, inverse data, context
uniqueness, sector intersections, complement identity, certificate pairing,
lower bounds, registered structural-family identity, path length, and report
scope.

Stable source commitments are

```text
production      6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50
Lean            81d5339058e555bd58383b52477abc0c100127d386999a37aa5a546d8256966d
exp124          1e86038358b35723ecdf5425c97fe741e003112d918db1de21e9eccb84d74d66.
```

The initial independent reviews were correctly blocking and motivated the
literal-inverse and registered-bridge repairs.  Both reviewers then reran
their attacks against the repaired tree.  The geometry lane covered sparse
identifiers, all four directed inverse cases, double inversion, and paths
through `n=23`; the theory lane rebuilt strict path composition and audited
the structural-family and conditional-Lean scope language.  Both returned
PASS with no remaining Work-109 blocker.  A separate clean-cache execution
also completed **95 PASS, 0 FAIL** with the same report digest.

## 7. Exact retained boundary

Work 109 does not prove arbitrary all-zero sphere normalization, geometric
correction wallets, lifts of Work-86 occurrence normalization, literal
geometric-kernel completeness, Morse-localized classification, component-map
injectivity, double/globular coherence, or finite derivation type.

## 8. Next scope

Proceed to Work 110.  Construct the defect-graded Pachner category and an
actual collared geometric correction-wallet port.  The decisive pilot is the
exact Work-54 path `T0 -> T1 -> T3 -> T9` with wallet profile
`0, 1-b, 1-a, 0` and a literal terminal reduction to the canonical empty
wallet.  Telescoping scalar arithmetic alone is not acceptance.
