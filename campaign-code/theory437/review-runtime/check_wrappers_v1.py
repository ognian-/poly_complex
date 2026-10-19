"""Independent bounded wrapper tests; no publication or admission."""
from pathlib import Path
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import importlib.util,json,subprocess,tempfile,shutil,types,sys
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
PUB=ROOT/'campaign-code/theory437/publication';WRAPPER=PUB/'services/checked_services_v1.py'
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def checked(ref):
 p=ROOT/ref['path'];assert pin(p)==ref;return json.loads(p.read_bytes())
doc=json.loads((PUB/'candidate-services-v1.json').read_bytes());spec=json.loads((PUB/'services/specifications-v1.json').read_bytes())
for row in doc['services']:
 for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:
  assert pin(ROOT/ref['path'])==ref
 assert row['root_adjudicated'] is False and row['native_composable'] is False and row['native_source_port'] is False
curved=spec['services']['t437-curved-marked-cycle-checked-v1'];paths={r['path']:r for r in curved['dependencies']}
importpath='campaign-code/theory437/root/curved/marking_checker_v1.py'
seedpath='campaign-code/theory418/root/octic/native-source-graph-output-v1.json'
exactpath='campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json'
assert {importpath,seedpath,exactpath}<=set(paths)
seed=checked(paths[seedpath]);nested=seed['exact_parameter_data']
assert Path(nested['path']).resolve()==ROOT/exactpath
assert nested['bytes']==paths[exactpath]['bytes'] and nested['sha256']==paths[exactpath]['sha256']
requests=HERE/'requests-v1';outputs=HERE/'outputs-v1';requests.mkdir(exist_ok=True);outputs.mkdir(exist_ok=True)
cases=[]
def add(sid,label,body,accepted):
 p=requests/(sid+'-'+label+'.json');p.write_bytes(body if isinstance(body,bytes) else (json.dumps(body)+'\n').encode())
 cases.append((sid,label,p,accepted))
for row in doc['services']:
 sid=row['id'];base=checked(row['changed']);add(sid,'source-changed',base,True)
 if '-k3-' in sid:
  novel=base|{'a':'7/5','generator_power':3};add(sid,'new-changed',novel,True)
  add(sid,'missing-gluing',novel|{'include_ambient_gluing':False},False)
  add(sid,'cm-rank',novel|{'a':'3'},False)
 elif '-octic-' in sid:
  novel=base|{'coefficients':['2','-1','0','3','-2','0','1','4'],'subgroup':[1,5]};add(sid,'new-changed',novel,True)
  add(sid,'wrong-action',novel|{'galois_action':'coefficient-galois-action'},False)
  add(sid,'bad-subgroup',novel|{'subgroup':[1,3,5]},False)
  separator=checked(row['additional_valid'][0]);add(sid,'nonintegral-valid',separator,True)
 else:
  novel=base|{'target':{'p':'-5/3','q':'7/4'}};add(sid,'new-changed',novel,True)
  add(sid,'wrong-sheet',novel|{'c_sheet':1},False)
  wrong=deepcopy(novel);wrong['target']['extra']='authority';add(sid,'nested-extra',wrong,False)
  bad=deepcopy(novel);bad['target']['p']=True;add(sid,'nested-bool',bad,False)
  raw=json.dumps(novel).replace('"p": "-5/3"','"p":"1", "p":"-5/3"').encode();add(sid,'nested-duplicate',raw,False)
  add(sid,'central-without-target',{k:v for k,v in novel.items() if k!='target'}|{'m':1,'n':2,'c_sheet':2},True)
 for label,body in [('duplicate',b'{"schema":"x","schema":"y"}'),('nonfinite',b'{"schema":NaN}'),('oversized',b' '*65537),('null',b'null'),('extra',base|{'promote':True})]:add(sid,label,body,False)

def run(case):
 sid,label,p,expected=case
 cmd=[sys.executable,str(WRAPPER),sid,str(p)]
 proc=subprocess.run(cmd,cwd=ROOT,capture_output=True,timeout=270)
 out=json.loads(proc.stdout)
 assert proc.returncode==(0 if expected else 2),(sid,label,proc.returncode,proc.stdout,proc.stderr)
 assert out['status']==('checked' if expected else 'guard-rejected'),(sid,label,out)
 assert type(out['automatic_promotions']) is int and out['automatic_promotions']==0
 if expected:
  assert out['native_composable'] is False and out['native_source_port'] is False and out['atlas_mutations']==0
 if label=='nonintegral-valid':assert out['child_output']['ambient_integral_under_written_period_theorem'] is False
 if sid== 't437-curved-marked-cycle-checked-v1' and label=='new-changed':
  recipe=out['child_output']['cycle_recipe'];assert len(recipe['terms'])==2048
  assert recipe['target']=={'p':'-5/3','q':'7/4'} and recipe['seed_ideal_specification']==paths[seedpath]
 dest=outputs/(sid+'-'+label+'.json');dest.write_bytes(proc.stdout)
 return {'service':sid,'case':label,'expected_accept':expected,'exit_code':proc.returncode,'status':out['status'],'request':pin(p),'output':pin(dest)}
