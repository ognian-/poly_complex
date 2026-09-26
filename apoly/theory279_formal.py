"""Capture the actual selective Lean invocation and explicit proof boundaries."""
import os
import subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    source='env-lean/EnvLean/Theory279Core.lean'
    p=subprocess.run([str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory279Core.lean'],
       cwd=ROOT,text=True,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    record={'command':['./lean-env.sh','lake','env','lean','EnvLean/Theory279Core.lean'],
      'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr,
      'source':{'path':source,'sha256':file_sha(ROOT/source)},'general_variable_theorems':3,
      'scope':'finite three-kernel incidence/complement counts and a terminal group-word substitution',
      'analytic_solid_Hodge_or_full_AC_formalized':False,'automatic_promotions':0}
    install('theory279-formal.json',json_data(record))
    assert p.returncode==0,p.stderr+p.stdout

if __name__=='__main__':build()
