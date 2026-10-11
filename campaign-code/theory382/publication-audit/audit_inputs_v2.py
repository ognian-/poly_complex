#!/usr/bin/env python3
"""Read-only independent check of actual Theory382 publication inputs."""
from fractions import Fraction
import argparse
import json
from pathlib import Path
import audit_publication_v4 as extension

a = extension.audit


def check_inputs(report):
    d = a.D
    import sys
    sys.path.insert(0,str(a.ROOT/d/'publication-prep-v2'))
    from input_versions_v1 import validate_input_versions
    versions = validate_input_versions(a.ROOT)
    report.check('versioned_root_map_exact_seven_roles', len(versions['inputs']) == 7)
    selected = a.read(d+'root/selected-records-input-v2.json')
    records = selected['records']
    ids = {r['id'] for r in records}
    contract = a.read(d+'root/publication-contract-v1.json')
    baseline = a.read('theory382-baseline.json')
    capture = a.read(d+'continuity-prep/predecessor-capture-v1.json')
    inventory = a.read(d+'continuity-prep/generated/operative-inventory-v1.json')
    wanted = {(r['commitment_id'], r['facet_id']) for r in inventory['incidences'] if r['operative_assignment_required']}
    coverage = a.read(d+'root/complete-receiver-coverage-v1.json')
    rows = coverage['rows']
    report.check('root_contract_27_records_27_coordinates_9_works_9_services', contract == dict(automatic_promotions=0,coordinate_count=27,first_work_number=41977,new_checked_services=9,new_native_interfaces=0,new_native_rules=0,record_count=27,root_adjudicated=True,work_count=9))
    report.check('selected_authority_and_unique_ids', selected['root_adjudicated'] is True and selected['automatic_promotions'] == 0 and len(records) == len(ids) == 27 and all(r['root_adjudicated'] and not r['full_parent_closed'] and not r['semantic_executable'] and r['automatic_promotions'] == 0 and r['native_ports'] == 0 for r in records))
    report.check('complete_2298_receiver_applications_exact', len(rows) == len(wanted) == 2298 and {(r['commitment_id'],r['facet_id']) for r in rows} == wanted and coverage['bindings'] == 2298 and coverage['parents'] == 63 and coverage['facets'] == 557 and coverage['source_actions'] == 46)
    report.check('all_receiver_applications_have_review_and_residual', all(r['adjudicated_by'] == 'root' and r['root_adjudicated'] and r['automatic_promotions'] == 0 and not r['facet_closed'] and not r['broader_parent_closed'] and r['literal_original_and_all_current_contexts_retained'] and r['review_qualifications'] and r['current_residual'] for r in rows))
    draft = a.read(d+'continuity-integration/normalized-binding-coverage-draft-v1.json.gz')
    bypair = {(r['commitment_id'],r['facet_id']):r for r in draft['rows']}
    keep = ['all_context_indices','context_index_document','inventory_index','inventory_ref','lane','primary_binding_pass','primary_facet_pass','shared_mathematical_family']
    report.check('all_primary_binding_and_context_evidence_preserved', all(all(r[k] == bypair[(r['commitment_id'],r['facet_id'])][k] for k in keep) for r in rows))
    cache = {}
    def resolve(ref):
        p = ref.get('manifest',ref)['path']
        if p not in cache: cache[p] = a.read(p)
        v=cache[p]
        for t in ref.get('json_pointer','').split('/')[1:]:
            t=t.replace('~1','/').replace('~0','~')
            v=v[int(t)] if isinstance(v,list) else v[t]
        return v
    report.check('every_binding_review_pointer_resolves', all(resolve(ref) is not None for r in rows for ref in r['review_qualifications']))
    sources = a.read(d+'continuity-integration/source-action-coverage-draft-v1.json')['rows']
    literal = a.read(d+'continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions']
    report.check('all46_literal_source_actions_executed_exactly', len(sources) == len(literal) == 46 and {r['inventory_ordinal'] for r in sources} == set(range(46)) and all(resolve(r['exact_action_and_probe']).get('literal_action',resolve(r['exact_action_and_probe']).get('literal_source_action')) == dict(literal[r['inventory_ordinal']], inventory_ordinal=r['inventory_ordinal']) and r['commitment_id'] == literal[r['inventory_ordinal']]['commitment_id'] for r in sources))
    report.check('all_source_reviews_exact_pins', len(coverage['source_action_reviews']) >= 3 and all(a.pin(r['path']) == {k:r[k] for k in ('path','bytes','sha256')} for r in coverage['source_action_reviews']))
    actual_source_reviews = [a.read(d+'review-geometry/source-review-v1.json')['actions'], a.read(d+'review-analytic/source-action-review-v1.json')['actions'], a.read(d+'review-integral/source-review-v1.json')['literal_action_reviews']]
    reviewed_actions = [x for lane in actual_source_reviews for x in lane]
    report.check('three_fresh_source_reviews_cover46_ordinals_exactly', len(reviewed_actions) == 46 and {x['inventory_ordinal'] for x in reviewed_actions} == set(range(46)) and all(x['commitment_id'] == literal[x['inventory_ordinal']]['commitment_id'] and x['automatic_promotions'] == 0 for x in reviewed_actions))
    lifecycle = a.read(d+'root/local-debt-lifecycle-v2.json')
    oldlife = a.read('campaign-code/theory381/root/local-debt-lifecycle-v1.json')
    report.check('86_completed_inputs_and_prior_clauses_exact_prefix', lifecycle['completed_bindings'] == oldlife['completed_bindings'] and len(lifecycle['completed_bindings']) == 86 and lifecycle['new_exact_local_discharges'] == 0 and lifecycle['all_broad_original_parents_pending'] and lifecycle['partial_completed_clauses'][:len(oldlife['partial_completed_clauses'])] == oldlife['partial_completed_clauses'] and len(lifecycle['partial_completed_clauses']) - len(oldlife['partial_completed_clauses']) == lifecycle['new_completed_scoped_clauses'] == 27)
    assembly = a.read(d+'root/record-assembly-input-v3.json')
    groups = assembly['work_groups']
    report.check('work41977_through41985_partition_all27', len(groups) == 9 and sorted(g['number'] for g in groups) == list(range(41977,41986)) and sorted(rid for g in groups for rid in g['record_ids']) == sorted(ids) and set(assembly['families']) == ids)
    coordinates = a.read(d+'root/coordinate-specs-v1.json')['coordinates']
    report.check('27_unique_coordinates_match_selected', len(coordinates) == len({r[0] for r in coordinates}) == 27 and {r[1] for r in coordinates} == ids)
    registry = a.read('atlas-deltas/theory382/checked-source-services-v1.json')['services']
    oldreg = a.read(capture['checked_service_prefix']['path'])['services']
    report.check('41_services_preserve_exact32_prefix', len(registry) == len({r['id'] for r in registry}) == 41 and len(oldreg) == 32 and registry[:32] == oldreg)
    runtime = a.read(d+'review-runtime/review-v1.json')
    report.check('runtime_review_actual41_services_and9_new', runtime['status'] == 'PASS' and runtime['automatic_promotions'] == 0 and runtime['all_services_discovered'] == 41 and runtime['new_services_tested'] == 9 and runtime['inherited_service_records_unchanged'] == 32)
    effort = a.read(d+'root/paper-execution-effort-reconciliation-v1.json')
    total = sum(Fraction(str(r['substantive_units'])) for r in effort['rows'])
    protected = sum(Fraction(str(r['protected_paper_implementation_units'])) for r in effort['rows'])
    report.check('exact_paper_effort22_over71_above25percent', total == Fraction(str(effort['total_substantive_units'])) and protected == Fraction(str(effort['protected_implementation_units'])) and protected/total == Fraction(effort['protected_fraction']) == Fraction(22,71) and protected/total >= Fraction(1,4))
    report.check('source_effort_claim_exact_pin', assembly['source_context'].get('paper_execution_effort_evidence') == a.pin(d+'root/paper-execution-effort-reconciliation-v1.json'))
    report.check('all_four_halo_clients_and15_open_gates', set(assembly['halo']['clients']) == {'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'} and assembly['halo']['hard_gates'] == 15 and assembly['halo']['hard_gates_closed'] == 0)
    portfolio = a.read(d+'root/successor-test-portfolio-v2.json')
    oldtests = a.read('campaign-code/theory381/root/successor-test-portfolio-v1.json')['tests']
    tests = portfolio['tests']
    report.check('28_successor_tests_consume27_and_carry25', len(tests) == 28 and {rid for t in tests for rid in t['consumes_record_ids']} == ids and {rid for t in tests for rid in t['predecessor_test_ids']} == {t['id'] for t in oldtests} and len(oldtests) == 25)
    report.check('successor_root_pins_exact_current_selected_and_residuals', portfolio['current_admitted_records'] == a.pin(d+'root/selected-records-input-v2.json') and portfolio['current_residual_decisions'] == a.pin(d+'root/root-residual-decisions-v2.json') and portfolio['root_adjudicated'] and portfolio['automatic_promotions'] == 0)
    report.check('successor_tests_preserve_guarded_unexecuted_status', all(t['status'] == 'advisory-next-attempt-not-executed' and t['automatic_promotions'] == 0 and t['review_qualifications_override_unqualified_primary_or_draft_wording'] and t['experiment'] and t['hostile_controls'] and t['missing_producer_and_reopening_trigger'] for t in tests))
    report.check('all_inputs_below_strict100MB', all((a.ROOT/p).stat().st_size < 100_000_000 for p in [d+'execution-scope-v1.json', *[str(x.relative_to(a.ROOT)) for x in (a.ROOT/d/'root').glob('*.json')]]))
    for path in [d+'root/selected-records-input-v2.json',d+'root/reviewed-mathematics-freeze-v2.json',d+'root/complete-receiver-coverage-v1.json',d+'root/root-residual-decisions-v2.json',d+'root/local-debt-lifecycle-v2.json',d+'root/record-assembly-input-v3.json',d+'root/successor-test-portfolio-v2.json',d+'root/paper-execution-effort-reconciliation-v1.json',d+'review-runtime/review-v1.json']:
        report.pins(a.read(path),path)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',default='input-review-v2.json')
    args=parser.parse_args()
    output=(a.OUT/args.output).resolve()
    assert output.is_relative_to(a.OUT)
    report=a.Audit()
    report.section('qualifications',lambda:extension.qualification_checks(report))
    report.section('inputs',lambda:check_inputs(report))
    status='PASS' if report.checks and all(report.checks.values()) and not report.errors else 'FAIL'
    result=dict(schema='Theory382IndependentPublicationInputAudit-v1',status=status,
        automatic_promotions=0,mathematical_admission=False,authoritative_files_mutated=False,
        live_publication_outputs_not_yet_audited=True,checks=report.checks,errors=report.errors,
        verified_unique_pins=len(report.seen),inputs=[a.pin(a.D+'root/'+n) for n in ('selected-records-input-v2.json','publication-contract-v1.json','complete-receiver-coverage-v1.json','record-assembly-input-v3.json','successor-test-portfolio-v2.json','paper-execution-effort-reconciliation-v1.json')])
    output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=status,checks=len(report.checks),failed=[k for k,v in report.checks.items() if not v],errors=report.errors,verified_unique_pins=len(report.seen),output=str(output.relative_to(a.ROOT))),indent=2))
    return 0 if status=='PASS' else 1


if __name__=='__main__':
    raise SystemExit(main())
