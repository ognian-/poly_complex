"""Append root's prospective Picard question without promoting a result."""
from common_v1 import *
from copy import deepcopy

M=read(OUT/'current-role-map-v1.json');V=deepcopy(M['current_roles'])
candidate=pin('campaign-code/theory400/root/successor-six-factor-candidate-v1.json')
raw=read(candidate)
question='Candidate for consumers66 and73: quotient the12 covector orbit by ± into six pairs and realize its signed factor action on C11^6 using the hyperelliptic involution sending D to -D. Check chosen representatives, the sign cocycle and all120 group compositions; prove the retained Pic0[5] rank3 injection by coordinate restrictions, and retain field, Frobenius/norm, original state/cup/clock and higher coherence guards. No six-factor construction has been proved in Theory400.'
disc=read(V['new_discovery_handoff']);matches=[d for d in disc['questions']if d['id']=='actual-12factor-adjoint-Picard'];assert len(matches)==1
d=matches[0];assert {66,73}<=set(d['tests'])
d['next_exact_test']+=' '+question
d['additional_candidate_successor_question']=dict(candidate=candidate,consumer_test_ordinals=[66,73],question=question,status='candidate-unexecuted',current_campaign_result=False,automatic_promotions=0)
for n in (66,73):
 d['declared_primary_next_questions_by_consumer'][str(n)].append(question)
 d['current_consumer_probes'][str(n)]['additional_candidate_experiment']=dict(candidate=candidate,question=question,mandatory_next_campaign_attempt=True,status='candidate-unexecuted',automatic_promotions=0)
d['evidence'].append(candidate)
disc.update(previous_revision=V['new_discovery_handoff'],root_prospective_addendum=candidate)
newdisc=save('new-discovery-handoff-v2.json',disc);V['new_discovery_handoff']=newdisc
port=read(V['successor_test_portfolio']);port.update(previous_revision=V['successor_test_portfolio'],new_discovery_handoff=newdisc)
for t in port['tests']:
 for q in t['additional_discovery_questions']:
  q['question']['manifest']=newdisc
  if q['id']==d['id']:q['next_exact_test']=d['next_exact_test']
 if t['ordinal']in (66,73):t['additional_successor_candidates']=[dict(candidate=candidate,discovery_id=d['id'],question=question,mandatory_next_campaign_attempt=True,current_campaign_result=False,automatic_promotions=0)]
newport=save('successor-test-portfolio-v2.json',port);V['successor_test_portfolio']=newport
preserve=read(V['successor_preservation']);preserve.update(previous_revision=V['successor_preservation'],successor_portfolio=newport,additional_candidate_successor=candidate,additional_candidate_consumers=[66,73],additional_discovery_group_count=0,additional_discovery_pair_count=0)
V['successor_preservation']=save('successor-preservation-v2.json',preserve)
M.update(previous_revision=pin(OUT/'current-role-map-v1.json'),current_roles=V,root_prospective_addendum=candidate)
save('current-role-map-v2.json',M)
print('Prospective six-factor candidate preserved for consumers66/73; no new result, group, pair or authority.')
