"""Run the documented exact minimal view after root activates426 aliases."""
from pathlib import Path
import json,subprocess,sys,hashlib,shutil
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=D/'public-configuration-v1';V=R.parent/'poly_complex-theory426-runtime-public-view'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
assert (R/'search-current.json').read_bytes()==(R/'theory426-search-current-v1.json').read_bytes(),'Root activation required; no bypass'
assert not V.exists() and V.parent==R.parent and V.name=='poly_complex-theory426-runtime-public-view'
prepare=[sys.executable,'-B','campaign-code/theory424/review-publication-final/prepare_native_view_v1.py','--directory',str(V),'--config','theory426-search-current-v1.json']
run=[sys.executable,'-B','apoly/policy_bound_search_417.py','run','--directory',str(V),'--','native','--given','campaign-code/theory417/runtime/native/public-ready-given-v2.json','--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory426-public-operator','--evidence','theory426-search-current-v1.json','--max-steps','2','--checker-budget','2']
checks=[];made=False
try:
 for name,cmd in [('native-view-prepare',prepare),('native-view-run',run)]:
  p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=240);out=P/(name+'.json');err=P/(name+'.stderr');out.write_text(p.stdout);err.write_text(p.stderr)
  if name=='native-view-prepare'and p.returncode==0:made=True
  assert p.returncode==0,(name,p.stderr)
  v=json.loads(p.stdout);assert v['automatic_promotions']==0
  if name=='native-view-run':
   assert v['returncode']==0 and v['current_native_admission_checked_before_and_after']is True and v['new_component_uses_historical_policy_view']is False
   assert v['result']['result']['mode']=='explicit-native-execution'and v['result']['result']['checker_budget']==2
  checks.append(dict(name=name,command=cmd,returncode=p.returncode,stdout=pin(out),stderr=pin(err)))
finally:
 if made:
  meta=json.loads((V/'.policy-search-view.json').read_text());assert meta['directory']==str(V)and meta['repository']==str(R)
  shutil.rmtree(V)
out=dict(schema='Theory426ActualPublicNativeChecks-v1',status='PASS',configuration=pin(R/'theory426-search-current-v1.json'),checks=checks,exact_owned_disposable_view_removed=not V.exists(),view=str(V),aliases_mutated=False,native_entrypoint_unchanged=True,automatic_promotions=0)
(D/'public-native-configuration-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',commands=len(checks),owned_view_removed=not V.exists())))
