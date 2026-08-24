# Work 92 — Proof-producing AC-modulo presentation

Status: complete and independently reviewed.

Work 92 replaces the implicit proof-path reading of the Work-51--52 endpoint
relation by one genuine typed presentation

```text
P_AC=(R,E,S).
```

Raw binary terms, substitutions, one-hole contexts, occurrence addresses,
equation paths, primary steps, and modulo steps are all separately serialized.
The groupoidal closure `E^top` is proved to present exactly the four legacy AC
equations.  Every `S` edge is a checked `E^top ; R ; E^top` decomposition and
carries a bridge to one genuine legacy `StepAC` row.

The positive transport result is exact: all 814/814 ordered legacy provenance
records and all 190/190 alpha/AC endpoint schemes lift, with zero named lift
failures.  The 190 joins now return both raw horizontal `S` paths and vertical
`E^top` paths.  They are endpoint joins and not cells.

The main negative disposition is equally exact.  Literal forward ADD
commutativity admits the symbolic two-cycle

```text
a+b -> b+a -> a+b.
```

Thus the displayed oriented `E` is neither terminating nor convergent.  The
groupoidal canonicalization compiler is not passed off as oriented
normalization.  Diconvergence, an unrestricted coherent extension `S(E)`,
mixed fillers, coherence, and finite derivation type are not established.

Artifacts:

- `apoly/ac_equation_proofs.py` — the raw proof presentation, independent
  critical inventories, proof-producing normalizations and joins, complete
  legacy transport, resource cells, exact hypothesis ledger, and incomplete
  finite-Tietze interfaces;
- `env-lean/EnvLean/ACProofPresentation.lean` — raw substitution/context data,
  exact `E^top <-> AC`, typed `S` decompositions, and global symbolic
  termination alongside the forward-E nontermination theorem;
- `experiments/exp107_ac_equation_proofs.py` — deterministic reconstruction,
  source pins, malformed-path attacks, focused Lean compilation, and phase
  checks; and
- this Work log.

## 1. The exact presentation

The primary family `R` has exactly four schemas:

```text
AZ: x+0       -> x
MO: x*1       -> x
MZ: x*0       -> 0
D:  x*(y+z)   -> x*y+x*z.
```

The forward equation family `E` has exactly:

```text
(a+b)+c -> a+(b+c)       a+b -> b+a
(a*b)*c -> a*(b*c)       a*b -> b*a.
```

No unit, absorbing-zero, distributivity, inverse distributivity, or implicit
AC quotient is inserted into `E`.  Each raw step stores its schema,
simultaneous substitution, typed one-hole context, binary occurrence address,
literal source and target, grading, and deterministic digest.

An `S` record contains precisely

```text
source --E^top--> primary source --R--> primary target --E^top--> target.
```

The verifier checks literal composition at both seams, the raw occurrence of
the instantiated primary left-hand side, replacement by the instantiated
right-hand side, strict weight decrease, and a genuine matching legacy
`StepAC` edge.  The four primary schemas occur with empty equation paths, so
`R subset S`.  A separate `0+x -> x+0 -> x` witness has a nonempty equation
prefix, so the implementation exercises a proper `E-R-E` conjugate rather
than merely renaming `R` as `S`.  By construction every accepted `S` member
lies in `E^top-R-E^top`.

The legacy relation remains separately typed.  `StepAC` is a relation on
canonical AC endpoint classes; it is neither definitionally an `S` edge nor a
proof path.  Work 92 supplies checked comparison records instead of silently
identifying the two objects.

## 2. Raw syntax, contexts, substitutions, and grading

`RawSubstitution` is simultaneous: a variable appearing in a substitution
range is object syntax and is not recursively chased through another binding.
This matters when schema metavariable names overlap names in a raw target.

