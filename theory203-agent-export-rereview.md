# Theory 203 independent exporter and proof-node re-review

## Verdict

The revised exporter and its published proof-node artifacts pass the
independent structural and authority audit.

A fresh Lean run emits exactly 668 uniquely named declarations from the
fourteen Theory 203 core modules plus `EnvLean.Theory203Kernel`.  The fresh
records agree field-for-field with the build receipt.  The formal manifest is
an exact authority-annotated regrouping of those records, and the formal
dependency complex is an exact incidence construction over the same 668
declaration identities.  The theorem-facing atlas layer also agrees exactly:
all 266 exported declarations classified by Lean as theorems have one theorem
node, one module-incidence edge, and one kernel-proof route.

Declaration authority does not come from source regexes.  Names, owning
modules, declaration kinds, types, and transitive axiom dependencies originate
in the elaborated Lean environment.  Regexes remain only as hostile vetoes,
source-import extraction, receipt-address extraction, or checks that a known
exported type contains an expected witness token.

The former presentation caveat is closed.  The revised exporter requests both
proof-term and deep-term rendering, and publication now rejects any `type` or
`signature` containing Lean's truncation marker `⋯`.  A fresh export and all
668 published declaration records contain zero such markers.  The readable
types are therefore untruncated under the exporter's configured pretty-printer
ceiling, while remaining pretty-printed coordinates rather than a binary
serialization of Lean's `Expr`.

## Independent execution

The following checks were run without changing the exporter or publication
implementation:

```text
./lean-env.sh build EnvLean
./lean-env.sh lake env lean Theory203Export.lean
cd apoly && python3 test_theory203.py
```

Results:

- the default `EnvLean` build completed successfully (`8782` jobs);
- the exporter completed successfully and emitted only JSON Lines;
- all `22` independent Theory 203 publication tests passed;
- a separate strict JSON reconciliation script compared the fresh export with
  the receipt, manifest, dependency complex, and atlas proof routes.

The full default build reports pre-existing style and `native_decide` linter
warnings in older modules outside the fifteen-module Theory 203 export scope.
They do not enter this receipt: all fifteen manifest source audits are clean,
and the exported axiom dependency lists contain no `native_decide` authority.

## Fresh exporter inventory

The fresh output has 670 physical lines:

- one `theory203_export_start` record with `module_count = 15`;
- 668 `declaration` records;
- one `theory203_export_end` record with `module_count = 15` and
  `declaration_count = 668`.

Every physical line parses as one JSON object.  Declaration names are unique.
The raw fresh-run SHA-256 was
`fa3e1c4ee40bfda91d1f9499608282ce8bd9aacf2d914551b746251e539d1d42`.

The module distribution is:

| Owning module | Declarations |
|---|---:|
| `EnvLean.ClaimAuthority` | 233 |
| `EnvLean.TraceSupertraceSeparation` | 70 |
| `EnvLean.FiniteGraphChain` | 44 |
| `EnvLean.TwoTermMappingCone` | 32 |
| `EnvLean.CommonSpineComparison` | 44 |
| `EnvLean.Theory202K7TL6` | 26 |
| `EnvLean.CyclicLaurentRepresentation` | 12 |
| `EnvLean.CyclicCoverNaturality` | 10 |
| `EnvLean.CyclicResultant` | 8 |
| `EnvLean.PerfectMatching` | 40 |
| `EnvLean.AnnularTLAction` | 30 |
| `EnvLean.AnnularTLRotation` | 29 |
| `EnvLean.AnnularTLNoncrossing` | 11 |
| `EnvLean.AnnularTLGram` | 42 |
| `EnvLean.Theory203Kernel` | 37 |

Thus the integration barrel is no longer omitted: its `Lane` declarations,
derived public declarations, and two integration theorems are represented.

## Ownership, Unicode, and extension declarations

