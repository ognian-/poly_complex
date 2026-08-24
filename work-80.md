# Work 80 — Immutable arithmetic macroballs and the occurrence section

Status: complete and independently reviewed.

Work 80 gives the Audit-4 geometric-kernel question one strict two-level
syntax.  A regular oriented polygonal semantic sphere carries the arithmetic,
its deterministic tagged face-centre refinement carries the boundary mesh,
and a constructed triangulated 3-ball has exactly that serialized boundary.
The Work also implements the raw signed-occurrence functor and a connected
section on every finite occurrence list.  It does not prove that an arbitrary
macroball is connected to the section image of its value.

Artifacts:

- `apoly/arithmetic_macroball.py` — immutable labels, semantic spheres,
  face-centre refinements, constructed carriers, macroballs, evaluators,
  occurrence data, the section, and scoped comparison maps;
- `env-lean/EnvLean/ArithmeticMacroball.lean` — exact evaluator and
  occurrence identities over the Work-79 polynomial syntax;
- `experiments/exp95_arithmetic_macroball.py` — no-argument fail-fast gate
  with independent evaluator, boundary-chain, and canonicalization replays;
  and
- this Work log.

The artifact list is an integration contract.  Live execution and review
outcomes appear only in Section 8.

## 1. Immutable semantic syntax

The accepted semantic object is a finite connected oriented regular
polygonal cell decomposition of `S^2`.  Its vertices have atomic labels in
`{0,1,-1,x_i}`; its faces have cyclic attaching maps with no repeated vertex,
no collapsed edge, and no independent face weight.  The validation boundary
checks the oriented edge chain literally: every unoriented edge occurs twice
with opposite signs, the one-skeleton and dual face graph are connected, the
Euler characteristic is two, and the local vertex links are cycles.  These
finite combinatorial conditions are the exact admitted polygonal-sphere
syntax for this Work; they are not a general recognition theorem for arbitrary
cell presentations.

All public records use exact concrete types, recursively immutable tuples,
and constructor validation.  In particular, mutable containers, Boolean
integers, subclass impostors, malformed tags, and nonregular attaching maps
fail closed.  Semantic vertices, boundary-mesh vertices, and interior
vertices are disjoint tagged sorts.  The latter two are inert: they cannot
carry an arithmetic label or occur in a semantic monomial.

An oriented isomorphism is label preserving and orientation preserving.
Reversal is never silently identified by cycle normalization: reversed face
cycles remain reversed, and the identity map from `S` to `reverse(S)` fails
the oriented-isomorphism check.  An oriented sphere can nevertheless be
oriented-isomorphic to its reversed presentation when an explicit
label-preserving reflective symmetry exists; this is a genuine oriented map
between the two differently oriented presentations, not normalization that
forgets orientation.  Equality of printed names, unordered incidence, or
`Phi` is not isomorphism.  Canonical serialization is rooted and oriented,
minimizes over every legal root dart, and then densely renumbers every tag
sort.  Thus vertex renumbering, face renumbering, cyclic rotation, and
symmetric-square rotation have one serialization, while a reversal is equal
only when such an explicit oriented isomorphism actually exists.

## 2. The local face-centre refinement and carrier

For each semantic face, `tau` inserts one face-centre boundary-mesh vertex and
the oriented fan of triangles from each boundary edge to that centre.  The
construction is local to the face: unchanged-context insertion preserves the
old vertex IDs, face IDs, cycles, and tagged triangles literally through the
identity inclusion, even for sparse IDs; only the inserted right context is
shifted into a disjoint namespace.  An oriented semantic isomorphism extends
equivariantly to the tagged refinement.  Centres
are named by the canonical semantic face tag rather than allocation order.

The Lean surface makes that stability explicit.  Each polygon carries a
stable `faceName`; `renameBoundary` receives separate face-name and semantic-
vertex maps, so a vertex renaming cannot accidentally rename a face centre.
`PositiveRotationEquivalent` permits only positive cyclic rotation, not
reversal.  `OrientedSemanticIso` records both equivalences, label preservation,
a face permutation, and the positive-rotation witnesses.  Theorems
`tau_rename` and `OrientedSemanticIso.tau_equivariant` then state naturality
under those two maps rather than under list position or a selected corner.

