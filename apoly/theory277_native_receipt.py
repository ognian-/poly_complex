"""Exercise the new supplied-input constructor through the actual live facade."""
import json
import subprocess
import sys
from theory257_adjudication import ROOT, install, json_data, file_sha
if __name__=='__main__':
    paths=['theory277-native-preflight-config.json','search-examples/t277-root-request.json',
      'search-examples/t277-root-inputs.json','search-examples/t277-root-goal.json',
      'apoly/theory277_native.py','apoly/theory277_spectral.py','apoly/theory277_live_search_current.py']
    command=[sys.executable,str(ROOT/'apoly/atlas_search.py'),'--config',str(ROOT/paths[0]),
      'native','--request',str(ROOT/paths[1]),'--given',str(ROOT/paths[2]),
      '--execute','--goal',str(ROOT/paths[3]),'--reviewer','Theory277 main exact-input test',
      '--evidence','actual bounded integer matrix and Laurent input; no analytic proof promotion','--checker-budget','1']
    r=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    if r.returncode:print(r.stdout+r.stderr);raise SystemExit(r.returncode)
    d=json.loads(r.stdout);assert d['result']['result']['status']=='constructed'
    install('theory277-native.json',json_data({'schema':'Theory277NativePreflight-v1',
      'command':command,'returncode':r.returncode,'output':d,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'native_rules':80,'native_interfaces':86,'catalogue_objects':54,
      'execution_scope':'one explicitly supplied finite receiver; no retrieval binding',
      'automatic_promotions':0}))
    print('PASS actual live weighted-root construction')
