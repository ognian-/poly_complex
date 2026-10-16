"""Preserve exact active source identities and receiver applications; zero execution credit."""
from common_v1 import *
from copy import deepcopy
I,IN,S,B,T,ctx,V,ctxby,op=opening();old=read(IN['source_followups']); prior=read(IN['current_source_identity_merge_audit']); aliases=deepcopy(prior['aliases']);oldids={r['id']for r in old['additional_source_followups']}
# These identities follow the exact predecessor body applications, not title similarity.
newaliases={'2609.09509v2':'2609.09509v2-stable-kernel-twist','2609.15902v1':4,'2609.15902':4,'2609.22952v1':'2609.22952v1-positive-Gamma-Tonelli','2609.22952':'2609.22952v1-positive-Gamma-Tonelli','2610.01460':'cantor-af-2610.01460','openai-Gale-faithful-cyclic-character-rank':'openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026','openai-Gale-curves':'openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026'}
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
def an(f):return [r['ordinal']for r in analytic if f in r['mechanism_ids']]
for sid,f,i in [('2609.15902v1','npt',1),('2609.15902v1','quantum',1),('2609.22952v1','mellin',0),('2609.22952v1','bits',0),('hesselholt-big-de-rham-witt-notes','witt',3),('2610.01460','af',2)]:
 app(sid,an(f),ref(D+'analytic/mechanism-comparisons-v1.json','/mechanisms/'+f),read(D+'analytic/source-read-receipts-v1.json')['rows'][i])
# Current path-integral adaptation consumes the actual root differential basis; its exact source association remains in inherited consumer rows.
app('tate-1966-integral-hom',[15,22,31,43,51],ref(D+'geometry/semisimplicity-source-adoption-v1.json'))
app('milne-abelian-varieties',[77,79,88,89],ref(D+'root/sources/source-pins-v1.json'))
# Actual current root applications below reuse exact inherited source identities.
for r,rr in rows(D+'root/new-source-followups-v1.json','additional_source_followups'):
 app(r['source_id'],r['consumer_test_ordinals'],rr,r.get('source_body'))
runtime=read(D+'runtime/new-source-followups-v1.json')
for key in ['rows','new_sources']:
 for i,r in enumerate(runtime.get(key,[])):
  assert isinstance(r,dict),('Runtime source must be explicit',r)
  app(r['source_id'],r['consumer_test_ordinals'],ref(D+'runtime/new-source-followups-v1.json','/'+key+'/'+str(i)),r.get('source_body'))
newids=[];new=[]
for r in updates:
 if r['source_kind']=='literal'or r['source_id']in oldids or r['source_id']in newids:continue
 sid=r['source_id'];newids.append(sid);apps=[x for x in updates if x['source_id']==sid]
 new.append(dict(id=sid,source_id=sid,source_kind='supplemental',consumer_test_ordinals=sorted({n for x in apps for n in x['consumer_test_ordinals']}),full_primary_application_refs=[x['primary_application']for x in apps],source_identity_is_not_a_theorem=True,new_followup_registration=True,new_paper_body_credit=0,new_paper_body_credit_requires_separate_exact_body_history_adjudication=True,source_action_closed=False,root_adoption_required=True,automatic_promotions=0))
assert len(old['source_actions'])==46 and len(oldids)==OPENING_COUNTS['supplemental_sources']==133
p=save('source-identity-applications-v3',dict(schema='Theory422SourceIdentityApplications-v1',aliases=aliases,inherited_aliases=prior['aliases'],exact_identity_addenda=[dict(alias=k,canonical=v,exact_current_application_refs=[u['primary_application']for u in updates if str(u['literal_source_identity'])==k],historical_identity_evidence=[IN['current_source_identity_merge_audit'],pin(P+'literal-source-identity-check-v1.json')],scope=('The root Gale alias names the exact OpenAI paper pinned in source-read-v1; literal41 is a different body and remains distinct; the exact canonical Gale identity is already present at opening.' if k.startswith('openai-Gale') else 'Exact inherited source alias retained; source body versions and distinct literal receiver applications remain separate.'))for k,v in newaliases.items()],rows=updates,inherited_sources=IN['source_followups'],new_ids=newids,new_identity_count=len(newids),inherited_literal_count=46,inherited_supplemental_count=133,old_source_records_unchanged=True,new_body_discovery_credit=0,identity_scope='Identity conservation, not first corpus appearance or execution credit.',automatic_promotions=0))
s=save('source-followups-prepared-v3',dict(schema='Theory422AdvisorySourceFollowups-v1',source_actions=deepcopy(old['source_actions']),additional_source_followups=deepcopy(old['additional_source_followups'])+new,count=46,inherited_additional_source_count=133,additional_source_count=133+len(new),inherited_exact_source_records=IN['source_followups'],current_source_update_universe=p,original_literal_array_unchanged=True,original_supplemental_prefix_unchanged=True,new_sources_appended=newids,root_adoption_required=True,automatic_promotions=0))
save('integral-family-consumer-routing-v1',dict(schema='Theory422IntegralFamilyDiscoveryRouting-v1',families=families,evidence=[pin(D+'integral-history/family-receiver-passes-v1.json')],routing_is_not_execution=True,root_adoption_required=True,automatic_promotions=0))
print(json.dumps(dict(status='PASS-ADVISORY',new_ids=newids,source_followups=s,updates=len(updates))))
