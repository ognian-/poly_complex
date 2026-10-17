"""Staged current-data manual; root admission and actual documented CLI checks required."""
from common_v1 import *
from campaign_config_v1 import *
import argparse

def prepare(version,contracts_path,root_report_path,reviewed_frontend,combined_frontend):
 s=Store();rr=s.read(root_report_path);need(rr['status']=='ROOT-ADMITTED-NORMALIZATION','Admitted normalization required');ro=rr['outputs'];selected=s.checked(ro['selected-records-input']);contracts=s.read(contracts_path)['services'];prefix=OWN+f'documentation-v{version}/';rp=pin(reviewed_frontend);cp=pin(combined_frontend)
 table='\n'.join('| `'+r['id']+'` | `'+r['positive']['path']+'` | `'+r['changed']['path']+'` |'for r in contracts)
 text=f'''# Current atlas search after Theory430

The immutable configuration is `theory430-search-current-v1.json`; current aliases are `search-current.json` and `search-manual.md`. Written retrieval contains {{total}} records: {{scoped}} scoped results and {{pending}} pending questions. Theory430 adds {len(selected['records'])} scoped records in {selected['canonical_family_clusters']} explicitly admitted construction clusters ({selected['mathematical_family_clusters']} mathematical and {selected['software_family_clusters']} software). Shared receiver records and repeated consumer applications are not independent statistical lineages.

There are {{services}} separately callable services, including {{new_services}} additions. Native436 rules/443 interfaces and Source427/439 retain their historical authority. Written retrieval, checked instances and native constructors remain distinct; `automatic_promotions=0`.

## Written discovery

```bash
python3 -B {reviewed_frontend} --config theory430-search-current-v1.json info
python3 -B {reviewed_frontend} --config theory430-search-current-v1.json query t430-root-original-CM3-geometric-marked-H1 --limit 1
python3 -B {reviewed_frontend} --config theory430-search-current-v1.json query t430-root-full-plane-pairing-inverse-and-Haar --limit 1
python3 -B {reviewed_frontend} --config theory430-search-current-v1.json query t430-integral-work2 --limit 1
bash campaign-code/theory361/run-python.sh {combined_frontend} --config theory430-search-current-v1.json info
python3 -B {combined_frontend} --config theory430-search-current-v1.json query t430-root-full-plane-pairing-inverse-and-Haar --reviewed-only --limit 1
python3 -B apoly/corpus_card_search.py "quaternion period reconstruction" --library literature/october-2026-high-value --limit 2
```

The retained428 frontends consume the explicit430 configuration. Actual and original receiver fields project independently only when explicitly admitted and nonempty. Historical fields, evidence, original predicates and residuals survive. Completed local operands supersede only their precise obsolete missing clauses.

Exact-ID retrieval validates digests, admissions and current qualifications. General-text and unknown-ID searches remain bounded retrieval. A no-path result is bounded by the pinned atlas, grammar, visible slice, query and budget. Combined `info` uses the pinned Sage launcher. Combined queries without `--reviewed-only` retain the historical Source owner check and refuse the changed live `AGENTS.md`. Native417 info/query do not implement the current reviewed metadata contract.

Reviewed queries have a4096-character cap. Corpus queries must be nonempty, at most1000 characters, with limit1–16. The `../poly-assist` mirror is read-only. Retrieval and source reading alone do not certify execution or mathematical transfer.

## Separately callable checks

Every request has its literal schema. Integral services bind their exact operation and receiver; geometry services bind mode and receiver. The adapter accepts the declared child success status (`PASS`, or geometry `constructed`) and output schema, preserves child JSON and normalizes refusals. Caller bytes and repository dependencies are checked before and after execution; analytic children also check their pinned read-only mirror dependencies. These checks do not certify atomic snapshots or A-B-A mutation history.

| Exact service ID | Positive request | Changed request |
|---|---|---|
{table}

```bash
python3 -B apoly/checked_source_service_context_429.py --config theory430-search-current-v1.json list --query t430
python3 -B apoly/checked_source_service_context_429.py --config theory430-search-current-v1.json execute {contracts[0]['id']} --input {contracts[0]['positive']['path']}
```

Every checked-service execution includes `admitted_service_context` with the exact admitted contract hash, registry/admission pins, guards and evidence. Read this context together with the preserved child output. In particular, inherited finite entropy calculations using ordinary trace rho require density81rho for normalized M81 trace, including the perturbation. Candidate child provenance flags do not replace root registry admission.

The full512-plane inverse uses the declared rational plane-generated class module and its exact cup pairings. It does not reconstruct arbitrary H4 classes, certify effectivity or integral saturation, or identify the original24/Pham marking. Its finite Haar decomposition is a coefficient-space construction, not an identification with the infinite RDIC operator. Fiber automorphisms and root-field monodromy remain distinct.

Original CM3 maps use the specified new complex structure, actual affine translation and transported polarization. The C15 target is its elliptic factor; the primitive CM15 component is zero. Original H3, curve H1 and their cohomological variances remain separate. Doubled compact CM carriers do not automatically provide a complex structure on the old punctured product. The new C49 elliptic correspondence still needs its full literal98 marking.

The octic surface constructor verifies saturated equations, containment, dimension and degree; it does not identify the four old CM classes. Theta products concern the actual first quotient elliptic factor; final cyclic9 invariant sections remain a separate obligation. The finite-machine checker does not supply a physical clock or native Source registration. Its outer PASS means the request was checked; nested `result.status` can be REFINE or REJECT and remains decisive. Conditional DPP intensities are probability marginals only under the explicitly checked sum-one guard. Finite Witt, entropy, NPT, Gamma, cable and continuation services retain each exact coefficient, analytic-domain, trace, regularity and approximation guard from the admitted contract.

## Trajectory, native execution and continuity

`campaign-code/theory430/trajectory/evaluation-v1.json` records the deterministic full-plane inverse-to-action pipeline. Its two separately callable children do not create native Source composition. A useful nonprimitive inverse is separately available and recorded by the evaluator fallback; the pipeline refusal object itself does not contain that partial output. Temporal and whole-lineage refusals test boundaries, not learned generalization. Training, new weights, reinforcement readiness and automatic promotion remain disabled; effective training sample size is zero.

After current aliases are activated, inherited native routes use a fresh minimal view:

```bash
python3 -B campaign-code/theory424/review-publication-final/prepare_native_view_v1.py --directory ../poly_complex-theory430-search-view --config theory430-search-current-v1.json
python3 apoly/policy_bound_search_417.py run --directory ../poly_complex-theory430-search-view -- native --given campaign-code/theory417/runtime/native/public-ready-given-v2.json --request campaign-code/theory417/runtime/native/public-ready-request-v2.json --goal campaign-code/theory417/runtime/native/public-ready-goal-v2.json --execute --reviewer Theory430-public-operator --evidence theory430-search-current-v1.json --max-steps 2 --checker-budget 2
python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate
```

The minimal native view does not supply a complete historical-policy Source view. The logical commitment stream uses `discovery-frontier/commitments-current-v1.json`; the physical legacy ledger remains immutable. All78 commitments,63 pending parents,89 tests,2272 pending bindings and5353 historical contexts survive. Completed local discovery questions retain their full historical consumers and watched reopening conditions. They cannot silently reset to pending, and they do not close broader parents. The accepted seven-consumer original/doubled-carrier CM15 question is carried explicitly alongside every inherited discovery and new430 question.

Theory430 is the third campaign in the authorized428–433 batch. Complete Theory431 is frozen unopened at campaign closure. Fresh opening, the remaining campaigns, aggregate review and clean push remain separate obligations.
'''
 manual=write_owned(prefix+'manual-template.md',text.encode(),True)
 field=write_owned(prefix+'receiver-field-policy.json',dict(schema='Theory430CurrentReceiverFieldPolicy-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,implementation=rp,combined_implementation=cp,current_qualifications=ro['reviewed-record-receiver-qualifications'],completed_operand_metadata=ro['completed-scoped-operands'],current_actual_receiver='Explicit nonempty current field only; historical field retained.',current_original_receiver='Independent explicit field only; actual does not imply original.',native_policy='Unchanged native417 routing and retained428 reviewed/combined frontends with explicit430 configuration.',source_query='Historical Source AGENTS.md guard remains; reviewed-only query is supported.',checked_service_context=pin('apoly/checked_source_service_context_429.py'),evidence=[pin('campaign-code/theory428/runtime/equivalence-and-timings-v1.json'),pin('campaign-code/theory428/runtime/hostile-controls-v1.json')],actual_current_public_validation_required=True))
 s.finish();return write_owned(prefix+'documentation-report.json',dict(schema='Theory430DocumentationPreparation-v1',manual=manual,receiver_field_policy=field,service_contracts=pin(contracts_path),normalization=pin(root_report_path),implementation=pin(OWN+Path(__file__).name),root_publication_admission_required=True,actual_documented_public_commands_still_required=True,automatic_promotions=0))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--contracts',required=True);p.add_argument('--root-report',required=True);p.add_argument('--reviewed-frontend',default='apoly/reviewed_frontier_qualified_428.py');p.add_argument('--combined-frontend',default='apoly/current_atlas_search_qualified_428.py');a=p.parse_args();print(json.dumps(prepare(a.version,a.contracts,a.root_report,a.reviewed_frontend,a.combined_frontend),indent=2))
