"""Independent exact current-selection audit; root pins are explicit CLI arguments."""
from audit_support_v1 import *
from collections import Counter
import argparse
p=argparse.ArgumentParser();p.add_argument('--selection-sha256',required=True);p.add_argument('--mathematics-sha256',required=True);a=p.parse_args()
SEL=H+'selected-records-input-v1.json';MATH=H+'mathematical-adjudication-v1.md'
assert pin(SEL)['sha256']==a.selection_sha256 and pin(MATH)['sha256']==a.mathematics_sha256
j=read(SEL);rows=j['records'];assert [r['ordinal'] for r in rows]==list(range(1,90));assert len({r['id']for r in rows})==89
assert j['root_adjudicated']is True and type(j['automatic_promotions'])is int and j['automatic_promotions']==0
iqp=D+'review-integral/per-ordinal-reviewed-qualifications-v1.json';iq={r['ordinal']:r for r in read(iqp)['records']}
aqp=D+'review-analytic/per-ordinal-review-v1.json';aq={r['ordinal']:r for r in read(aqp)['rows']}
gqp=D+'review-geometry/reviewed-qualifications-v1.json';gq={r['ordinal']:r for r in read(gqp)['rows']}
assert len(iq)==33 and len(aq)==25 and len(gq)==30 and len(set(iq)|set(aq)|set(gq))==88
reviewed=[];serviceids=set()
for r in rows:
 n=r['ordinal'];assert r['root_adjudicated']is True and type(r['automatic_promotions'])is int and r['automatic_promotions']==0
 assert r['full_parent_closed']is False and r['native_composable']is False and r['semantic_executable']is False and type(r['native_ports'])is int and r['native_ports']==0
 assert r['original_completion_tests_pending']is True and r['record_kind']=='scoped-result'
 c=resolve(r['original_candidate']);assert c['ordinal']==n and c['id']==r['id']
 assert resolve(r['opening_test_ref'])['ordinal']==n
 assert r['inherited_receiver_description']==c.get('actual_receiver',c.get('receiver'))
 assert r['actual_receiver']==r['inherited_receiver_description']
 assert r['consumes_record_ids']==[resolve(r['current_receiver_ref'])['id']]
 for ref in refs(r):check(ref)
 assert set(c.get('guards',[]))<=set(r['guards'])
 evid={x['path']for x in r['evidence']}
 if n in iq:
  q=iq[n];required=[q['mathematical_qualification'],q['source_application_boundary']];assert iqp in evid
  assert q['record_id']==r['id'] and q['disposition']=='supported_with_explicit_qualifications'
 elif n in aq:
  q=aq[n];required=[x['scope_guard']for x in q['family_qualifications']]+q['new_required_qualifications'];assert aqp in evid
  assert q['record_id']==r['id'] and q['status']=='accept-with-explicit-scope-qualifications'
 elif n in gq:
  q=gq[n];required=q['inherited_guards']+[x['guard']for x in q['family_qualifications']];assert gqp in evid
  assert q['record_id']==r['id'] and q['decision']=='qualified-acceptance-advisory'
 else:
  assert n==87;required=[];assert D+'review-runtime/review-v1.json' in evid
 assert set(required)<=set(r['guards']),(n,set(required)-set(r['guards']))
 assert MATH in evid
 serviceids.update(r['callable_services'])
 reviewed.append(dict(ordinal=n,id=r['id'],original_candidate=r['original_candidate'],independent_required_guards=len(required),candidate_and_receiver_exactly_preserved=True,authority='reviewed scoped written result; separate checked-service and native authority'))
by={r['ordinal']:r for r in rows}
for n in [23,29,76,78,83,88,89]:
 text=' '.join([by[n]['statement'],by[n]['remaining_operand'],by[n]['next_exact_test']]+by[n]['guards'])
 assert 'full134' in text and 'index5' in text and '720' in text,(n,'full134/index5/index720 handoff missing')
 assert any('fixed rational full134 constructor is completed' in g.lower() for g in by[n]['guards']),n
for n in [83,88,89]:assert D+'review-geometry/NS-index720-addendum-v1.json' in {x['path']for x in by[n]['evidence']}
assert any('same-campaign407 postactivation' in g for g in by[87]['guards'])
assert len(serviceids)==4
runtime=read(D+'review-runtime/review-v1.json');assert runtime['status']=='PASS'
assert runtime['inherited_service_count']==229 and runtime['new_services']==4 and runtime['proposed_service_count']==233
reg=read(runtime['proposed_service_registry']);assert {s['id']for s in reg['services'][229:]}==serviceids
for ref in refs(runtime):check(ref)
result=dict(schema='Theory407IndependentCurrentSelectionReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,records=89,selected_records=pin(SEL),root_mathematics=pin(MATH),unique_pin_checks=len(checked),reviewed_records=reviewed,original_candidate_and_receiver_history_preserved=True,all_independent_per_ordinal_qualifications_retained=True,reviewed_lane_counts=dict(Counter(r['lane']for r in rows)),checked_service_ids=sorted(serviceids),runtime_review=pin(D+'review-runtime/review-v1.json'),reviewed_required_qualifications=['Two distinct original rank4 producers and fixed full134 rational Hodge40 equations are complete local inputs.','Compact index5 and explicit NS overlattice index720 columns remain; no integral generation or family transport follows.','Special a1/3 surface and fixed a2 are distinct; special82 is not full84.','The octic global normal result extends an already local predecessor statement; no fabricated erratum.','AS3 genus3 and geometry A5 genus2 receivers remain distinct.','Retained full Brownian input requires unused angular/future information.','Initial integral pre-repair seal is unavailable; reviewed finalv2 is the valid target.','Written results, callable checked instances and native grammar authority remain distinct.'],limitation='This exact selected-record/guard/evidence review adds no89-fold independent mathematical replay and claims no public activation.')
freeze('current-selection-review-v1.json',result)
print(json.dumps(dict(status='PASS-ADVISORY',records=89,checked_unique_pins=len(checked),services=len(serviceids))))
