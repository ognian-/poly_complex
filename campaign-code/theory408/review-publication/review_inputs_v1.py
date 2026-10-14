"""Independent final root input projection audit, no publication writes."""
from audit_support_v1 import *
from collections import Counter
from fractions import Fraction
import argparse
p=argparse.ArgumentParser();p.add_argument('--decisions',required=True);p.add_argument('--sha256',required=True);a=p.parse_args()
assert pin(a.decisions)['sha256']==a.sha256
j=read(a.decisions)
for ref in refs(j):check(ref)
assert j['root_adjudicated'] is True and j['automatic_promotions']==0
assert j['new_whole_binding_closures']==j['new_exact_local_discharges']==j['new_native_rules']==j['new_native_interfaces']==0
assert j['binding_completion_admission'] is None and j['record_count']==j['successor_test_count']==89 and j['new_checked_services']==4
S=read(H+'selected-records-input-v1.json')['records'];ids={r['id']for r in S}
assert Counter(rid for g in j['work_groups']for rid in g['record_ids'])==Counter(ids)
assert len(j['work_groups'])==20 and len(set(j['families'].values()))==j['family_count']==36
assert set(j['families'])==ids and set(j['families'].values())<=ids
assert len(j['coordinates'])==len({r[0]for r in j['coordinates']})
assert all(r[1]in ids for r in j['coordinates'])
assert j['candidate_service_contracts']==pin(H+'candidate-service-contracts-v2.json')
contracts=read(j['candidate_service_contracts'])['services'];proposals=read(D+'review-runtime/candidate-service-contract-proposals-v2.json')['services']
assert contracts==proposals
assert {r['id']for r in contracts}=={s for r in S for s in r['callable_services']}
assert j['local_binding_independent_review']==pin(OUT+'local-binding-review-v1.json')
assert j['runtime_review']==pin(D+'review-runtime/review-v2.json')
total=sum(Fraction(str(r['total']))for r in j['effort_rows']);protected=sum(Fraction(str(r['protected']))for r in j['effort_rows'])
assert (total,protected)==(482,176) and protected/total>=Fraction(1,4)
assert len({r['lane']for r in j['effort_rows']})==len(j['effort_rows'])
assert j['source_context']['literal_source_actions']==46 and j['source_context']['additional_source_followups']==71 and j['source_context']['source_consumer_pairs']==387
assert len(j['source_growth_records'])==11
assert j['halo']['hard_gates_closed']==0 and len(j['halo']['clients'])==4
adopt=read(j['publication_evidence_adoption'])
for ref in refs(adopt):check(ref)
out=dict(schema='Theory408IndependentPublicationInputReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_decisions=pin(a.decisions),unique_pins_checked=len(checked),selected_records=pin(H+'selected-records-input-v1.json'),records=89,works=20,mathematical_families=36,checked_services=4,new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0,completed_inputs=131,pending_bindings=2299,source_followups=117,source_consumer_pairs=387,effort=dict(substantive=str(total),protected=str(protected),fraction=str(protected/total),estimated_not_measured=True),service_rows_exactly_equal_fresh_proposals=True,whole_binding_admission_is_null=True,authority='Independent exact root input review; root alone publishes. Metadata compatibility corrections retain their archived prior inputs and do not alter mathematics.',pending=['Actual root publication and postactivation public validation','Official continuity and closure gates'])
freeze('publication-input-review-v1.json',out)
print(json.dumps(dict(status='PASS-ADVISORY',pins=len(checked),total=str(total),protected=str(protected))))
