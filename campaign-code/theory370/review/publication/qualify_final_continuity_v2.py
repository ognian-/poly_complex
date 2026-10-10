"""Qualify historical draft flags through the explicit current root overlay.

Successful v1 conservation checks remain frozen and are not replayed.
"""
import json
from check_search_v1 import ROOT, canonical, pin, load, check, visit, freeze, CHECKS, ERRORS

previous_path='campaign-code/theory370/review/publication/final-continuity-integrity-v1.json'
previous=load(previous_path)
finalpath='planning/after-theory370/scope-v1.json';final=load(finalpath)
records=load('atlas-deltas/theory370/reviewed-records-v1.json')['records']
byid={r['id']:r for r in records}
expected={(p,r['id']) for r in records for p in set(r['parents'])}
expected_errors={'new actual admitted context finalized scoped '+str(pair) for pair in expected}
check(len(previous['errors'])==188 and set(previous['errors'])==expected_errors,
      'v1 failures confined to188 overstrict historical draft flag checks')
visit(previous['evidence'])
overlay=final['actual_theory370_successor_freeze'];visit(overlay)
check(final['root_finalization_pending'] is False and overlay['root_finalization_pending'] is False
      and overlay['adjudicated_by']=='root' and overlay['draft_fields_retained_as_historical'] is True,
      'current root finalization overlay explicitly qualifies preserved draft fields')
check(final['actual_theory370_complete_receiver_review']==pin('campaign-code/theory370/root/complete-receiver-coverage-v1.json')
      and final['actual_theory370_root_commitment_adjudication']==pin('theory370-commitment-adjudication-v1.json'),
      'current root overlay pins actual complete feedback and adjudication')
visit(final['actual_theory370_root_commitment_adjudication'])
contexts=[]
for parent in final['questions']:
    for context in parent['accepted_actual_math_facets_from_theory370']:
        pair=parent['commitment_id'],context['facet_id'];contexts.append(pair)
        check(context['full_literal_root_selected_record']==byid[pair[1]]
              and context['full_parent_closed'] is False and context['root_finalization_pending'] is True
              and context['status']=='root-selected-awaiting-final-publication-and-handoff',
              'historical context preserved exactly under current overlay '+str(pair))
check(len(contexts)==len(set(contexts))==188 and set(contexts)==expected,
      'all188 historical contexts qualified once by actual current overlay')
officials=[]
for path in ['campaign-code/theory370/root/official-closure-observation-v1.json',
             'campaign-code/theory370/root/official-successor-validation-observation-v2.json']:
    observation=load(path)
    check(observation['status']=='PASS' and observation['exit_code']==0 and observation['automatic_promotions']==0,
          'pinned official checker outcome '+path)
    if 'closure' in path:
        check(observation['attempted']==observation['pending']==63,
              'official closure covers63 with63original parents still pending')
    else:
        check(observation['all_pending_in_scope'] is True and observation['pending']==63
              and observation['campaign_executed'] is False,
              'actual explicit successor validates all pending without claiming execution')
    officials.append(pin(path))
report=dict(schema='Theory370IndependentFinalPublicationContinuity-v2',
    status='BOUNDED-PASS' if not ERRORS else 'FAIL',counts=previous['counts'],checks=CHECKS,errors=ERRORS,
    previous_failed_receipt=pin(previous_path),historical_failure_preserved=True,
    correction='The v1 checker incorrectly required preserved historical draft-context flags to be false. The explicit current root overlay finalizes the successor and pins actual complete coverage/adjudication while retaining draft fields as historical.',
    current_root_finalization_overlay=overlay,current_successor=pin(finalpath),official_observations=officials,
    original_completion_tests_pending=True,all15_hard_gates_open=True,
    broad_parent_closures=0,Source_instances=0,native_checker_calls=0,automatic_promotions=0,
    passed_conservation_checks_replayed=False,official_closure_invoked=False,
    mathematical_soundness_decided_by_this_checker=False,
    authority='Structural conservation and authority-boundary audit only; root receiver-local mathematics remains the promotion boundary.')
ref=freeze('final-continuity-integrity-v2.json',report)
print(json.dumps(dict(status=report['status'],errors=ERRORS,receipt=ref),indent=2))
