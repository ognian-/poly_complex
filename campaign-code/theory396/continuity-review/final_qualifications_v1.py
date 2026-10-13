from common_v1 import *
import copy
cp='campaign-code/theory396/root/selected-records-input-v3.json';C=read(cp)['records']
old='Weighted U translations can be made isometric only with an explicitly invariant weight.'
new='Weighted U translations are unitary for the domain proof only with BOTH an explicitly G-invariant Riemannian metric and a G-invariant weight, using the same pullback in every degree.'
p=copy.deepcopy(read(OUT/'parent-substantive-passes-v2.json'));assert old in p['parents'][41]['receiver_local_argument'];p['parents'][41]['receiver_local_argument']=p['parents'][41]['receiver_local_argument'].replace(old,new);p['current_guard_addendum']=dict(original_fresh_boundary_source=pin(OUT/'parent_boundaries_v1.py'),metric_and_weight_invariance_explicit=True,root_proof=pin('campaign-code/theory396/root/translation-domain-adjudication-v1.md'));pp=save('parent-substantive-passes-v3.json',p)
def rep(v):
 if isinstance(v,str):return v.replace(old,new)
 if isinstance(v,list):return [rep(x)for x in v]
 if isinstance(v,dict):
  if v.get('manifest',{}).get('path')=='campaign-code/theory396/continuity-review/parent-substantive-passes-v2.json':return dict(v,manifest=pp)
  return {k:rep(x)for k,x in v.items()}
 return v
for stem in ['complete-binding-supplement','producer-probe-results','local-debt-lifecycle-advisory']:
 ext='.json.gz'if stem in ['complete-binding-supplement','producer-probe-results']else'.json'
 x=rep(read(OUT/(stem+'-v2'+ext)))
 if stem=='complete-binding-supplement':x['shared_parent_investigations']=pp
 save(stem+'-v3'+ext,x)
traj='campaign-code/theory396/trajectory-policy/advisory-packet-v1.json';tr=read(traj)
d=copy.deepcopy(read(OUT/'new-discovery-handoff-v2.json'));q=dict(id='same-output-AF-zeta-producer-ranking',tests=[71,74],next_exact_test=tr['successor_question'],evidence=pin(traj),origin='accepted-trajectory-policy-discovery',parents=sorted(set(C[70]['parents']+C[73]['parents'])),mandatory_successor_consumers=True,whole_parent_closed=False,guards=['Both candidate producers need independent receiver-local admission before eligibility.','Direct-spectrum requires Re(s)>2 with a certified tail; meromorphic continuation retains its separate pole and resource guards.','Use same typed output, equal checker budgets and whole-AF-family holdouts; companion algorithms remain one mathematical family.','No current learned ranking gain, current second service or ready training data is inferred.'],automatic_promotions=0);d['questions'].append(q);dp=save('new-discovery-handoff-v3.json',d)
port=rep(copy.deepcopy(read(OUT/'successor-test-portfolio-v3.json')));port['new_discovery_handoff']=dp;port['complete_binding_handoff']=pin(OUT/'complete-binding-supplement-v3.json.gz');port['trajectory_current_evaluation']=pin(traj)
for t in port['tests']:
 for r in t['additional_discovery_questions']:r['question']['manifest']=dp
 if t['ordinal']in[71,74]:t['additional_discovery_questions'].append(dict(id=q['id'],question=ptr(OUT/'new-discovery-handoff-v3.json','/questions/'+str(len(d['questions'])-1)),next_exact_test=q['next_exact_test'],guards=q['guards']))
port['previous_advisory']=pin(OUT/'successor-test-portfolio-v3.json');po=save('successor-test-portfolio-v4.json',port)
pres=copy.deepcopy(read(OUT/'successor-preservation-v3.json'));pres.update(binding_supplement=pin(OUT/'complete-binding-supplement-v3.json.gz'),parent_passes=pp,successor_portfolio=po,new_discovery_handoff=dp,previous_advisory=pin(OUT/'successor-preservation-v3.json'));save('successor-preservation-v4.json',pres)
sa=copy.deepcopy(read(OUT/'source-action-addenda-v2.json'));sa['rows'][23]['current_changed_applications'].append(dict(lane='fresh-trajectory-policy',full_review=pin(traj),actual_receiver_pass='21 canonical episodes and3 candidate action contracts in2 mathematical families; each symbolic policy uses12 of21 allocated checker calls with6 valid,3 useful partial,3 hostile rejected and9 bounded no-path/abstentions.',source_guard='Each exact request schema has at most one eligible producer: this tests dispatch and guards, not ranking improvement. No fitting, model, RL or admissible training ESS.',next_source_application=q['next_exact_test'],changed_evidence=[pin('campaign-code/theory396/trajectory-policy/evaluation-v1.json')],operative_current_qualification_refs=[pin('campaign-code/theory396/trajectory-policy/publication-qualification-v1.json')],new_paper_execution_credit=0))
sap=save('source-action-addenda-v3.json',sa)
sf=copy.deepcopy(read(OUT/'source-followups-v2.json'));sf['current_source_addenda']=sap;sf['previous_advisory']=pin(OUT/'source-followups-v2.json');sfp=save('source-followups-v3.json',sf)
# Explicit current source routing in final successor while preserving all arrays.
port=copy.deepcopy(port);port['source_followups']=sfp;port['previous_advisory']=po;po=save('successor-test-portfolio-v5.json',port)
pres.update(source_followups=sfp,successor_portfolio=po,previous_advisory=pin(OUT/'successor-preservation-v4.json'));save('successor-preservation-v5.json',pres)
print('Final additive guards,26 mandatory discovery questions and actual trajectory source23 evaluation preserved.')
