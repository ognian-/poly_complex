"""Fresh written-atlas and both complete source-pool exposure before construction."""
import collections,gzip,hashlib,json,re,sys
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path.cwd();O=ROOT/'campaign-code/theory372/analytic'
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
sys.path.insert(0,str(ROOT/'campaign-code/theory372/continuity-prep'))
from read_inventory_v1 import lane_payload
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
A=json.load(open(ROOT/'campaign-code/theory372/continuity-prep/assignment-analytic-v1.json'))
I=json.load(open(ROOT/A['inventory']['path']));docs={}
for k,p in A['documents'].items():
 assert pin(ROOT/p['path'])['sha256']==p['sha256'];docs[k]=json.load(open(ROOT/p['path']))
def resolve(ref):
 x=docs[ref['document']]
 for t in ref['json_pointer'].split('/')[1:]:
  t=t.replace('~1','/').replace('~0','~');x=x[int(t)] if isinstance(x,list) else x[t]
 assert hashlib.sha256(canonical(x)).hexdigest()==ref['canonical_sha256']
 return x
payload=lane_payload('analytic');incidences=[];byfacet=collections.defaultdict(list)
for n,loaded in zip(A['owned_incidence_indices'],payload['incidences']):
 row=I['incidences'][n];current=loaded['current_context'];old=loaded['original_operative_row']
 saved=dict(index=n,binding=row,full_latest_context=current,full_inherited_operative_record=old,all_complete_context_occurrences=loaded['complete_context_occurrences'],all_context_refs=loaded['all_context_refs'])
 incidences.append(saved);byfacet[row['facet_id']].append(saved)
S=json.load(open(ROOT/A['literal_source_action_inventory']['path']))
sources=[S['source_actions'][n] for n in A['owned_source_action_indices']]
parents=[dict(row=q,full_question=resolve(q['question_record'])) for q in A['full_primary_parent_records']]
full=dict(schema='Theory372AnalyticFullAssignmentResolved-v1',parents=parents,incidences=incidences,source_actions=sources,assignment=pin(ROOT/'campaign-code/theory372/continuity-prep/assignment-analytic-v1.json'),automatic_promotions=0)
with gzip.open(O/'full-assignment-resolved-v1.json.gz','wt') as f:json.dump(full,f,ensure_ascii=False,sort_keys=True,indent=2)
requests=[]
for q in A['full_primary_parent_records']:requests.append(('parent',q['commitment_id'],q['original_question']))
for fid,rows in byfacet.items():
 words=[]
 for row in rows:
  c=row['full_latest_context']
  for k,v in c.items():
   if any(s in k for s in ('operand','question','test','receiver','guard','action')):words.append(json.dumps(v,ensure_ascii=False))
 requests.append(('facet',fid,(fid+' '+' '.join(dict.fromkeys(words)))[:8000]))
for s in sources:requests.append(('source-action',str(s['action_index']),json.dumps(s['literal_action'],ensure_ascii=False)[:8000]))
requests += [
 ('orthogonal','operator-valued-central-free-history','normal operator valued conditional expectation finite Fourier band bimodule compression cyclic history complete entropy pinching domination'),
 ('orthogonal','dominated-unbounded-normal-entropy','Araki relative entropy normal states domination operator order pinching log dimension support'),
 ('orthogonal','strict-unitary-extension-degree-seven','Toeplitz Gram shift unitary completion retained choices seventh Fourier moment paraorthogonal polynomial positive correlation'),
 ('orthogonal','practical-original-clock-evaluator','log Laplace Bernstein clock singular integral Gamma normalizer certified outward quadrature positive mixture inverse Mellin two tails'),
 ('orthogonal','recorder-state-geometry-historical','selected state full metric weighted divergence Hamiltonian volume Gamma clock nonlinear coordinate heat Laplacian'),
 ('orthogonal','contact-trace-state-surprise','Ricci contact nilmanifold collapse spectral probability multiscale trace conditional entropy'),
 ('orthogonal','Stein-double-leg-guard','Gamma sum weighted Stein conditional identity inverse shift two legs contour Fox H')]
pool=collections.defaultdict(list);files=sorted((ROOT/'literature').glob('*/mechanisms/*.jsonl'))
for p in files:
 library=p.relative_to(ROOT).parts[1]
 for n,line in enumerate(p.read_text().splitlines(),1):
  if line.strip():
   d=json.loads(line);w=set(re.findall('[a-z0-9]{3,}',json.dumps(d,ensure_ascii=False).casefold()));pool[library].append((str(p.relative_to(ROOT)),n,d,w))
stop=set('actual original source full current with from into that this question receiver remaining pending complete construct supply scoped theory facet using after before already target mathematical native producer record metadata authority automatic promotions evidence guards'.split())
owner=ReviewedFrontier(json.load(open(ROOT/'search-current.json')));results=[]
try:
 for kind,key,q in requests:
  terms=set(re.findall('[a-z0-9]{3,}',q.casefold()))-stop;libraries=[]
  for library,items in pool.items():
   hits=[(len(terms&w),p,n,d) for p,n,d,w in items if terms&w];hits.sort(key=lambda z:(-z[0],z[1],z[2]))
   libraries.append(dict(library=library,complete_pool_count=len(items),eligible_count=len(hits),full_eligible_order=[dict(score=s,path=p,line=n,mechanism_id=d.get('mechanism_id')) for s,p,n,d in hits],display=[dict(score=s,path=p,line=n,full_record=d) for s,p,n,d in hits[:3]],display_cap=3))
  results.append(dict(kind=kind,address=key,question=q,reviewed_query=q[:4000],reviewed_query_limit=4000,reviewed_atlas=owner.query(q[:4000],limit=3),source_libraries=libraries,constructor_chosen=False,automatic_promotions=0))
 owner.verify()
finally:owner.close()
obj=dict(schema='Theory372AnalyticProspectiveQuestionsProposalsFreeze-v1',baseline_commit='35203797723872664fd590d346b47c27f1f7eef3',blind_seal=pin(ROOT/'campaign-code/theory372/blind/seal-v1.json'),blind_verified_before_corpus=True,full_assignment=pin(O/'full-assignment-resolved-v1.json.gz'),counts=dict(parents=len(parents),facets=len(byfacet),receiver_bindings=len(incidences),source_actions=len(sources),queries=len(results),source_pools={k:len(v) for k,v in pool.items()}),queries=results,pins=[pin(ROOT/'search-current.json'),pin(ROOT/'apoly/reviewed_frontier_search.py')]+[pin(p) for p in files],native_ports=0,Source_instances=0,native_checker_calls=0,automatic_promotions=0,limits='Literal overlap exposure and reviewed written records are advisory; no mathematical transport or inferred native binding. All eligible orders retained; display capped independently in each corpus.')
with gzip.open(O/'questions-proposals-frozen-v1.json.gz','wt') as f:json.dump(obj,f,ensure_ascii=False,sort_keys=True,indent=2)
print(json.dumps(dict(status='FROZEN-BEFORE-CONSTRUCTOR',counts=obj['counts'],freeze=pin(O/'questions-proposals-frozen-v1.json.gz'))))
