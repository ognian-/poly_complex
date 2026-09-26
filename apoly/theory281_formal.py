"""Compile only the new reusable finite kernels and preserve the actual output."""
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
if __name__=='__main__':
    p=subprocess.run(['./lean-env.sh','lake','env','lean','EnvLean/Theory281Core.lean'],cwd=ROOT,text=True,capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    assert 'sorryAx' not in p.stdout+p.stderr
    install('theory281-formal.json',json_data({'schema':'Theory281Formal-v1','returncode':p.returncode,
      'stdout':p.stdout,'stderr':p.stderr,'general_variable_theorems':4,
      'source':{'path':'env-lean/EnvLean/Theory281Core.lean','sha256':file_sha(ROOT/'env-lean/EnvLean/Theory281Core.lean')},
      'authority':'Lean-kernel checked finite algebra/resource kernels, not deep native/analytic/Hodge proofs',
      'automatic_promotions':0}))
