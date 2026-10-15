from common_v1 import *
from copy import deepcopy
I,IN,S,B,T,ctx,V,ctxby,op=opening(); old=read(IN['source_followups'])
aliases=deepcopy(read(IN['current_source_identity_merge_audit'])['aliases'])
aliases.update({'Hesselholt-de-Rham-Witt':'hesselholt-big-de-rham-witt-notes','2609.34819-weighted-Cartier':'t415-root-Cech-Cartier-2609.34819','2609.23722v1':'t414-determinant-2609.23722v1','2102.05016':'2102.05016v3','1101.5847':'1101.5847v2'})
fm=read(D+'integral/family-receiver-passes-v1.json'); families={f:sorted(int(n)for n,fs in fm['test_family_map'].items()if f in fs)for f in fm['families']}
updates=[]
def app(sid,ns,rr,body=None):
 literal=sid;sid=aliases.get(str(sid),sid);kind='literal'if str(sid).isdecimal()else'supplemental';sid=int(sid)if kind=='literal'else sid
 assert ns and all(type(n)is int and 1<=n<=89 for n in ns)
 updates.append(dict(source_id=sid,source_kind=kind,literal_source_identity=literal,consumer_test_ordinals=sorted(set(ns)),primary_application=rr,exact_source_body=body,full_original_application_preserved=True,source_reading_or_registration_credit=0,automatic_promotions=0))
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('geometry/new-source-followups-v1.json','followups'),('runtime/new-source-followups-v1.json','sources')]:
 for r,rr in rows(D+tail,key):app(r.get('source_id',r.get('id')),r['consumer_test_ordinals'],rr,r.get('source')or r.get('canonical_body_sha256'))
for r,rr in rows(D+'integral/source-to-execution-v1.json'):
 sid=r['source_id'];canon=aliases.get(str(sid),sid)
 fs=[f for f,x in fm['families'].items()if any(aliases.get(str(s),s)==canon for s in x['sources'])]
 assert fs,(sid,'missing exact family mapping');ns=sorted({n for f in fs for n in families[f]});app(sid,ns,rr,r.get('body_pins'))
# The source-directed reconstruction consumes established identities, not new labels.
for sid,ns in [('villaflor-loyola-1812.03964v5-conic-periods',[76,78,88]),('MS1908.03221v2',[76,78,88]),('DFV2112.14818v2',[76,78,88])]:app(sid,ns,ref(D+'root/marking/reconstruction-source-proposal-v1.json'))
# Preserve every actual source-surprise application and its exact bounded feedback.
sur=read(D+'source-surprise/proposal-freeze-v1.json')
for pi,ns in [(0,[20,33]),(1,[15,33]),(2,[42,48]),(3,[58,67])]:
 pr=sur['proposals'][pi]
 for si in pr['source_indices']:
  body=sur['sources'][si];sid=body['path'].split('/arxiv/')[1].split('/')[0]
  app(sid,ns,ref(D+'source-surprise/advisory-v2.json','/feedback/'+str(pi)),body)
app('CPS2104.05576v1',[88],ref(P+'literal-semantic-predecision-v1.json','/mathematical_comparison/CPS'))
oldids={r['id']for r in old['additional_source_followups']};newids=[];new=[]
for r in updates:
 if r['source_kind']=='literal'or r['source_id']in oldids or r['source_id']in newids:continue
 sid=r['source_id'];newids.append(sid);apps=[x for x in updates if x['source_id']==sid]
 new.append(dict(id=sid,source_id=sid,source_kind='supplemental',consumer_test_ordinals=sorted({n for x in apps for n in x['consumer_test_ordinals']}),full_primary_application_refs=[x['primary_application']for x in apps],source_identity_is_not_a_theorem=True,new_followup_registration=True,new_paper_body_credit=0,new_paper_body_credit_requires_separate_exact_body_history_adjudication=True,source_action_closed=False,root_adoption_required=True,automatic_promotions=0))
assert len(old['source_actions'])==46 and len(oldids)==112
p=save('source-identity-applications-v2',dict(schema='Theory417SourceIdentityApplications-v1',aliases=aliases,rows=updates,inherited_sources=IN['source_followups'],new_ids=newids,new_identity_count=len(newids),inherited_literal_count=46,inherited_supplemental_count=112,old_source_records_unchanged=True,new_body_discovery_credit=0,identity_scope='New registration means absent from the inherited active followup identity set. It does not mean first corpus appearance, new source theorem, or new-paper execution credit. Exact body versions remain pinned per application; unresolved2610.06518 version remains unresolved.',automatic_promotions=0))
s=save('source-followups-prepared-v1',dict(schema='Theory417AdvisorySourceFollowups-v1',source_actions=deepcopy(old['source_actions']),additional_source_followups=deepcopy(old['additional_source_followups'])+new,count=46,inherited_additional_source_count=112,additional_source_count=112+len(new),inherited_exact_source_records=IN['source_followups'],current_source_update_universe=p,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=newids,root_adoption_required=True,automatic_promotions=0))
save('integral-family-consumer-routing-v1',dict(schema='Theory417IntegralFamilyDiscoveryRouting-v1',families=families,evidence=[pin(D+'integral/family-receiver-passes-v1.json')],routing_is_not_execution=True,root_adoption_required=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',new_ids=newids,source_followups=s,updates=len(updates)),indent=2))
