"""Exact source identity/application conservation; no paper or execution credit."""
from common_v1 import *
from copy import deepcopy
I,IN,S,B,T,ctx,V,ctxby,op=opening();old=read(IN['source_followups']);prior=read(IN['current_source_identity_merge_audit']);aliases=deepcopy(prior['aliases']);oldids={r['id']for r in old['additional_source_followups']};updates=[];audit=[]
fm=read(D+'integral-history/family-receiver-passes-v1.json');families={f:sorted(int(n)for n,fs in fm['test_family_map'].items()if f in fs)for f in fm['families']}
# Literal action4 already identifies exactly this paper. Compare full body hash,
# not body_sha256, which the readers use for different selected line spans.
a=read(D+'analytic/source-read-receipts-v1.json')['rows'][1]
h=next(x for x in prior['rows']if x['source_id']==4 and x.get('exact_source_body',{}).get('path')==a['path'])
p=pin(a['path']);assert p['sha256']==a['sha256']==h['exact_source_body']['sha256']
aliases['2609.15902-conditional-entropy']=4
audit.append(dict(alias='2609.15902-conditional-entropy',canonical=4,exact_primary_body=p,historical_application=ref(IN['current_source_identity_merge_audit'],'/rows/'+str(prior['rows'].index(h))),current_source_read=ref(D+'analytic/source-read-receipts-v1.json','/rows/1'),identical_full_body_digest=True,selected_excerpt_digests_are_not_body_identity=True))
bodyby={}
reads=read(D+'analytic/source-read-receipts-v1.json')['rows']
for sid,i in [('Araki1976-relative-entropy-lower-semicontinuity',6),('Stacks07GK-divided-power-axioms',7),('cantor-af-2610.01460',0),('2609.15902-conditional-entropy',1),('hesselholt-big-de-rham-witt-notes',2)]:bodyby[sid]=[pin(reads[i]['path'])]
bodyby['dlmf-gamma-beta-2026-10-15']=[dict(primary_url=reads[i]['url'],actual_web_read_receipt=ref(D+'analytic/source-read-receipts-v1.json','/rows/'+str(i)),local_body_unavailable=True)for i in [4,5]]
rootreads=read(D+'root/sources/primary-read-v1.json')['rows'];rid={'neurohr-thesis-2018':'neurohr-thesis','massey-9908101':'massey-sebastiani-9908101'}
for x in rootreads:bodyby[x['source']]=[pin(x[k])for k in ['pdf','text','file']if k in x]
for sid,source in rid.items():bodyby[sid]=bodyby[source]
def app(r,rr,ns=None):
 sid0=r.get('source_id',r.get('id'));sid=aliases.get(str(sid0),sid0);kind='literal'if str(sid).isdecimal()else'supplemental';sid=int(sid)if kind=='literal'else sid
 ns=ns or r.get('consumer_test_ordinals');assert ns,(sid,'missing consumers')
 body=r.get('source_body',r.get('source_application',{}).get('source_read'))
 bodies=[pin(body)]if body and isinstance(body,dict)and 'path'in body else bodyby.get(sid0,[])
 updates.append(dict(source_id=sid,source_kind=kind,literal_source_identity=sid0,consumer_test_ordinals=sorted(set(ns)),primary_application=rr,exact_source_bodies=bodies,full_original_application_preserved=True,source_reading_or_registration_credit=0,automatic_promotions=0))
for tail in ['integral-history/new-source-followups-v1.json','integral-history/source-to-execution-v1.json']:
 for r,rr in rows(D+tail):
  sid=aliases.get(str(r['source_id']),r['source_id']);fs=[f for f,x in fm['families'].items()if any(aliases.get(str(s),s)==sid for s in x['sources'])];assert fs,(sid,'missing family');app(r,rr,sorted({n for f in fs for n in families[f]}))
for tail,key in [('analytic/new-source-followups-v1.json','rows'),('geometry/new-source-followups-v1.json','rows'),('root/new-source-followups-v1.json','additional_source_followups'),('runtime/new-source-followups-v1.json','sources')]:
 for r,rr in rows(D+tail,key):app(r,rr)
# Check every directly supplied body and retain per-application provenance even
# when the canonical paper already exists. No merge based on title similarity.
for u in updates:
 for b in u['exact_source_bodies']:
  if 'path'in b:pin(b)
newids=[];new=[]
for r in updates:
 if r['source_kind']=='literal'or r['source_id']in oldids or r['source_id']in newids:continue
 sid=r['source_id'];newids.append(sid);apps=[x for x in updates if x['source_id']==sid]
 new.append(dict(id=sid,source_id=sid,source_kind='supplemental',consumer_test_ordinals=sorted({n for x in apps for n in x['consumer_test_ordinals']}),full_primary_application_refs=[x['primary_application']for x in apps],exact_source_bodies=[b for x in apps for b in x['exact_source_bodies']],source_identity_is_not_a_theorem=True,new_followup_registration=True,new_paper_body_credit=0,new_paper_body_credit_requires_separate_exact_body_history_adjudication=True,source_action_closed=False,root_adoption_required=True,automatic_promotions=0))
assert len(old['source_actions'])==I['counts']['literal_sources'] and len(oldids)==I['counts']['supplemental_sources']
p=save('source-identity-applications-v5',dict(schema='Theory424SourceIdentityApplications-v1',aliases=aliases,inherited_aliases=prior['aliases'],exact_identity_addenda=audit,rows=updates,inherited_sources=IN['source_followups'],new_ids=newids,new_identity_count=len(newids),inherited_literal_count=46,inherited_supplemental_count=138,old_source_records_unchanged=True,new_body_discovery_credit=0,identity_scope='Active followup identity conservation; all current applications stay explicit; no first corpus appearance or execution credit.',automatic_promotions=0))
s=save('source-followups-prepared-v5',dict(schema='Theory424AdvisorySourceFollowups-v1',source_actions=deepcopy(old['source_actions']),additional_source_followups=deepcopy(old['additional_source_followups'])+new,count=46,inherited_additional_source_count=138,additional_source_count=138+len(new),inherited_exact_source_records=IN['source_followups'],current_source_update_universe=p,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=newids,root_adoption_required=True,automatic_promotions=0))
save('integral-family-consumer-routing-v1',dict(schema='Theory424IntegralFamilyDiscoveryRouting-v1',families=families,evidence=[pin(D+'integral-history/family-receiver-passes-v1.json')],routing_is_not_execution=True,root_adoption_required=True,automatic_promotions=0))
save('source-preparation-qualification-v3',dict(schema='Theory424SourcePreparationQualification-v1',active_identity_audit=p,prepared_followups=s,inherited_identity_qualification=IN['current_source_identity_merge_audit'],all_new_ids_are_followup_ids_not_claims_of_new_corpus_papers=True,analytic_NIST_reuses_existing_DLMF_Gamma_body_family=True,automatic_promotions=0))
save('exact-source-body-alias-audit-v1',dict(schema='Theory424ExactSourceBodyAliasAudit-v1',status='PASS',rows=audit,all_current_application_bodies=[dict(source_id=u['source_id'],application=u['primary_application'],bodies=u['exact_source_bodies'])for u in updates],operative_source_preparation=p,new_corpus_paper_credit=0,new_followup_identity_count=len(newids),automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',new_ids=newids,source_followups=s,updates=len(updates))))
