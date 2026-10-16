from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,importlib.util
R=Path(__file__).resolve().parents[3];O=R/'campaign-code/theory425/review-publication';D=R/'campaign-code/theory425/runtime';sys.path.insert(0,str(D))
import query_current_v1 as q
checks=[]
def check(n,c,d=None):assert c,n;checks.append(dict(name=n,status='PASS',detail=d))
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
pins=[pin(D/x)for x in ['query_current_v1.py','common_v1.py','resolve_contract_documents_v1.py','producer-contracts-v1.json']]
queries=[('old6','actual-C49-geometric-basis-v2','old-six-rational-to-integral98','primitive integral six loop coordinates','t425-producer-old6'),('joint-FV','actual-A5-and-J7-Z3-FV','target-FV-precision60','joint crystalline precision sixty Frobenius Verschiebung','t425-producer-crystalline')]
for label,receiver,target,text,ident in queries:
 cmd=['python3','-B','campaign-code/theory425/runtime/query_current_v1.py','--receiver',receiver,'--target',target,text];p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=60);check('actual CLI '+label,p.returncode==0,p.stderr);out=json.loads(p.stdout);check('exact current producer '+label,len(out['matches'])==1 and out['matches'][0]['contract']['id']==ident and out['exact_reference_documents']==38);check('manual bounded authority '+label,out['mathematical_admission_from_lookup']is False and out['current_default_changed']is False and out['automatic_promotions']==0 and out['missing_is_bounded']is True);(O/('query-'+label+'-public-review-v1.json')).write_text(p.stdout)
base=queries[0];check('wrong receiver abstention',q.query('unregistered',base[2],base[3])['matches']==[]);check('wrong target abstention',q.query(base[1],'nonexistent-target',base[3])['matches']==[])
for label,text,limit in [('bool limit',base[3],True),('zero limit',base[3],0),('high limit',base[3],17),('empty query',' ',4),('long query','x'*1001,4),('nonstring query',17,4)]:
 try:q.query(base[1],base[2],text,limit)
 except ValueError:checks.append(dict(name=label,status='PASS',rejected=True))
 else:raise AssertionError(label+' not rejected')
reg=json.loads((D/'producer-contracts-v1.json').read_bytes());refs=[r for c in reg['records']for r in c['record_refs']];by={}
for r in refs:
 if r['id']in by:check('duplicate document refs identical',by[r['id']]==r)
 else:by[r['id']]=r
check('all39 logical refs38 exact documents',len(refs)==39 and len(by)==38)
check('all query implementation and registry pins stable',all(pin(R/p['path'])==p for p in pins))
out=dict(schema='Theory425IndependentOptionalQueryReview-v1',status='PASS',checks=checks,pins=pins,automatic_promotions=0,source_execution_credit=0,scope='Actual optional CLI lookup and input/abstention guards.19 manually annotated cards,38 exact documents; no learned generalization or mathematical execution. Reviewed resolution skips one byte-identical repeated document reference; all39 references are otherwise distinct and checked.')
(O/'query-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
