"""Capture selective Lean evidence; not a deep-geometry formalization."""
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

if __name__=='__main__':
    command=['./lean-env.sh','lake','env','lean','EnvLean/Theory276Core.lean']
    p=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    assert p.returncode==0,(p.stdout,p.stderr)
    source='env-lean/EnvLean/Theory276Core.lean'
    assert 'sorry' not in (ROOT/source).read_text()
    install('theory276-formal.json',json_data({
        'schema':'Theory276Formal-v1','command':command,'returncode':p.returncode,
        'stdout':p.stdout,'stderr':p.stderr,'general_variable_theorems':4,
        'source':{'path':source,'sha256':file_sha(ROOT/source)},
        'environment':[{'path':v,'sha256':file_sha(ROOT/v)} for v in
                       ['lean-env.sh','env-lean/lean-toolchain','env-lean/lake-manifest.json']],
        'deep_geometry_formalized':False,'automatic_promotions':0}))
