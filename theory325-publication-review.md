# Theory325 — independent publication and default-route review

Reviewer `/root/t325_relative_corpus`, on root's explicit bounded review
assignment. This is a read-only review of main-owned scripts and metadata;
the reviewer does not execute publication, modify those scripts, change
search defaults, or promote mathematics. `automatic_promotions=0`.

## Initial script review, before specification/main/config exist

Status: **script-level checks pass conditionally; publication metadata is
not yet reviewed or approved**. At this inspection the publication
specification, main integration, current configuration, manual snapshot,
native-probe receipt and runtime-dependency closure were not available.
`theory325_services.py` deliberately still had `DEPENDENCY_SHA='PENDING'`,
which rejects executable native calls. Root will request a final metadata
pass before publication; that pass must be appended below, not inferred
from this initial review.

Inspected SHA256 pins:

| Artifact | SHA256 |
|---|---|
| `apoly/theory325_publish.py` | `9fb86329f0473aefeb5c8ef1fe37491db55beb3bd53ebec8a0813f9026a4c470` |
| `apoly/theory325_live_search_current.py` | `a37d1c2e238b94d605a34deaeee41a6be4b6e9b13a42549a43ab9eb9a677a6cc` |
| `theory325-baseline.json` | `1e7c19cd7e40c82669b23308a810284053e0365734b48cad371a63830a012e48` |
| `apoly/theory325_interfaces.py` | `1030a569bc08b5c5d04b73f071d71e1a4c6cd080f202efaa754f4147b0fd846d` |
| `apoly/theory325_services.py` | `179d0270e2efa0c3bb09638bb60211bb0c843e74a0e90ba848f0445d09391b31` |
| `apoly/theory325_search.py` | `ec38ae1f109bedb2b7dcb483dfb0872970211efce929d4eda0ac48024f1cc157` |

The targeted read also covered the inherited serializer/materializer,
live issuance/run checks, native-capacity composition, current CLI
configuration dispatch and Theory324 v2 manifest headers. It did not
replay or rematerialize the entire old atlas, rerun old mathematical
services, or materialize the full source-memory index.

### Parent versions and append-only prefixes

`PARENT` is read from the frozen Theory325 baseline, not inherited from
the Theory324 Python class's historically older CURRENT constant. Its
three relevant paths are exactly

    atlas-deltas/theory324/atlas-v2/manifest.json
    atlas-deltas/theory324/grammar-manifest-v2.json
    theory324-coordinate-delta-v2.json

The publisher materializes those explicit paths; each atlas target
collection is `old[collection]+new[collection]`, with delta ordinals
starting at its old length. It checks unique record IDs and edge endpoint
membership. Grammar ordinals start at the reconstructed parent's full
length45229, with new P-addresses beginning at P45230. The coordinate
parent points to the v2 JSONL and count1102. Work40650 follows the
parent's final work40649. These are the intended parent prefixes, with
no observed v1 fallback in the new publisher.

All proposed output collisions are checked before any install; the
inherited `install` additionally refuses different contents at an
existing path. Re-materialization checks the published target semantic
digest afterward. This is append-only publication, not deletion or
rewriting of the parent's evidence. No publisher invocation was made
during this review.

Two preflight hardening gaps were reported to root, not silently fixed:

- The script uses the baseline's paths but does not itself compare their
  current hashes to `baseline.pins`. Parent materialization verifies
  internal manifest/segment integrity, but that is distinct from proving
  the parent manifest has not been replaced since the campaign freeze.
  The final preflight must explicitly compare the baseline parent pins.
- Coordinate shapes/axes are derived, not validated; all rows receive
  `exact=True`. The final specification review must verify rectangular
  matrices, axis lengths, actual coefficients, exact versus symbolic
  quantities and declared native scope. This is not evidence that an
  incorrect coordinate has been published: no coordinate specification
  was yet present.

### Semantic authority and route distinctions

Atlas nodes are explicitly non-executable; mathematical proof routes and
residual signatures are distinct. A grammar schema is executable only
when its name matches one of the four literal interface declarations.
Every generic source/target link retains receiver guards; source
similarity is explicitly not a record-to-port binding. The four services
produce scoped analyses rather than silently discharging every residual.
The actual specification and main text remain necessary to establish
that no individual coordinate/schema exaggerates this boundary.

The hardcoded native counts265 rules and277 interfaces agree with the
parent v2 counts261 and273 plus the four new declarations. The native
catalogue remains54; no source-record census is treated as executable
native coverage. The registry remains the explicitly named stable
Theory267 reviewed record set. Those older version numbers are deliberate
dependencies, not stale current-atlas selection.

