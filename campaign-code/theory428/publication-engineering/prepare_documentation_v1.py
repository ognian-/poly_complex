"""Stage current operational documentation using exact contracts and frontends."""
from common_v1 import *
from campaign_config_v1 import *
import argparse

def prepare(version,contracts_path,root_report_path,reviewed_frontend,combined_frontend):
 s=Store();contracts=s.read(contracts_path)['services'];rr=s.read(root_report_path);need(rr['status']=='ROOT-ADMITTED-NORMALIZATION','Documentation requires exact admitted selection');ro=rr['outputs'];selected=s.checked(ro['selected-records-input']);scope=s.read(OPENING)
 rp=pin(reviewed_frontend);cp=pin(combined_frontend);need(len(contracts)==14,'Expected14 explicit current contracts')
 table='\n'.join('| `'+r['id']+'` | `'+r['positive']['path']+'` | `'+r['changed']['path']+'` |'for r in contracts)
 n=len(selected['records']);counts={k:selected[k]for k in ['canonical_family_clusters','mathematical_family_clusters','software_family_clusters']}
 text=f'''# Current atlas search after Theory428

The immutable configuration is `theory428-search-current-v1.json`; current aliases are `search-current.json` and `search-manual.md`. Written retrieval contains {{total}} records: {{scoped}} scoped results and {{pending}} pending questions. Theory428 adds {n} scoped records in {counts['canonical_family_clusters']} explicitly adjudicated construction clusters ({counts['mathematical_family_clusters']} mathematical and {counts['software_family_clusters']} software). Geometry's C49 peer record shares its root envelope family and earns zero independent execution credit. Statistical lineage identity is separate from construction-topic counting.

There are {{services}} separately callable services, including {{new_services}} additions. Native436 rules/443 interfaces and inherited Source427/439 remain unchanged. Written claims, checked instances and native constructors retain their exact authority boundaries; `automatic_promotions=0`.

## Written discovery

```bash
python3 -B {reviewed_frontend} --config theory428-search-current-v1.json info
python3 -B {reviewed_frontend} --config theory428-search-current-v1.json query t428-root-c49-polarized-algebraic-envelope --limit 1
python3 -B {reviewed_frontend} --config theory428-search-current-v1.json query t428-root-octic-integral-projective-norm-lattice --limit 1
python3 -B {reviewed_frontend} --config theory428-search-current-v1.json query t428-geometry-octic --limit 1
python3 -B {reviewed_frontend} --config theory428-search-current-v1.json query t428-integral-q8 --limit 1
bash campaign-code/theory361/run-python.sh {combined_frontend} --config theory428-search-current-v1.json info
python3 -B {combined_frontend} --config theory428-search-current-v1.json query t428-geometry-octic --reviewed-only --limit 1
```

Current actual and original receiver fields project independently only when explicitly admitted and nonempty; each replaced historical field remains available. An actual-receiver description cannot invent an original comparison. Historical record bytes, guard evidence and exact source references survive. Completed local operands supersede only their precise obsolete missing clauses.

The428 exact-ID selector retains full digest/admission checks and current qualifications. Unknown IDs and general-text queries remain bounded retrieval. Every no-path result is bounded by the pinned library, grammar, visible slice, query and budget. A search match is candidate evidence.

Combined `info` imports the historical Source backend and uses the pinned Sage launcher. Combined query without `--reviewed-only` retains the historical Source owner check and refuses the live changed `AGENTS.md`. Native417 `info/query` do not implement this current reviewed metadata contract. The minimal native view below does not supply a complete historical-policy Source view.

```bash
python3 -B apoly/corpus_card_search.py "Prym period marking" --library literature/october-2026-high-value --limit 2
```

Reviewed queries have a4096-character cap. Corpus queries must be nonempty, at most1000 characters, with limit1–16. The `../poly-assist` mirror is read-only. Retrieval, exact-source reading, separately callable checking and native composition remain separate activities.

## New separately callable checks

Every inherited service row remains exact. The14 new services use their literal direct request shapes. The two geometry requests intentionally have no top-level schema key; each service ID binds its exact `kind`. All other services retain their declared schema. The pinned wrapper validates child `PASS` and the expected output schema, preserves the entire child output, and normalizes refusals. Direct v1 geometry output is historical; strict raw JSON/dependency validation belongs to the root v2 adapter.

| Exact service ID | Positive request | Changed request |
|---|---|---|
'''+table+f'''

```bash
python3 -B apoly/checked_source_service_qualified.py --config theory428-search-current-v1.json list --query t428
python3 -B apoly/checked_source_service_qualified.py --config theory428-search-current-v1.json execute {contracts[0]['id']} --input {contracts[0]['positive']['path']}
```

Inspect dispatcher status and nested child output. Each exact contract declares its byte cap, timeout, literal receiver and dependencies. Strict duplicate/nonfinite rejection and before/after dependency validation are boundary checks, not an atomic snapshot or A-B-A history guarantee. Root registry admission and actual public execution are separate from the candidate child provenance flags.

The C49 projector acts rationally on actual geometric98 homology; the full degree18 elliptic push and transfer have their actual homological variance. The rank30 envelope has nonprincipal polarization. The primitive unimodular rank14 lattice is not Hodge-stable in this Jacobian. None supplies the absent original18/84/134/Work2 comparison merely by matching dimensions.

The octic12-dimensional result concerns marked flat classes in the retained36 remaining Hodge along the entire specified k1/k2 germ. It is not a uniform per-fibre Hodge dimension: at the Fermat fibre the retained36 are Hodge. The constant10 classes have their separate algebraic construction. The integral norm-index8 result retains the original24/Pham and full marking obligations. Existing Theory422 moving-cycle existence/effectivity remains a completed input.

Analytic and integral checks preserve their actual positive-reference domains, fractional-Gamma branch, retained PD operation, exact affine action, metric receiver and external-bit/clock distinctions. The scalar full cable cone obstruction and the energy-adapted trial concern different claims. Individual local algebraic, analytic and computational results do not close their broader parents.

## Trajectory, native execution and continuity

The actual-map trajectory evaluation is pinned in `campaign-code/theory428/trajectory/evaluation-v1.json`; runtime equivalence and hostiles are pinned in `campaign-code/theory428/runtime/`. Typed proposals execute deterministic guards. Unsupported temporal and whole-lineage actions abstain. No learned generalization, training, new weights, reinforcement readiness or automatic promotion is inferred from symbolic checks. Companion receipts remain one mathematical family.

After current aliases are activated, the inherited native routes use a fresh minimal view:

```bash
python3 -B campaign-code/theory424/review-publication-final/prepare_native_view_v1.py --directory ../poly_complex-theory428-search-view --config theory428-search-current-v1.json
python3 apoly/policy_bound_search_417.py run --directory ../poly_complex-theory428-search-view -- native --given campaign-code/theory417/runtime/native/public-ready-given-v2.json --request campaign-code/theory417/runtime/native/public-ready-request-v2.json --goal campaign-code/theory417/runtime/native/public-ready-goal-v2.json --execute --reviewer Theory428-public-operator --evidence theory428-search-current-v1.json --max-steps 2 --checker-budget 2
python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate
```

The logical commitment stream is selected by `discovery-frontier/commitments-current-v1.json`; the old physical ledger is immutable. All78 commitments and63 pending parents survive. The complete89-test successor, full original predicates, source/discovery/discussion consumers and completed-operand precedence are mandatory. Theory428 is the first campaign of the authorized428–433 batch. The complete Theory429 successor is frozen unopened and remains authorized; opening, campaign closure, aggregate review and clean push are separate obligations.
'''
 prefix=OWN+f'documentation-v{version}/';manual=write_owned(prefix+'search-manual-input.md',text.encode(),True)
 field=write_owned(prefix+'receiver-field-policy.json',dict(schema='Theory428CurrentReceiverFieldPolicy-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,implementation=rp,combined_implementation=cp,current_qualifications=ro['reviewed-record-receiver-qualifications'],completed_operand_metadata=ro['completed-scoped-operands'],current_actual_receiver='Explicit nonempty current field only; historical field retained.',current_original_receiver='Independent explicit field only; actual does not imply original.',native_policy='Unchanged native417 routing with separate428 reviewed/combined current metadata.',source_query='Live historical Source AGENTS.md guard remains; reviewed-only query is supported.',evidence=[pin(D+'runtime/equivalence-and-timings-v1.json'),pin(D+'runtime/hostile-controls-v1.json')],public428validation_required=True))
 s.observe(rp);s.observe(cp);s.finish();return write_owned(prefix+'documentation-report.json',dict(schema='Theory428DocumentationPreparation-v1',manual=manual,receiver_field_policy=field,service_contracts=pin(contracts_path),normalization=pin(root_report_path),implementation=pin(OWN+'prepare_documentation_v1.py'),root_publication_admission_required=True,actual_documented_public_commands_still_required=True,automatic_promotions=0))

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--contracts',required=True);p.add_argument('--root-report',required=True);p.add_argument('--reviewed-frontend',default='apoly/reviewed_frontier_qualified_428.py');p.add_argument('--combined-frontend',default='apoly/current_atlas_search_qualified_428.py');a=p.parse_args();print(json.dumps(prepare(a.version,a.contracts,a.root_report,a.reviewed_frontend,a.combined_frontend),indent=2))
