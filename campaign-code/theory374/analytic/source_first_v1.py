"""Fresh source-first literal receiver freeze. No constructor or promotion."""
from pathlib import Path
import json,gzip,hashlib,re,runpy,time,sys,collections
sys.dont_write_bytecode=True
R=Path.cwd();O=R/'campaign-code/theory374/analytic'
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)) if p.is_relative_to(R) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):
 p=O/n
 if n.endswith('.gz'):
  with gzip.open(p,'wt') as f:json.dump(x,f,ensure_ascii=False,sort_keys=True,separators=(',',':'))
 else:p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
 return pin(p)
def decode(x):
 if isinstance(x,str):
  try:return json.loads(x)
  except (ValueError,TypeError):return x
 return x
def find(x,key):
 x=decode(x)
 if isinstance(x,dict):
  if key in x:return x[key]
  for v in x.values():
   z=find(v,key)
   if z is not None:return z
 elif isinstance(x,list):
  for v in x:
   z=find(v,key)
   if z is not None:return z
 return None
m=runpy.run_path(str(R/'campaign-code/theory374/continuity-prep/read_inventory_v1.py'));a=m['Adapter']();p=a.compact_lane_payload('analytic');a.verify()
parents={q['commitment_id']:q for q in p['questions']};bindings=[]
for i,b in enumerate(p['incidences']):
 old=b['original_operative_row'];cur=b['current_context'];guards=find(cur.get('current_receiver_guards',[]),'local_receiver_guards')
 if guards is None:guards=find(old['guards'],'local_receiver_guards')
 if guards is None:guards=decode(cur.get('current_receiver_guards',[]))
 remaining=find(old['remaining_operand'],'inherited_typed_remaining_operand')
 if remaining is None:remaining=decode(old['remaining_operand'])
 current_remaining=find(cur.get('current_remaining_operand'),'inherited_typed_remaining_operand') or cur.get('current_remaining_operand')
 bindings.append(dict(lane_ordinal=i,commitment_id=b['commitment_id'],facet_id=b['facet_id'],literal_parent_question=parents[b['commitment_id']]['question'],literal_original_guard_projection=guards,literal_original_remaining_projection=remaining,current_remaining_projection=current_remaining,original_row_canonical_sha256=hashlib.sha256(canon(old)).hexdigest(),current_context_canonical_sha256=hashlib.sha256(canon(cur)).hexdigest(),all_context_refs=b['all_context_refs'],original_operative_reconstruction_chain=b['original_operative_reconstruction_chain'],original_parent_question_ref=b['literal_parent_question_record_ref']))
inputs=write('literal-binding-inputs-v1.json.gz',dict(count=len(bindings),bindings=bindings,counts=a.counts('analytic'),reconstruction='Adapter binding_payload with original/current canonical hashes and full historical context refs; no full scope copy.'))
prior=json.loads((R/'campaign-code/theory373/analytic/source-actions-primary-extracts-v1.json').read_text());sources=[]
for i,s in enumerate(a.source_action_payload('analytic')['source_actions']):
 v=prior[i];assert v['parent']==s['commitment_id'];ranges=[]
 for q in v['literal_primary_ranges']:
  anchor=q['anchor'];f=(R/anchor['path']).resolve();data=f.read_bytes();assert hashlib.sha256(data).hexdigest()==anchor['sha256'];text=data.decode().splitlines()[anchor['start_line']-1:anchor['end_line']]
  ranges.append(dict(anchor=anchor,text_sha256=hashlib.sha256('\n'.join(text).encode()).hexdigest(),lines_read=len(text),read_this_campaign=True))
 sources.append(dict(local_ordinal=i,global_inventory_ordinal=s['inventory_ordinal'],commitment_id=s['commitment_id'],literal_action_ref=s['full_action_ref'],full_action_canonical_sha256=hashlib.sha256(canon(s['literal_action'])).hexdigest(),full_selected_cards=v['full_selected_cards'],literal_primary_ranges=ranges))
extra=[('../poly-assist/sources/arxiv/2609.15805v1/source/SincEquationAug2026__1_.tex',256,292),('../poly-assist/sources/arxiv/2609.17303v1/source/Free_group_setting.tex',3,230),('../poly-assist/sources/arxiv/2609.17303v1/source/LSI_on_Free_Groups.tex',76,88)]
extras=[]
for path,l,h in extra:
 f=(R/path).resolve();t=f.read_text().splitlines();assert h<=len(t);extras.append(dict(file=pin(f),start_line=l,end_line=h,text_sha256=hashlib.sha256('\n'.join(t[l-1:h]).encode()).hexdigest(),role='exact-source reader; applicability hypotheses tested locally'))
