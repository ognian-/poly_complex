# Work log — exact contracts and Audit-3 trust boundary

Status: complete and independently adversarially reviewed; `exp62` passes
`56/56`.

This stage executes the mandatory Audit-3 entry gate before Work 48.  It
repairs the two public contracts identified by `audit-3.md`, removes the two
vacuous Lean theorem-shaped declarations, freezes the full Audit-3 program in
the theorem ledger, and adds a deterministic trust-boundary experiment.

The implementation is confined to:

- `apoly/macro.py`: structural endpoints and typed reversible macro moves;
- `apoly/newton.py`: exact rational Newton hulls and explicit dimensions;
- `experiments/exp62_contracts.py`: 56 deterministic fail-fast checks;
- corrections to `experiments/exp07_local_moves.py`,
  `experiments/exp16_macrofiber.py`, `experiments/exp46_completeness.py`, and
  `experiments/exp54_definition_ledger.py`;
- trust cleanup in `env-lean/EnvLean/Certs.lean` and
  `env-lean/EnvLean/Squier3.lean`;
- `theorem-ledger.json`, `audit-3-coverage.md`, `environment-apoly.yml`,
  `SETUP.md`, and the historical correction in `work-2.md`.

This gate proves no geometric-carrier connectivity, unrestricted rewrite
connectivity, global coherence, or numerical-polyhedron theorem.

## 1. Literal macroface endpoint contract

A semantic face has the data

```text
(vertex-label tuple, polynomial weight, ordered triangulation),
```

and a weighted complex has an ordered face list and a name.  Work 47 defines
`structural_endpoint_equivalent(A,B)` to mean:

1. the names agree literally;
2. the face lists have the same length and order;
3. corresponding vertex-label tuples and triangulations agree literally;
4. corresponding weights agree after exact symbolic expansion.

Thus equality of `Phi` does not itself identify permutations, names, labels,
or triangulations.  Those changes occur only through explicit certificates.
This replaces the historical endpoint test, which compared a value and a
multiset of nonzero weights and could therefore stop at the wrong object.

## 2. Typed reversible macro moves

Every move in the certified path API is an instance of
`MacroMoveCertificate` with checked `apply`, `undo`, and `inverse` operations.
The historical state-only helpers remain explicitly marked as such.  The
implemented certificate types are:

| certificate | retained inverse data |
|---|---|
| merge two faces | both decorated inputs and the merged face |
| split one face | the decorated parent and ordered decorated children |
| add/remove a zero face | the entire zero-face snapshot and its index |
| permute faces | every pre-move snapshot and the exact permutation |
| rename a complex | both names |
| redecorate a face | the before/after snapshots and index |

`SemanticFace` canonicalizes supported scalar/text label data and finite
tuple/list composites recursively to immutable decorations.  Unsupported
custom mutable label objects are rejected.  `FaceSnapshot` repeats that
canonicalization in a frozen value and copies the triangulation into tuples,
so later mutation of a `SemanticFace` cannot erase issued inverse data.  Each
certificate validates its required local precondition before changing a
copied state.  Merge, split, and redecoration additionally check
polynomial-weight conservation; zero insertion/removal verifies an exact zero
weight.

The verifier requires all of the following:

```text
every item has the typed certificate interface,
every forward precondition holds,
Phi is exact and constant at every state,
the final state is structurally endpoint-equivalent to the target,
the reverse-ordered inverse path returns to the structural source.
```

Malformed inputs return `False`; constructors raise on an invalid requested
move rather than issuing a partial certificate.

## 3. Connectivity theorem in the broad macro calculus

Let

```text
A = (a_1,...,a_m),   B = (b_1,...,b_n),
sum_i a_i = sum_j b_j
```

be finite ordered valid weighted semantic-face presentations.  Decorations
belong to the supported canonical label domain above; complex names are
arbitrary strings.

If the two weight lists have the same multiset, deterministic least-unused
matching handles repeated weights.  One explicit permutation puts the weights
in target order, individual redecoration moves install the exact target face
snapshots, and a rename installs the target name.

Otherwise, merge the source repeatedly at indices zero and one.  This leaves
one accumulator of weight `sum_i a_i`.  The endpoint cases are exhaustive:

- if the source is empty and the target is nonempty, first insert a recorded
  zero accumulator;
- if the target is empty, equality of sums forces the accumulator to be zero,
  so remove that zero face;
- if the target has one face, redecorate the accumulator to its exact target
  snapshot;
- if the target has at least two faces, split the accumulator into the ordered
  target snapshots; conservation holds because the two endpoint sums agree.

A final explicit rename reaches `B`.  Every step preserves the sum, and every
inverse has the discarded data above.  This proves the ledger record
`macro.literal-endpoint-replay` for the declared broad move family.

The construction is target-dependent, not a canonical normal form.  Its split
operation may replace a face by any finite ordered weight decomposition with
the same sum.  Consequently this theorem must not be rephrased as connectivity
by Stage-I face-sum moves, Pachner moves, or the unrestricted project rewrite
presentation.