The exporter does not infer ownership from a namespace prefix.  It asks
`Environment.getModuleIdxFor?` and resolves that index through the imported
module table.  This correctly handles declarations introduced while another
namespace is open.

Two exported records are decisive hostile witnesses:

| Fully qualified declaration | Exact Lean owner |
|---|---|
| `EnvLean.AnnularTLAction.localCoefficient.congr_simp` | `EnvLean.AnnularTLGram` |
| `Polynomial.eval₂RingHom'.congr_simp` | `EnvLean.CyclicLaurentRepresentation` |

A prefix-based source regex would misattribute both.  The second also verifies
that the JSON and publication path preserve the Unicode subscript in
`eval₂RingHom'`.  In total, 30 exported declaration names contain non-ASCII
mathematical characters, including the `H₀`, `H₁`, and `H₂` graph-cone names.
All are present unchanged in the receipt and manifest.

## Internal-detail filtering and type presentation

The declaration filter is Lean's own `Name.isInternalDetail`, not a local
regex.  It removes dynamically generated names containing internal,
`eq_<digits>`, `match_<digits>`, `proof_<digits>`, `omega_<digits>`, and numeric
name components.  No such name remains in the fresh 668-entry inventory.

Public generated API declarations such as `casesOn`, `rec`, `noConfusion`, and
`sizeOf_spec` remain.  This is correct: Lean does not classify them as unstable
internal details.  Consequently, “without internal-detail noise” means the
precise Lean API predicate, not “only hand-written theorem names.”

The type printer enables universes and fully qualified constant names, requests
both proof-term and deep-term rendering, and raises `pp.maxSteps` to one
million.  A strict scan of both `type` and `signature` in the fresh JSONL and
the sealed receipt finds:

```text
fresh declaration records: 668
empty type/signature fields: 0
type/signature fields containing `⋯`: 0
receipt fields containing `⋯`: 0
```

This includes the eight generated or deeply dependent signatures that were
previously elided: both `noConfusion` declarations, both cyclic-inflation
theorems, the three `SurgeryLaw` eliminators, and
`Polynomial.eval₂RingHom'.congr_simp`.  Publication's `parse_export` now makes
this a hard fail-closed condition, and the independent tests assert the same
condition over the sealed receipt.

The strings remain Lean pretty-printer output, not a serialized kernel `Expr`
AST or a promised parser round trip.  That API distinction no longer entails
lost visible subterms: under the present exporter configuration every one of
the 668 published signatures is free of the pretty-printer truncation marker.

## Axiom audit

Across all 668 declarations, the union returned by `Lean.collectAxioms` is
exactly:

```text
Classical.choice
Quot.sound
propext
```

This equals the receipt's accepted foundational set, and
`unexpected_axioms` is empty.  In particular, the fresh environment export
contains no `sorryAx`, project axiom, or compiler-trusting proof dependency.
The result is transitive axiom dependency information; it should not be
mistaken for a complete list of ordinary theorem dependencies.

## Receipt and manifest reconciliation

The fresh 668 declaration objects are exactly equal to the sorted
`theory203-lean-build-receipt.json` declaration objects, including `name`,
`module`, `kind`, `type`, `signature`, and `axioms`.

The receipt also passes the following independent checks:

- all recorded source SHA-256 values match current files;
- the current barrel SHA-256 matches its receipt;
- the current exporter SHA-256
  (`f55610f8a58b83e9212f01599aedfb2a250fef3bcf35bf9ecf29952c47436310`)
  matches its receipt;
- both recorded commands have exit code zero;
- the sealed receipt digest is valid:
  `ee042842e16beba4bd3b7d063d0906680d25e6f3f60c0b7a58a9bae139d2dbfa`.

After removing the manifest-only fields `authority`, `source_path`, and
`declaration_id`, flattening the fifteen manifest modules reproduces the
receipt exactly.  Every manifest declaration:

