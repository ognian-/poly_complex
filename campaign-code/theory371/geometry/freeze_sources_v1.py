import json,pathlib,hashlib,re,datetime,sys
sys.path.insert(0,'apoly')
from reviewed_frontier_search import ReviewedFrontier
P=pathlib.Path(__file__).parent

def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def csha(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def write(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
a=json.load(open('campaign-code/theory371/root/assignment-geometry-v1.json'))
questions=[dict(id='facet:'+fid,question=fid.replace('-',' ')+' actual rational integral coefficient receiver and source guard') for fid in a['facet_ids']]
questions += [dict(id='focus:'+str(i),question=q) for i,q in enumerate(['CM15 exceptional weighted Galois descent rational Hodge cycle full Jacobian','CM surface rational Hodge maps same surface nonzero four cup period','Jacobian primitive cyclotomic factor divisor powers Hodge torus','ramified lifting Grassmann plane unit square fourth classes','derived ghost filtered Rees spin Maslov integral graph lattice'])]
qref=write('question-before-constructor-v1.json',dict(schema='Theory371GeometryFrozenQuestions-v1',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),assignment=pin('campaign-code/theory371/root/assignment-geometry-v1.json'),blind=pin('campaign-code/theory371/blind/advisory-v1.json'),constructor_selected=False,automatic_promotions=0,questions=questions))
cfg=json.load(open('search-current.json'));owner=ReviewedFrontier(cfg)
reviewed=[]
for q in questions[-5:]:reviewed.append(dict(question=q,actual_result=owner.query(q['question'],4)))
for rid in ['t370-CM15-full-Jacobian-mixed-factor-carrier-qualification','t370-CM15-primitive-integral-rational-exceptional-Hodge-target','t370-cubic329-pure-Eisenstein-bounded-families','t370-CM11-all-power-Hodge-divisor-generation']:
 reviewed.append(dict(question=rid,actual_result=owner.query(rid,1)))
owner.verify();info=owner.info();owner.close()
reviewref=write('current-reviewed-before-constructor-v1.json',dict(schema='Theory371ActualCurrentReviewedGeometryQueries-v1',status='PASS',question_freeze=qref,configuration=pin('search-current.json'),entrypoint=pin('apoly/current_atlas_search.py'),service=pin('apoly/reviewed_frontier_search.py'),actual_info=info,queries=reviewed,Source_instances=0,native_checker_calls=0,model_calls=0,automatic_promotions=0,first_origin_claimed=False,command='./campaign-code/theory361/run-python.sh campaign-code/theory371/geometry/freeze_sources_v1.py; actual ReviewedFrontier.query with pinned current configuration'))
pools=[]
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 library=[];pins=[]
 for f in sorted(pathlib.Path(folder).glob('*.jsonl')):
  pins.append(pin(f))
  for n,line in enumerate(f.read_text().splitlines(),1):
   if line.strip():
    row=json.loads(line);library.append((str(f),n,row,set(re.findall(r'[a-z0-9][a-z0-9]{2,}',line.lower()))))
 results=[]
 for q in questions:
  terms=set(re.findall(r'[a-z0-9][a-z0-9]{2,}',q['question'].lower()))
  scores=sorted([(len(terms&words),path,line,row)for path,line,row,words in library],key=lambda z:(-z[0],z[1],z[2]))
  results.append(dict(question=q,full_eligible_order=[dict(path=p,line=n,score=s,canonical_sha256=csha(r))for s,p,n,r in scores if s],displayed=[dict(path=p,line=n,score=s,canonical_sha256=csha(r),record=r)for s,p,n,r in scores[:4]]))
 pools.append(dict(literal_library=folder,input_files=pins,total_rows=len(library),actual_queries=results))
corref=write('both-corpus-before-constructor-v1.json',dict(schema='Theory371GeometryActualBothLiteralCorpusQueries-v1',status='PASS',question_freeze=qref,ranking='literal lowercase alphanumeric set overlap; descending count then exact path and line; no embeddings; display4, all eligible order retained',corpora=pools,model_calls=0,Source_instances=0,native_calls=0,automatic_promotions=0,first_origin_claimed=False))
old=json.load(open('campaign-code/theory370/geometry/source-action-feedback-v1.json'));sourcepaths={}
def collect(v):
 if isinstance(v,dict):
  if 'path' in v and 'start_line'in v and 'end_line'in v:sourcepaths.setdefault(v['path'],set()).add((v['start_line'],v['end_line']))
  for z in v.values():collect(z)
 elif isinstance(v,list):
  for z in v:collect(z)
for row in old['actions']:collect(row['full_original_action'])
sourcepaths.setdefault('../poly-assist/sources/arxiv/2405.20394v5/source/IUMJ_accepted.tex',set()).update([(464,491),(921,977),(1022,1064),(1069,1106)])
sourcepaths.setdefault('../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/03-surface.tex',set()).update([(1,123)])
packets=[]
for p,ranges in sourcepaths.items():
 lines=pathlib.Path(p).read_text().splitlines();packets.append(dict(file=pin(p),actual_literal_read=[dict(start_line=s,end_line=e,literal=lines[s-1:e])for s,e in sorted(ranges)]))
sourceref=write('primary-literal-source-before-constructor-v1.json',dict(schema='Theory371GeometryPrimaryLiteralReads-v1',status='READ-FROZEN-SOURCE-GUARDED',source_packets=packets,unchanged_source_action_reference=pin('campaign-code/theory370/geometry/source-action-feedback-v1.json'),all_twelve_actions_preserved=[dict(parent=r['parent'],original_action=r['full_original_action'])for r in old['actions']],source_mirror_mutations=0,automatic_promotions=0))
write('before-constructor-seal-v1.json',dict(schema='Theory371GeometryBeforeConstructorSeal-v1',status='PASS',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question_freeze=qref,current_reviewed=reviewref,literal_corpora=corref,primary_reads=sourceref,constructors_run=False,automatic_promotions=0))
print(json.dumps(dict(status='PASS',reviewed_queries=len(reviewed),corpus_queries=len(questions)*2,primary_files=len(packets),source_actions=len(old['actions']))))