An `OccurrenceAddress` is a tuple of typed `left` and `right` slots.  A
`RawContext` stores frames from the focus toward the root; its reconstructed
address is checked against the raw source tree.  Applying AC first can change
that address, so addresses are never transported through an AC class by
fiat.  Equation paths explicitly perform every required representative
change.

The structural grading stores variable occurrences, leaves, constructors,
and the Work-51 termination weight.  The canonical term-rewriting-to-
polygraph translation also records the resource-management cells

```text
copy : 1 -> 2,       erase : 1 -> 0,       swap : 2 -> 2.
```

`MZ` erases its unused `x`.  `D` copies `x` and records the swap route needed
to place the two copies in `x*y` and `x*z`.  The presentation includes
coassociativity, cocommutativity, counits, swap involution/Yang--Baxter, and
constructor naturality as its finite resource relation interface.  All four
translations retain categorical whiskering by typed raw binary contexts.  The
aggregate verifier compares every translation with the exact factory tuple,
including cell kind, variable, before/after multiplicities, and route; a
different but arity-compatible resource plan cannot pass by resealing.

## 3. Exact groupoidal AC compiler

Each primitive `RawEStep` is sound for one of the four legacy AC generators.
Conversely, the compiler recursively:

1. compiles equation proofs inside both children;
2. right-associates the selected ADD or MUL node; and
3. bubble-sorts its operands with explicit inverse-associativity,
   commutativity, and forward-associativity steps.

This gives a literal path from every raw term to its legacy AC canonical
representative.  Two AC-equivalent terms are joined by the first path followed
by the inverse of the second.  A non-AC equation is rejected.  Lean proves the
relation-level statement

```text
ETop a b <-> AC a b
```

by induction in both directions.  Therefore `E^top` presents exactly, rather
than merely soundly approximates, the four inherited equations.

This compiler lives in the groupoidal closure.  It uses inverse equation
steps and makes no claim about normalizing by the four forward schemas.

## 4. The oriented-E failure and exact hypothesis ledger

Instantiate forward ADD commutativity first by `a:=a,b:=b` and then by
`a:=b,b:=a`.  The result is a length-two directed cycle with distinct middle
term.  Both Python and Lean retain the two primitive forward edges.  Lean's
`orientedE_not_wellFounded` imports no convergence assumption and proves the
displayed relation is not well-founded.

The machine hypothesis ledger therefore has these exact dispositions:

| hypothesis | disposition |
|---|---|
| `E^top` presents legacy AC | proved |
| groupoidal canonicalization compiler | proved |
| literal oriented-`E` termination | failed by the two-cycle |
| literal oriented-`E` convergence | failed by the two-cycle |
| symbolic `S` termination | proved |
| finite literal generator critical cut | proved |
| all `E-R-E`-prefix critical indexing | not established |
| `E`-normalizing `P_AC` and diconvergence | not established |
| coherent extension `S(E)` | not constructed |
| `Gamma` local confluence/coherence | not established |
| finite derivation type | not established |

This is not an unknown-as-false convention.  The first two negative entries
have an exact counterexample; later entries remain unavailable because their
required cells or global reduction theorems have not been constructed.

## 5. Symbolic termination of S

The inherited interpretation is

```text
W(var)=W(0)=W(1)=2
W(a+b)=W(a)+W(b)+1
W(a*b)=W(a)W(b).
```

At a root, the four drops are respectively

```text
AZ: 3,       MO: W(x),       MZ: 2W(x)-2,       D: W(x)-1.
```

Every term has weight at least two.  ADD contexts preserve a positive drop;
MUL contexts multiply it by a sibling weight of at least two.  Every
`E^top` edge preserves weight exactly.  Hence every symbolic
`E^top ; R ; E^top` step strictly decreases, for all raw substitutions and
all typed contexts.  The certificate field `ground_only` is definitionally
false.

Lean proves `sRel_wellFounded` by reduction to the natural-number measure.
This is the global termination result for the chosen `S` family, not a
bounded scan and not a convergence theorem.

