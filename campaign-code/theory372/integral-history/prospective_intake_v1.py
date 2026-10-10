from pathlib import Path
import importlib.util,json,gzip,hashlib,runpy,sys,time
sys.dont_write_bytecode=True
R=Path.cwd(); O=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('inv',R/'campaign-code/theory372/continuity-prep/read_inventory_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);A=m.lane_payload('integral-history')
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,x):
 p=O/name;p.parent.mkdir(parents=True,exist_ok=True);b=canonical(x)+b'\n';p.open('xb').write(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(p)
facets=sorted({r['original_operative_row']['facet_id']for r in A['incidences']})
requests=[dict(id='parent.'+q['commitment_id'],query=q['question'],kind='parent')for q in A['questions']]
requests +=[dict(id='facet.'+f,query=f.replace('-',' '),kind='facet')for f in facets]
for i,a in enumerate(A['source_actions']):
 requests.append(dict(id='sourceaction.'+str(i),kind='sourceaction',query=a['commitment_id']+' '+json.dumps(a['literal_action'],ensure_ascii=False)))
extra=[('native-nonzero-star','integral cohomology torus cubical cochain nonuniform minimax modular nearest lattice dual cycle'),('positive-characteristic-inverse','formal inverse power series commutative ring unit linear coefficient characteristic Lagrange inversion'),('metric-conjugate-cubic','volume preserving diffeomorphism pullback metric Laplace Beltrami heat operator naturality'),('history-word-quotient','reversible Turing machine histories free group graph covering homotopy transition'),('signed-log-fold','Hardy field inverse composition logarithm exponential asymptotic polynomial quotient'),('orthogonal-reopening','Whitehead torsion based cellular elementary expansion integral filling coefficient bound')]
requests +=[dict(id='surprise.'+n,kind='surprise',query=q)for n,q in extra]
freeze=save('before-constructor-question-freeze-v1.json',dict(schema='Theory372IntegralHistoryQuestionFreeze-v1',assignment=pin(R/'campaign-code/theory372/continuity-prep/assignment-integral-history-v1.json'),baseline='35203797723872664fd590d346b47c27f1f7eef3',blind_seal=pin(R/'campaign-code/theory372/blind/seal-v1.json'),search_current=pin(R/'search-current.json'),search_manual=pin(R/'search-manual.md'),requests=requests,automatic_promotions=0,constructors_selected=False,first_origin=False))
C=runpy.run_path(str(R/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));public=C['activate_public_metadata'](C['definition_spec']())
rows={};pins=[]
for p in sorted((R/'literature').glob('*/mechanisms/*.jsonl')):
 pp=pin(p);pins.append(pp)
 for n,line in enumerate(p.read_bytes().splitlines(),1):
  if not line.strip():continue
  x=json.loads(line);ident=x.get('mechanism_id')
  if ident and ident not in rows:rows[ident]=dict(source=x,file=pp,line=n,line_sha256=hashlib.sha256(line).hexdigest())
snap=save('source-mechanism-snapshot-v1.json.gz',dict(rows=rows,pins=pins))
indices={}
for name,needle in [('september','september'),('october','october')]:
 rr=[dict(id=k,kind='literature-mechanism',name=v['source'].get('source_claim',k),text=json.dumps(v['source'],ensure_ascii=False))for k,v in rows.items()if needle in v['file']['path']]
 indices[name]=public['DeterministicTextIndex'](rr)
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(R/'search-current.json')));out=[]
try:
 for req in requests:
  written=owner.query(req['query'],4);source={}
  for name,index in indices.items():
   result=index.search(req['query'],limit=len(index.rows));source[name]=dict(full_eligible_proposal=result,selected_full_sources=[rows[a['id']]for a in result['portfolio'][:3]])
  pp=save('proposals/'+req['id']+'.json.gz',dict(request=req,current_written_proposal=written,corpus_proposals=source,snapshot=snap,automatic_promotions=0,native_calls=0,first_origin=False))
  out.append(dict(id=req['id'],pin=pp,eligible_written=written['eligible_records'],selected_written=[x.get('record_id',x.get('id'))for x in written.get('matches',[])],corpus_counts={k:len(v['full_eligible_proposal']['portfolio'])for k,v in source.items()}))
finally:owner.close()
save('before-constructor-intake-receipt-v1.json',dict(status='PASS',freeze=freeze,snapshot=snap,requests=out,request_count=len(out),corpus_rows={k:len(v.rows)for k,v in indices.items()},assignment_parents=len(A['questions']),unique_facets=len(facets),full_bindings=len(A['incidences']),full_contexts=sum(len(r['complete_context_occurrences'])for r in A['incidences']),source_actions=len(A['source_actions']),automatic_promotions=0,Source_instances=0,native_calls=0,mirror_mutations=0))
print(json.dumps(dict(status='PASS',requests=len(out),facets=len(facets),corpus_rows={k:len(v.rows)for k,v in indices.items()})))