The constructed carrier cones the complete refined boundary to a fresh
interior apex.  Its tetrahedra use the oriented boundary triangles and its
signed simplicial boundary is computed independently.  Interior triangles
cancel in opposite pairs and the surviving signed chain is exactly `tau(S)`.
A `Macroball` is admitted only when the carrier's canonical boundary
serialization equals the canonical serialization of `tau(S)` literally.
Permuting the boundary vertex order without transporting oriented incidence,
or changing even one triangle, therefore fails closed.

Lean uses the same literal construction: `canonicalConeMesh` maps every
triangle of `tau` to one cone tetrahedron, `canonicalConeMesh_boundary` is
definitional, and `ConstructedMacroball.boundaryContract` exposes the exact
boundary equality.  The theorem `no_empty_forged_macroball` proves that even
vacuous carrier evidence cannot substitute the empty mesh for this cone.
These are construction theorems, not recognition of arbitrary meshes as
3-balls.

Semantic scratch constructions preserve the complete left vertex/face
namespace and shift only the right semantic namespace into a disjoint range.
Fine carriers are not scratch-renamed or glued.  Connected addition uses only
designated zero ports whose semantic face value is literally zero: it removes
the two chosen semantic disks, leaves every nonzero semantic face exposed,
then visibly discards both input fine carriers and constructs the canonical
cone over the result.  This re-coning prevents hidden mesh/interior namespace
collisions.  The canonical zero is one specified connected macroball.  Other
connected objects may also evaluate to zero; equality of value never
identifies them with the designated object.

## 3. Semantic and diagnostic evaluators

`Phi_semantic` sums the original vertex-products around the polygonal
macrofaces.  A face containing `0` is inactive; otherwise its occurrence sign
is the product of its `-1` labels and its monomial records every variable
label with multiplicity.  Padding by semantic `1` vertices is neutral.  No
weight may be attached independently of these labels.

`Phi_mesh` is retained under that explicit diagnostic name.  It evaluates the
fine boundary triangles only under the declared inert mesh policy and is not
accepted as a replacement for `Phi_semantic`.  The experiment uses an
independent small polynomial collector to check that the two evaluators remain
distinct on a nontrivial refinement.

The raw functor `U` returns every signed nonzero semantic-face occurrence,
including duplicates and opposite pairs.  It never cancels or combines them.
`collect` is the unique layer in Work 80 that sums equal signed monomials, and
the gate independently replays

```text
Phi_semantic(S) = collect(U(S)).
```

Work 86 may later normalize occurrence lists, but no such normalization is
silently imported here.

## 4. The connected occurrence section

For any finite signed occurrence list, `G` constructs one monomial block per
entry, pads the base to a legal polygon with semantic `1` vertices, cones it
through zero-labelled scaffolding, and joins successive blocks through
designated zero ports.  Empty input is represented by the canonical connected
zero macroball.  Duplicate and opposite occurrences remain separate blocks.
Every lateral or gluing face contains a semantic `0` and is discarded by `U`.
Consequently the exact replay is

```text
U(G(a)) = a
```

up to occurrence order only.  The implementation checks this identity for
the empty list, repeated occurrences, opposite signs, mixed monomials, and
arbitrary finite degree.  No cancellation is used in the section proof.

Degree zero and degree one are genuine polygonal bases padded by semantic
`1`; degrees three and four are separate legal examples.  The parametric
constructor accepts every nonnegative integer degree and gives its vertex,
face, mesh, and tetrahedron counts by explicit formulas.  A degree-four
occurrence cannot be forged by putting four variables behind one triangle.

The two implementation surfaces have deliberately different totality status.
Python constructs the regular blocks and zero-port connected sums directly,
so its `G` is executable and total on every exact finite occurrence tuple.
Lean proves the same occurrence and `Phi` equations for every finite list only
after receiving a `FormalZeroPortSectionImplementation`; that record contains
the explicitly external constructor-regularity and oriented zero-port-sum
hypotheses.  No Python execution is treated as an inhabitant of that Lean
record, so the formal topological coverage remains conditional and named.

## 5. Scoped comparison with the Section-1 syntax

`pack` and `erase` are intentionally narrower than a coextensive equivalence.
Their internal exact common domain is an admitted oriented regular semantic
boundary whose carrier is literally the canonical cone over `tau(S)`.
`pack` tags that frozen data as a macroball; `erase` returns the same strict
admitted boundary and canonical cone.  Both routes commute with `Phi` on this
domain.

