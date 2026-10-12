"""Independent actual public CLI controls against the frozen candidate config."""
from pathlib import Path
import sys,subprocess,json,gzip,copy,os
sys.path.insert(0,str(Path(__file__).parent))
from prepare_review_v1 import R,D,read,pin,freeze
CFG='campaign-code/theory389/root/native-probes/configuration-v1.json'
ROOTPROBES='campaign-code/theory389/root/native-probes/'
BASE=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py']
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
records=[]
def run(name,args,expected=0,cfg=CFG,stdin=None):
 argv=BASE+['--config',cfg]+args
 p=subprocess.run(argv,cwd=R,capture_output=True,text=True,input=stdin,timeout=45,env=env)
 out=json.loads(p.stdout)if p.stdout else None
 trace=dict(argv=argv,exit_status=p.returncode,stdout=out,stderr=p.stderr)
 path=R/D/'native-traces'/f'{name}.json.gz';path.parent.mkdir(exist_ok=True)
 assert not path.exists();path.write_bytes(gzip.compress(json.dumps(trace,sort_keys=True).encode(),mtime=0))
 assert p.returncode==expected,(name,p.returncode,p.stderr)
 records.append(dict(case=name,exit_status=p.returncode,trace=pin(path)))
 return out
def args(given,request=ROOTPROBES+'positive-request-v1.json',goal=ROOTPROBES+'positive-goal-v1.json',budget=3):
 return ['native','--given',given,'--request',request,'--goal',goal,'--execute','--reviewer','Theory389-independent-runtime','--evidence',str(D/'baseline-v1.json'),'--checker-budget',str(budget),'--max-steps','3']
for name,budget in [('positive',3),('changed',3),('partial',2),('shape-zero',3),('tiny-shape',3),('cost-short',3)]:
 data=run(name,args(ROOTPROBES+name+'-given-v1.json',ROOTPROBES+name+'-request-v1.json',ROOTPROBES+name+'-goal-v1.json',budget))
 out=data['result']['result'];expected='constructed'if name in ['positive','changed']else'budget-stop'if name=='partial'else'no-certificate'
 assert out['status']==expected and out['checker_calls']<=budget
 if name=='partial':
  assert out['checker_calls']==2 and out['result']is None and out['certificate']is None
  assert len(out['partial_constructions'])==2 and all(x['value']['sort']!='DirichletInterval388'for x in out['partial_constructions'].values())
 records[-1].update(status=out['status'],checker_calls=out['checker_calls'],final_certificate=out['certificate']is not None)
for sort in ['SharedEulerFactors388','BetaInterval388','DirichletInterval388']:
 p=freeze('native-inputs/forged-'+sort+'.json',[dict(id='source',type=sort,value={})])
 run('raw-forgery-'+sort,args(p['path']),expected=2)
given=read(ROOTPROBES+'positive-given-v1.json')
for name,mutate in [('wrong-schema',lambda d:d.update(schema='forged')),('extra-field',lambda d:d.update(forged=1)),('bool-n',lambda d:d.update(n=True)),('float-shape',lambda d:d.update(a=0.5)),('bad-grid-precision',lambda d:d.update(bits=63)),('zero-denominator',lambda d:d.update(a='1/0'))]:
 g=copy.deepcopy(given);mutate(g[0]['value']);p=freeze('native-inputs/'+name+'.json',g)
 out=run(name,args(p['path']))['result']['result'];assert out['status']=='no-certificate'and out['result']is None
 records[-1].update(status=out['status'])
g=read(ROOTPROBES+'positive-goal-v1.json');g['label']='forged';p=freeze('native-inputs/wrong-goal.json',g)
run('goal-mismatch',args(ROOTPROBES+'positive-given-v1.json',goal=p['path']),expected=2)
run('no-goal',['native','--given',ROOTPROBES+'positive-given-v1.json','--request',ROOTPROBES+'positive-request-v1.json','--execute','--reviewer','reviewer','--evidence','evidence','--checker-budget','3'],expected=2)
run('catalogue-denied',args(ROOTPROBES+'positive-given-v1.json')+['--catalogue'],expected=2)
out=run('interfaces',['interfaces','--given',ROOTPROBES+'positive-given-v1.json','--output-sort','DirichletInterval388']);assert len(out['result']['interfaces'])==1
out=run('plan-stdin',['native','--given',ROOTPROBES+'positive-given-v1.json','--request','-','--max-steps','3'],stdin=(R/ROOTPROBES/'positive-request-v1.json').read_text());assert out['result']['mode']=='planning-only'
for name,config in [('old','search-current.json'),('new',CFG)]:
 out=run(name+'-info',['info'],cfg=config)
 assert ('native_composition_extension'in out['result'])==(name=='new')
 if name=='new':assert out['result']['native_composition_extension']['current_entrypoint_rule_union']==430
cfg=read(CFG);cfg['native_composition_extension']['admission']['sha256']='0'*64;p=freeze('native-inputs/invalid-admission-config.json',cfg)
run('invalid-admission',['info'],cfg=p['path'],expected=2)
freeze('native-public-validation-v1.json',dict(schema='Theory389IndependentPublicNativeReview-v1',status='PASS',cases=records,automatic_promotions=0,source_owner_initializations=0,configuration=pin(CFG),admission=pin('campaign-code/theory389/root/native-composition-admission-v1.json')))
print(json.dumps(dict(status='PASS',cases=len(records))))