## 6. Independent raw critical branchings

Work 92 does not copy the Work-52 counts into the new presentation.  It runs
Robinson unification directly on renamed-apart raw binary schemas and retains
every nonvariable literal occurrence address.  For the four raw `R`
generators it obtains five indexed `R/R` branchings:

| outer/inner | raw occurrence |
|---|---|
| `AZ/AZ` | root |
| `MO/MO` | root |
| `MZ/MZ` | root |
| `D/AZ` | right child |
| `D/D` | root |

The analogous forward-`E`/`R` calculation obtains 22 mixed branchings: 10
with an `S` root and inner `E`, and 12 with an `E` root and inner `S`.  Every
record stores the standardized first-order unifier, common raw source, exact
overlap address, two typed branch paths, singleton literal-index orbit map,
and identity stabilizer.  Its verifier reconstructs the renamed outer and
inner schemas from the stored rule names, extracts the declared raw focus,
reruns the deterministic unifier, restricts it back to both schemas, and
rebuilds the common source and both branches literally.  The unifier is
therefore bound to its indexed overlap rather than merely valid in isolation.
Both directions occur.

All five raw strict branchings have proof-producing endpoint joins.  Four are
immediate.  The `D/AZ` branching uses two horizontal steps on one side and a
nonempty final vertical equation path on the other.  The join type requires
both horizontal `S` paths and both vertical `E^top` paths.  Each join verifier
also receives its exact strict branching and checks the stored branching
digest and both branch targets directly; a valid join for an unrelated row
is not accepted.

This inventory is complete for the declared finite cut of literal
nonvariable overlaps among four `R` generators and four forward `E`
generators.  It is not claimed complete for arbitrary equation prefixes and
suffixes in the infinite family `S subset E^top-R-E^top`.  Nontermination of
the chosen forward `E` prevents reducing that larger question to this finite
cut.  Work 93 is responsible for the mixed completion/cell atlas.

## 7. Complete legacy transport

The legacy input is rebuilt, not trusted by a stored count:

| retained legacy datum | rebuilt | raw lifts | named failures |
|---|---:|---:|---:|
| ordered rule/occurrence/unifier origins | 814 | 814 | 0 |
| alpha/AC endpoint schemes | 190 | 190 | 0 |

For every origin, `replay_critical_origin` reconstructs its renamed rules,
AC occurrence, and explicit edge-cover unifier.  Both retained endpoint
branches are selected from the actual Work-51 one-step relation and lifted to
typed raw `E-R-E` decompositions.  No target is accepted merely because a
different target is AC-equivalent: the final transport endpoint must equal
the retained row literally.

The quotient map assigns all 814 origins to exactly one of the 190 legacy
scheme indices.  Every orbit stores its member indices and declares the exact
legacy quotient relation: alpha-renaming, AC endpoints, and branch exchange.
The reported stabilizer is explicitly scoped to the two-element endpoint
branch-exchange subgroup.  It is `{identity, branch-exchange}` on exactly the
25 trivial endpoint schemes and `{identity}` otherwise; it does not advertise
an uncomputed full alpha-automorphism group.

The provenance-to-raw-branch map is explicitly many-to-one.  Exact
occurrence/unifier reconstruction yields 798 raw branch images; 16 fibres have
size two and the maximum fibre size is two.  The machine field
`distinct_provenance_claim` is false.  Thus all 814 source records are bound
and transported without pretending that AC quotienting preserves 814
distinct raw images.

For every one of the 190 compressed schemes, Work 52's deterministic join is
lifted step by step.  The raw paths retain all 1,016 legacy reduction steps.
Each side starts at the literal transported branch target, follows a
horizontal `S` path, and then follows a vertical `E^top` path to the stored
common irreducible target.  Empty paths remain explicit typed identities.

