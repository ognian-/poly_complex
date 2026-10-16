"""Disposable race-model probes: endpoint hashing is not mutation history."""
from common_v1 import *
import importlib.util,tempfile,subprocess,sys
sp=importlib.util.spec_from_file_location('bounded_wrapper',D/'published_candidates_v1.py');w=importlib.util.module_from_spec(sp);sp.loader.exec_module(w)
rows=[]
for mode in ['dependency-drift','caller-drift','aba-restored']:
 with tempfile.TemporaryDirectory(prefix='t425-boundary-')as tmp:
  root=Path(tmp);dep=root/'dependency.bin';dep.write_bytes(b'A');request=root/'request.json';request.write_bytes((D/'public-requests/old6-saturated.json').read_bytes());original=request.read_bytes()
  script=root/'child.py';script.write_text("from pathlib import Path\nimport json\np=Path("+repr(str(dep))+")\np.write_bytes(b'B')\n"+("p.write_bytes(b'A')\n"if mode=='aba-restored'else '')+("Path("+repr(str(request))+").write_bytes(b'changed')\np.write_bytes(b'A')\n"if mode=='caller-drift'else '')+"print(json.dumps(dict(status='PASS',automatic_promotions=0,native_composable=False)))\n")
  spec=dict(command=[sys.executable,str(script)],dependencies=[dict(path='dependency.bin',bytes=1,sha256=sha256(b'A').hexdigest())])
  w.ROOT=root;w.specs=lambda:{'c49-old-loops':spec}
  result=w.safe_execute('c49-old-loops',request)
  assert (result['status']=='CHECKED-INSTANCE')==(mode=='aba-restored')
  rows.append(dict(mode=mode,status=result['status'],meaning='Restored endpoint hashes cannot detect an intervening A-B-A mutation; no permanent history claim.'if mode=='aba-restored'else'Detected changed dependency or caller bytes at endpoint.',disposable_simulation=True,actual_math_execution=False))
put('snapshot-boundary-probes-v1.json',dict(schema='Theory425SnapshotBoundaryProbes-v1',status='PASS-SCOPE-QUALIFIED',rows=rows,implementation=pin(D/'published_candidates_v1.py'),automatic_promotions=0))
print(json.dumps(rows))
