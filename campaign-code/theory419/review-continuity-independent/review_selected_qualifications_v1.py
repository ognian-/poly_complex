import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;B=R/'campaign-code/theory419'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def load(p):return json.loads((B/p).read_text())
s=load('root/selected-records-input-v1.json');o=load('analytic/observer-noise-qualification-v3.json');p=load('root/prym-addition-qualification-v1.json');a=load('root/research-qualification-v1.json');pr=load('root/current-producer-precedence-v1.json')
for n in o['affected_test_ordinals']:
 r=s['records'][n-1];assert 'observer-noise-qualification-v3.json' in json.dumps(r);assert o['explicit_rejection'] in r['guards'];assert o['center_guard'] in r['guards']
for n in p['consumer_test_ordinals']:
 r=s['records'][n-1];assert all(g in r['guards'] for g in p['guards']);assert p['completed_input'] in r['statement']
assert len(a['qualifications'])==89
for q in a['qualifications']:
 r=s['records'][q['ordinal']-1];assert q['record_id']==r['id'];assert r[q['field']]==q['replacement']
assert len(pr['qualifications'])==90 and pr['selected_records']==pin(B/'root/selected-records-input-v1.json')
assert all(q['full_parent_closed'] is False for q in pr['qualifications'])
out=dict(schema='Theory419IndependentSelectedQualificationPropagation-v1',status='PASS-ADVISORY',automatic_promotions=0,observer_corrected_consumer_ordinals=o['affected_test_ordinals'],observer_explicit_old_event_rejection_preserved=True,observer_truth_center_guard_preserved=True,prym_addition_consumer_ordinals=p['consumer_test_ordinals'],prym_changed_receiver_and_integral_gluing_guards_preserved=True,actual_receiver_qualifications=89,current_producer_precedence_qualifications=90,qualification_counts_are_distinct=True,whole_parent_closures=0,scope='Exact metadata propagation of previously independently reviewed and root-adjudicated qualifications, not a new proof or revalidation of source mathematics.',evidence=[pin(B/x) for x in ['root/selected-records-input-v1.json','root/research-qualification-v1.json','root/current-producer-precedence-v1.json','analytic/observer-noise-qualification-v3.json','root/prym-addition-qualification-v1.json']])
assert not (D/'selected-qualification-review-v1.json').exists();(D/'selected-qualification-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS9observer31Prym89receiver90precedence')
