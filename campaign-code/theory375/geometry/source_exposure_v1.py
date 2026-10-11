"""Read-only, literal geometry source exposure; no constructor or promotion."""
import datetime,gzip,hashlib,json,pathlib,re,sys
P=pathlib.Path(__file__).resolve().parent
ROOT=P.parents[2]
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x,gz=False):
 p=P/n;assert not p.exists(),p;b=canon(x);p.write_bytes(gzip.compress(b,mtime=0)if gz else b+b'\n');return pin(p)
def terms(x):return set(re.findall(r'[a-z0-9][a-z0-9]{2,}',x.lower()))
A=json.loads((P/'inventory-exposure-v1.json').read_bytes())
Q=[]
for i,b in enumerate(A['incidences']):
 Q.append(dict(id=f'binding-{i}',parent=b['commitment_id'],facet=b['facet_id'],original=b['original_operative_row'],current=b['current_context'],all_history_refs=b['all_context_refs']))
for i,a in enumerate(A['source_actions']):Q.append(dict(id=f'action-{i}',parent=a['commitment_id'],literal=a))
for q in A['questions']:Q.append(dict(id='parent-'+q['commitment_id'],parent=q['commitment_id'],literal=q))
Q.extend([dict(id='CM19-determinant',question='E=Q(zeta19), primitive type {1,2,4,5,7,8,9,13,16}; K fixed by {1,7,11}; determinant rank3 over K, Tate twist weight3 to weight1, induced type elliptic quadratic Q(sqrt(-19)); ordered exterior exceptional H6 embedding and algebraic codimension2 correspondence.'),dict(id='CM15-Weil-level',question='Both M1 and M2 finite Schwartz functions on common rank48 symplectic input, explicit numeric sufficient principal Weil level with phases and unitary splitting; same-surface rational H1 maps and ordered nonzero period.'),dict(id='native-power-puncture',question='Actual C5 principal Jacobian Abel Jacobi period marking and translation origin; [n] maps inverse image puncture open Un to U, number n4 punctures, n3 top-cohomology and full n4 Jacobian; fixed81punctured self-map obstruction.'),dict(id='cubic329-new-route',question='Literal cubic329 characteristiczero planes full Grassmann charts; ramified GF8 general Eisenstein beyond prior GF4 finite exclusions; exact geometric cycle construction and pairing residual.'),dict(id='orthogonal-Hopffield',question='Nonreduced alpha2 Hopf derivative Milnor coefficient parity Frobenius Hasse derivative full map comparison versus reduced points; nilpotent primitive coordinate survives.'),dict(id='ordered-categorical',question='Relative spin versus closed spin branes Hamiltonian cylinder disk quilt Novikov coefficient ordered tensor Clifford quantum sphere product proper excess oriented multiRees.' )])
qpin=write('questions-before-constructor-v1.json.gz',dict(schema='Theory375GeometryQuestionFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),blind_seal=pin(ROOT/'campaign-code/theory375/blind/seal-v1.json'),queries=Q,constructors_selected=False,automatic_promotions=0),True)
catalog=[];orders=[];anchors={};pools=[]
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 lib=[];pins=[]
 for f in sorted((ROOT/folder).glob('*.jsonl')):
  pins.append(pin(f))
  for ln,s in enumerate(f.read_text().splitlines(),1):
   if not s.strip():continue
   r=json.loads(s);idx=len(catalog);catalog.append(dict(index=idx,path=str(f),line=ln,record=r));lib.append((idx,terms(s)))
 pools.append(dict(folder=folder,pins=pins,records=len(lib)))
 for q in Q:
  qt=terms(canon(q).decode());rank=sorted(((len(qt&t),i)for i,t in lib),key=lambda z:(-z[0],catalog[z[1]]['path'],catalog[z[1]]['line']))
  ids=[i for s,i in rank[:2]if s];orders.append(dict(question_id=q['id'],pool=folder,full_eligible_order=[[i,s]for s,i in rank if s],selected=ids))
  for idx in ids:
   for an in catalog[idx]['record'].get('anchors',[]):
    if all(k in an for k in ['path','start_line','end_line']):anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=q['id'],catalog_index=idx,expected_sha256=an.get('sha256')))
for i,a in enumerate(A['source_actions']):
 core=a['literal_action'].get('full_root_retained_source_action',{}).get('action',{})
 for an in core.get('source_anchors',[]):anchors.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=f'action-{i}',literal_original_action=True,expected_sha256=an.get('sha256')))
reads=[];missing=[]
for (path,lo,hi),uses in sorted(anchors.items()):
 f=(ROOT/path).resolve()
 if not f.is_file():missing.append(dict(path=path,start=lo,end=hi,uses=uses));continue
 b=f.read_bytes();lines=b.decode(errors='replace').splitlines();reads.append(dict(source=pin(f),start_line=lo,end_line=hi,literal_lines=lines[lo-1:hi],uses=uses,digests_match=all(not u.get('expected_sha256')or u['expected_sha256']==hashlib.sha256(b).hexdigest()for u in uses)))
cm=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
for f in sorted(cm.glob('*.tex')):
 lines=f.read_text().splitlines();reads.append(dict(source=pin(f),start_line=1,end_line=len(lines),literal_lines=lines,uses=[dict(question_id='CM19-determinant'),dict(question_id='CM15-Weil-level')],full_source_bytes_consumed=True))
c=write('physical-catalog-v1.json.gz',dict(pools=pools,records=catalog),True)
o=write('physical-query-orders-v1.json.gz',dict(questions=qpin,catalog=c,orders=orders,rank='Literal token overlap; cap2 per physical source pool; no source authority inferred'),True)
r=write('before-constructor-primary-reads-v1.json.gz',dict(orders=o,reads=reads,missing=missing,mirror_mutations=0),True)
config=json.loads((ROOT/'theory374-search-current-v1.json').read_bytes());owner=ReviewedFrontier(config,root=ROOT);actual=[]
for q in [x for x in Q if x['id']in ['CM19-determinant','CM15-Weil-level','native-power-puncture','cubic329-new-route','orthogonal-Hopffield','ordered-categorical']]:
 actual.append(dict(question_id=q['id'],result=owner.query(q['question'],4)))
owner.verify();owner.close();review=write('actual-reviewed-before-constructor-v1.json.gz',dict(library_records=383,actual_queries=actual,native_checker_calls=0,Source_instances=0,automatic_promotions=0),True)
s=write('before-constructor-seal-v1.json',dict(schema='Theory375GeometrySourceBeforeConstructorSeal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question_pin=qpin,query_order=o,primary_reads=r,reviewed_queries=review,queries=len(Q),parents=16,bindings=575,facets=193,literal_actions=12,primary_spans=len(reads),missing_spans=len(missing),constructors_selected=False,initial_source_exposure_complete=True,full_bulk_source_semantic_review_claimed=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED-SOURCE-BEFORE-CONSTRUCTOR',seal=s,queries=len(Q),spans=len(reads),missing=len(missing))))