The new live constructor initializes current Theory325 paths directly and
does not invoke the inherited parent's CURRENT default. It pins all
configured data, its coordinate JSONL, annotations, native bindings and
the wrapper chain through Theory325. Its lazy source constructor receives
`self.config`, checks every returned source pin against the live boundary,
and closes the source if validation fails. Inherited run guards require
an unchanged issued envelope, unchanged pins, the independently requested
goal, explicit reviewer/evidence and checker budget. No advisory text
match becomes a native input.

`theory325_search.py` deliberately reuses the immutable Theory324 CLI
operator, whose dynamic backend comes from the requested configuration.
It does not hardcode Theory324 data. The CLI default is
`search-current.json`; currently that file still points to Theory324 v2,
as expected before activation. Final review must check the frozen new
config, live config and backend CURRENT agree after root prepares them.
Planning is default and execution requires `--execute`. CLI catalogue
use is opt-in; the historical direct Python constructor defaults
`use_catalogue=True`, a distinct API default that must not be described
as the CLI default. The retained eleven-file Theory324 chart closure is
a deliberately unchanged operator dependency, not the source atlas path.

### Pending final pass

Before publication, inspect the completed specification, main integration,
coordinate literals and labels, schema-to-service assignments, no-change
benchmark claims, default configuration/manual snapshot, runtime pins and
actual native/hostile test receipts. Rehash changed scripts and compare
all four baseline data pins. Record any discovered issue and its exact
resolution; only then append a final bounded verdict. This initial pass
alone is not an authorization or claim that publication has completed.

## Final prepublication pass on the completed inputs

Root explicitly requested this second pass after supplying the completed
metadata. Verdict: **accepted for root's publication in the reviewed
scope; no numerical, receiver-scope, parent-prefix or schema-binding
correction is required**. This is a prepublication review, not a claim
that the current CLI already runs or that the atlas has been published.
No publisher, native service, source-index constructor or CLI execution
was invoked by this reviewer in this pass.

The two initial preflight gaps are addressed. The revised publisher now
compares all baseline data files with their frozen baseline pins before
materialization, and checks coordinate axis lengths and matrix row lengths.
Those checks use assertions and require the documented non-optimized
Python interpreter. Independently, the reviewer checked all four actual
baseline data hashes and all twelve actual coordinate rows. The parent
paths remain Theory324 v2; no corrected v2 metadata is discarded.

### Exact final inputs

| Artifact | SHA256 |
|---|---|
| `apoly/theory325_publish.py` | `346e86c10cd2ab4b7af47073b8d3da275c76722e6eeaca0fecc943dc35393672` |
| `apoly/theory325_live_search_current.py` | `a37d1c2e238b94d605a34deaeee41a6be4b6e9b13a42549a43ab9eb9a677a6cc` |
| `theory325-publication-spec.json` | `403c2eb3b24bfda039b35f9464e4bbe07c53faf77ee4049fe71dee62bd568b29` |
| `theory325-main-integration.md` | `1c3905beb3ca8fd042d206a472223871e8051b0605d4ba1fda0ec55c059f179b` |
| `theory325-current-config.json` and current `search-current.json` | `a71b54f947d3e68f6afeb8c1a586071427145cf5c8a751538f164ed4d7f676d0` |
| `theory325-search-manual-snapshot.md` | `d609bb6ecda5e5a9c715ffc35926669b68b37aeb4089b5d6db469682dd0c5241` |
| `theory325-native-probes.json` | `9869ae1493141aeda144ff927f24d668e2952d21d63bb730729d8e570e6a23bb` |
| `theory325-runtime-dependencies.json` | `9986fa61ad998200c812585001fba06a2f56740ac1e7afb07859b85599e333f5` |
| `theory325-activation.json` | `929526fb4e0b2a2166fd9f7249bd66dc76b19820c7476cfb54f9004b5bff7d51` |
| `theory325-policy.json` | `70defd2edfdf61672a81971e9732dae145d19f1110d5f9d322f8d597c47a51a5` |

All698 runtime dependency entries match their current files. The
activation's dependency, review and final-service hashes match too.
Replacing the installed dependency hash in the final service by the
literal `PENDING` reconstructs exactly the previously reviewed draft
hash. Thus the activation changes only the reviewed hash placeholder;
the strict Hodge `analysis` rejection correction is preserved. These
are byte/metadata checks, not replays of698 mathematical results.

### Coordinate audit

Every published coordinate is a one-dimensional finite list with exactly
matching ordered labels. Entries are integers or exact rational strings,
not floating estimates or Boolean surrogates. The numerical scopes are:

