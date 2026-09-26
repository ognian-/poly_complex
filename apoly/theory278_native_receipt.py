"""Actual new native facade run, separate from the parent-backed search experiment."""
import json
import subprocess
import sys
from theory257_adjudication import ROOT,install,json_data,file_sha

if __name__=='__main__':
    paths=['theory278-native-preflight-config.json','search-examples/t278-fold-request.json',
      'search-examples/t278-fold-inputs.json','search-examples/t278-fold-goal.json',
      'apoly/theory278_native.py','apoly/theory278_spectral.py','apoly/theory278_live_search_current.py']
    command=[sys.executable,str(ROOT/'apoly/atlas_search.py'),'--config',str(ROOT/paths[0]),
      'native','--request',str(ROOT/paths[1]),'--given',str(ROOT/paths[2]),
      '--execute','--goal',str(ROOT/paths[3]),'--reviewer','Theory278 main supplied-input test',
      '--evidence','actual bounded integer torus-fold matrices; no runtime analytic theorem','--checker-budget','1']
    result=subprocess.run(command,cwd=ROOT,text=True,capture_output=True)
    if result.returncode:print(result.stdout+result.stderr);raise SystemExit(result.returncode)
    data=json.loads(result.stdout);assert data['result']['result']['status']=='constructed'
    install('theory278-native.json',json_data({'schema':'Theory278NativePreflight-v1',
      'command':command,'returncode':result.returncode,'output':data,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'native_rules':81,'native_interfaces':87,'catalogue_objects':54,
      'scope':'explicit supplied finite operator, no retrieval binding or analytic proof','automatic_promotions':0}))
    print('PASS actual live torus-fold construction')