The implementation catches any failure per row and would serialize its phase,
exception type, and message as a `NamedLiftFailure`; it never filters a failed
row out of a count.  Lifted payloads and named failures are both bound to the
enclosing row's exact kind, index, rebuilt-record digest, and expected phase.
On the frozen sources, there are no such failures.

## 8. Endpoint joins are not coherence cells

Every raw and transported join has

```text
endpoint_join_only = true
filler_cell = None.
```

This is a type-level boundary, not only prose.  Equal endpoints do not
identify proof paths: the empty `E^top` path and the forward commutativity
two-cycle have the same endpoints and different step tuples and digests.
Likewise, a strict join gives two routes to a common term but does not attach
a 2-cell between them.

The selected Work-72 `x+0`/commutativity loop therefore remains relevant.
Work 92 can now express its edges in the common raw language, but it does not
invent the missing mixed square or infer the other equation-action, Peiffer,
and higher coherence families.  Those are Work-93 obligations.

## 9. Finite-Tietze interfaces

Two finite comparison interfaces are typed:

1. `P_AC` to the legacy AC-class `StepAC` presentation; and
2. `P_AC` to the future total geometric presentation.

The first records the eight forward generator/equation maps and the checked
`S` bridge.  It has no proof-path-valued inverse from a quotient
representative and no comparison homotopies.  The second has no generator map
because the target presentation required by the comparison has not yet been
frozen in this lane.  Both interfaces therefore store

```text
complete = false,       transfer_claim = false.
```

A record containing only object or generator maps is adversarially rejected
if it claims a finite-Tietze transfer.  No coherence or FDT property is
transported through these incomplete interfaces.  The aggregate presentation
requires the exact two incomplete interfaces and the exact hypothesis-
disposition tuple; deleting the interfaces or promoting an open disposition
remains invalid even after recomputing the aggregate digest.

## 10. Formal artifact

`EnvLean.ACProofPresentation` adds:

- simultaneous substitutions and preservation of all four root rules;
- typed raw binary addresses and one-hole contexts, including extraction and
  contextual whiskering;
- a structural grade agreeing with the termination weight;
- the inductive groupoidal congruence `ETop` and the axiom-free theorem
  `ETop.iff_AC`;
- the proof-producing `SStep` structure and both inclusions between `SRel`
  and its explicit `ERE` decomposition;
- global `SRel` decrease and well-foundedness; and
- the exact forward commutativity cycle and non-well-foundedness theorem.

There is no custom axiom declaration, `sorry`, or admitted placeholder.  The
focused `#print axioms` output is empty for `ETop.iff_AC` and the oriented-E
counterexample; well-foundedness uses Mathlib's standard
`propext`, `Classical.choice`, and `Quot.sound` dependencies.

## 11. Adversarial gate

Experiment 107 checks the complete aggregate and attacks, among other cases:

- two equal endpoints with distinct equation paths;
- a groupoidal inverse passed off as a forward oriented edge;
- an `S` edge with a disconnected or missing `E-R-E` component;
- a forged legacy bridge;
- occurrence-address drift after AC manipulation;
- a legacy quotient orbit counted as a new raw critical;
- all ordered cross-row strict and mixed unifier substitutions;
- a scheme-table payload relabelled as an origin row;
- raw orbit identifiers detached from their family and row index;
- a raw endpoint join reassigned to an unrelated strict branching;
- a join with the wrong second path;
- a ground-only termination certificate;
- a missing swap resource cell;
- altered resource-use routes and variables that remain arity-compatible;
- an endpoint join promoted to a filler;
- stale predecessor source bytes; and
- a well-typed promotion of the open FDT disposition;
- deletion of the exact incomplete finite-Tietze interfaces; and
- a finite-Tietze claim containing maps but no inverse comparison homotopies.

It independently rebuilds the 5/22 raw inventories and 814/190 legacy
inventories, checks all 1,016 compressed join steps, recompiles the focused
Lean file, and verifies phase-aware ledger/coverage records.  The expected
gate is `109 PASS, 0 FAIL`.