| Coordinate | Exact values | Checked interpretation |
|---|---|---|
| cyclic-Gram | 1,1,1 | n=3, r=1; diagonal of the derived normalized fibre Gram in 1,x,x² |
| cyclic-gap-support | 0,4 | r=1 Haar Laplacian support; zero is not a spectral atom |
| log-UI-exponent | 1/2 | uniform CDF bound on r in [1/2,2], 0<lambda<1; not a positive-gap claim |
| point-diffuse-kernel | 1/3,0 | n=3 point-fibre versus Haar-integrated traces; different measures explicitly retained |
| cluster-rank | 2 | spatial bottom-cluster rank before coefficient-fibre multiplicity |
| relative-chain-profile | 1,2,1 | chain ranks of retained B, not its cohomology ranks or W-graded acyclicity |
| bar-nonlinearity | -1/4 | coefficient of se in Pbar₂(sg₀,sf₀[0]) at q=1/2 with the stated suspension signs |
| relative-log-pairing | 1 | coefficient of [b[-1]]; distinct relative/log inputs and period2*pi*i retained |
| two-fibre-Betti | 1,1,4 | H0,H1,H2 ranks of the fixed native domain; higher homology vanishes |
| component-quotient | 3,1,2 | saturated component rank, free quotient rank, and index of V+Z beta; not full K3 NS data |
| period-disk | 1/8,272/1029,1/4 | geometric period radius and exact/relaxed lower coefficients; explicitly not a regulator radius |
| Hodge-coefficient | 49/65536 | quadratic lower coefficient using the declared global-form normalization; regular extension term remains absent |

For the last two rows the reviewer independently computed, in exact
rationals,

    (4/9)*(2-(1-1/8)^(-2))*(1-2/8)/(1-1/8)=272/1029>1/4,
    (1/4)^2*(1-1/8)^2/64=49/65536.

The proof and independent Hodge review retain the missing factors pi²
and |epsilon| in the period inequality and the square in the Hodge
inequality. None of these constants is an elliptic-period evaluation or
normal-function regular-remainder certificate. Likewise assigning real
coefficient scope to the exact support endpoints and CDF exponent does
not turn a finite spectral sample into the continuum proof.

### Specification, authority and operational receipts

The specification has28 fine-grain work addresses,14 schemas and12
coordinates, with all component/work source paths present. The four
executable schema name/input/output triples exactly match the four
literal SPECS; the other ten remain non-executable mathematical schemas
with explicit premises. Their guards distinguish actual common domains,
outer gaps, relative/noncommutative products, finite bar length, external
log modules, geometric period disks and unproduced normal-function data.

The predicted work range is40650–40677. The parent grammar prefix45229
plus14 gives45243 declarations; coordinate count1102 plus12 gives1114.
The native265/277 and catalogue54 counts match the actual probe metadata.
Append-only target construction and parent ordinals remain as checked
above; their final serialized materialization still belongs to root's
publication/validation step, not this read-only review.

The native receipt contains seven `constructed` analyses, each charging
one checker call; eight malformed/coefficient hostiles return
`no-certificate`, and the zero-budget hostile returns `budget-stop`
with zero checker calls. The regulator analysis explicitly keeps
`effective_regulator_radius_supplied=False`,
`geometric_period_radius_is_regulator_radius=False`, and
`numeric_regulator_nonzero_certified=False`. A constructed analysis is
therefore not a constructed regulator value. These are inspected existing
receipts, not fresh executions by this reviewer.

The20 policy episodes are7 constructed analyses +9 hostile/budget cases
+4 post-proof sketches. They retain four grouped origins, unknown
effective statistical sample size, no measured learned gains/holdouts,
closed readiness, and no training or weights. Main integration and the
conditioned halo retain all15 broad open gates and the narrower historical
Theory271 condensed results. No source proximity, duplicated receipt,
finite coordinate or review agreement is used as automatic promotion.

### Publication still required before declaring the route operational

The publisher CURRENT, backend CURRENT, frozen config data and live
`search-current.json` now agree exactly on the intended Theory325 paths.
At this prepublication read, those atlas/grammar/coordinate target files
do **not** yet exist; only the stable registry exists. Thus the new live
pointer is staged ahead of materialization. This fact was explicitly
reported to root. It is not evidence of successful current-CLI execution
and must not be left as the campaign's finished state.

Root must publish the checked data, exercise the actual maintained CLI
against those paths, and freeze its successful/hostile validation receipts
before closure. The manual's declared counts and route are consistent with
the reviewed specification; its references to final CLI receipts remain
forward obligations until that validation runs. This final prepublication
verdict identifies no additional mathematical or metadata blocker to that
root-owned step. No publication or root-file mutation was performed by the
reviewer. `automatic_promotions=0`.
