from pathlib import Path
import sys,json,gzip,hashlib,runpy
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
def pin(p):b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=O/n;b=json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()+b'\n';p.open('xb').write(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)
requests=[dict(id='metric-curved-prism',query='actual marked cubical whole box nonlinear smooth homotopy full singular simplex prism integral boundary chain map'),dict(id='char3-formal-polynomial',query='unit Jacobian formal inverse characteristic three Artin Schreier polynomial automorphism Frobenius derivative'),dict(id='Work2-sector-farkas',query='integer cohomology period lattice minimax branch rational linear program dual exact certificate'),dict(id='historical-loop-quotient',query='reversible recorder instruction state path groupoid history graph fundamental group torus relation'),dict(id='signed-log-fold-hostile',query='polynomial summand exponential term quotient inverse composition logarithm Hardy field asymptotic'),dict(id='source-ring-descent',query='formal power series inverse unit linear jet domain generic polynomial inverse coefficient descent')]
inputs=[pin(O/'cubic-pullback-metric-receipt-v1.json'),pin(O/'formal-cubic-all-characteristics-receipt-v1.json')]
freeze=save('after-feedback-question-freeze-v1.json',dict(status='FROZEN-BEFORE-SECOND-CONSTRUCTOR',inputs=inputs,requests=requests,automatic_promotions=0,first_origin=False))
snapshot=json.loads(gzip.decompress((O/'source-mechanism-snapshot-v1.json.gz').read_bytes()));rows=snapshot['rows'];C=runpy.run_path(str(R/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));pub=C['activate_public_metadata'](C['definition_spec']());indices={}
for name,needle in [('september','september'),('october','october')]:
 rr=[dict(id=k,kind='literature-mechanism',name=v['source'].get('source_claim',k),text=json.dumps(v['source'],ensure_ascii=False))for k,v in rows.items()if needle in v['file']['path']];indices[name]=pub['DeterministicTextIndex'](rr)
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(R/'search-current.json')));out=[]
try:
 for req in requests:
  source={}
  for name,index in indices.items():
   result=index.search(req['query'],limit=len(index.rows));source[name]=dict(full_eligible_proposal=result,selected_full_sources=[rows[a['id']]for a in result['portfolio'][:3]])
  pp=save('feedback-proposals/'+req['id']+'.json.gz',dict(request=req,freeze=freeze,written=owner.query(req['query'],4),corpus=source,automatic_promotions=0));out.append(dict(id=req['id'],proposal=pp))
finally:owner.close()
save('after-feedback-proposals-v1.json',dict(status='PASS',freeze=freeze,inputs=inputs,rows=out,automatic_promotions=0,native_calls=0,source_mutations=0));print('PASS',len(out))