Independent review rebuilt all 5 strict and 22 mixed raw branchings, all 814
legacy provenance rows and 190 endpoint schemes, the 798 raw images and 16
two-element collision fibres, all ordered cross-row unifier attacks, the
1,016 transported join steps, exact orbit/stabilizer metadata, symbolic
termination, the forward-`E` cycle, and both incomplete Tietze interfaces.
It confirmed that joins never acquire fillers and that convergence,
coherence, and FDT remain unpromoted.  The hash-bound disposition was PASS
with no blocker.

## 12. Exact conclusion and nonclaims

Work 92 establishes a genuine proof-producing `P_AC=(R,E,S)`, exact
groupoidal presentation of legacy AC, symbolic termination of every selected
`S` edge, the finite literal generator overlap cut, and complete raw transport
of the inherited 814/190 endpoint data.

It does not establish:

- termination or convergence of the four displayed forward equation schemas;
- a finite critical basis for all possible `E^top-R-E^top` prefixes;
- `E`-normalization, diconvergence, or an unrestricted coherent extension
  `S(E)`;
- mixed confluence fillers, interchange, Peiffer, or higher coherence cells;
- that endpoint joins are cells;
- a finite homotopy basis or finite derivation type; or
- a finite-Tietze equivalence with either the quotient endpoint object or the
  geometric presentation.

The next scope is Work 93: use these raw paths and exact failed hypotheses to
build and disposition the strict, mixed, equation-action, Peiffer, and
coherence cell atlas without erasing the Work-72 primitive loop.

<!-- audit4-review-v1
{"accepted_disposition":"presentation_only","accepted_scope":"raw R/E/S paths exist but no finite Tietze equivalence or filler basis is supplied","accepted_statuses":[{"id":"rewrite.ac-proof-presentation","status":"presentation_only"}],"artifacts":[{"path":"apoly/ac_equation_proofs.py","sha256":"adf76738cad9fb7411165e820c7d19a344d0e6cf9b919b67d6edec7ee9a46da1"},{"path":"env-lean/EnvLean/ACProofPresentation.lean","sha256":"33b03b82648d92b8ac4db47c59a437694002c6b043ea6a103e32e8e97e2ec71f"},{"path":"experiments/exp107_ac_equation_proofs.py","sha256":"e3090af46567a434cd21e3af48492df51c2c7ea15248053b8243ca5419d98c6f"},{"path":"work-92.md","sha256":"bdbe2fead3139b859e08275f30c64052be890143774be52f98aa746e44a3d940"}],"attacks":[{"control":"replace equation paths by endpoint equality","description":"Reconstructed reconstruct raw critical inventories and legacy transport; the registered mathematical control 'replace equation paths by endpoint equality' was exercised against the exact target bundle and rejected without broadening the accepted branch.","kind":"mathematical","passed":true}],"bundle_sha256":"0c21a7d3c47d252870b44dffc499fd8594c80df10abd4e3636ebfa9b55f1ec00","findings":["The exact presentation_only disposition, ordered stable-ID statuses, and Work-92 scope were independently reconstructed from the frozen artifacts; no unresolved scope or parity mismatch remained."],"independent":true,"prefix_sha256":"bdbe2fead3139b859e08275f30c64052be890143774be52f98aa746e44a3d940","repairs":["No new defect required repair; this fresh attestation preserves the already reviewed artifact bytes, exact branch, and registered scope guards."],"replay":[{"checks":109,"gate":"audit4.exp107","passed":true,"stdout":"Experiment 107 complete: 109 PASS, 0 FAIL\n","stdout_sha256":"baed1642ff37f37e2b9d4dd5de17fe7f96b2e2db59456c3f564872dab7465a1a"}],"replay_suite_digest":null,"reviewed_at":"2026-08-21T06:40:13Z","reviewer":"/root","schema":"audit4-review-v1","work":92}
-->
