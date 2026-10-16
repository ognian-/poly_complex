from pathlib import Path
import json,gzip,hashlib,sys,re,collections,importlib.util
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;U=R/'campaign-code/theory425/runtime'
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier

def read(p):return json.loads((p if isinstance(p,Path)else R/p).read_text())
def canon(o):return json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def verify(p):
 b=(R/p['path']).read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256'],p['path'];return b
p=read(U/'prospective-protocol-v1.json');reg=read(U/'producer-contracts-v1.json');old=json.loads(verify(p['frozen_registry']))['records'];assert reg['records'][:13]==old and len(reg['records'])==19
sp=importlib.util.spec_from_file_location('resolver',U/'resolve_contract_documents_v1.py');res=importlib.util.module_from_spec(sp);sp.loader.exec_module(res)
owner=QualifiedReviewedFrontier(read('theory424-search-current-v1.json'));docs=[owner.current_view(x)for x in owner._records];assert len(docs)==3910
new=read(U/'unannotated-holdout-corpus-v2.json')['rows'];docs+=new;docs,restored=res.restore(docs,old);assert len(restored)==6
assert [x['id']for x in docs[-6:]]==[x['reference']['id']for x in read(U/'historical-document-resolution-v1.json')['restored']]
# Independent implementation of lexical and typed ranking.
def tok(x):return set(re.findall('[a-z0-9]+',x.casefold()))
prepared=[(x,tok(canon(x).decode()),tok(' '.join(str(x.get(k,''))for k in ['title','actual_receiver','statement','construction'])),hashlib.sha256(canon(x)).hexdigest())for x in docs]
def rank(q,policy,cards):
 byid=collections.defaultdict(list)
 for card in cards:
  for rr in card['record_refs']:byid[rr['id']].append(card)
 query=tok(q['query']);hits=[]
 for doc,full,core,digest in prepared:
  viable=[x for x in byid[doc['id']]if x['receiver']==q['receiver']]
  if policy.startswith('typed'):
   if not viable:continue
   fam=viable[0]['family'];score=len(query&tok(viable[0]['summary']))
  else:
   fam=None;score=len(query&(full if policy=='full-row'else core))
   if score==0:continue
  hits.append(dict(id=doc['id'],score=score,record_sha256=digest,family=fam))
 hits.sort(key=lambda x:(-x['score'],x['id']))
 if policy=='typed-current-diverse':
  chosen=[];seen=set()
  for h in hits:
   if h['family']not in seen:chosen.append(h);seen.add(h['family'])
  hits=chosen
 return hits[:3],byid
experiment=read(U/'search-experiment-v1.json');before=read(U/'unannotated-results-v2.json')['rows'];rows=before+experiment['rows'];assert len(before)==24 and len(experiment['rows'])==60
recomputed=[]
for row in rows:
 cards=old if row['phase']=='unannotated-resolved'else reg['records']
 if row['phase']=='actual-whole-lineage-exclusion':
  excluded=set(row['excluded_families']);ids=set(row['removed_contract_ids']);cards=[c for c in cards if c['id']not in ids]
  assert excluded and all(c['family']not in excluded for c in cards)
  expect=[c['id']for c in reg['records']if c['family']in excluded or c['receiver']in{row['question']['receiver'],p['questions'][4]['receiver']if row['question']['id'].endswith('crystalline')else row['question']['receiver']}]
  assert set(expect)==ids
 hits,byid=rank(row['question'],row['policy'],cards);assert hits==row['display'],(row['phase'],row['question']['id'],row['policy']);assert row['checker_calls']==len(hits)<=3
 labels=[]
 for hit,actual in zip(hits,row['checks']):
  found=None
  for c in byid[hit['id']]:
   if c['receiver']!=row['question']['receiver']:continue
   if row['question']['target']in c['outputs']:found=('validated-contract',c);break
   if set(row['question'].get('partial',[]))&set(c['outputs']):found=('useful-partial',c);break
  assert actual['accepted']==bool(found)
  if found:assert actual['terminal']==found[0]and actual['contract']==found[1]['id']and actual['guards']==found[1]['guards'];labels.append(found[0])
  else:assert actual['terminal']==('unresolved-contract'if not byid[hit['id']]else'typed-mismatch')
 recomputed.append(dict(phase=row['phase'],question=row['question']['id'],policy=row['policy'],complete='validated-contract'in labels,partial='useful-partial'in labels,checker_calls=len(hits)))
owner.verify();owner.close()
# All explicit pins in frozen protocol, experiment, producer cards and joint probes.
seen={}
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys()and isinstance(x['path'],str):
   verify(x);seen[(x['path'],x['sha256'])]=x
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for x in[p,reg,experiment,read(U/'joint-crystalline-precision60-v1.json'),read(U/'quantum-support-probe-v1.json')]:walk(x)
# Direct modular reconstruction for both target curves, not only the A5 coarse tag.
joint=read(U/'joint-crystalline-precision60-v1.json');assert len(joint['rows'])==2 and {r['genus']for r in joint['rows']}=={2,3}
mod=3**60
def mm(a,b):return[[sum(x*y for x,y in zip(r,c))%mod for c in zip(*b)]for r in a]
for a in joint['rows']:
 n=2*a['genus'];pi=[[3*int(i==j)for j in range(n)]for i in range(n)];assert mm(a['F'],a['V'])==pi==mm(a['V'],a['F']);assert mm(mm(list(map(list,zip(*a['F']))),a['cup']),a['F'])==[[3*v%mod for v in rr]for rr in a['cup']]
out=dict(schema='Theory425IndependentRuntimeRoutingChecks-v1',status='PASS',selected_episodes=84,diagnostic_v1_independent_credit=0,restored_pinned_documents=6,pins_checked=len(seen),producer_prefix_exact=13,producer_rows=19,recomputed=recomputed,joint_crystalline_receiver_verified=True,trained_model=False,training_effective_sample_size=0,interpretation='Exact manual contract routing only. Same query text appears as each new summary; no learned or blind generalization claim. Joint crystalline changed receiver is separately qualified.',automatic_promotions=0)
(D/'independent-routing-checks-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS independent84episode replay and',len(seen),'pins')
