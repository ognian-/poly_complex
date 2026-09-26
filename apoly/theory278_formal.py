"""Capture only the actual selective kernel-checking scope."""
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha
if __name__=='__main__':
    command=['./lean-env.sh','lake','env','lean','EnvLean/Theory278Core.lean']
    r=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    if r.returncode:print(r.stdout+r.stderr);raise SystemExit(r.returncode)
    paths=['env-lean/EnvLean/Theory278Core.lean','lean-env.sh','env-lean/lean-toolchain','env-lean/lake-manifest.json']
    install('theory278-formal.json',json_data({'schema':'Theory278Formal-v1','command':command,
      'returncode':r.returncode,'stdout':r.stdout,'stderr':r.stderr,
      'source':{'path':paths[0],'sha256':file_sha(ROOT/paths[0])},
      'environment':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths[1:]],
      'general_variable_theorems':3,'deep_geometry_formalized':False,'automatic_promotions':0}))
