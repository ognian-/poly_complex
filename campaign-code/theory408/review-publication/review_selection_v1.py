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
  assert n==87;required=[];assert D+'review-runtime/router-independent-review-v1.json' in evid
 assert set(required)<=set(r['guards']),(n,set(required)-set(r['guards']))
 assert MATH in evid
 serviceids.update(r['callable_services'])
 reviewed.append(dict(ordinal=n,id=r['id'],original_candidate=r['original_candidate'],independent_required_guards=len(required),candidate_and_receiver_exactly_preserved=True,authority='reviewed scoped written result; separate checked-service and native authority'))
by={r['ordinal']:r for r in rows}
for n in (83,88,89):
 assert H+'marking/polarization-proof-qualification-v1.md' in {x['path']for x in by[n]['evidence']}
 assert any('index4' in g or 'index-four' in g or 'index4' in by[n]['remaining_operand'] for g in by[n]['guards'])
for n in (18,23,30,31):
 if n in aq:
  assert any('[0,1/20]' in g or '[0, 1/20]' in g or '0,1/20' in g for g in by[n]['guards']) or not any(x['family_id']=='Periods' for x in aq[n]['family_qualifications'])
assert any('Same-campaign408 postactivation' in g for g in by[87]['guards'])
assert len(serviceids)==4
router=read(D+'review-runtime/router-independent-review-v1.json')
for ref in refs(router):check(ref)
result=dict(schema='Theory408IndependentCurrentSelectionReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,records=89,selected_records=pin(SEL),root_mathematics=pin(MATH),unique_pin_checks=len(checked),reviewed_records=reviewed,original_candidate_and_receiver_history_preserved=True,all_independent_per_ordinal_qualifications_retained=True,reviewed_lane_counts=dict(Counter(r['lane']for r in rows)),checked_service_ids=sorted(serviceids),router_review=pin(D+'review-runtime/router-independent-review-v1.json'),reviewed_required_qualifications=['Compact integral22 gluing and primitive NS18 are completed inputs; actual equations generate only index4, with two remaining root targets.','Primitive product star includes primitive(1,1) tensor primitive(1,1) components; mandatory corrected proof is included.','The1620 conic class enumeration is not1620 executable polynomial ideals; only explicit orbit equations receive construction authority.','Special84 rational basis is not an original134 or relative18 marked converter.','Actual M81 is in B(L2), not commutative L-infinity or a smooth H1 realization; callable real-rational matrices are bounded.','Theory365 finite Fox-H exclusion is completed original-law input with precise common-strip guards and zero new proof credit.','Moving-period numerical derivative and Taylor bounds are restricted to[0,1/20].','All inherited Thorin K-and-epsilon and bounded-Laplace-window guards survive cumulative qualification.','Written results, separately callable exact checks and native constructions retain distinct authority.'],limitation='Exact selected-record, guard and evidence integrity audit; not89 independent new proof reconstructions, public activation or whole-binding completion.')
freeze('current-selection-review-v1.json',result)
print(json.dumps(dict(status='PASS-ADVISORY',records=89,checked_unique_pins=len(checked),services=len(serviceids))))