The adversarial fixtures cover:

- repeated equal weights with an explicit nontrivial permutation;
- different names, labels, face order, and triangulations;
- the empty zero presentation versus one decorated zero face;
- an empty presentation versus the ordered sum `(x,-x,0)`;
- cancellation `(x,-x)` to the empty presentation;
- exact equality between expanded and unexpanded polynomial weights;
- unequal values, source/target mutation after certificate issuance, a
  non-certificate item, malformed typed fields, and an invalid nonzero
  scaffolding certificate.

`experiments/exp16_macrofiber.py` now uses this certificate API and retracts
its former implication for Open Question 25.10.  `work-2.md` records the same
historical correction prominently.

## 4. Exact Newton hull contract

`apoly.newton` now has the following trust boundary:

```text
sparse SymPy term support over exact nonnegative integer exponents
                 |
                 v
Sage Polyhedron(vertices=support, base_ring=QQ)
                 |
                 v
checked integral vertex coordinates and exact affine dimension.
```

There is no SciPy/Qhull call, floating rank computation, linear-programming
fallback, or rounded conversion.  Nonintegral point coordinates and malformed
signature exponents, including floats, nonintegral rationals, booleans, and
negative exponents, are rejected.  Partial, repeated, or same-name-ambiguous
coordinate orders are also rejected.  If Sage or its exact rational
polyhedral backend cannot be imported, a nontrivial hull request raises
`ExactPolyhedronBackendUnavailable`.

Support extraction intentionally avoids dense `sympy.Poly`: a polynomial such
as

```text
1 + x^(2^53+111) + y
```

has only three stored terms.  Exp62 verifies that the returned triangle
contains the literal integer `2^53+111` and that exchanging `(x,y)` for
`(y,x)` exchanges the coordinates exactly.

Dimensions are returned as

```text
(affine_dim, ambient_dim).
```

The conventions are:

| finite hull | affine dimension |
|---|---:|
| empty | `-1` |
| one point | `0` |
| otherwise | exact Sage rational-polyhedron dimension |

The ambient dimension is the length of the tracked exponent coordinate order;
an embedded empty hull therefore retains its supplied ambient dimension.
Exp62 checks an empty hull in ambient dimension three, a point, a collinear
set in `Q^3`, and a plane in `Q^3`, including duplicates and malformed
coordinate controls.

For a nonzero constant, the Newton polytope in ambient dimension zero is the
single point `[()]`; zero has the empty polytope.  The Minkowski multiplication
checker now always returns the documented four-tuple, including this constant
case.  These facts establish `newton.exact-affine-hull` relative to the named
exact Sage backend.  They do not establish anything about a historical
floating hull or about extension complexity.

## 5. Occurrence labels and trusted Lean declarations

The inert assignment-expression placeholder in exp07 was removed.  Exp46 no
longer contains a dead `and False` branch: it directly verifies that every
stored path edge has an explicit move-kind label.  The occurrence-level
regression belongs to `apoly.polygraph`: exp62 freezes the labels

```text
add-zero@root[0], add-zero@root[1]
```

for two identical zero occurrences and separately checks a nested constructor
path.  Thus equal rewritten endpoints do not erase occurrence identity.

The historical declarations

```text
Certs.prop4p1_lower_bound
Squier3.squiertower_contractible
```

formerly had theorem-shaped types ending in `True`.  They are no longer
axioms or theorems and cannot enter a proposition inventory.  Deprecated
compatibility names remain only as

```text
def ... : Unit := ()
```

Exp54 and exp62 reject the old axiom/theorem spellings.  The full Lean build
checks the quarantine in the same environment as the genuine formal results.

## 6. Stable Audit-3 ledger

The machine ledger now contains exactly 69 unique records:

```text
51 retained Audit-2 records
+2 corrected Work-47 theorems
+16 explicitly open Audit-3 programs
--
69 total
```

The 18 new stable identifiers cover the macro and Newton contracts plus every
remaining Audit-3 lane: unrestricted evaluation connectivity, persistent
higher cells, scoped four-rule convergence/FDT, defect and Orlik-Terao
resolutions, geometric lifts, exact polytopes/persistence, unital Lawvere
semantics, rank-two ribbon/modular data, filtered categorification, quantum-
plane Hochschild theory, realization monodromy, minimal geometry/circuit
bounds, UAPoly universality, and the independent bounded ball census.

Every record has an object, hypotheses, quantifiers, scope, evidence,
permitted wording, status, and indexed artifacts.  The two completed contracts
are `proved`; all 16 later programs remain `open`.  No bounded experiment is
allowed to update a broader identifier silently.

`audit-3-coverage.md` has exactly one machine-parity row per JSON identifier.
Exp54 verifies all 69 identifiers, status/disposition parity, artifact
existence, and evidence/index parity.  Exp62 independently freezes the 18 new
statuses and every theorem-boundary/artifact-index field through a canonical
JSON SHA-256 digest.

## 7. Reproducibility boundary

