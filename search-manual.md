# Theory425 opening: current search and commitment routing

The opening configuration is `theory425-opening-search-current-v1.json`. The mathematical recipes below use their frozen Theory424 configuration and reviewed data. Current commitment checks include the new logical ledger segment:

```sh
python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope campaign-code/theory425/root/execution-scope-v1.json
python3 -B apoly/reviewed_frontier_qualified.py --config theory425-opening-search-current-v1.json info
```

The physical `discovery-frontier/commitments-v1.jsonl` is an immutable historical segment. `discovery-frontier/commitments-current-v1.json` selects the current segmented stream. The legacy checker only reads its historical physical prefix. This opening changes documentation and commitment transport; it adds no mathematical atlas entry or service.

# Search operator manual — Theory424 reviewed frontier

The configured native frontend remains `apoly/current_atlas_search_417.py`. The immutable configuration is `theory424-search-current-v1.json`; the current alias is `search-current.json`. Theory424 adds 89 scoped written records and 3 separately callable services, giving 311 registered services. Source retains 427 rules and 439 interfaces; the admitted native union retains 436 rules and 443 interfaces. Automatic promotions remain zero. Written mathematics, checked instances and native constructions retain separate authority.

## Current written retrieval

Use exact current record IDs and literal receivers. Search results rank candidates; root mathematical admission remains separate.

```bash
python3 -B apoly/reviewed_frontier_qualified.py --config theory424-search-current-v1.json info
python3 -B apoly/reviewed_frontier_qualified.py --config theory424-search-current-v1.json query t424-root-77 --limit 1
python3 -B apoly/reviewed_frontier_qualified.py --config theory424-search-current-v1.json query t424-root-89 --limit 1
python3 -B apoly/reviewed_frontier_qualified.py --config theory424-search-current-v1.json query t424-geometry-19 --limit 1
python3 -B apoly/checked_source_service_qualified.py --config theory424-search-current-v1.json list --query t424
python3 apoly/corpus_card_search.py "Pham cycles" --library literature/october-2026-high-value --limit 2
```

A top-k miss remains bounded by the query, visible library and budget. Reviewed queries have a 4096-character cap. Corpus queries must be nonempty, at most 1000 characters, with limits 1–16. Source evidence is version pinned; the poly-assist mirror remains read-only.

## Separately callable current checks

All 308 inherited service rows retain their exact bytes and mandatory receiver qualifications. The three new services have zero native Source ports. The current guarded service contracts are:

| Service | Declared receiver |
|---|---|
| `t424-c49-cycle-checked-v1` | Integral cycles in the actual C49 geometric98 basis; order18 deck action |
| `t424-octic-period-checked-v1` | Actual smooth-octic positive-rho tail cycle, k=0,1,2 |
| `t424-cubic-inverse-checked-v1` | Original four-quadrics chart with the retained21-monomial marking |

```bash
python3 -B apoly/checked_source_service_qualified.py --config theory424-search-current-v1.json execute t424-c49-cycle-checked-v1 --input campaign-code/theory424/runtime/requests/c49-cycle-valid-v1.json
python3 -B apoly/checked_source_service_qualified.py --config theory424-search-current-v1.json execute t424-octic-period-checked-v1 --input campaign-code/theory424/runtime/requests/octic-period-valid-v1.json
python3 -B apoly/checked_source_service_qualified.py --config theory424-search-current-v1.json execute t424-cubic-inverse-checked-v1 --input campaign-code/theory424/runtime/requests/cubic-inverse-valid-v1.json
```

Each command uses its literal `Theory424CheckedServiceRequest-v1` request envelope and current pinned dependencies. Inspect both dispatcher status and the nested mathematical result. Duplicate or unknown fields, Boolean integers, nonfinite values, wrong receivers and unsupported mathematical inputs reject or return an explicit guarded refusal. Core dispatcher tests use actual temporary caller inputs; final public frontend validation is separately recorded after root registry admission and alias activation. Replaying a checked instance adds no independent mathematical family.

## Current frontier and source accounting

The [root mathematical adjudication](campaign-code/theory424/root/mathematical-adjudication-v1.md) and [exact selected records](campaign-code/theory424/root/selected-records-input-v2.json) state current results, guards, original receiver boundaries and residuals. The written library contains 3910 records: 3665 scoped results and 245 pending questions. The [source context](theory424-source-context-manifest-v1.json) and [discovery backlog](theory424-discovery-backlog-v1.json) retain exact predecessor source arrays and all current producer/consumer mappings. Identity counts and repeated consumer receipts are not independent execution credit.

Theory425 is open as campaign 2 of the active Theory424–427 goal. Its complete execution scope is `campaign-code/theory425/root/execution-scope-v1.json`, retaining all89 tests and their complete inherited obligations. Published mathematical search still uses reviewed Theory424 evidence. The remaining campaigns and aggregate review are required before goal completion.

## Search and trajectory authority

The current experiment freezes questions before new producer annotation and compares unannotated temporal and whole-lineage holdouts with explicitly informed annotations under an equal cap of three contract checks and zero constructors per routing episode. Eighty routing traces quotient fourteen cases across six annotated producer families. Three shared service executions remain separate from routing and are counted once. Training effective sample size is zero; no learned model, reinforcement, return conditioning or default replacement is admitted. See the [current role map](campaign-code/theory424/runtime/publication-role-map-v1.json) for exact search, model-card, trace and evaluation pins. A bounded no-path reopens after a changed receiver, guard, producer or visible registry.

The inherited native components and their qualified policy routes remain pinned by the current configuration. Historical native commands and interpreter requirements are documented in the [Theory423 manual](theory423-search-manual-v1.md); native execution is reviewed separately from the current checked-service calls. No native execution receipt follows from written retrieval or a service result.

## Optional current producer diagnostic

This manually annotated registry ranks exact receiver/output contracts. Its six
new cards cost at least31 semantic decisions. Before annotation, the frozen
registry recovered no complete targets and one partial among six fresh questions;
after annotation it recovered five local targets and one partial. These informed
results do not establish learned generalization or change the default backend.
The qualified written backend supplies the final admitted statements and guards.

```bash
python3 -B campaign-code/theory424/runtime/query_current_v1.py --receiver actual-C49-geometric-basis-v2 --target integral-cycle-intersection-and-deck 'integral cycles intersection deck' --limit 4
python3 -B campaign-code/theory424/runtime/query_current_v1.py --receiver actual-octic-positive-rho-tail-cycle --target closed-scaled-periods 'closed geometric period branch' --limit 4
```

## Current native execution

For explicit415/416/417 native requests, the reviewed minimal view contains only
the five regular verification files plus its manifest. The unmodified policy
wrapper verifies them and executes the live repository with the exact interpreter
and admission guards. This preparation does not support the historical Source
or historical info routes; it does not substitute for their dependency closure.

```bash
python3 -B campaign-code/theory424/review-publication-final/prepare_native_view_v1.py --directory ../poly_complex-theory424-search-view --config theory424-search-current-v1.json
python3 apoly/policy_bound_search_417.py run --directory ../poly_complex-theory424-search-view -- native --given campaign-code/theory417/runtime/native/public-ready-given-v2.json --request campaign-code/theory417/runtime/native/public-ready-request-v2.json --goal campaign-code/theory417/runtime/native/public-ready-goal-v2.json --execute --reviewer Theory424-public-operator --evidence theory424-search-current-v1.json --max-steps 2 --checker-budget 2
```

Keep publication frozen while this disposable view exists, do not edit its shared
files, and remove it after use. Historical policy bytes are verification data;
the live repository instructions remain controlling. The final public receipt
records actual execution and cleanup.
