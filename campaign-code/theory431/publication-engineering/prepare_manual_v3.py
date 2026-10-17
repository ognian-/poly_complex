"""Prepare431 operational documentation from the frozen430v2 authority boundaries."""
from common_v1 import *
from campaign_config_v1 import *

def prepare():
 require_calibrated();s=Store();baseline=s.read(BASELINE_CONFIGURATION);oldmanual=pin('theory430-search-manual-v2.md');s.observe(oldmanual)
 contracts=s.read(OWN+'service-inputs-v3/candidate-service-contracts.json')['services'];need(len(contracts)==14,'Fourteen calibrated contracts required')
 table='\n'.join('| `'+r['id']+'` | `'+r['positive']['path']+'` | `'+r['changed']['path']+'` |'for r in contracts)
 text=HEADER+'\n'+table+'\n'+FOOTER
 manual=write_owned(OWN+'manual-input-v3.md',text.encode(),True)
 recipes=[]
 def add(name,args,purpose):recipes.append(dict(name=name,argv=args,expected_returncode=0,purpose=purpose,execution_required_after_root_admission=True))
 cfg=['--config','theory431-search-current-v1.json']
 add('reviewed-info',['python3','-B','apoly/reviewed_frontier_qualified_428.py',*cfg,'info'],'Current admitted written totals and qualifications')
 for ident in ['t431-root-DGR-explicit-flex-elliptic-maps','t431-root-C49-full-three-torsion-and-quaternion-cover','t431-integral-marking']:
  add(ident,['python3','-B','apoly/reviewed_frontier_qualified_428.py',*cfg,'query',ident,'--limit','1'],'Exact current receiver and retained residual')
 add('combined-info',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_428.py',*cfg,'info'],'Pinned Sage combined information operator')
 add('combined-reviewed-query',['python3','-B','apoly/current_atlas_search_qualified_428.py',*cfg,'query','t431-root-plane-integral-pairing-Smith','--reviewed-only','--limit','1'],'Reviewed-only avoids changed historical Source owner policy')
 add('corpus-query',['python3','-B','apoly/corpus_card_search.py','elliptic flex quaternion','--library','literature/october-2026-high-value','--limit','2'],'Bounded retrieval only; read-only source mirror')
 add('service-list',['python3','-B','apoly/checked_source_service_context_429.py',*cfg,'list','--query','t431'],'Fourteen exact admitted services with contract guards')
 byid={r['id']:r for r in contracts}
 for ident in ['t431-DGR-flex-map-constructor-checked-v1','t431-actual-canonical-theta-products-v1']:
  add(ident,['python3','-B','apoly/checked_source_service_context_429.py',*cfg,'execute',ident,'--input',byid[ident]['positive']['path']],'Actual public invocation with admitted context')
 add('pipeline-useful-partial',['python3','-B','apoly/checked_source_service_context_429.py',*cfg,'execute','t431-DGR-map-period-pipeline-checked-v1','--input',D+'trajectory/requests/partial-budget.json'],'Outer checked retains child REFINE and partial_construction')
 add('commitment-ledger-validate',['python3','-B','campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py','validate'],'Canonical logical ledger; no legacy mutation')
 rp=write_owned(OWN+'manual-cli-recipes-v3.json',dict(schema='Theory431ManualRecipes-v1',recipes=recipes,manual=manual,actual_public_execution_pending=True,authority='Prepared documentation only; root review and actual staged configuration execution required',automatic_promotions=0))
 s.finish();return write_owned(OWN+'manual-preparation-v3.json',dict(schema='Theory431ManualPreparation-v1',manual_input=manual,cli_recipes=rp,predecessor_manual=oldmanual,predecessor_configuration=pin(BASELINE_CONFIGURATION),service_contracts=pin(OWN+'service-inputs-v3/candidate-service-contracts.json'),implementation=pin(OWN+Path(__file__).name),expected_counts=dict(written=4212,scoped=3966,pending=246,services=400,new_records=39,new_services=14,native_rules=436,native_interfaces=443),root_admission_required=True,public_execution_required=True,automatic_promotions=0))
HEADER='''# Current atlas search after Theory431

The immutable configuration is `theory431-search-current-v1.json`; current aliases are `search-current.json` and `search-manual.md`. Written retrieval contains {total} records: {scoped} scoped results and {pending} pending questions. Theory431 adds {new_records} guarded scoped records. Shared constructions and repeated consumer applications are grouped by the explicit root family adjudication; they are not independent statistical lineages.

There are {services} separately callable services, including {new_services} additions. Native436 rules/443 interfaces and Source427/439 retain their historical authority. Written retrieval, checked instances and native constructors remain distinct; `automatic_promotions=0`.

## Written discovery

```bash
python3 -B apoly/reviewed_frontier_qualified_428.py --config theory431-search-current-v1.json info
python3 -B apoly/reviewed_frontier_qualified_428.py --config theory431-search-current-v1.json query t431-root-DGR-explicit-flex-elliptic-maps --limit 1
python3 -B apoly/reviewed_frontier_qualified_428.py --config theory431-search-current-v1.json query t431-root-C49-full-three-torsion-and-quaternion-cover --limit 1
python3 -B apoly/reviewed_frontier_qualified_428.py --config theory431-search-current-v1.json query t431-integral-marking --limit 1
bash campaign-code/theory361/run-python.sh apoly/current_atlas_search_qualified_428.py --config theory431-search-current-v1.json info
python3 -B apoly/current_atlas_search_qualified_428.py --config theory431-search-current-v1.json query t431-root-plane-integral-pairing-Smith --reviewed-only --limit 1
python3 -B apoly/corpus_card_search.py "elliptic flex quaternion" --library literature/october-2026-high-value --limit 2
```

The retained428 frontends consume the explicit431 configuration. Actual and original receiver fields project independently only when explicitly admitted and nonempty. Historical fields, evidence, original predicates and residuals survive. Completed local operands supersede only their precise obsolete missing clauses.

Exact-ID retrieval validates digests, admissions and current qualifications. General-text and unknown-ID searches remain bounded retrieval. A no-path result is bounded by the pinned atlas, grammar, visible slice, query and budget. Combined `info` uses the pinned Sage launcher. Combined queries without `--reviewed-only` retain the historical Source owner check and refuse the changed live `AGENTS.md`. Native417 info/query do not implement the current reviewed metadata contract.

Reviewed queries have a4096-character cap. Corpus queries must be nonempty, at most1000 characters, with limit1–16. The `../poly-assist` mirror is read-only. Retrieval and source reading alone do not certify execution or mathematical transfer.

## Separately callable checks

Use each supplied request literally. All new services except the canonical theta service require their exact JSON `schema` field. The theta request must omit that field: its named input contract is metadata, and its literal `input_schema` is null. An explicitly supplied null or invented schema is rejected. The exact theta receiver remains mandatory.

Integral services bind their exact operation and receiver. Root services bind their exact DGR curve receiver and run under the pinned Sage launcher. The wrapper preserves child JSON and accepts only each declared output schema and status. The DGR pipeline additionally permits a useful `REFINE` result, retaining its constructed maps and missing operand. An outer `checked` receipt means the check ran; it does not turn that partial result into a completed construction.

Public timeouts remain within the retained300-second ceiling. Each integral/history child is limited to280 seconds with20 seconds for its wrapper, refining the source-declared360-second ceiling. A timeout is a bounded execution stop and does not establish a mathematical obstruction.

Caller bytes and repository dependencies are checked before and after execution; analytic children also check their pinned read-only mirror dependencies. These checks do not certify atomic snapshots or A-B-A mutation history.

| Exact service ID | Positive request | Changed request |
|---|---|---|
'''
FOOTER='''
```bash
python3 -B apoly/checked_source_service_context_429.py --config theory431-search-current-v1.json list --query t431
python3 -B apoly/checked_source_service_context_429.py --config theory431-search-current-v1.json execute t431-DGR-flex-map-constructor-checked-v1 --input campaign-code/theory431/root/requests/dgr-flex-positive-v1.json
python3 -B apoly/checked_source_service_context_429.py --config theory431-search-current-v1.json execute t431-actual-canonical-theta-products-v1 --input campaign-code/theory431/geometry/requests/theta-positive-v1.json
python3 -B apoly/checked_source_service_context_429.py --config theory431-search-current-v1.json execute t431-DGR-map-period-pipeline-checked-v1 --input campaign-code/theory431/trajectory/requests/partial-budget.json
```

Every checked-service execution includes `admitted_service_context` with the exact admitted contract hash, registry/admission pins, guards and evidence. Read this context together with the preserved child output. In particular, inherited finite entropy calculations using ordinary trace rho require density81rho for normalized M81 trace, including the perturbation. Candidate child provenance flags do not replace root registry admission. The historical service-correction table retains exactly its two inherited correction rows; current service guards live in admitted contracts and execution context.

The DGR flex service constructs degree-three maps on four retained smooth genus-four curve fibres, including the exceptional flex chart. The CM trace service and pipeline retain the principal algebraic sixth-root branch and differential normalization. Published original-to-Prym H1 comparisons do not identify the DGR surface embedding, its O(D) polarization, a literal Jacobian cycle marking or the old punctured product. Full section-ring and conductor statements retain their source-conditioned embedding hypotheses. The C49 quaternion cover still needs explicit deck lifts and the full integral98 marking.

Canonical theta products use the actual h2 semicharacter and cyclic9 descent at tensor powers1 and2. Conversion into rational Weierstrass equations and field descent remain pending. Octic surface union equations and cycle relations do not identify the individual old CM coefficients. The CM15 tensor projector supplies an actual rational correspondence with H31/H13 types, not the desired H22 cycle. The plane Smith invariants belong to the coefficient-pairing presentation; they do not prove ambient H4 torsion or integral saturation.

The finite recorder service preserves `child_output.result.original_result.status`, including `REFINE` and `REJECT`, beneath its completed wrapper and recorder checks. It supplies neither a physical clock nor native Source registration. Conditional DPP intensities remain probability marginals only under the explicit sum-one guard. Finite Witt/Nygaard detectors do not supply an infinite-tower or solid-limit comparison. Entropy, NPT, Gamma, cable and continuation services retain their exact coefficient, domain, trace, regularity and approximation guards.

## Trajectory, native execution and continuity

`campaign-code/theory431/trajectory/evaluation-v2.json` records the deterministic DGR map-to-period pipeline and an equal-checker-budget direct baseline. A one-checker budget or unresolved sixth-root branch yields `REFINE` with `partial_construction` inside the child output. Temporal and whole-lineage refusals test boundaries, not learned generalization. The two child checks do not create native Source composition. Training, new weights, reinforcement readiness and automatic promotion remain disabled; effective training sample size is zero.

After current aliases are activated, inherited native routes use a fresh minimal view:

```bash
python3 -B campaign-code/theory424/review-publication-final/prepare_native_view_v1.py --directory ../poly_complex-theory431-search-view --config theory431-search-current-v1.json
python3 apoly/policy_bound_search_417.py run --directory ../poly_complex-theory431-search-view -- native --given campaign-code/theory417/runtime/native/public-ready-given-v2.json --request campaign-code/theory417/runtime/native/public-ready-request-v2.json --goal campaign-code/theory417/runtime/native/public-ready-goal-v2.json --execute --reviewer Theory431-public-operator --evidence theory431-search-current-v1.json --max-steps 2 --checker-budget 2
python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate
```

The minimal native view does not supply a complete historical-policy Source view. The logical commitment stream uses `discovery-frontier/commitments-current-v1.json`; the physical legacy ledger remains immutable. All78 commitments,63 pending parents,89 tests,2272 pending bindings and5353 historical contexts survive. Completed local discovery questions retain their historical consumers and watched reopening conditions. They cannot silently reset to pending, and they do not close broader parents. The seven-consumer original/doubled-carrier CM15 question remains carried alongside every inherited discovery and new431 question.

Theory431 is the fourth campaign in the authorized428–433 batch. Complete Theory432 is frozen unopened at campaign closure. Fresh opening, the remaining campaigns, aggregate review and clean push remain separate obligations. Work43195–43198 retain the four research packets as the fine-grain evidence layer.

The preserved431 service-inputs-v1 documents the theta public-dispatch schema mismatch. Version2 repaired that schema but its two integral/history outer timeouts exceeded the unchanged public300-second ceiling. Current publication uses service-inputs-v3 with both repairs. No original evidence or failed receipt was rewritten.
'''
if __name__=='__main__':print(json.dumps(prepare(),indent=2))
