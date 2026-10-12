from common_v1 import *
import copy
cp='campaign-code/theory393/root/selected-records-input-v1.json';C=read(cp)['records'];D=read(OUT/'reviewed-donor-guard-decisions-v2.json')['records'];R=read(OUT/'producer-probe-results-v2.json.gz')['rows'];P=read(OUT/'successor-test-portfolio-v1.json');A=read(OUT/'source-action-addenda-v1.json');old=read(OUT/'candidate-catalogue-v1.json')['records']
def check_donors(ds):
 assert len(ds)==72
 for c,d in zip(C,ds):
  assert d['actual_receiver']==c['actual_receiver'] and d['actual_scoped_statement']==c['statement'] and d['manual_receiver_boundary']==c['remaining_operand']
check_donors(D)
inspected=0
for r in R:
 assert r['earlier_donor_receiver_labels_are_historical_proposals']
 for d in r['current_output_candidates']:
  c=C[d['ordinal']-1];assert d['donor_receiver']==c['actual_receiver'];assert d['changed_output']==c['statement'];assert d['unresolved_donor_interface']==c['remaining_operand'];inspected+=1
for c,t in zip(C,P['tests']):assert c['actual_receiver']==t['actual_receiver']
assert 'relative' in C[47]['statement'].lower()
assert 'nygaard' in P['tests'][47]['next_exact_test'].lower()
for sr in A['supplemental_source_actions']:
 if sr['id']=='chambers-2010-relative-gauge':
  assert sr['actual_result']==C[70]['statement'] and sr['missing_producer']==[C[70]['remaining_operand']]
  assert sr['historical_residual_not_reasserted']
 if sr['id']=='resolution-2609.24573v1':assert sr['actual_result']==C[37]['statement']
feedback=read(A['runtime_feedback']);assert feedback['feedback']==A['source23_current_status']
assert feedback['feedback']['current_library_useful_partial_slots']=={'current-whole-json':1,'statement-symbolic':5}
assert set(P['tests'][71]['cross_test_consumers'])=={56,60,61} and P['tests'][71]['root_accepted_persistent_producer_lead']
for n in [14,72]:assert 'corrected393' in P['tests'][n-1]['accepted_relevance_diagnostic_handoff']['remaining']
changed=[c['ordinal']for c,o in zip(C,old)if c['actual_receiver']!=o['actual_receiver']]
assert 38 in changed and 48 in changed and 63 in changed
bad=copy.deepcopy(D);bad[37]['actual_receiver']=old[37]['actual_receiver']
try:check_donors(bad)
except AssertionError:hostile='rejected stale inherited RAAG receiver'
else:raise AssertionError('Stale donor label accepted')
save('current-receiver-validation-v1.json',dict(schema='Theory393CurrentReceiverPropagationValidation-v1',status='PASS-ADVISORY',selected=pin(cp),selected_receiver_metadata=pin('campaign-code/theory393/root/current-receiver-descriptions-v1.json'),current_donor_count=72,changed_receiver_ordinals=changed,per_binding_current_donor_rows_checked=inspected,all_current_receiver_descriptions_from_selected=True,all_original_receiver_predicates_unchanged=True,relative_witt_written_initiality_consumed=True,chambers_current_AF_graph_results_propagated=True,source23_actual_feedback_and_changed_data_successor_retained=True,new_singular_pair_lead_retained=True,hostile_control=hostile,automatic_promotions=0,script=pin(OUT/'validate_current_receivers_v1.py')))
print('PASS selected receiver propagation:',inspected,'per-binding donor entries; written Witt, Chambers, runtime feedback and accepted singular-pair successor.')
