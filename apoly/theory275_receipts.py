"""Freeze new exact checks and selective formalization after mathematical review."""
import re
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory275_math import run

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    source='env-lean/EnvLean/Theory275Core.lean'
    assert not re.search(r'\bsorry\b',(ROOT/source).read_text())
    command=['./lean-env.sh','lake','env','lean','EnvLean/Theory275Core.lean']
    p=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    assert p.returncode==0,p.stdout+p.stderr
    assert 'sorryAx' not in p.stdout and 'error:' not in p.stdout
    names=['left_right','right_left_defect','quotient_shift_inverse','correspondence_response']
    assert all('Theory275.'+n in p.stdout for n in names)
    install('theory275-formal.json',json_data({'schema':'Theory275Formal-v1',
      'source':pin(source),'explanation':pin('theory275-formal.md'),'command':command,
      'returncode':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'theorems':names,
      'general_variable_theorems':4,'contains_sorry':False,'whole_project_build':False,
      'environment':[pin(x) for x in ['SETUP.md','lean-env.sh','env-lean/lean-toolchain',
        'env-lean/lakefile.toml','env-lean/lake-manifest.json']],
      'development':'One failed rewrite was corrected, then a harmless unused simp argument removed.',
      'deep_native_analytic_or_geometric_theorems_formalized':False,'automatic_promotions':0}))
    result=run()
    result['pins']=[pin(p) for p in ['apoly/theory275_math.py','theory275-hodge.md','theory275-spectral.md']]
    install('theory275-math-checks.json',json_data(result))
    print('Formal kernels and exact companion receipts frozen')

if __name__=='__main__':build()