with ThreadPoolExecutor(max_workers=3) as ex:results=list(ex.map(run,cases))

# Verify failures around execution in an isolated copy; no production dependency mutation.
ms=importlib.util.spec_from_file_location('t437_review_wrapper',WRAPPER);w=importlib.util.module_from_spec(ms);ms.loader.exec_module(w)
internal=[]
with tempfile.TemporaryDirectory(prefix='t437-independent-runtime-') as td:
 temporary=Path(td)
 for row in spec['services'].values():
  for ref in [row['child'],*row['dependencies']]:
   dst=temporary/ref['path'];dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/ref['path'],dst)
 spec_copy=temporary/'spec.json';spec_copy.write_bytes(w.SPEC.read_bytes());w.ROOT=temporary;w.SPEC=spec_copy
 valid_input=requests/'t437-curved-marked-cycle-checked-v1-new-changed.json'
 def must_reject(label,call,contains):
  try:call()
  except (ValueError,TypeError,KeyError,OSError) as exc:
   assert contains in str(exc),(label,str(exc));internal.append({'case':label,'rejected':True,'reason':str(exc)})
  else:raise AssertionError('accepted '+label)
 for dep in [importpath,seedpath,exactpath]:
  p=temporary/dep;raw=p.read_bytes();p.write_bytes(raw+b'\n')
  must_reject('changed-'+Path(dep).name,lambda:w.execute('t437-curved-marked-cycle-checked-v1',valid_input),'Changed dependency:')
  p.write_bytes(raw)
 original_spec=spec_copy.read_bytes();spec_copy.write_bytes(original_spec+b'\n')
 must_reject('changed-specification',lambda:w.execute('t437-curved-marked-cycle-checked-v1',valid_input),'Changed/unbound service specifications')
 spec_copy.write_bytes(original_spec)
 realrun=w.subprocess.run
 # No child is executed in these malformed-output controls.
 def fake(data,code=0):return lambda *a,**kw:types.SimpleNamespace(stdout=data,stderr=b'',returncode=code)
 sample={'schema':'Theory437MarkedCycleRecipeOutput-v2','status':'PASS','accepted':True,'automatic_promotions':0}
 for label,value,code,reason in [('wrong-child-status',sample|{'status':'checked'},0,'Unknown child status/failure'),('boolean-child-promotions',sample|{'automatic_promotions':False},0,'Child output authority/schema mismatch'),('success-with-exit2',sample,2,'Unknown child status/failure'),('missing-child-accepted',{k:v for k,v in sample.items() if k!='accepted'},0,'Unknown child status/failure')]:
  w.subprocess.run=fake(json.dumps(value).encode(),code)
  must_reject(label,lambda:w.execute('t437-curved-marked-cycle-checked-v1',valid_input),reason)
 def late_change(*args,**kwargs):
  p=temporary/importpath;p.write_bytes(p.read_bytes()+b'\n')
  return types.SimpleNamespace(stdout=json.dumps(sample).encode(),stderr=b'',returncode=0)
 w.subprocess.run=late_change
 must_reject('dependency-changed-during-call',lambda:w.execute('t437-curved-marked-cycle-checked-v1',valid_input),'Changed dependency:')
 w.subprocess.run=realrun
out={'schema':'Theory437IndependentPrepublicationRuntime-v1','status':'PASS','automatic_promotions':0,'candidate_contracts':pin(PUB/'candidate-services-v1.json'),'wrapper':pin(WRAPPER),'specifications':pin(PUB/'services/specifications-v1.json'),'valid':sum(r['expected_accept'] for r in results),'hostile':sum(not r['expected_accept'] for r in results),'cases':results,'isolated_fail_closed_controls':internal,'curved_dependency_chain_verified':True,'root_admission_performed':False,'publication_staged':False,'aliases_activated':False,'limits':'Wrapper execution and dependency boundaries; final configured public route is a later review.'}
(HERE/'wrapper-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k in ('status','valid','hostile','curved_dependency_chain_verified')}))
