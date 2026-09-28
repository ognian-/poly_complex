"""Actual maintained backend recipes, focused tests and seven Lean kernels."""
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def formal():
 rows=[]
 for name in ('Metric','Hom'):
  p=f'env-lean/EnvLean/Theory314{name}.lean'
  cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean',f'EnvLean/Theory314{name}.lean']
  r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
  assert r.returncode==0,r.stdout+r.stderr
  assert 'sorryAx' not in r.stdout+r.stderr
  rows.append({'command':cmd,'path':p,'sha256':file_sha(ROOT/p),'exit_code':r.returncode,'output':r.stdout+r.stderr})
 install('theory314-formal.json',json_data({'schema':'Theory314Formal-v1','runs':rows,'kernel_count':7,
  'scope':'four minimum/period/cocycle and three conditional centralizer kernels; not geometry or full bar/sign proof',
  'development_note':'first metric proof used wrong inequality orientation; corrected to linarith before successful compilation',
  'automatic_promotions':0}))

def build():
 base=[sys.executable,str(ROOT/'apoly/atlas_search.py'),'--config',str(ROOT/'theory314-current-config.json')]
 def ex(n,s):return str(ROOT/f'search-examples/t314-{n}-{s}.json')
 cases=[('info',['info']),('query',['query','filtered bracket integral boundary','--limit','2']),
  ('grammar',['grammar','--output-sort','NativeDegreeTwoIsogenyNonTateCycleRecipe','--limit','2']),
  ('coordinates',['coordinates','--id','coord-t314-boundary-energy','--limit','2']),
  ('chart',['chart','--request',str(ROOT/'search-examples/t314-chart.json')]),
  ('interfaces',['interfaces','--output-sort','NativeDegreeTwoIsogenyNonTateCycleRecipe','--given',ex('nontate','inputs'),'--limit','2'])]
 for name,budget,goalsuffix in [('nontate',1,'goal'),('integral-boundary',2,'cli-goal'),('nonproduct',3,'goal')]:
  cases.append(('native' if name=='nontate' else 'native-'+name,
   ['native','--request',ex(name,'request'),'--given',ex(name,'inputs'),'--execute','--goal',ex(name,goalsuffix),
    '--reviewer','Theory314 main','--evidence','independently reviewed literal multi-stage constructor','--checker-budget',str(budget)]))
 def run(item):
  name,args=item;r=subprocess.run(base+args,cwd=ROOT,text=True,capture_output=True)
  data={'command':base+args,'exit_code':r.returncode,'stderr':r.stderr}
  if r.stdout:
   try:data['response']=json.loads(r.stdout)
   except json.JSONDecodeError:data['stdout']=r.stdout
  install(f'theory314-cli-{name}-v1.json',json_data(data));print(name,r.returncode,flush=True)
  assert r.returncode==0,(name,r.stdout[:1000],r.stderr[-1000:])
 with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,cases))
 tests=[]
 for pattern in ('test_theory314*.py','test_search_manual.py'):
  cmd=[sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p',pattern,'-v']
  r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
  tests.append({'command':cmd,'exit_code':r.returncode,'output':r.stdout+r.stderr})
  assert r.returncode==0,tests[-1]
 install('theory314-tests.json',json_data({'schema':'Theory314Tests-v1','runs':tests,'automatic_promotions':0}))
 formal();print('PASS nine actual CLI recipes, focused tests and seven selective Lean kernels',flush=True)

if __name__=='__main__':
 if sys.argv[1:]==['--formal-only']:formal()
 else:build()
