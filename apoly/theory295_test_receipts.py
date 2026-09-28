"""Changed-scope tests and selective kernel compilation, not historical replay."""
import os,subprocess,sys,time
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONPATH':str(ROOT/'apoly')+':'+str(ROOT)}
    cmd=[sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_theory295*.py','-v']
    t=time.perf_counter();p=subprocess.run(cmd,cwd=ROOT,env=env,capture_output=True,text=True)
    install('theory295-mathematics-tests.json',json_data({'command':cmd,'exit_code':p.returncode,
      'stdout':p.stdout,'stderr':p.stderr,'elapsed_seconds':time.perf_counter()-t,'automatic_promotions':0}))
    assert p.returncode==0,p.stderr
    print(p.stderr,flush=True)
    cmd=['./lean-env.sh','lake','env','lean','EnvLean/Theory295Core.lean']
    p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    assert p.returncode==0,p.stderr
    assert 'sorryAx' not in p.stdout
    install('theory295-formal.json',json_data({'source':{'path':'env-lean/EnvLean/Theory295Core.lean',
      'sha256':file_sha(ROOT/'env-lean/EnvLean/Theory295Core.lean')},'theorems':[
      'secondary_reduction','quadratic_anti_part','two_pole_cancellation','transport_retraction'],
      'compile':{'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},
      'deep_geometric_claim_formalized':False,'automatic_promotions':0}))
    print('PASS four Lean kernels',flush=True)

if __name__=='__main__':build()
