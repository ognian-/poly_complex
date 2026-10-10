"""Fresh complete lossless geometry question/source freeze; no constructor execution."""
import json,pathlib,hashlib,datetime,re,gzip,runpy,sys
P=pathlib.Path(__file__).parent
A=runpy.run_path('campaign-code/theory373/continuity-prep/read_inventory_v1.py')['lane_payload']('geometry')
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def digest(x):return hashlib.sha256(canonical(x)).hexdigest()
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x,compressed=False):
 p=P/n;assert not p.exists();b=canonical(x);p.write_bytes(gzip.compress(b,mtime=0)if compressed else b+b'\n');return pin(p)
def terms(x):return set(re.findall(r'[a-z0-9][a-z0-9]{2,}',x.lower()))
queries=[]
for i,b in enumerate(A['incidences']):
 o=b['original_operative_row'];c=b['current_context'];queries.append(dict(id='binding-'+str(i),binding_index=i,parent=o['commitment_id'],facet_id=o['facet_id'],question=c['current_remaining_operand'],guards=c.get('literal_registered_guards',o['guards']),context_hash=digest(c),all_context_refs=b['all_context_refs'],full_binding_hash=digest(b)))
for i,b in enumerate(A['source_actions']):queries.append(dict(id='action-'+str(i),source_action_index=i,parent=b['commitment_id'],question=b['literal_action'],full_action_ref=b['full_action_ref'],full_action_hash=digest(b)))
focus=[('pair-isometry','Exact E=Q(zeta15), F=Q(t) rational Hermitian pair isometry for diag(b1,b6) and diag(b5,b2) or diag(b4,b3); common principal3 ball quotient rational H1 images and nonzero ordered theta period; common finite Schwartz data and deeper-level descent.'),('marked-Jacobian','Actual C5 y2=x5-1 genus2 Jacobian integral q5 quotient marking polarization Symn Abel Jacobi addition Wd effective Poincare formula; punctured abelian surface remove81 torsion points full T4 three skeleton compact and puncture periods.'),('Hamiltonian-Floer','Actual cubic cotangent exact graph Hamiltonian isotopy compact support Liouville exact brane relative spin grading Maslov Floer and native physical forcing response; original deck seams original metric changed complex structure.'),('general-Eisenstein','All seed2 cubic quartic ramification terminals continuation over general Eisenstein nonmonomial polynomials residue extension exact finite Grassmann ideal and algebraic nonzero cycle residual modulo V.'),('odd-original-Fermat','Actual compact q3 positive Fermat rank2 CH8 correspondence degree field versus native affine84 integral SNC 95 marked period maps boundary normal circle torsion Tate shift branch variance.'),('orthogonal-history','Symmetric product Abel Jacobian W5 effective theta squared divided two on genus7 C15, actual multiplication and diagonal kernels do not imply exceptional switch algebraicity or ordinary integral gluing.')]
for k,q in focus:queries.append(dict(id=k,question=q,guards=['Source role and exact receiver guards required; no automatic promotion.']))
qpin=write('questions-before-constructor-v1.json',dict(schema='Theory373GeometryCompleteQuestionFreeze-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline_commit='9744d499',inventory_adapter=pin('campaign-code/theory373/continuity-prep/read_inventory_v1.py'),inventory_bundle=pin('campaign-code/theory373/continuity-prep/generated/bundle-v1.json'),blind_seal=pin('campaign-code/theory373/blind/seal-v1.json'),queries=queries,parent_questions=A['questions'],literal_actions=A['source_actions'],constructors_selected=False,automatic_promotions=0))
source_catalog=[];pools=[];query_results=[];anchors={}
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 lib=[];pins=[]
 for f in sorted(pathlib.Path(folder).glob('*.jsonl')):
  pins.append(pin(f))
  for n,line in enumerate(f.read_text().splitlines(),1):
   if line.strip():
    r=json.loads(line);index=len(source_catalog);source_catalog.append(dict(index=index,path=str(f),line=n,record_sha256=digest(r),record=r));lib.append((index,terms(line)))
 pools.append(dict(library=folder,input_pins=pins,total_records=len(lib),indices=[i for i,t in lib]))
 for q in queries:
  ts=terms(q['question']if isinstance(q['question'],str)else canonical(q['question']).decode());ranked=sorted(((len(ts&w),i)for i,w in lib),key=lambda z:(-z[0],source_catalog[z[1]]['path'],source_catalog[z[1]]['line']));selected=[i for s,i in ranked[:2]]
  query_results.append(dict(question_id=q['id'],library=folder,question_sha256=digest(q),full_eligible_order=[[i,s]for s,i in ranked if s],selected_record_indices=selected))
  for i in selected:
   r=source_catalog[i]['record']
   for an in r.get('anchors',[]):
    if all(k in an for k in ['path','start_line','end_line']):anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=q['id'],source_catalog_index=i,expected_source_sha256=an.get('sha256')))
