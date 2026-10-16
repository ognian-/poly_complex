"""Independent set and exact-question audit, without importing the assembler."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import json,gzip
ROOT=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parent
BASE='campaign-code/theory421/';cache={};pins={}
def path(x):return x['path'] if isinstance(x,dict) else x
def pin(x):
 p=path(x);b=(ROOT/p).read_bytes();r=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 if isinstance(x,dict):assert all(r[k]==x[k] for k in ['bytes','sha256']),p
 pins[p]=r;return r
def read(x):
 p=path(x)
 if p not in cache:
  pin(x);b=(ROOT/p).read_bytes();cache[p]=json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
 elif isinstance(x,dict):assert pins[p]['sha256']==x['sha256'] and pins[p]['bytes']==x['bytes']
 return cache[p]
def resolve(r):
 j=read(r['manifest'])
 for k in r['json_pointer'].split('/')[1:]:j=j[int(k)] if isinstance(j,list) else j[k.replace('~1','/').replace('~0','~')]
 return j
def pair(r):return r['commitment_id'],r['facet_id']
def rows(p,key='rows'):return read(BASE+p)[key]
def sourcekey(r):
 sid=r.get('source_id',r.get('id'));lit=type(sid)is int or str(sid).isdecimal();return ('literal',int(sid)) if lit else ('supplemental',sid)
def discussionid(r):
 if 'persistent_question_id' in r:return r['persistent_question_id']
 return resolve(r.get('exact_inherited_discussion',r.get('exact_original_discussion_consumer')))['persistent_question_id']
def main():
 I=read(BASE+'root/opening/inventory-v1.json');inp=I['complete_inputs'];old=read(inp['complete_binding_handoff'])['rows'];contexts=read(inp['complete_context_inventory'])['contexts'];operative=read(inp['operative_binding_view'])
 oldby={pair(x):x for x in old};oldindex={pair(x):i for i,x in enumerate(old)}; assert len(oldby)==2272
 ctx=defaultdict(list)
 for i,r in enumerate(contexts):ctx[pair(r)].append(i)
 completed={tuple(x)for x in operative['completed_local_pairs']};assert len(completed)==158 and not set(oldby)&completed
 assert set(oldby)|completed==set(ctx) and len(contexts)==5353 and sum(len(ctx[k])for k in oldby)==5067
 files={'analytic':('analytic/literal-results-v1.json.gz','rows'),'integral-history':('integral-history/literal-facet-handoff-v1.json.gz','rows'),'geometry':('geometry/complete-literal-passes-v1.json','rows'),'root-marking':('root/marking/consumer-handoff-v1.json','watched_producer_passes'),'root-octic':('root/octic/consumer-handoff-v1.json','watched_producer_passes'),'root-runtime':('runtime/runtime-literal-coverage-v1.json','rows')}
 primary={};allviews=defaultdict(list);literal_questions=0;closurekeys=['facet_closed','broader_parent_closed','full_parent_closed','full_literal_predicate_closed','full_original_predicate_closed','full_original_binding_closed','new_literal_closure']
 for role,(p,key) in files.items():
  portfolio=read(I['roles'][role]);ob=portfolio['literal_binding_obligations'];mandatory=set(ob['mandatory_literal_binding_indices']);owned=set(ob['owned_literal_binding_indices']);seen=set()
  for j,r in enumerate(rows(p,key)):
   k=pair(r);ix=oldindex[k];assert ix in mandatory and ix not in seen;seen.add(ix);assert pair(old[ix])==k
   assert all(r.get(c) is not True for c in closurekeys),(role,j,'unexpected closure')
   assert r.get('all_context_indices',ctx[k])==ctx[k]
   for field in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer']:
    if field in r:
     equal=r[field]==oldby[k][field]
     if not equal and field=='original_question_ref':equal=resolve(r[field])==oldby[k]['original_question']
     assert equal,(role,j,field);literal_questions+=1
   allviews[k].append(dict(role=role,manifest=p,index=j))
   if ix in owned:assert k not in primary;primary[k]=dict(role=role,manifest=p,index=j)
  assert seen==mandatory
 assert set(primary)==set(oldby) and sum(map(len,allviews.values()))==4332
 dprior=read(inp['new_discovery_handoff'])['questions'];de={(d['id'],n)for d in dprior for n in d['tests']};dv=defaultdict(list)
 df=['analytic/discovery-consumer-results-v1.json.gz','integral-history/discovery-consumer-probes-v1.json.gz','geometry/discovery-consumer-passes-v1.json','root/marking/discovery-consumer-probes-v1.json','root/octic/discovery-consumer-probes-v1.json','runtime/discovery-consumer-passes-v1.json']
 for p in df:
  for j,r in enumerate(rows(p)):dv[r.get('discovery_id',r.get('question_id')),r['consumer_test_ordinal']].append((p,j))
 assert set(dv)==de and len(de)==5750
 sprior=read(inp['source_consumer_probes'])['rows'];se={(*sourcekey(r),r['consumer_test_ordinal'])for r in sprior};sv=defaultdict(list)
 sf=['analytic/source-action-results-v1.json','integral-history/source-consumer-passes-v1.json','geometry/source-consumer-passes-v1.json','root/marking/source-consumer-probes-v1.json','root/octic/source-consumer-probes-v1.json','runtime/source-consumer-passes-v1.json']
 for p in sf:
  for j,r in enumerate(rows(p)):sv[(*sourcekey(r),r['consumer_test_ordinal'])].append((p,j))
 assert set(sv)==se and len(se)==1164
 qprior=read(inp['discussion_supplement'])['commitments'];qe={(q['persistent_question_id'],n)for q in qprior for n in q['consumer_test_ordinals']};qv=defaultdict(list)
 qf=['analytic/discussion-consumer-results-v1.json','integral-history/discussion-consumer-passes-v1.json','geometry/discussion-consumer-passes-v1.json','root/marking/discussion-consumer-results-v1.json','root/octic/discussion-consumer-results-v1.json','runtime/discussion-consumer-passes-v1.json']
 for p in qf:
  for j,r in enumerate(rows(p)):qv[discussionid(r),r['consumer_test_ordinal']].append((p,j))
 assert set(qv)==qe and len(qe)==54
 source=read(BASE+'review-continuity/source-followups-prepared-v1.json');oldsource=read(inp['source_followups'])
 assert source['source_actions']==oldsource['source_actions'] and source['additional_source_followups'][:129]==oldsource['additional_source_followups']
 added=source['additional_source_followups'][129:];assert len(added)==4 and all(r['new_paper_body_credit']==0 for r in added)
 identities=read(BASE+'review-continuity/source-identity-applications-v1.json');gale='openai-math:032:Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-September-30-2026'
 assert identities['aliases']['openai-Gale-curves']==identities['aliases']['openai-Gale-faithful-cyclic-character-rank']==gale
 idcheck=read(BASE+'review-continuity/literal-source-identity-check-v1.json');assert idcheck['new_independent_execution_credit']==0 and idcheck['new_paper_discovery_credit']==0
 a=resolve(idcheck['literal41_actual_source']);assert '17506' in json.dumps(a)
 life=read(BASE+'review-continuity/discovery-operand-lifecycle-v1.json')['rows'];o=next(r for r in life if r['id']=='t420-root-octic-four-phase-inverse')
 assert o['watched_consumers']==[14,27,29,53,59,73,77,79,88,89] and o['whole_binding_closed'] is False and o['whole_parent_closed'] is False
 assert o['status']=='completed-scoped-producer-retained-as-input'
 out=dict(schema='Theory421IndependentInheritedJoinAudit-v1',status='PASS-ADVISORY',independent_of_primary=True,root_adjudicated=False,automatic_promotions=0,opening=pin(BASE+'root/opening/inventory-v1.json'),pending_literal_pairs=len(primary),all_literal_views=sum(map(len,allviews.values())),exact_present_original_fields_compared=literal_questions,contexts=len(contexts),active_contexts=5067,completed_contexts=286,completed_inputs=len(completed),inherited_discovery_identities=len(dprior),discovery_pairs=len(de),discovery_views=sum(map(len,dv.values())),source_pairs=len(se),source_views=sum(map(len,sv.values())),discussion_pairs=len(qe),discussion_views=sum(map(len,qv.values())),new_source_followup_ids=[r['id']for r in added],new_paper_body_credit=0,source_identity_guards='Source4/87 historical metadata anomaly retained without execution credit; literal41 is17506, not Gale. Gale aliases canonicalized to exact OAI body identity.',narrow_octic_completion='The four-phase inverse is a completed producer input; all10 original compound consumer questions remain pending.',literal_closures_claimed=0,final_selected_and_assembled_successor_audit_pending=True,qualification='Identity and preservation audit only. Current mathematical producer sufficiency and final selected89 require separate review.',input_pins=list(pins.values()))
 (D/'inherited-join-audit-v3.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
 print(json.dumps({k:v for k,v in out.items()if k in ['status','pending_literal_pairs','all_literal_views','discovery_pairs','source_pairs','discussion_pairs','exact_present_original_fields_compared']}))
if __name__=='__main__':main()
