"""Capture actual changed-scope checks, not historical replay statistics."""
import os,sys,subprocess,re
from theory257_adjudication import ROOT,install,json_data,file_sha

def run(cmd):
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,
      env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')+':'+str(ROOT)})
    result={'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    if p.returncode:raise RuntimeError(str(result))
    return result
def main():
    math=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_theory296_*.py','-v'])
    math['test_count']=int(re.search(r'Ran (\d+) tests',math['stderr']).group(1))
    math['source_pins']={p.relative_to(ROOT).as_posix():file_sha(p) for pattern in
      ('apoly/theory296_*.py','tests/test_theory296_*.py') for p in ROOT.glob(pattern)}
    install('theory296-mathematics-tests.json',json_data(math));print('PASS mathematics',math['test_count'],flush=True)
    formal=run([str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory296Core.lean'])
    assert 'sorryAx' not in formal['stdout']+formal['stderr']
    install('theory296-formal.json',json_data({'schema':'Theory296Formal-v1','compile':formal,
      'source':{'path':'env-lean/EnvLean/Theory296Core.lean','sha256':file_sha(ROOT/'env-lean/EnvLean/Theory296Core.lean')},
      'theorems':['involutive_cocycle','invariant_factor','integral_fill_lift','branch_half_residue'],
      'not_formalized':['Hodge cycle construction','Pham topology','analytic completion','regulator comparison'],
      'automatic_promotions':0}));print('PASS four Lean kernels',flush=True)
    result=run([sys.executable,str(ROOT/'apoly/theory296_probe.py')]);print(result['stdout'],flush=True)
if __name__=='__main__':main()
