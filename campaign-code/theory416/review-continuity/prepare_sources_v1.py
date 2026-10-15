from common_v1 import *
from copy import deepcopy
I,IN,S,B,T,ctx,V,ctxby,op=opening(); old=read(IN['source_followups'])
aliases={'2609.37610':8,'2609.37610v1':8,'2610.02987':19,'2609.18351v1':'t415-graph-bidomain-2609.18351v1','2609.18351v1-graph-bidomain':'t415-graph-bidomain-2609.18351v1','hesselholt-drw-notes':'hesselholt-big-de-rham-witt-notes','2609.29011':'2609.29011v1','2609.21287':'2609.21287v1','2609.17139':'2609.17139v1','2609.23941':'2609.23941v1','2609.21189':'2609.21189v1'}
family_consumers={'work2':[1,3,38,39,53,54,55,83],'inverse':[1,3,38,39,53,54,61,83],'bidomain':[1,3,9,10,28,30,34,35,37,54,55,56,58,60,61,65,66,67,70,72,75],'heisenberg':[2,3,16,38,46,60,73,83],'bogomolov':[2,3,16,38,46,60,73,83],'q8':[4,73,83],'signed':[5,16,39,83,88],'physical':[6,7,30,36,63,65],'boundary':[4,10,25,28,58,66,67,73],'as3':[26,27,31,42,43,48,51,68],'witt':[26,27,42,48,51,68],'octic':[23,24,29,32,33,76,78,79,80,81,82,86,88,89]}
orig=read('campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions'];assert '2609.37610' in json.dumps(orig[8])and'2610.02987'in json.dumps(orig[19])
updates=[]
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('geometry/new-source-followups-v1.json','followups'),('root/marking/new-source-followups-v1.json','sources'),('runtime/new-source-followups-v2.json','sources'),('integral/source-to-execution-v1.json','rows')]:
 for r,rr in rows(D+tail,key):
  literal=r.get('source_id',r.get('id',r.get('source')));assert isinstance(literal,(int,str));sid=aliases.get(str(literal),literal);kind='literal'if str(sid).isdecimal()else'supplemental';sid=int(sid)if kind=='literal'else sid
  ns=r.get('consumer_test_ordinals')or sorted({n for f in r['families']for n in family_consumers[f]})
  updates.append(dict(source_id=sid,source_kind=kind,literal_source_identity=literal,consumer_test_ordinals=ns,primary_application=rr,exact_source_body=r.get('body',r.get('source'))if isinstance(r.get('body',r.get('source')),dict)else None,full_original_application_preserved=True,source_reading_or_registration_credit=0,automatic_promotions=0))
oldids={r['id']for r in old['additional_source_followups']};newids=[];new=[]
for r in updates:
 if r['source_kind']=='literal'or r['source_id']in oldids or r['source_id']in newids:continue
 sid=r['source_id'];newids.append(sid);apps=[(i,x)for i,x in enumerate(updates)if x['source_id']==sid]
 new.append(dict(id=sid,source_id=sid,source_kind='supplemental',consumer_test_ordinals=sorted({n for i,x in apps for n in x['consumer_test_ordinals']}),full_primary_application_refs=[x['primary_application']for i,x in apps],source_identity_is_not_a_theorem=True,new_followup_registration=True,new_paper_body_credit=0,new_paper_body_credit_requires_separate_exact_body_history_adjudication=True,source_action_closed=False,root_adoption_required=True,automatic_promotions=0))
assert len(newids)==7
p=save('source-identity-applications-v1',dict(schema='Theory416SourceIdentityApplications-v1',aliases=aliases,rows=updates,inherited_sources=IN['source_followups'],literal_identity_evidence=pin('campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json'),new_ids=newids,new_identity_count=len(newids),old_source_records_unchanged=True,new_body_discovery_credit=0,automatic_promotions=0))
s=save('source-followups-v1',dict(schema='Theory416AdvisorySourceFollowups-v1',source_actions=deepcopy(old['source_actions']),additional_source_followups=deepcopy(old['additional_source_followups'])+new,count=46,inherited_additional_source_count=105,additional_source_count=112,inherited_exact_source_records=IN['source_followups'],current_source_update_universe=p,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=newids,root_adoption_required=True,automatic_promotions=0))
save('integral-family-consumer-routing-v1',dict(schema='Theory416IntegralFamilyDiscoveryRouting-v1',families=family_consumers,evidence=[pin(D+'integral/family-receiver-passes-v1.json'),pin(D+'integral/current-producer-comparisons-v1.json'),pin(D+'root/marking/consumer-handoff-v1.json')],routing_is_not_execution=True,root_adoption_required=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',new_ids=newids,source_followups=s,updates=len(updates)),indent=2))