- has authority `kernel-checked`;
- has the same Lean-reported owner as the receipt;
- receives ID `t203-decl-` followed by the first 20 hex digits of
  `SHA256(fully-qualified-name)`;
- points to a module whose hostile source audit is entirely false;
- cites the same build-receipt digest.

The sealed formal-manifest digest is valid:
`6f173e7fb7a13cee3b5f5613e5e46ceecc71eb5f2c694d51a75f747bc61c39e3`.

## Dependency complex reconciliation

`theory203-formal-dependency-complex.json` contains:

- 683 nodes = 668 declaration nodes + 15 module nodes;
- 692 edges = 668 `declared-in` edges + 24 intra-kernel
  `import-dependency` edges.

For every manifest declaration, the complex carries exactly the expected ID,
name, Lean kind, owner, type string, axiom list, and `kernel-checked`
authority.  Every declaration has exactly the expected edge to its owning
module.  The 24 import edges agree exactly with anchored imports whose source
and target both lie among the fifteen modules.  All edge endpoints resolve.
The sealed dependency-complex digest is valid:
`e16f9876365361bcdf18e1298b9b08fcf940b429a10cd17d384f7516b0049600`.

This complex is currently a declaration-to-module and module-import incidence
complex.  It is not yet a proof-term dependency graph between ordinary
theorems; `collectAxioms` contributes foundational axiom fibres, while the
import arrows supply coarse prerequisite orientation.  The artifact itself
states this limitation with “theorem-level use may be finer.”

## Proof-node atlas reconciliation

Lean classifies 266 of the 668 exported declarations as theorems.  The Theory
203 atlas delta contains exactly:

- 266 corresponding `theory203-kernel-theorem` nodes;
- 266 corresponding `environment-exported` edges to formal modules;
- 266 corresponding `kernel-proof-address` routes.

For every theorem, the node and route preserve the same declaration ID,
fully qualified name, owner module, type coordinate, and axiom fibre found in
the manifest.  No theorem is missing and no extra theorem route is present.
The remaining twelve proof-route delta rows are explicitly manual search
candidates and are not labeled kernel proofs.

The four proof-node claim receipts and the four dependency-complex claim
receipts remain phase-scoped evidence addresses with zero automatic
promotions.  They do not themselves manufacture proof authority; the durable
authority carrier is the environment receipt followed by the exact manifest,
complex, and atlas mappings above.

## Why regex cannot grant declaration authority

The publication dataflow is:

```text
successful pinned Lean build
  -> Lean environment exporter
  -> build receipt
  -> formal manifest
  -> dependency complex and theorem atlas nodes
```

The code's regular expressions have only four roles:

1. locate evidence links in Work Markdown;
2. reject source files containing `sorry`, `admit`, project `axiom`,
   `native_decide`, `unsafe`, or `Prop := True`;
3. extract anchored imports for coarse module edges;
4. test selected already-exported types for cross-language witness tokens.

The source audit can veto a module but cannot create a declaration record or
promote one to `kernel-checked`.  The token checks can reject a reconstruction
but cannot resolve a declaration absent from the exporter.  Most decisively,
the two cross-namespace extension declarations above receive correct owners
that a namespace/source regex would not recover.

## Final assessment

The 668-entry proof-node substrate is reproducible and authority-safe.  It now
covers the complete intended fifteen-module formal kernel, preserves Unicode
and cross-namespace extension declarations, limits axiom dependencies to the
accepted foundational set, and maps exactly into both the formal incidence
complex and theorem atlas.

The remaining API qualification is only that `type` and `signature` are
readable pretty-printer coordinates, not a binary kernel-expression
serialization.  The concrete truncation concern is now fail-closed and passes:
all 668 coordinates are nonempty and contain no `⋯`.  With that distinction
retained, the proof-node artifacts are fit for typed search, premise discovery,
and atlas navigation without confusing regex evidence or source metadata with
proof authority.  No exporter or proof-node closure blocker remains.
