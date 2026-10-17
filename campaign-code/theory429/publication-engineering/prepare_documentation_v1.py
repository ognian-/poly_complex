"""Current operational manual; inherited frontend code is pinned, not renamed."""
from common_v1 import *
from campaign_config_v1 import *
import argparse
def prepare(version,contracts_path,root_report_path,reviewed_frontend,combined_frontend):
 s=Store();contracts=s.read(contracts_path)['services'];rr=s.read(root_report_path);need(rr['status']=='ROOT-ADMITTED-NORMALIZATION','Admitted selection required');ro=rr['outputs'];selected=s.checked(ro['selected-records-input']);need(len(contracts)==14,'Exact fourteen-service catalogue required')
 rp=pin(reviewed_frontend);cp=pin(combined_frontend);s.observe(rp);s.observe(cp)
 table='\n'.join('| `'+r['id']+'` | `'+r['positive']['path']+'` | `'+r['changed']['path']+'` |'for r in contracts)
 text=f'''# Current atlas search after Theory429

The immutable configuration is `theory429-search-current-v1.json`; current aliases are `search-current.json` and `search-manual.md`. Written retrieval contains {{total}} records: {{scoped}} scoped results and {{pending}} pending questions. Theory429 adds {len(selected['records'])} scoped records in {selected['canonical_family_clusters']} root-adjudicated construction clusters ({selected['mathematical_family_clusters']} mathematical and {selected['software_family_clusters']} software). Shared Q8, C49, octic and cyclic-receiver records retain explicit family accounting; topic clusters are not independent statistical lineages.

There are {{services}} separately callable services, including {{new_services}} additions. Native436 rules/443 interfaces and Source427/439 retain their historical authority. Written retrieval, checked instances and native constructors remain distinct; `automatic_promotions=0`.

## Written discovery

```bash
python3 -B {reviewed_frontend} --config theory429-search-current-v1.json info
python3 -B {reviewed_frontend} --config theory429-search-current-v1.json query t429-root-c49-smaller-geometric-envelope --limit 1
python3 -B {reviewed_frontend} --config theory429-search-current-v1.json query t429-root-original-H3-integral-MHS-obstruction --limit 1
python3 -B {reviewed_frontend} --config theory429-search-current-v1.json query t429-geometry-octic --limit 1
python3 -B {reviewed_frontend} --config theory429-search-current-v1.json query t429-integral-work2 --limit 1
bash campaign-code/theory361/run-python.sh {combined_frontend} --config theory429-search-current-v1.json info
python3 -B {combined_frontend} --config theory429-search-current-v1.json query t429-geometry-octic --reviewed-only --limit 1
```

The retained428 frontends consume the explicit429 configuration. Actual and original receiver fields project independently only when explicitly admitted and nonempty. Historical fields, evidence, original predicates and residuals survive. Completed local operands supersede only their precise obsolete missing clauses.

The exact-ID selector validates digests, admissions and current qualifications. General-text and unknown-ID searches remain bounded retrieval. A no-path result is bounded by the pinned atlas, grammar, visible slice, query and budget. Combined `info` uses the pinned Sage launcher. Combined queries without `--reviewed-only` retain the historical Source owner check and refuse the changed live `AGENTS.md`. Native417 info/query do not implement the current reviewed metadata contract.

```bash
python3 -B apoly/corpus_card_search.py "quaternion period reconstruction" --library literature/october-2026-high-value --limit 2
```

Reviewed queries have a4096-character cap. Corpus queries must be nonempty, at most1000 characters, with limit1–16. The `../poly-assist` mirror is read-only. Retrieval and source reading do not alone certify execution or mathematical transfer.

## Separately callable checks

Every request has its declared literal schema. The shared integral dispatcher additionally binds each service ID to the exact operation and receiver. The wrapper accepts only child PASS with the declared output schema, preserves raw child output, and normalizes refusals. Caller bytes and repository dependencies are checked before and after execution; the analytic children also check their pinned read-only mirror dependencies. These checks do not certify atomic snapshots or A-B-A mutation history.

| Exact service ID | Positive request | Changed request |
|---|---|---|
'''+table+f'''

```bash
python3 -B apoly/checked_source_service_qualified.py --config theory429-search-current-v1.json list --query t429
python3 -B apoly/checked_source_service_qualified.py --config theory429-search-current-v1.json execute {contracts[0]['id']} --input {contracts[0]['positive']['path']}
```

Inspect the dispatcher status and nested child output. Root registry admission and actual public execution remain separate from candidate child provenance flags. The plane inverse accepts the six-dimensional seed sector in the literal original64 marking and retains the ambient correction minus2(sum c)h². Joint36 classes have separately retained transport words. Fiber automorphisms and root-field monodromy are distinct actions; no based-loop convention or full integral H4 marking is inferred. The40/42 Hodge counts concern marked flat classes along the entire specified germs inside the enlarged66, not every individual fibre.

The C49 rank24 projector uses actual geometric maps and rational coefficients. Its integral polarization/gluing and original18/84/134 comparison remain pending. The original Q8 integral module splitting differs from the rational MHS splitting on the explicitly chosen algebraic carrier; orientation, polarization sign convention and exact order3 obstruction are retained.

The Witt output `ordinary_dlog_zero` describes the length-one Kähler differential only. Higher ordinary de Rham-Witt classes require their stated comparison. PF and Hilbert entropy traces retain the root normalization qualification. The NPT scan is bounded and has no optimality claim. Kinematic common-time flows do not solve the original stationary forced PDE. The theta target division polynomial is not yet a completed degree9 quotient map. All service-specific guards and residuals remain operative.

## Trajectory, native execution and continuity

`campaign-code/theory429/trajectory/evaluation-v2.json` records the deterministic equation-to-transport pipeline. It invokes two separately callable children and is not native Source composition. Temporal/lineage refusals are boundary tests, not learned generalization. Training, new weights, reinforcement readiness and automatic promotion remain disabled; effective training sample size is zero.

After current aliases are activated, inherited native routes use a fresh minimal view:

```bash
python3 -B campaign-code/theory424/review-publication-final/prepare_native_view_v1.py --directory ../poly_complex-theory429-search-view --config theory429-search-current-v1.json
python3 apoly/policy_bound_search_417.py run --directory ../poly_complex-theory429-search-view -- native --given campaign-code/theory417/runtime/native/public-ready-given-v2.json --request campaign-code/theory417/runtime/native/public-ready-request-v2.json --goal campaign-code/theory417/runtime/native/public-ready-goal-v2.json --execute --reviewer Theory429-public-operator --evidence theory429-search-current-v1.json --max-steps 2 --checker-budget 2
python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate
```

The minimal native view does not supply a complete historical-policy Source view. The logical commitment stream uses `discovery-frontier/commitments-current-v1.json`; the physical legacy ledger remains immutable. All78 commitments,63 pending parents and89 tests survive. Exact local discovery completion can now reduce the active backlog: the two root-admitted428 plane-equation and smaller-envelope questions retain their complete historical consumers and watched reopening conditions. A completed local question cannot silently reset to pending; broader parents remain open.

Theory429 is the second campaign in the authorized428–433 batch. The complete Theory430 successor remains unopened and authorized. Campaign closure, fresh opening, aggregate review and clean push are separate obligations.
'''
 prefix=OWN+f'documentation-v{version}/';manual=write_owned(prefix+'search-manual-input.md',text.encode(),True)
 field=write_owned(prefix+'receiver-field-policy.json',dict(schema='Theory429CurrentReceiverFieldPolicy-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,implementation=rp,combined_implementation=cp,current_qualifications=ro['reviewed-record-receiver-qualifications'],completed_operand_metadata=ro['completed-scoped-operands'],current_actual_receiver='Explicit nonempty current field only; historical field retained.',current_original_receiver='Independent explicit field only; actual does not imply original.',native_policy='Unchanged native417 routing and retained428 reviewed/combined frontends with explicit429 configuration.',source_query='Historical Source AGENTS.md guard remains; reviewed-only query is supported.',evidence=[pin('campaign-code/theory428/runtime/equivalence-and-timings-v1.json'),pin('campaign-code/theory428/runtime/hostile-controls-v1.json')],actual_current_public_validation_required=True))
 s.finish();return write_owned(prefix+'documentation-report.json',dict(schema='Theory429DocumentationPreparation-v1',manual=manual,receiver_field_policy=field,service_contracts=pin(contracts_path),normalization=pin(root_report_path),implementation=pin(OWN+Path(__file__).name),root_publication_admission_required=True,actual_documented_public_commands_still_required=True,automatic_promotions=0))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--contracts',required=True);p.add_argument('--root-report',required=True);p.add_argument('--reviewed-frontend',default='apoly/reviewed_frontier_qualified_428.py');p.add_argument('--combined-frontend',default='apoly/current_atlas_search_qualified_428.py');a=p.parse_args();print(json.dumps(prepare(a.version,a.contracts,a.root_report,a.reviewed_frontend,a.combined_frontend),indent=2))
