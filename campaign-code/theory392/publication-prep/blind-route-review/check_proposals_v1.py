"""Exact blind-routing diff and existing preflight stale-pin audit."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast,importlib.util,json,re,sys,tempfile
sys.dont_write_bytecode=True
OUT=Path(__file__).resolve().parent;PUB=OUT.parent;ROOT=OUT.parents[3]
checks=[]
def need(ok,why):
 if not ok:raise ValueError(why)
def check(name,ok):need(ok,name);checks.append(dict(name=name,status='PASS'))
def reject(name,fn):
 try:fn()
 except(ValueError,KeyError,FileNotFoundError)as e:
  checks.append(dict(name=name,status='PASS',hostile='REJECTED',reason=re.sub(r'blind-route-fixture-[A-Za-z0-9_-]+','blind-route-fixture-<temporary>',str(e))));return
 raise ValueError('Hostile accepted: '+name)
def pin(path):
 p=Path(path);p=p if p.is_absolute()else ROOT/p;raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
publisher=(OUT/'publish_scoped_math_v7.py').read_text();assembler=(OUT/'assemble_records_v7.py').read_text();runner=(OUT/'run_publication_v9.py').read_text()
check('publisher changes only blind path to adjudicated advisory path',publisher==(PUB/'publish_scoped_math_v6.py').read_text().replace("blind='campaign-code/theory392/blind/advisory-v1.json'","blind=read('campaign-code/theory392/root/blind-adjudication-v1.json')['advisory']['path']"))
check('assembler changes only full blind pin to adjudicated advisory pin',assembler==(PUB/'assemble_records_v6.py').read_text().replace("blind=pin(D+'blind/advisory-v1.json')","blind=read(D+'root/blind-adjudication-v1.json')['advisory']"))
check('runner changes only two serializer targets',runner==(PUB/'run_publication_v8.py').read_text().replace("'publish':'publish_scoped_math_v6.py','assemble':'assemble_records_v6.py'","'publish':'publish_scoped_math_v7.py','assemble':'assemble_records_v7.py'"))
# Import the actual current preflight implementation, without invoking validate.
sys.path.insert(0,str(PUB));spec=importlib.util.spec_from_file_location('theory392_blind_routing_preflight',PUB/'preflight_v2.py');pre=importlib.util.module_from_spec(spec);spec.loader.exec_module(pre)
check('existing preflight explicitly checks root blind adjudication',"D+'root/blind-adjudication-v1.json'"in(PUB/'preflight_v2.py').read_text())
# Extract exactly the generated path/full-pin expressions from proposed ASTs.
def blind_expr(source):
 values=[node.value for node in ast.walk(ast.parse(source))if isinstance(node,ast.keyword)and node.arg=='blind']
 need(len(values)==1,'Unexpected blind keyword count');return compile(ast.Expression(values[0]),'<blind-route-expression>','eval')
pex=blind_expr(publisher);aex=blind_expr(assembler)
with tempfile.TemporaryDirectory(prefix='blind-route-fixture-',dir=OUT)as temp:
 temp=Path(temp);strict=temp/'strict-advisory.json';prep=temp/'preparation-only.json'
 strict.write_text(json.dumps(dict(schema='StrictBlindFixture-v1',standing_clients=4,status='PASS'))+'\n')
 prep.write_text(json.dumps(dict(schema='PreparationOnlyFixture-v1',executions=0,status='PREPARATION-ONLY'))+'\n')
 strictref=pin(strict);prepref=pin(prep);adjudication=dict(root_adjudicated=True,advisory=strictref,preparatory_packet=prepref,automatic_promotions=0)
 checked=pre.check_refs(adjudication)
 check('existing preflight verifies both explicitly pinned strict and preparatory fixtures',len(checked)==2)
 def fixture_read(path):
  need(path=='campaign-code/theory392/root/blind-adjudication-v1.json','Unexpected routing read');return adjudication
 env=dict(read=fixture_read,D='campaign-code/theory392/')
 check('publisher actually emits root-selected strict path',eval(pex,env)==strictref['path']and eval(pex,env)!=prepref['path'])
 check('halo actually emits exact root-selected strict pin',eval(aex,env)==strictref)
 before=json.dumps(adjudication,sort_keys=True);eval(pex,env);eval(aex,env)
 check('routing does not mutate adjudication or either advisory pin',json.dumps(adjudication,sort_keys=True)==before)
 changed=deepcopy(adjudication);changed['advisory']['sha256']='0'*64
 reject('stale strict pin rejected by existing preflight',lambda:pre.check_refs(changed))
 strict.write_text(strict.read_text()+' ')
 reject('strict advisory changed after sealing rejected by existing preflight',lambda:pre.check_refs(adjudication))
 missing=dict(adjudication);missing.pop('advisory')
 reject('missing root-selected advisory cannot fall back to preparation',lambda:eval(aex,dict(read=lambda p:missing,D='campaign-code/theory392/')))
proposals=[dict(source=pin(OUT/name),destination='campaign-code/theory392/publication-prep/'+name)for name in('publish_scoped_math_v7.py','assemble_records_v7.py','run_publication_v9.py')]
report=dict(schema='Theory392BlindRoutePublicationReview-v1',status='PASS',automatic_promotions=0,root_adoption_required=True,authority_writes=0,checks=checks,count=len(checks),implementation=pin(__file__),existing_preflight=pin(PUB/'preflight_v2.py'),proposals=proposals,previous=[pin(PUB/name)for name in('publish_scoped_math_v6.py','assemble_records_v6.py','run_publication_v8.py')],limitations=['This checks exact routing expressions and the existing preflight with explicitly synthetic pinned strict/preparatory packets; it does not claim completion of the running strict sentinel.','Root must install the three exact files and run current preflight/publication against the final root adjudication and strict packet.','No preflight, finalizer, engine manifest, current alias or historical evidence was changed.'])
raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();path=OUT/'review-v1.json';need(not path.exists()or path.read_bytes()==raw,'Immutable advisory review differs');path.write_bytes(raw)
print(json.dumps(dict(status='PASS',checks=len(checks),receipt=pin(path),proposals=proposals),indent=2))
