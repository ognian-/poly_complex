"""Fresh full literal inventory and physical-variant source exposure; no constructor."""
import collections,gzip,hashlib,json,re,runpy,sys,time
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path.cwd();O=ROOT/'campaign-code/theory373/analytic'
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,x):
 with gzip.open(O/name,'wt') as f:json.dump(x,f,ensure_ascii=False,sort_keys=True,separators=(',',':'))
 return pin(O/name)
payload=runpy.run_path(str(ROOT/'campaign-code/theory373/continuity-prep/read_inventory_v1.py'))['lane_payload']('analytic')
full=write('full-assignment-resolved-v1.json.gz',payload)
parents={q['commitment_id']:q for q in payload['questions']};requests=[]
for q in payload['questions']:requests.append(('parent',q['commitment_id'],q['question']))
for i,row in enumerate(payload['incidences']):
 b=row['original_operative_row'];cur=row['current_context']
 words=[b['facet_id'],parents[b['commitment_id']]['question']]
 for k,v in cur.items():
  if any(t in k for t in ('operand','remaining','next_actual','question','test')):words.append(json.dumps(v,ensure_ascii=False))
 requests.append(('binding',str(i),' '.join(words)[:6000]))
for i,s in enumerate(payload['source_actions']):requests.append(('source-action',str(i),json.dumps(s['literal_action'],ensure_ascii=False)[:7000]))
requests += [('surprise','whole-initialized-law','initialized history conditional expectation stopping finite corner missing stationary process'),('surprise','two-sided-metric-quotient','Toeplitz operator system quotient Lipschitz Fejer Jackson Fourier coefficient bimodule complete metric approximation'),('surprise','Gamma-positive-quadrature','Thorin Gamma generalized convolution positive quadrature log singular Mellin negative moment inverse tail'),('surprise','uniform-sector-core','subordinated heat sectorial convolution L infinity complex time Gamma clock weak star core')]
files=sorted((ROOT/'literature').glob('*/mechanisms/*.jsonl'));pools=collections.defaultdict(list);variant_index=[]
for p in files:
 library=p.relative_to(ROOT).parts[1];pp=pin(p)
 for line,text in enumerate(p.read_text().splitlines(),1):
  if not text.strip():continue
  d=json.loads(text);key=f'{pp["path"]}:{line}';terms=set(re.findall('[a-z0-9]{3,}',json.dumps(d,ensure_ascii=False).casefold()))
  item=dict(physical_variant=key,path=pp['path'],line=line,canonical_sha256=hashlib.sha256(canonical(d)).hexdigest(),mechanism_id=d.get('mechanism_id'),source_id=d.get('source_id'),full_record_preserved_at_physical_source=True)
  variant_index.append(item);pools[library].append((item,d,terms))
variantpin=write('physical-source-variants-v1.json.gz',dict(variants=variant_index,physical_variants=len(variant_index),deduplication_performed=False,pins=[pin(p) for p in files]))
sys.path.insert(0,str(ROOT/'apoly'));from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(ROOT/'search-current.json')))
stop=set('actual original source full current with from into that this question receiver remaining pending complete construct supply scoped theory facet using after before already target mathematical native producer record metadata authority automatic promotions evidence guards'.split())
results=[];start=time.perf_counter()
try:
 for kind,key,q in requests:
  terms=set(re.findall('[a-z0-9]{3,}',q.casefold()))-stop;libraries=[]
  for library,items in pools.items():
   ranked=[(len(terms&w),item,d) for item,d,w in items if terms&w];ranked.sort(key=lambda z:(-z[0],z[1]['physical_variant']))
   libraries.append(dict(library=library,physical_pool_count=len(items),eligible_count=len(ranked),full_eligible_order=[dict(score=n,physical_variant=item['physical_variant']) for n,item,d in ranked],display=[dict(score=n,variant=item,full_record=d) for n,item,d in ranked[:3]],display_cap=3))
  results.append(dict(kind=kind,address=key,question=q,reviewed_atlas=owner.query(q[:4000],limit=3),source_libraries=libraries,constructor_chosen=False,automatic_promotions=0))
 owner.verify()
finally:owner.close()
obj=dict(schema='Theory373AnalyticProspectiveFreeze-v1',baseline_commit='9744d499119b551c02d90bdc1f50bb6d0bbc6ce8',blind=pin(ROOT/'campaign-code/theory373/blind/seal-v1.json'),full_assignment=full,scope=pin(ROOT/'planning/after-theory372/scope-v2.json'),physical_source_variants=variantpin,counts=dict(parents=len(parents),bindings=len(payload['incidences']),facets=len(set(r['original_operative_row']['facet_id'] for r in payload['incidences'])),literal_source_actions=len(payload['source_actions']),queries=len(results),source_pools={k:len(v) for k,v in pools.items()}),roles=['fresh exact-source reader','fresh atlas-adapter reader','fresh orthogonal-surprise reader'],role_execution='bounded distinct passes by this fresh lane agent; no free collaboration slot',queries=results,pins=[pin(ROOT/'search-current.json'),pin(ROOT/'apoly/reviewed_frontier_search.py')],elapsed_seconds=time.perf_counter()-start,constructor_chosen=False,native_ports=0,automatic_promotions=0,first_origin=False)
print(json.dumps(dict(status='FROZEN-BEFORE-CONSTRUCTOR',counts=obj['counts'],freeze=write('questions-proposals-frozen-v1.json.gz',obj))))
