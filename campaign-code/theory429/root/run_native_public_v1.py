"""Run the unchanged native constructor under the current429 policy view."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent/'public-validation'
CONFIG='theory429-search-current-v2.json';MANUAL='theory429-search-manual-v2.md'
def pin(p):
 p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 assert (R/'search-current.json').read_bytes()==(R/CONFIG).read_bytes()
 D.mkdir(exist_ok=True);assert not (D/'native-review-v1.json').exists()
 commands=[['python3','-B','campaign-code/theory424/review-publication-final/prepare_native_view_v1.py','--directory','../poly_complex-theory429-search-view','--config',CONFIG],['python3','apoly/policy_bound_search_417.py','run','--directory','../poly_complex-theory429-search-view','--','native','--given','campaign-code/theory417/runtime/native/public-ready-given-v2.json','--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory429-public-operator','--evidence',CONFIG,'--max-steps','2','--checker-budget','2']]
 rows=[]
 for i,cmd in enumerate(commands):
  start=time.monotonic();r=subprocess.run(cmd,cwd=R,capture_output=True,timeout=180)
  out=D/f'native-{i}.stdout';err=D/f'native-{i}.stderr';assert not out.exists() and not err.exists();out.write_bytes(r.stdout);err.write_bytes(r.stderr)
  rows.append(dict(command=cmd,exit_code=r.returncode,elapsed_seconds=time.monotonic()-start,stdout=pin(out),stderr=pin(err)))
  assert r.returncode==0,r.stderr.decode(errors='replace')
 v=json.loads((D/'native-1.stdout').read_bytes())
 assert v['current_native_admission_checked_before_and_after'] is True and v['historical_verifiers_unmodified'] is True
 assert v['result']['result']['result']['status']=='constructed' and v['result']['result']['result']['checker_calls']==2 and v['automatic_promotions']==0
 review=dict(schema='Theory429ActualNativePublicValidation-v1',status='PASS',current_configuration=pin(CONFIG),current_manual=pin(MANUAL),implementation=pin(__file__),rows=rows,automatic_promotions=0,scope='Actual unchanged native417 route in the current policy view; zero new native constructors.')
 (D/'native-review-v1.json').write_text(json.dumps(review,indent=2)+'\n');print(json.dumps(dict(status='PASS',review=pin(D/'native-review-v1.json'))))
if __name__=='__main__':main()
