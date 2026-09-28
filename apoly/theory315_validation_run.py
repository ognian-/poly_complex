"""Actual current backend recipes, focused tests and selective Lean kernels."""
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def tests_and_formal():
 tests=[]
 for pattern in ('test_theory315*.py','test_search_manual.py'):
  cmd=[sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p',pattern,'-v']
  r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
  tests.append({'command':cmd,'exit_code':r.returncode,'output':r.stdout+r.stderr})
  assert r.returncode==0,tests[-1]
 install('theory315-tests.json',json_data({'schema':'Theory315Tests-v1','runs':tests,'automatic_promotions':0}))
 rows=[]
 for name in ('Geometry','Multiplication'):
  p=f'env-lean/EnvLean/Theory315{name}.lean';cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean',f'EnvLean/Theory315{name}.lean']
  r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
  assert r.returncode==0,r.stdout+r.stderr
  assert 'sorryAx' not in r.stdout+r.stderr
  rows.append({'command':cmd,'path':p,'sha256':file_sha(ROOT/p),'exit_code':r.returncode,'output':r.stdout+r.stderr})
 install('theory315-formal.json',json_data({'schema':'Theory315Formal-v1','runs':rows,'kernel_count':5,
  'scope':'two cup/corrected-differential and three multiplicativity/associator/spectral-gap algebraic kernels; not full geometry/analysis',
  'automatic_promotions':0}))
 print('PASS focused Python tests and five Lean kernels',flush=True)

def cli(only=None):
 base=[sys.executable,str(ROOT/'apoly/atlas_search.py'),'--config',str(ROOT/'theory315-current-config.json')]
 def ex(n,s):return str(ROOT/f'search-examples/t315-{n}-{s}.json')
 cases=[('info',['info']),('query',['query','octonionic multiplication trace fold','--limit','2']),
  ('grammar',['grammar','--output-sort','NativeOctonionicTraceModule','--limit','2']),
  ('coordinates',['coordinates','--id','coord-t315-law-spectrum','--limit','2']),
  ('chart',['chart','--request',str(ROOT/'search-examples/t315-chart.json')]),
  ('interfaces',['interfaces','--output-sort','NativeOctonionicMultiplicationResidual','--given',ex('rdic','inputs'),'--limit','2'])]
 for name,budget,goal in [('supplied-isogeny-cycle',1,'goal'),('coherent-relative-thom',1,'goal'),
                         ('metric',2,'cli-goal'),('rdic',2,'cli-goal')]:
  cases.append(('native-'+name,['native','--request',ex(name,'request'),'--given',ex(name,'inputs'),
   '--execute','--goal',ex(name,goal),'--reviewer','Theory315 main',
   '--evidence','reviewed actual literal constructors and verified precursor','--checker-budget',str(budget)]))
 if only is not None:cases=[r for r in cases if r[0]==only]
 def run(item):
  name,args=item;r=subprocess.run(base+args,cwd=ROOT,text=True,capture_output=True)
  data={'command':base+args,'exit_code':r.returncode,'stderr':r.stderr}
  if r.stdout:
   try:data['response']=json.loads(r.stdout)
   except json.JSONDecodeError:data['stdout']=r.stdout
  install(f'theory315-cli-{name}-v1.json',json_data(data));print(name,r.returncode,flush=True)
  assert r.returncode==0,(name,r.stdout[:1500],r.stderr[-1500:])
 with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,cases))
 print('PASS',len(cases),'actual current CLI recipes',flush=True)

if __name__=='__main__':
 if sys.argv[1:]==['--tests-formal']:tests_and_formal()
 elif sys.argv[1:]==['--cli']:cli()
 elif sys.argv[1:]==['--only-rdic']:cli('native-rdic')
 else:tests_and_formal();cli()