sourcepin=write('source-catalog-v1.json.gz',dict(schema='Theory373GeometrySourceCatalog-v1',pools=pools,records=source_catalog,physical_mechanism_variant_guards_preserved=True),True)
orderpin=write('all-source-orders-before-constructor-v1.json.gz',dict(schema='Theory373GeometryAllSourceQueryOrders-v1',question_freeze=qpin,catalog=sourcepin,query_results=query_results,ranking='literal full context overlap; descending score then path,line; full eligible order before display cap2 per physical pool',automatic_promotions=0),True)
reads=[];unavailable=[]
for (path,lo,hi),uses in sorted(anchors.items()):
 f=pathlib.Path(path)
 if not f.is_file():unavailable.append(dict(path=path,start_line=lo,end_line=hi,uses=uses,reason='literal source unavailable; no theorem/native transport'));continue
 try:lines=f.read_text().splitlines();encoding='utf8'
 except UnicodeDecodeError:lines=f.read_text(encoding='latin1').splitlines();encoding='latin1 lossless byte decoding; mathematics needs character review'
 p=pin(f);reads.append(dict(source=p,start_line=lo,end_line=hi,literal_lines=lines[lo-1:hi],encoding=encoding,uses=uses,digest_matches_all=all(not u['expected_source_sha256']or u['expected_source_sha256']==p['sha256']for u in uses)))
folder=pathlib.Path('../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
for f in sorted(folder.glob('*.tex')):
 lines=f.read_text().splitlines();reads.append(dict(source=pin(f),start_line=1,end_line=len(lines),literal_lines=lines,uses=[dict(question_id='pair-isometry',source_catalog_index=None),dict(question_id='orthogonal-history',source_catalog_index=None)],full_proof_read=True,encoding='utf8',digest_matches_all=True))
readpin=write('primary-source-reads-before-constructor-v1.json.gz',dict(schema='Theory373GeometryPrimarySourceReads-v1',orders=orderpin,reads=reads,unavailable=unavailable,source_mirror_mutations=0,automatic_promotions=0),True)
sys.path.insert(0,'apoly');from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.loads(pathlib.Path('search-current.json').read_bytes()));out=[]
for q in queries:
 question=q['question']if isinstance(q['question'],str)else canonical(q['question']).decode();out.append(dict(id=q['id'],result=owner.query(question,4)))
owner.verify();info=owner.info();owner.close()
writtenpin=write('current-written-before-constructor-v1.json.gz',dict(schema='Theory373GeometryActualCurrentWrittenSearch-v1',question_freeze=qpin,config=pin('search-current.json'),info=info,queries=out,automatic_promotions=0),True)
seal=write('before-constructor-seal-v1.json',dict(schema='Theory373GeometryCompleteBeforeConstructorSeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=qpin,source_catalog=sourcepin,source_orders=orderpin,primary_reads=readpin,current_written=writtenpin,bindings=len(A['incidences']),parents=len(A['questions']),source_actions=len(A['source_actions']),unique_facets=len({b['original_operative_row']['facet_id']for b in A['incidences']}),source_pool_denominators=[x['total_records']for x in pools],primary_anchor_ranges=len(reads),source_unavailable=len(unavailable),constructors_selected=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED',seal=seal,bindings=len(A['incidences']),queries=len(queries),ranges=len(reads),unavailable=len(unavailable),pools=[p['total_records']for p in pools])))