`environment-apoly.yml` pins the core Environment-A versions, including
Python, Sage, Singular, GAP, gfan, SymPy, NumPy, SciPy, NetworkX, GUDHI, and
quimb.  `SETUP.md` now gives the repository-level construction command:

```bash
conda env create -f environment-apoly.yml
```

The manifest makes the exact-polyhedron and computer-algebra trust boundary
visible.  It does not claim byte-identical operating-system or solver builds.

## 8. Exact check inventory

Exp62 is deterministic and fail-fast:

```text
§A  endpoint equality, typed replay/inverse, empty/repeats/negatives   24
§B  large exact hulls, dimensions, malformed data, backend failure   20
§C  occurrence labels, Lean quarantine, ledger parity, environment   12
                                                                     --
                                                                     56
```

The proportional legacy regression set is:

```text
exp07   local-move occurrence and soundness controls
exp08_newton.py   Newton/tropical baseline
exp15   semantic macroface operations
exp16   structural macroface endpoint replay
exp17_tropical.py Newton/tropical fiber behavior
exp46   path labels and bounded-search semantics
exp54   complete machine/human theorem-ledger parity
exp62   Work-47 contract gate
Lean    full lake build
```

## 9. Reproduction

Use the pinned Environment A:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONPYCACHEPREFIX=/tmp/apoly-work47-pycache python -m py_compile \
  apoly/macro.py apoly/newton.py experiments/exp62_contracts.py
PYTHONDONTWRITEBYTECODE=1 python experiments/exp62_contracts.py
PYTHONDONTWRITEBYTECODE=1 python experiments/exp54_definition_ledger.py
./lean-env.sh build
```

Observed results:

| regression | result |
|---|---:|
| exp62 | `56 PASS, 0 FAIL` |
| exp54 | `56 PASS, 0 FAIL` |
| exp46 | `28 PASS, 0 FAIL` |
| exp07, exp08, exp15, exp16, exp17 | pass |
| full Lean build | `8723` jobs, success |
| exact machine/Markdown ledger parity | `69/69` identifiers |

## 10. Independent adversarial review

Review crossed component ownership.  The Newton implementer reviewed the
macro contract; the macro implementer reviewed Newton; and a third reviewer
audited the Lean/ledger/experiment integration after exp62 and this log
existed.

The macro review found four load-bearing issues:

1. nested mutable decorations could alias into a frozen snapshot;
2. malformed typed certificate fields could leak `AttributeError`;
3. local move preconditions were described as whole-state witnesses;
4. exp16 printed failures without failing its process.

Recursive decoration canonicalization/rejection, explicit snapshot type
checks, a fail-closed verifier boundary, narrowed wording, and fail-fast exp16
assertions close these findings.  A second pass found and closed two further
edges: a mutable custom `Number` subclass and `certificates=None`.  Exp62
A20--A24 retain every negative.  The reviewer additionally swept 1,458 ordered
equal-value pairs with recursive decorations; all forward/inverse endpoints
verified.

The Newton review found three issues:

1. dictionary/signature exponents used `int`, silently truncating floats and
   rationals and accepting booleans or negatives;
2. distinct same-name SymPy symbols made the canonical order hash-seed
   dependent and reports ambiguous;
3. a partial coordinate order could project distinct monomials to duplicate
   support points.

Exact nonnegative exponent validation and rejection of partial, repeated, or
same-name-ambiguous coordinate orders close these seams; public support is now
sorted and deduplicated.  Exp62 B17--B20 retain the counterexamples.  The
reviewer also compared 40 randomized affine dimensions with exact SymPy ranks,
checked exact Python/SymPy/NumPy/Sage integers, constants, coordinate
permutations, and the legacy experiments; all passed.

The integration review required an exact freeze rather than nonempty theorem
fields, corrected “occurrence-level” to “move-kind” for exp46, narrowed the
certified-path wording, and identified generated tracked bytecode.  Exp62 C9
now hashes every field of all 18 records and their artifact entries; the
wording corrections are present, and generated bytecode is excluded from the
final diff.  The reviewer independently reran exp54/exp62, checked all 69
records and 18 Audit-3 additions, parsed the manifest, and compiled the focused
Lean files.  Final cross-review reported no remaining mathematical, contract,
trust, or theorem-boundary blocker.

## 11. Exact nonclaims and handoff

Work 47 establishes only the two scoped records stated above and the ledger
inventory.  In particular:

- equal `Phi` is not proved to imply Stage-I geometric, Pachner, or
  unrestricted rewrite connectivity;
- the target-dependent macro construction is not a canonical normal form;
- exact Newton hulls do not prove extension-complexity or persistence claims;
- `Unit` compatibility data are not formal theorems;
- a planned ledger row is not evidence for its proposed theorem;
- none of the Work 48--67 classification programs is closed by this gate.

With independent review complete, Work 48 may use the frozen categorical
record without changing these boundaries, while the other root lanes may use
the exact macro/Newton APIs under their declared dependencies.
