from pathlib import Path
import json,gzip,sys,hashlib,runpy
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(p,x):
 p=O/p;p.open('x').write(json.dumps(x,sort_keys=True,indent=2)+'\n');return pin(p)
q='Global inverse cubic retained graph Jacobian determinant one volume compensation nonlinear whole box transport EML object dimension heat obstruction'
freeze=save('volume-compensation-question-freeze-v1.json',dict(question=q,source_readings=pin(O/'source-readings-v1.json'),actual_inverse_producer=pin(O/'global-cubic-inverse-EML-receipt-v1.json'),root_metadata=pin(R/'campaign-code/theory371/root/metadata/receipt.json'),constructor_selected=False,first_origin=False,automatic_promotions=0))
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.load(open(R/'search-current.json')))
try:written=owner.query(q,4)
finally:owner.close()
C=runpy.run_path(str(R/'campaign-code/theory368/postchange/current-watch-draft-common-v3.py'));pub=C['activate_public_metadata'](C['definition_spec']());snapshot=json.loads(gzip.decompress((O/'source-mechanism-snapshot-v1.json.gz').read_bytes()))['rows'];results={}
for name in ['september','october']:
 rr=[dict(id=k,kind='literature-mechanism',name=v['source'].get('source_claim',k),text=json.dumps(v['source'],ensure_ascii=False))for k,v in snapshot.items()if name in v['file']['path']]
 idx=pub['DeterministicTextIndex'](rr);results[name]=idx.search(q,limit=len(rr))
save('volume-compensation-proposals-v1.json',dict(freeze=freeze,written=written,corpus=results,automatic_promotions=0,constructors_selected=False,Source_instances=0,native_calls=0,first_origin=False))
print(json.dumps(dict(status='PASS',written_eligible=written['eligible_records'],corpus={k:len(v['portfolio'])for k,v in results.items()})))
