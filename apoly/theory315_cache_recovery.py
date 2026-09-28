"""Rerun only two failed source-index recipes in a fresh disk-backed cache.

The v1 failure receipts are preserved. No shared cache or atlas is deleted.
"""
import json,os,subprocess,sys
from pathlib import Path
from theory257_adjudication import ROOT,install,json_data,file_sha

def build(directory):
 directory=Path(directory).resolve()
 if directory.parent!=Path('/home/ogi-agent/.cache') or not directory.name.startswith('poly-complex-t315.'):
  raise ValueError('explicit campaign-owned mktemp directory required')
 if not directory.is_dir():raise ValueError('pre-created temporary directory required')
 env={**os.environ,'TMPDIR':str(directory)}
 rows=[]
 for name,args in [('query',['query','octonionic multiplication trace fold','--limit','2']),
                   ('coordinates',['coordinates','--id','coord-t315-law-spectrum','--limit','2'])]:
  old=f'theory315-cli-{name}-v1.json';failure=json.loads((ROOT/old).read_text())
  assert failure['exit_code']==1 and 'database or disk is full' in failure['stderr']
  cmd=[sys.executable,str(ROOT/'apoly/atlas_search.py'),'--config',str(ROOT/'theory315-current-config.json')]+args
  r=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)
  data={'command':cmd,'environment_override':{'TMPDIR':str(directory)},'exit_code':r.returncode,'stderr':r.stderr,
   'supersedes_environment_failure':{'path':old,'sha256':file_sha(ROOT/old)},
   'no_mathematics_or_backend_change':True}
  if r.stdout:
   try:data['response']=json.loads(r.stdout)
   except json.JSONDecodeError:data['stdout']=r.stdout
  p=f'theory315-cli-{name}-v2.json';install(p,json_data(data))
  assert r.returncode==0,(name,r.stdout[:1500],r.stderr[-1500:])
  rows.append({'path':p,'sha256':file_sha(ROOT/p)})
  print('PASS disk-backed',name,flush=True)
 install('theory315-cache-recovery.json',json_data({'schema':'Theory315CacheRecovery-v1','runs':rows,
  'directory':str(directory),'initial_failure':'/tmp tmpfs31GiB full; root filesystem536GiB available at diagnosis',
  'action':'fresh mktemp directory plus subprocess TMPDIR override; no files deleted',
  'authority':'disposable derived indexes, no canonical source/atlas mutation','automatic_promotions':0}))
if __name__=='__main__':build(sys.argv[1])
