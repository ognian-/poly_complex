from pathlib import Path
from hashlib import sha256
import json,subprocess
D=Path(__file__).parent; ROOT=Path.cwd(); B=D.parent
pin=lambda p:dict(path=str(p.relative_to(ROOT)if p.is_absolute()else p),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest())
def write(n,d):(D/n).write_text(json.dumps(d,indent=2)+'\n')
service_rows=[]; controls=[]
for key,impl,data,positive,changed,hostile,schema,outschema in [
 ('integral',B/'root/marking/integral_cycle_service_v1.py',B/'root/marking/integral-cycle-catalog-v1.json',B/'root/marking/integral-positive-input-v1.json',B/'root/marking/integral-changed-input-v1.json',B/'root/marking/integral-hostile-lattice-input-v1.json','Theory408IntegralDivisorProductRequest-v1','Theory408IntegralDivisorProductResponse-v1'),
 ('special84',B/'geometry/special84_service_v1.py',B/'geometry/special84-basis-data-v1.json',B/'geometry/special84-positive-input-v1.json',B/'geometry/special84-changed-input-v1.json',B/'geometry/special84-hostile-wrongreceiver-input-v1.json','Theory408Special84Request-v1','Theory408Special84Response-v1')]:
 deps=[impl,data]
 if key=='integral':
  deps += [B/'root/marking/integral-service-dependencies-v1.json']+[Path(r['path'])for r in json.loads((B/'root/marking/integral-service-dependencies-v1.json').read_text())['dependencies']]
  deps += [B/'root/marking/polarization-proof-qualification-v1.md',B/'root/marking/derivations-v1.md']
 else:
  deps += [B/'geometry/special-graph-output-v1.json',B/'geometry/special-isomorphism-output-v1.json',Path('campaign-code/theory407/geometry/special82-products-output-v1.json'),B/'geometry/geometry-derivations-v1.md']
 deps=list(dict.fromkeys(deps)); mn=key+'-transitive-pins-v1.json';write(mn,{'schema':'Theory408ReviewedServicePins-v1','dependencies':[pin(p)for p in deps],'automatic_promotions':0}); mh=sha256((D/mn).read_bytes()).hexdigest()
 wrapper=D/(key+'_reviewed_service_v1.py')
 wrapper.write_text('''"""Pin all declared producer dependencies before import; strict JSON request boundary."""
from pathlib import Path
import argparse,json,hashlib,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
MANIFEST_SHA=%r
MANIFEST=%r
IMPLEMENTATION=%r
KIND=%r
def pairs(rows):
 d={}
 for k,v in rows:
  if k in d:raise ValueError('Duplicate JSON field: '+k)
  d[k]=v
 return d
def verify():
 raw=(D/MANIFEST).read_bytes()
 if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:raise ValueError('Changed reviewed manifest')
 for r in json.loads(raw)['dependencies']:
  b=(ROOT/r['path']).read_bytes()
  if len(b)!=r['bytes']or hashlib.sha256(b).hexdigest()!=r['sha256']:raise ValueError('Changed transitive producer before import: '+r['path'])
def run_file(path):
 verify()
 raw=Path(path).read_bytes()
 if len(raw)>16384:raise ValueError('Input byte bound exceeded')
 req=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('Nonfinite JSON')))
 spec=importlib.util.spec_from_file_location('t408_reviewed_'+KIND,ROOT/IMPLEMENTATION);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 return mod.run(req)if KIND=='integral'else mod.main(req)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  out=run_file(a.input);print(json.dumps(out,sort_keys=True));raise SystemExit(0 if out['status']=='checked'else 2)
 except(ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError,RecursionError,OSError)as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
'''%(mh,mn,str(impl),key))
 req=json.loads(positive.read_text());missing=dict(req);missing.pop('schema');mi=D/(key+'-missing-field-input-v1.json');write(mi.name,missing)
 cases=[('positive',positive,'checked'),('changed',changed,'checked'),('hostile',hostile,'rejected'),('missing-field',mi,'rejected')]
 if key=='integral':cases += [('zero',B/'root/marking/integral-zero-input-v1.json','checked'),('wrong-marking',B/'root/marking/integral-wrong-marking-input-v1.json','rejected'),('bound',B/'root/marking/integral-bound-input-v1.json','rejected')]
 else:cases += [('zero',B/'geometry/special84-zero-input-v1.json','checked'),('duplicate',B/'geometry/special84-hostile-duplicate-input-v1.json','rejected'),('wrongtype',B/'geometry/special84-hostile-wrongtype-input-v1.json','rejected')]
 for name,p,expected in cases:
  r=subprocess.run(['python3','-B',str(wrapper),'--input',str(p)],capture_output=True,timeout=30); out=json.loads(r.stdout);assert out['status']==expected and r.returncode==(0 if expected=='checked'else 2),(key,name,r.stderr[:1000])
  controls.append({'service':key,'case':name,'input':pin(p),'implementation':pin(wrapper),'status':out['status'],'exit_code':r.returncode,'output_bytes':len(r.stdout),'output_sha256':sha256(r.stdout).hexdigest(),'stderr_bytes':len(r.stderr),'automatic_promotions':0})
 ident='t408-original-integral-divisor-product'if key=='integral'else't408-special84-signed-cycle-constructor'
 service_rows.append({'id':ident,'name':'Integral index-four divisor-product constructor'if key=='integral'else'Special a=1/3 named rational Hodge84 constructor','capability':'checked-instance','environment':'python','implementation':pin(wrapper),'arguments':['--input','{input}'],'command':'python3 -B apoly/checked_source_service_qualified.py execute '+ident+' --input PATH.json','input_schema':schema,'output_schema':outschema,'max_input_bytes':16384,'timeout_seconds':30,'positive_example':pin(positive),'changed_example':pin(changed),'hostile_example':pin(hostile),'dependencies':[pin(D/mn)]+[pin(p)for p in deps],'evidence':[pin(D/'review-derivations-v1.md')],'authority':'Independently reviewed exact receiver-local construction with pinned computational data and written geometric proof; separately callable only.','guards':['Fixed receiver, declared marking, exact bounded typed coefficients.','No family/relative marking comparison, native composition, formal Lean proof or general Hodge assertion.','Index4 NS equations leave C2 x C2 integral gluing unresolved; use corrected product-star tensor-type statement.'if key=='integral'else'Raw W and omega W retain algebraic components; two explicit isomorphic presentations, no common-ring/original134/relative18 converter.'],'native_composable':False,'native_source_port':False,'automatic_promotions':0})
write('public-control-receipt-v1.json',{'schema':'Theory408IndependentGeometryServiceControls-v1','status':'PASS','actual_subprocess_calls':len(controls),'rows':controls,'automatic_promotions':0})
write('reviewed-service-candidates-v1.json',{'schema':'Theory408GeometryReviewedServices-v1','services':service_rows,'automatic_promotions':0,'root_adoption_required':True})
print('PASS',len(controls),'actual reviewed CLI controls')