extractpin=write('source-actions-primary-extracts-v1.json',dict(actions=sources,extra_primary_sources=extras,source_theorems_automatically_imported=False))
# Physical mechanism rows, retaining variants distinct from the indexed quotient.
pools=collections.defaultdict(list);files=sorted((R/'literature').glob('*/mechanisms/*.jsonl'));variants=[]
for f in files:
 fp=pin(f);lib=f.relative_to(R).parts[1]
 for line,t in enumerate(f.read_text().splitlines(),1):
  if not t.strip():continue
  c=json.loads(t);ref=dict(file=fp,line=line,mechanism_id=c.get('mechanism_id'),source_id=c.get('source_id'),canonical_sha256=hashlib.sha256(canon(c)).hexdigest());terms=set(re.findall('[a-z0-9]{3,}',json.dumps(c,ensure_ascii=False).lower()));variants.append(ref);pools[lib].append((ref,c,terms))
vp=write('physical-source-variants-v1.json.gz',dict(count=len(variants),variants=variants,deduplicated=False))
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(R/'search-current.json')))
stop=set('actual original source full current with from into that this question receiver remaining pending complete construct supply scoped theory facet using after before already target mathematical native producer record metadata authority automatic promotions evidence guards preserve read'.split())
requests=[('parent',q['commitment_id'],q['question']) for q in p['questions']]
for b in bindings:requests.append(('binding',str(b['lane_ordinal']),b['facet_id']+' '+str(b['literal_original_guard_projection'])+' '+str(b['literal_original_remaining_projection'])))
for s in sources:requests.append(('source-action',str(s['global_inventory_ordinal']),json.dumps(s['full_selected_cards'])[:7000]))
requests += [('prospective','radial-full-B-intrinsic','normal conditional expectation radial projection Dirichlet closed form trace flux lumpability complete positivity difference'),('prospective','anytime-T4','Thorin subordinator Levy finite jump compact torus Gaussian Doeblin relative complete entropy'),('surprise','free-coefficient','free group tree cocycle word length positive definite multiplier trace Haar floor length shell'),('prospective','cusp-Euler','sinc Euler primitive distribution Fourier finite measure Thorin Gamma atom cusp derivative boundary layer')]
qs=[];started=time.time()
try:
 for kind,key,q in requests:
  terms=set(re.findall('[a-z0-9]{3,}',q.lower()))-stop;libs=[]
  for lib,rows in pools.items():
   rank=[(len(terms&t),ref,c) for ref,c,t in rows if terms&t];rank.sort(key=lambda z:(-z[0],z[1]['file']['path'],z[1]['line']))
   libs.append(dict(library=lib,physical_pool_count=len(rows),eligible_count=len(rank),ordered_candidate_digest=hashlib.sha256(canon([(n,r['file']['path'],r['line']) for n,r,c in rank])).hexdigest(),display_cap=3,selected=[dict(score=n,variant=r,card=c) for n,r,c in rank[:3]],selection='Literal receiver fields; stable path/line tie. Ranking advisory, no role assignment or promotion.'))
  qs.append(dict(kind=kind,address=key,literal_query=q,reviewed_atlas=owner.query(q[:4000],limit=1),source_libraries=libs,constructor_execution=False,automatic_promotions=0))
 owner.verify()
finally:owner.close()
write('questions-proposals-frozen-v1.json.gz',dict(schema='Theory374AnalyticSourceFirstFreeze-v1',freeze_unix=started,finished_unix=time.time(),binding_inputs=inputs,source_primary_reads=extractpin,physical_source_variants=vp,queries=qs,counts=dict(parents=17,bindings=645,facets=205,literal_source_actions=12,queries=len(qs),physical_variants=len(variants)),blind=pin(R/'campaign-code/theory374/blind/seal-v1.json'),scope=pin(R/'planning/after-theory373/scope-v1.json') if (R/'planning/after-theory373/scope-v1.json').exists() else pin(R/'campaign-code/theory374/root/inventory-execution-adoption-v1.json'),constructor_execution=False,automatic_promotions=0,native_ports=0))
print(json.dumps(dict(status='source-first-freeze',counts=a.counts('analytic'),queries=len(qs),physical_variants=len(variants))))
