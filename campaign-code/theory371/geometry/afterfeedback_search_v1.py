import pathlib,json,hashlib,re,datetime,sys
sys.path.insert(0,'apoly')
from reviewed_frontier_search import ReviewedFrontier
P=pathlib.Path(__file__).parent

def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def sha(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def write(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n');assert p.stat().st_size<100000000;return pin(p)
questions=['CM15 weighted Galois anti invariant exceptional Hodge surface rational maps','CM15 joint primitive lattice Smith integral saturation index625','CM15 factor projector addition isogeny polarization type kernel integral gluing','primitiveX15 Hodge all powers divisor generator versus joint factor correlations','cubic329 ramified plane quadratic unit square classes Hensel surviving branches','inverse cubic global expression third jet object per dimension metric prior','surface universal CM module induced type lower factor multiplicity field trace','logCY Rees derived fibre torsion semistable integral cycle comparison']
q=write('afterfeedback-questions-v1.json',dict(schema='Theory371GeometryChangedMathematicsAfterFeedbackQuestions-v1',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),after_actual_math=[pin(P/p)for p in ['proofs-v1.md','polarization-proof-v1.md','CM15-complete-exceptional-lattice-v1.json','CM15-integral-factor-gluing-v1.json','CM15-restricted-polarizations-v1.json','changed-ramification-unit-trees-v3.json','inverse-cubic-third-jet-v1.json']],questions=questions,actual_prior_probe_feedback=pin(P/'coverage-integrity-v1.json'),before_actual_queries=True,automatic_promotions=0))
cfg=json.load(open('search-current.json'));owner=ReviewedFrontier(cfg);review=[]
for text in questions:review.append(dict(question=text,result=owner.query(text,4)))
info=owner.info();owner.verify();owner.close();reviewref=write('afterfeedback-current-reviewed-v1.json',dict(schema='Theory371GeometryActualReviewedAfterFeedback-v1',status='PASS',question_freeze=q,configuration=pin('search-current.json'),entrypoint=pin('apoly/current_atlas_search.py'),service=pin('apoly/reviewed_frontier_search.py'),info=info,queries=review,Source_instances=0,native_calls=0,model_calls=0,automatic_promotions=0,first_origin_claimed=False))
libraries=[]
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 files=[];rows=[]
 for f in sorted(pathlib.Path(folder).glob('*.jsonl')):
  files.append(pin(f))
  for n,line in enumerate(f.read_text().splitlines(),1):
   if line.strip():
    row=json.loads(line);rows.append((str(f),n,row,set(re.findall(r'[a-z0-9][a-z0-9]{2,}',line.lower())),sha(row)))
 output=[]
 for text in questions:
  terms=set(re.findall(r'[a-z0-9][a-z0-9]{2,}',text.lower()));scored=sorted([(len(terms&w),p,n,r,h)for p,n,r,w,h in rows],key=lambda z:(-z[0],z[1],z[2]))
  output.append(dict(question=text,full_eligible_order=[dict(path=p,line=n,canonical_sha256=h,score=s)for s,p,n,r,h in scored if s],displayed=[dict(path=p,line=n,canonical_sha256=h,score=s,record=r)for s,p,n,r,h in scored[:4]]))
 libraries.append(dict(literal_library=folder,input_files=files,total_rows=len(rows),queries=output))
corref=write('afterfeedback-both-corpus-v1.json',dict(schema='Theory371GeometryActualBothCorpusAfterFeedback-v1',status='PASS',question_freeze=q,ranking='literal alphanumeric set-overlap count, exactpath/line ties; entire eligibleorder plus first4 records; no embedding',libraries=libraries,model_calls=0,Source_instances=0,native_calls=0,automatic_promotions=0,first_origin_claimed=False))
feedback=[]
for text in questions:feedback.append(dict(question=text,disposition='candidate exposure only; actualreceiver math and full source guards still govern',new_claim_automatically_promoted=False,original_parent_closed=False))
ref=write('afterfeedback-search-receipt-v1.json',dict(schema='Theory371GeometryActualAfterFeedbackSearchReceipt-v1',status='PASS',questions=q,reviewed=reviewref,both_literal_corpora=corref,root_actual_full416_Source_metadata=pin('campaign-code/theory371/root/metadata/receipt.json'),feedback=feedback,constructor_first_origin_claimed=False,automatic_promotions=0));print(json.dumps(dict(status='PASS',questions=len(questions),reviewed_queries=len(review),both_corpus_queries=len(questions)*2,receipt=ref)))