There is also an explicit Python bridge to the repository's actual mutable,
boundary-only `apoly.core.ArithComplex`.  An `ArithComplexPackingWitness`
contains (i) an immutable, total, injective map from every exact SymPy atom
used by the source to a semantic atom code and (ii) one oriented cycle for
every source boundary occurrence.  Admission compares the latter as a
multiset, with multiplicity, modulo cyclic rotation and reversal; the chosen
cycles must then pass the global oriented regular-sphere validator.  Boolean
constants, subclasses, mutable witness payloads, omitted atoms, reused codes,
and malformed cycles fail closed.

`admit_arith_complex` snapshots the exact label dictionary and boundary list
before constructing the immutable semantic sphere.  Mutation of the source
after admission therefore cannot change the admitted object.
`pack_arith_complex` visibly supplies the carrier absent from the source by
building the canonical cone over `tau(S)`.  It checks the established core
`Phi`, after the witness's explicit symbol-to-code renaming, against
`Phi_semantic`.  `erase_to_arith_complex` returns only a boundary-face
`ArithComplex`, optionally renaming codes back through the witness, and checks
the same exact `Phi` parity.  It is not and does not claim an inverse for any
original carrier.

The Lean `SectionOneBall` comparison has a different, stricter input shape:
its `AdmissiblePackingWitness` requires the inherited mesh already to equal
the canonical cone.  Work 80 does not formalize the mutable Python
`ArithComplex` adapter in Lean and does not infer that the Python bridge
discharges Lean's relative-triangulation coverage condition.

The remaining coverage debt is named rather than hidden: arbitrary Section-1
balls need not arrive with a compatible regular polygon partition or with the
literal local face-centre relative triangulation used by this Work.  Work 80
does not invoke a relative-triangulation theorem to synthesize those data and
does not promote the comparison to all inherited carriers.  For a raw
boundary-only `ArithComplex`, the original interior is absent or unspecified;
packing is explicitly a canonical-cone replacement, never carrier recovery.

## 6. Adversarial and independent replay surface

The Python gate independently attacks at least:

- the identity map on reversed cycles, or a claimed reversal without an
  explicit label-preserving reflective symmetry, presented as an oriented
  isomorphism;
- a repeated-vertex face and a nonregular attaching map;
- a boundary triangulation changed only by oriented vertex order;
- a square rotation and a context renumbering that must canonicalize equally;
- a mesh-only or interior vertex carrying a semantic label;
- a mesh tag leaked into a semantic monomial;
- a degree-four triangle forgery;
- mutation through caller-owned lists and subclass-based fake records;
- forged scratch certificates with mutable, nonbijective, nonidentity, or
  non-replaying reindexing maps;
- a second connected zero object incorrectly identified with the designated
  zero;
- zero-port gluing that removes a nonzero face; and
- cancellation in raw `U`, including duplicate and opposite occurrences;
- an unwitnessed or subclassed `ArithComplex`, an incomplete or noninjective
  symbol map, a malformed or incoherently oriented cycle multiset, a Boolean
  core constant, and source mutation after admission; and
- any attempt to read boundary erasure as recovery of a discarded carrier.

The positive replays include an independent semantic evaluator, an
independent signed tetrahedral-boundary calculation, and a brute-force tiny
rooted oriented canonicalization check.  These replays do not call the
corresponding implementation helpers to manufacture their expected answers.
For every occurrence bag in the section panel—including repeated blocks,
opposite blocks, and a three-block mixture—the gate separately compares the
independently extracted raw occurrence `Counter` directly with the input,
compares the independent semantic face sum with independent collection, and
compares production `Phi` with that same independently collected target.
Thus a production `U`/`Phi` bug cannot manufacture both sides of any
multi-block gate.

## 7. Exact nonclaims

Work 80 does not prove:

- general recognition of regular polygonal `S^2` presentations or PL
  3-balls;
- coextensive `pack`/`erase` maps for every object in theory Section 1;
- recovery of an original interior carrier from `erase_to_arith_complex`;
- an unconditional Lean inhabitant of
  `FormalZeroPortSectionImplementation` (Python `G` totality does not provide
  one);
- that `Phi_mesh` agrees with, or may replace, semantic `Phi`;
- uniqueness of the zero-valued connected macroball;
- cancellation inside the raw occurrence functor;
- connectivity from an arbitrary macroball to `G(U(S))`;
- finite generation of the geometric kernel;
- a bound on sizes of necessary intermediate macroballs; or
- any coherent-completeness or finite-derivation-type theorem.

