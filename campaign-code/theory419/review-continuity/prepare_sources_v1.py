"""Preserve active source identities and append exact current applications, not credit."""
from common_v1 import *
from copy import deepcopy
I,IN,S,B,T,ctx,V,ctxby,op=opening();old=read(IN['source_followups'])
inherited_aliases=deepcopy(read(IN['current_source_identity_merge_audit'])['aliases']);aliases=deepcopy(inherited_aliases)
oldids={r['id']for r in old['additional_source_followups']}
# Exact bibliographic identities; application and source-body versions stay pinned separately.
newaliases={'2609.17703v1':'2609.17703v1-prym-polarization','math/0105031v2':'kedlaya-2001-monsky-washnitzer','math/0105031':'kedlaya-2001-monsky-washnitzer','2609.33491v1':'fonollosa-2609.33491-Kummer-valuation-marking','2609.33491':'fonollosa-2609.33491-Kummer-valuation-marking','blanchet-2401.04477v3-ribbon-Heisenberg':'2401.04477v3','2401.04477':'2401.04477v3','2609.32751':'2609.32751v1','2609.30730v1':'2609.30730v1-form-level-period-reduction'}
for k,v in newaliases.items():assert k not in aliases or aliases[k]==v
aliases.update(newaliases)
fm=read(D+'integral-history/family-receiver-passes-v1.json');families={f:sorted(int(n)for n,fs in fm['test_family_map'].items()if f in fs)for f in fm['families']}
updates=[]
def app(sid,ns,rr,body=None):
 original=sid;sid=aliases.get(str(sid),sid);kind='literal'if str(sid).isdecimal()else'supplemental';sid=int(sid)if kind=='literal'else sid
 assert ns and all(type(n)is int and 1<=n<=89 for n in ns),(sid,ns)
 updates.append(dict(source_id=sid,source_kind=kind,literal_source_identity=original,consumer_test_ordinals=sorted(set(ns)),primary_application=rr,exact_source_body=body,full_original_application_preserved=True,source_reading_or_registration_credit=0,automatic_promotions=0))
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('integral-history/new-source-followups-v1.json','rows'),('geometry/new-source-followups-v1.json','followups'),('root/new-source-followups-v1.json','rows'),('root/new-source-followups-v1.json','existing_source_applications'),('runtime/new-source-followups-v1.json','sources')]:
 for r,rr in rows(D+tail,key):app(r.get('source_id',r.get('id')),r.get('consumer_test_ordinals',r.get('candidate_successor_test_ordinals')),rr,r.get('source')or r.get('source_pin')or r.get('source_body')or r.get('canonical_body_sha256'))
for r,rr in rows(D+'integral-history/source-to-execution-v1.json'):
 sid=r['source_id'];canon=aliases.get(str(sid),sid);fs=[f for f,x in fm['families'].items()if any(aliases.get(str(s),s)==canon for s in x['sources'])];assert fs,(sid,'missing exact family routing');ns=sorted({n for f in fs for n in families[f]});app(sid,ns,rr,r.get('body_pins',r.get('source_body')))
newids=[];new=[]
for r in updates:
 if r['source_kind']=='literal'or r['source_id']in oldids or r['source_id']in newids:continue
 sid=r['source_id'];newids.append(sid);apps=[x for x in updates if x['source_id']==sid]
 new.append(dict(id=sid,source_id=sid,source_kind='supplemental',consumer_test_ordinals=sorted({n for x in apps for n in x['consumer_test_ordinals']}),full_primary_application_refs=[x['primary_application']for x in apps],source_identity_is_not_a_theorem=True,new_followup_registration=True,new_paper_body_credit=0,new_paper_body_credit_requires_separate_exact_body_history_adjudication=True,source_action_closed=False,root_adoption_required=True,automatic_promotions=0))
assert len(old['source_actions'])==46 and len(oldids)==OPENING_COUNTS['supplemental_sources']==121
identity_evidence=[dict(alias=k,canonical=v,exact_current_application_refs=[u['primary_application']for u in updates if str(u['literal_source_identity'])==k],inherited_record=ref(IN['source_followups'],'/additional_source_followups/'+str(next(i for i,r in enumerate(old['additional_source_followups'])if r['id']==v)))if v in oldids else None,scope='Same bibliographic source identity; pinned body/version/application history retained; no retrospective first-origin credit.')for k,v in newaliases.items()]
p=save('source-identity-applications-v1',dict(schema='Theory419SourceIdentityApplications-v1',aliases=aliases,inherited_aliases=inherited_aliases,exact_identity_addenda=identity_evidence,rows=updates,inherited_sources=IN['source_followups'],new_ids=newids,new_identity_count=len(newids),inherited_literal_count=46,inherited_supplemental_count=121,old_source_records_unchanged=True,new_body_discovery_credit=0,identity_scope='Active followup identity deduplication. Registration means absent from this active set, not first corpus appearance, theorem transfer, or source-execution credit.',automatic_promotions=0))
s=save('source-followups-prepared-v1',dict(schema='Theory419AdvisorySourceFollowups-v1',source_actions=deepcopy(old['source_actions']),additional_source_followups=deepcopy(old['additional_source_followups'])+new,count=46,inherited_additional_source_count=121,additional_source_count=121+len(new),inherited_exact_source_records=IN['source_followups'],current_source_update_universe=p,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=newids,root_adoption_required=True,automatic_promotions=0))
save('integral-family-consumer-routing-v1',dict(schema='Theory419IntegralFamilyDiscoveryRouting-v1',families=families,evidence=[pin(D+'integral-history/family-receiver-passes-v1.json')],routing_is_not_execution=True,root_adoption_required=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',new_ids=newids,source_followups=s,updates=len(updates))))
