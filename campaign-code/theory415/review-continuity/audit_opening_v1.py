"""Fresh input/identity audit. Does not admit records or infer mathematical closure."""
from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
import json,gzip,argparse
ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,default=1);args=ap.parse_args();assert args.version>0
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory415/';pins={}
def pin(p):
 b=(R/p).read_bytes();x=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest());pins[p]=x;return x
def read(p):
 if isinstance(p,dict):assert pin(p['path'])=={k:p[k]for k in ('path','bytes','sha256')};p=p['path']
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pp(r):return r['commitment_id'],r['facet_id']
def sk(r):
 s=r.get('source_id',r.get('id'));kind=r.get('source_kind')or('literal'if str(s).isdecimal()else'supplemental');return kind,int(s)if kind=='literal'else s
I=read(D+'root/opening/inventory-v1.json');IN=I['complete_inputs']
for r in IN.values():pin(r['path']);read(r)if r['path'].endswith(('.json','.gz'))else None
B=read(IN['complete_binding_handoff'])['rows'];V=read(IN['complete_literal_variants'])['rows'];H=read(IN['new_discovery_handoff'])['questions'];SC=read(IN['source_consumer_probes'])['rows'];SF=read(IN['source_followups']);idx={pp(b):i for i,b in enumerate(B)}
DL={r['id']for r in H};DE={(r['id'],n)for r in H for n in r['tests']};SE={(*sk(r),r['consumer_test_ordinal'])for r in SC};counts=I['counts'];assert len(DE)==counts['discovery_consumer_pairs']and len(SE)==counts['source_consumer_pairs']
files={
'analytic': [('analytic/literal-results-v1.json.gz','rows'),('analytic/watched-producer-results-v1.json.gz','rows')],
'integral-history':[('integral-history/literal-facet-handoff-v1.json.gz','rows')],
'geometry':[('geometry/complete-literal-passes-v1.json','rows')],
'root-marking':[('root/marking/consumer-handoff-v1.json','watched_producer_passes')],
'root-runtime':[('runtime/runtime-literal-coverage-v1.json','rows')]}
dfiles={'analytic':'analytic/discovery-consumer-results-v1.json.gz','integral-history':'integral-history/discovery-consumer-probes-v1.json.gz','geometry':'geometry/discovery-consumer-passes-v1.json','root-marking':'root/marking/discovery-consumer-probes-v1.json','root-runtime':'runtime/discovery-consumer-passes-v1.json'}
sfiles={'analytic':('analytic/source-action-results-v1.json','rows'),'integral-history':('integral-history/source-consumer-passes-v1.json','rows'),'geometry':('geometry/source-consumer-passes-v1.json','rows'),'root-marking':('root/marking/source-consumer-probes-v1.json','rows'),'root-runtime':('runtime/source-consumer-passes-v1.json','rows')}
roles=[];pending=[];ds=Counter();ss=Counter();owners=set()
for role,rp in I['roles'].items():
 P=read(rp);literal=P['literal_binding_obligations'];ns=set(I['role_test_ordinals'][role]);seen=[];dfs=[];sfs=[]
 for tail,key in files[role]:
  p=D+tail
  if not(R/p).exists():pending.append(dict(producer=role,exact_missing_input=p,required_for='complete literal pass'));continue
  pin(p);seen += [idx[pp(r)]for r in read(p)[key]]
 if seen:
  assert set(seen)<=set(literal['mandatory_literal_binding_indices'])and len(seen)==len(set(seen))
  missing=set(literal['mandatory_literal_binding_indices'])-set(seen)
  if missing:pending.append(dict(producer=role,exact_missing_input=sorted(missing),required_for='omitted literal binding indices'))
  owners|=(set(literal['owned_literal_binding_indices'])&set(seen))
 p=D+dfiles[role]
 if(R/p).exists():
  pin(p);dfs=read(p)['rows'];actual={(r.get('discovery_id',r.get('question_id')),r['consumer_test_ordinal'])for r in dfs};expected={e for e in DE if e[1]in ns};required={e for e in actual if e[1]in ns};assert required==expected and actual<=DE;ds.update(actual)
 else:pending.append(dict(producer=role,exact_missing_input=p,required_for='exact inherited discovery consumer join'))
 tail,key=sfiles[role];p=D+tail
 if(R/p).exists():
  pin(p);sfs=read(p)[key];actual={(*sk(r),r['consumer_test_ordinal'])for r in sfs};expected={e for e in SE if e[2]in ns};required={e for e in actual if e[2]in ns};assert required==expected and actual<=SE;ss.update(actual)
 else:pending.append(dict(producer=role,exact_missing_input=p,required_for='exact inherited source consumer join'))
 roles.append(dict(role=role,owned_literal_count=len(literal['owned_literal_binding_indices']),mandatory_literal_count=len(literal['mandatory_literal_binding_indices']),observed_literal_count=len(seen),required_discovery_pairs=sum(e[1]in ns for e in DE),observed_discovery_rows=len(dfs),historical_extra_discovery_rows=sum(r['consumer_test_ordinal']not in ns for r in dfs),required_source_pairs=sum(e[2]in ns for e in SE),observed_source_rows=len(sfs),historical_extra_source_rows=sum(r['consumer_test_ordinal']not in ns for r in sfs)))
