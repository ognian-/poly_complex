"""Execute focused tests, selective Lean and the real documented current CLI."""
import json,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from theory257_adjudication import ROOT,install,json_data,file_sha

def tests_and_formal():
 runs=[]
 for pattern in ('test_theory316*.py','test_search_manual.py'):
  cmd=[sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p',pattern,'-v']
  r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
  runs.append({'command':cmd,'exit_code':r.returncode,'output':r.stdout+r.stderr})
  assert r.returncode==0,runs[-1]
 install('theory316-tests.json',json_data({'schema':'Theory316Tests-v1','runs':runs,'automatic_promotions':0}))
 formal=[]
 for name in ('Geometry','Kernels'):
  p=f'env-lean/EnvLean/Theory316{name}.lean'
  cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean',f'EnvLean/Theory316{name}.lean']
  r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
  assert r.returncode==0 and 'sorryAx' not in r.stdout+r.stderr,r.stdout+r.stderr
  formal.append({'command':cmd,'path':p,'sha256':file_sha(ROOT/p),'exit_code':r.returncode,'output':r.stdout+r.stderr})
 install('theory316-formal.json',json_data({'schema':'Theory316Formal-v1','runs':formal,'kernel_count':5,
  'scope':'two cochain/cap identities and three algebraic totalization/Schur/local-bound kernels; not full geometric or analytic proofs',
  'automatic_promotions':0}))
 print('PASS focused tests and five Lean kernels',flush=True)

def cli():
 base=[sys.executable,str(ROOT/'apoly/atlas_search.py'),'--config',str(ROOT/'theory316-current-config.json')]
 def ex(n,s):return str(ROOT/f'search-examples/t316-{n}-{s}.json')
 cases=[('info',['info']),('query',['query','integral congruence weighted law spectrum','--limit','2']),
  ('grammar',['grammar','--output-sort','NativeDiffuseLawMellin','--limit','2']),
  ('coordinates',['coordinates','--id','coord-t316-diffuse-law-ranks','--limit','2']),
  ('chart',['chart','--request',str(ROOT/'search-examples/t316-chart.json')]),
  ('interfaces',['interfaces','--output-sort','NativeDiffuseLawMellin','--given',ex('diffuse-law-to-Mellin','inputs'),'--limit','2'])]
 for name,budget in [('common-field-cycle-descent',1),('three-face-coherence',1),
                     ('integral-Schur-minimum',1),('diffuse-law-to-Mellin',2)]:
  cases.append(('native-'+name,['native','--request',ex(name,'request'),'--given',ex(name,'inputs'),
   '--execute','--goal',ex(name,'goal'),'--reviewer','Theory316 main',
   '--evidence','reviewed actual receiver construction with explicit scope','--checker-budget',str(budget)]))
 def run(item):
  name,args=item;r=subprocess.run(base+args,cwd=ROOT,text=True,capture_output=True)
  data={'command':base+args,'exit_code':r.returncode,'stderr':r.stderr}
  try:data['response']=json.loads(r.stdout)
  except json.JSONDecodeError:data['stdout']=r.stdout
  install(f'theory316-cli-{name}-v1.json',json_data(data))
  print(name,r.returncode,flush=True)
  assert r.returncode==0,(name,r.stdout[:1500],r.stderr[-1500:])
 with ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,cases))
 print('PASS ten actual current CLI recipes',flush=True)

if __name__=='__main__':
 if sys.argv[1:]==['--tests-formal']:tests_and_formal()
 elif sys.argv[1:]==['--cli']:cli()
 else:tests_and_formal();cli()
