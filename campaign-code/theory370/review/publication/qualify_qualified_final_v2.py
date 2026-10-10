"""Qualify the final check's row-reference-only assumption, without replay."""
import json
from collections import Counter
from check_search_v1 import ROOT, pin, load, visit, check, freeze, CHECKS, ERRORS

oldpath='campaign-code/theory370/review/publication/qualified-final-continuity-integrity-v1.json'
old=load(oldpath)
scope=load(old['current_successor']['path'])
coverage=load(old['root_complete_qualified_coverage']['path'])
carrierpath='campaign-code/theory370/review/publication/carrier-qualification-integrity-v1.json'
carrier=load(carrierpath)
expected_labels={'qualified current successor actual root receiver pass pointers '+q['commitment_id']
                 for q in scope['questions']}
check(old['status']=='FAIL' and len(old['errors'])==63 and set(old['errors'])==expected_labels,
      'preserved first final checker fails only its overstrict row-reference-only assumption')
failed=[c for c in old['checks'] if c['status']=='FAIL']
check(len(failed)==63 and {c['check'] for c in failed}==expected_labels,
      'all other15723 original checks retained without replay')
visit(old['current_successor']);visit(old['executed_scope']);visit(old['current_ledger'])
visit(old['root_complete_qualified_coverage'])
check(carrier['status']=='BOUNDED-PASS','appended advisory is actual qualified carrier pass')
total_rows=0;extra_refs=[]
for q in scope['questions']:
    refs=q['actual_theory370_postqualification_receiver_passes_v2']
    rowrefs=[r for r in refs if r.get('path')==old['root_complete_qualified_coverage']['path']
             and r.get('json_pointer','').startswith('/rows/')]
    other=[r for r in refs if r not in rowrefs]
    actual=[]
    for ref in rowrefs:
        visit(ref)
        check({k:ref[k] for k in ('path','bytes','sha256')}==old['root_complete_qualified_coverage'],
              'latest actual root row content pin '+q['commitment_id']+ref['json_pointer'])
        actual.append(coverage['rows'][int(ref['json_pointer'].split('/')[-1])])
    expected=[r for r in coverage['rows'] if r['commitment_id']==q['commitment_id']]
    check(actual==expected and len({r['facet_id'] for r in actual})==len(actual),
          'all exact current root row pointers literal ordered once '+q['commitment_id'])
    check(other==[pin(carrierpath)],'only extra current pass ref is qualified carrier advisory '+q['commitment_id'])
    for ref in other:visit(ref)
    total_rows+=len(actual);extra_refs.extend(other)
check(total_rows==1229 and len(extra_refs)==63,
      'all1229 exact row pointers plus one carrier advisory per63parents')
official=[]
for path,kind in [('campaign-code/theory370/root/official-closure-observation-v2.json','closure'),
                  ('campaign-code/theory370/root/official-successor-validation-observation-v3.json','validate')]:
    observation=load(path)
    check(observation['status']=='PASS' and observation['exit_code']==0
          and observation['automatic_promotions']==0 and observation['pending']==63
          and 'scope-v2.json' in observation['command'],
          'latest root-recorded exact qualified official observation '+kind)
    if kind=='closure':check(observation['attempted']==63 and observation['qualified_full_carrier'],
                             'root-recorded qualified closure all63attempted')
    else:check(observation['commitments']==78 and observation['all_pending_in_scope']
               and observation['campaign_executed'] is False,
               'root-recorded qualified future scope78registered63pendingunopened')
    official.append(pin(path))
report=dict(schema='Theory370IndependentQualifiedFinalContinuity-v2',
    status='BOUNDED-PASS' if not ERRORS else 'FAIL',checks=CHECKS,errors=ERRORS,
    preserved_first_checker=pin(oldpath),qualification='Each actual pass-ref list carries the exact ordered root rows plus a carrier advisory receipt. The first checker erroneously treated every support ref as a root row.',
    qualified_error_labels=sorted(expected_labels),prior_checks_retained_without_replay=len(old['checks'])-63,
    counts=old['counts'],current_successor=old['current_successor'],executed_scope=old['executed_scope'],
    current_ledger=old['current_ledger'],current_config=old['current_config'],current_manual=old['current_manual'],
    root_complete_qualified_coverage=old['root_complete_qualified_coverage'],
    qualification_id=old['qualification_id'],postqualification_all1229_audit=old['postqualification_all1229_audit'],
    qualified_companion_evidence=old['qualified_companion_evidence'],official_observations=official,
    actual_root_row_pointers=total_rows,additional_carrier_advisory_refs=len(extra_refs),
    automatic_promotions=0,broad_parent_closures=0,original_completion_tests_pending=True,
    all15hard_gates_open=True,Source_instances=0,native_checker_calls=0,official_closure_invoked=False,
    old_math_replayed=False,
    authority='Exact current-address/support-ref qualification. Official summaries are root-recorded observations; this agent did not invoke either checker or obtain their raw stdout.')
ref=freeze('qualified-final-continuity-integrity-v2.json',report)
print(json.dumps(dict(status=report['status'],counts=report['counts'],errors=ERRORS,receipt=ref),indent=2))
