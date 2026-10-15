"""Preserve exact active source identities and receiver applications; zero execution credit."""
from common_v1 import *
from copy import deepcopy
I,IN,S,B,T,ctx,V,ctxby,op=opening();old=read(IN['source_followups']); prior=read(IN['current_source_identity_merge_audit']); aliases=deepcopy(prior['aliases']);oldids={r['id']for r in old['additional_source_followups']}
# These identities follow the exact predecessor body applications, not title similarity.
newaliases={'2609.15902v1':4,'2609.15902':4,'2609.22952v1':'2609.22952v1-positive-Gamma-Tonelli','2609.22952':'2609.22952v1-positive-Gamma-Tonelli','2610.01460':'cantor-af-2610.01460'}
for k,v in newaliases.items():assert k not in aliases or aliases[k]==v
aliases.update(newaliases);updates=[]
fm=read(D+'integral-history/family-receiver-passes-v1.json');families={f:sorted(int(n)for n,fs in fm['test_family_map'].items()if f in fs)for f in fm['families']}
def app(sid,ns,rr,body=None):
 original=sid;sid=aliases.get(str(sid),sid);kind='literal'if str(sid).isdecimal()else'supplemental';sid=int(sid)if kind=='literal'else sid
 assert ns and all(type(n)is int and 1<=n<=89 for n in ns),(sid,ns)
 updates.append(dict(source_id=sid,source_kind=kind,literal_source_identity=original,consumer_test_ordinals=sorted(set(ns)),primary_application=rr,exact_source_body=body,full_original_application_preserved=True,source_reading_or_registration_credit=0,automatic_promotions=0))
for tail in ['integral-history/new-source-followups-v1.json','integral-history/source-to-execution-v1.json']:
 for r,rr in rows(D+tail):
  sid=aliases.get(str(r['source_id']),r['source_id']);fs=[f for f,x in fm['families'].items()if any(aliases.get(str(s),s)==sid for s in x['sources'])];assert fs,(sid,'missing exact family routing');ns=sorted({n for f in fs for n in families[f]});app(r['source_id'],ns,rr,r.get('source_body'))
for r,rr in rows(D+'geometry/new-source-followups-v1.json'):app(r['source_id'],r['consumer_test_ordinals'],rr,r['source_application'].get('source_read'))
analytic=read(D+'analytic/proposed-records-v1.json')['records']
def an(f):return [r['ordinal']for r in analytic if f in r['semantic_family_ids']]
for sid,f,i in [('2609.15902v1','npt',0),('2609.22952v1','mellin',1),('hesselholt-big-de-rham-witt-notes','witt',2)]:
 app(sid,an(f),ref(D+'analytic/mechanism-comparisons-v1.json','/mechanisms/'+f),read(D+'analytic/source-read-receipts-v1.json')['rows'][i])
app('2609.22952v1',an('period'),ref(D+'analytic/mechanism-comparisons-v1.json','/mechanisms/period'),read(D+'analytic/source-read-receipts-v1.json')['rows'][1])
app('2610.01460',an('af'),ref(D+'analytic/mechanism-comparisons-v1.json','/mechanisms/af'),ref(D+'analytic/source-read-af-v1.json'))
for sid,ns,i in [('2609.33491',[83,88,89],0),('2609.17703v1',[83,88,89],1)]:app(sid,ns,ref(D+'root/proposed-records-v3.json','/records/4'),read(D+'root/source-read-v1.json')['sources'][i])
# Actual runtime applications must exist before this preparation is frozen.
assert read(D+'runtime/new-source-followups-v1.json')['new_sources']==[]
for i,sid in enumerate([4,'2609.22952v1-positive-Gamma-Tonelli','OAI376','kedlaya-2001-monsky-washnitzer']):app(sid,[87],ref(D+'runtime/candidate-service-contract-proposals-v1.json','/services/'+str(i)))
newids=[];new=[]
for r in updates:
 if r['source_kind']=='literal'or r['source_id']in oldids or r['source_id']in newids:continue
 sid=r['source_id'];newids.append(sid);apps=[x for x in updates if x['source_id']==sid]
 new.append(dict(id=sid,source_id=sid,source_kind='supplemental',consumer_test_ordinals=sorted({n for x in apps for n in x['consumer_test_ordinals']}),full_primary_application_refs=[x['primary_application']for x in apps],source_identity_is_not_a_theorem=True,new_followup_registration=True,new_paper_body_credit=0,new_paper_body_credit_requires_separate_exact_body_history_adjudication=True,source_action_closed=False,root_adoption_required=True,automatic_promotions=0))
assert len(old['source_actions'])==46 and len(oldids)==OPENING_COUNTS['supplemental_sources']==127
p=save('source-identity-applications-v1',dict(schema='Theory420SourceIdentityApplications-v1',aliases=aliases,inherited_aliases=prior['aliases'],exact_identity_addenda=[dict(alias=k,canonical=v,exact_current_application_refs=[u['primary_application']for u in updates if str(u['literal_source_identity'])==k],historical_identity_evidence=[IN['current_source_identity_merge_audit'],pin(P+'literal-source-identity-check-v1.json')],scope='Same source mechanism application; literal actions4 and5 both cite15902 and remain distinct. This new conditional-chain application follows4. Body versions remain distinct.')for k,v in newaliases.items()],rows=updates,inherited_sources=IN['source_followups'],new_ids=newids,new_identity_count=len(newids),inherited_literal_count=46,inherited_supplemental_count=127,old_source_records_unchanged=True,new_body_discovery_credit=0,identity_scope='Identity conservation, not first corpus appearance or execution credit.',automatic_promotions=0))
s=save('source-followups-prepared-v1',dict(schema='Theory420AdvisorySourceFollowups-v1',source_actions=deepcopy(old['source_actions']),additional_source_followups=deepcopy(old['additional_source_followups'])+new,count=46,inherited_additional_source_count=127,additional_source_count=127+len(new),inherited_exact_source_records=IN['source_followups'],current_source_update_universe=p,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=newids,root_adoption_required=True,automatic_promotions=0))
save('integral-family-consumer-routing-v1',dict(schema='Theory420IntegralFamilyDiscoveryRouting-v1',families=families,evidence=[pin(D+'integral-history/family-receiver-passes-v1.json')],routing_is_not_execution=True,root_adoption_required=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',new_ids=newids,source_followups=s,updates=len(updates))))