oldids={r['id']for r in SF['additional_source_followups']};sources=[]
for tail,key in [('analytic/new-source-followups-v1.json','sources'),('analytic/new-source-followups-v1.json','web_sources'),('analytic/new-source-followups-v1.json','source_action_addenda'),('integral-history/new-source-followups-v1.json','rows'),('integral-history/additional-source-proposal-v1.json','rows'),('geometry/new-source-followups-v1.json','followups'),('root/marking/new-source-followups-v1.json','additional_source_followups')]:
 p=D+tail;pin(p)
 for i,r in enumerate(read(p)[key]):
  sid=r.get('id',r.get('source_id',r.get('source_action_ordinal')));sid=read(D+'review-continuity/source-alias-identity-evidence-v1.json')['aliases'].get(str(sid),sid);kind='literal'if str(sid).isdecimal()else'supplemental';sources.append(dict(source_id=sid,source_kind=kind,inherited_identity=kind=='literal'or sid in oldids,full_source_row=dict(manifest=pin(p),json_pointer='/'+key+'/'+str(i)),new_application_preserved=True))
newids=sorted({r['source_id']for r in sources if not r['inherited_identity']})
aliases={};qs=[]
for tail in ['analytic/new-discovery-questions-v1.json','integral-history/new-question-proposals-v1.json','geometry/new-discoveries-v1.json','root/marking/new-discoveries-v1.json','root/additional-discovery-questions-v1.json','root/late-discovery-questions-v1.json','runtime/new-discoveries-v1.json']:
 p=D+tail
 if not(R/p).exists():pending.append(dict(producer=tail,exact_missing_input=p,required_for='full new question handoff'));continue
 pin(p)
 k='discoveries'if tail.startswith('geometry/')else'questions'
 for i,r in enumerate(read(p)[k]):qs.append(dict(primary_id=r['id'],canonical_id=aliases.get(r['id'],r['id']),consumers=r.get('consumer_test_ordinals',r.get('candidate_successor_test_ordinals')),full_question=dict(manifest=pin(p),json_pointer='/'+k+'/'+str(i))))
out=dict(schema='Theory415FreshOpeningContinuityAudit-v1',status='PARTIAL-PASS-EXACT-REGISTERED-PRODUCERS-PENDING'if pending else'PASS-INPUT-AUDIT',root_adjudicated=False,automatic_promotions=0,opening_counts=counts,role_checks=roles,observed_owned_bindings=len(owners),observed_inherited_discovery_pairs=len(ds),missing_discovery_pairs=[list(x)for x in sorted(DE-set(ds))],observed_inherited_source_pairs=len(ss),missing_source_pairs=[list(x)for x in sorted(SE-set(ss),key=str)],source_application_rows=sources,provisional_new_source_ids=newids,current_question_rows=qs,blind_aliases=aliases,current_question_identities=len({r['canonical_id']for r in qs}),pending_inputs=pending,additional_registered_final_inputs=['root selected89records','root mathematical adjudication','root current producer precedence','root historical qualification admission','root successor mathematical notes','noncyclic root current context role map','fresh mathematics review','fresh runtime review'],input_pins=list(pins.values()),mathematics_inferred=False,whole_binding_closures_admitted=0,whole_binding_closure_result='Not inferred; separate full-predicate review required')
b=(json.dumps(out,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode();p=O/('opening-semantic-input-audit-v'+str(args.version)+'.json');assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps({k:v for k,v in out.items()if k not in ['input_pins','source_application_rows','current_question_rows']},indent=2))