More precisely, Lean defines `FormalZeroPortSectionCoverage` as the existence
of that implementation record and defines
`FormalZeroPortSectionCoverageDebt` as its negation.  Work 80 proves neither
proposition; the names expose the unresolved branch rather than selecting it.
Likewise, `PackEraseCoverageFailure` names a possible failure of coextensive
Section-1 coverage but is not asserted as a proved failure theorem here.

## 8. Reproduction and live review

The required final commands are:

```text
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-work80-exp95 \
  python experiments/exp95_arithmetic_macroball.py
./lean-env.sh lake env lean EnvLean/ArithmeticMacroball.lean
./lean-env.sh lake build EnvLean
```

Live results:

```text
exp95:                          145 PASS, 0 FAIL
focused ArithmeticMacroball:   PASS (Lean 4.33.0)
aggregate EnvLean build:        PASS (8,731 jobs)
independent adversarial review: COMPLETE; no remaining blocker
post-review replay:             145 PASS, 0 FAIL
```

Final SHA-256 values are:

```text
apoly/arithmetic_macroball.py:                 cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12
env-lean/EnvLean/ArithmeticMacroball.lean:     0411a9fef1a7c9376b44faf245a6a110a301fd31fe0082fff49ef7fc58d207b3
experiments/exp95_arithmetic_macroball.py:     be1198731805c8f7b9e99120d12e44aca1e39ab0a3dbbd8755db45fc804e0a5c
```

The independent reviewer attacked the exact admitted syntax, orientation
convention, carrier-boundary equality, occurrence preservation, section
totality, scratch namespaces, and scoped comparison maps.  In response, the
implementation replaced positional face-centre names, forgeable carrier
evidence, left-context scratch reindexing, a surrogate-only Section-1 panel,
production-oracle section checks, numeric-minimum cycle admission, and an
unconditional formal section claim with the stable, exact, independently
replayed contracts described above.  The final review also exercised 100
random `G` bags and sixteen independent actual-core bridge degree/sign cases.

The live theorem-ledger row is therefore `conditional`: Python `G` is total
on every exact finite occurrence tuple, while Lean's section identities for
every finite occurrence list remain relative to
`FormalZeroPortSectionImplementation`.  This disposition does not weaken the
universal Lean evaluator and `U`/collection identities, and it does not turn
the witnessed canonical-reconing `ArithComplex` bridge into arbitrary carrier
recognition.

<!-- audit4-review-v1
{"accepted_disposition":"conditional","accepted_scope":"the total Python occurrence section is construction-scoped and Lean retains named inputs","accepted_statuses":[{"id":"geometry.macroball-contract","status":"conditional"}],"artifacts":[{"path":"apoly/arithmetic_macroball.py","sha256":"cfd4162f8990bf3f8c57e385f073a6e48d2d9c9025e108c4886f95cee938bd12"},{"path":"env-lean/EnvLean/ArithmeticMacroball.lean","sha256":"0411a9fef1a7c9376b44faf245a6a110a301fd31fe0082fff49ef7fc58d207b3"},{"path":"experiments/exp95_arithmetic_macroball.py","sha256":"be1198731805c8f7b9e99120d12e44aca1e39ab0a3dbbd8755db45fc804e0a5c"},{"path":"work-80.md","sha256":"6f752f61ac9cc157b338dbc210c34007bcf391173bd5087edfc9770eb6c1831b"}],"attacks":[{"control":"reverse orientation","description":"Reconstructed recompute Phi, U, and G under a second convention; the registered mathematical control 'reverse orientation' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true},{"control":"leak a mesh vertex","description":"Reconstructed recompute Phi, U, and G under a second convention; the registered implementation control 'leak a mesh vertex' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"implementation","passed":true}],"bundle_sha256":"927a21855a5262f0529088376b66ed5565a8b3fc2378e26cfed6ef4dc65d6365","findings":["The exact conditional disposition, ordered stable-ID statuses, and Work-80 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"6f752f61ac9cc157b338dbc210c34007bcf391173bd5087edfc9770eb6c1831b","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":145,"gate":"audit4.exp95","passed":true,"stdout":"Experiment 95 complete: 145 PASS, 0 FAIL\n","stdout_sha256":"6a6f6b751f19eafe51760f5b78bd42e7725c1bbc610e5f7138c256b582b49ff7"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:01Z","reviewer":"/root","schema":"audit4-review-v1","work":80}
-->
