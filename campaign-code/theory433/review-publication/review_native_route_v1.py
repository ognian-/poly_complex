"""Execute the documented fresh view and unchanged two-checker native route."""
from pathlib import Path
from hashlib import sha256
import json,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,v):
 b=(json.dumps(v,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b,str(p)
 if not p.exists():p.write_bytes(b)
 return pin(p)
def main():
 config='theory433-search-current-v1.json';manual='theory433-search-manual-v1.md';view='../poly_complex-theory433-search-view'
 assert (ROOT/'search-current.json').read_bytes()==(ROOT/config).read_bytes()
 assert (ROOT/'search-manual.md').read_bytes()==(ROOT/manual).read_bytes()
 assert not (ROOT/view).exists()
 cases=[('native-view-preparation',[sys.executable,'-B','campaign-code/theory424/review-publication-final/prepare_native_view_v1.py','--directory',view,'--config',config]),
  ('native-two-checker-route',[sys.executable,'apoly/policy_bound_search_417.py','run','--directory',view,'--','native','--given','campaign-code/theory417/runtime/native/public-ready-given-v2.json','--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory433-public-operator','--evidence',config,'--max-steps','2','--checker-budget','2'])]
 results=[]
 for label,argv in cases:
  began=time.monotonic();p=subprocess.run(argv,cwd=ROOT,capture_output=True,timeout=400)
  raw=p.stdout if p.stdout.strip()else p.stderr
  try:out=json.loads(raw)
  except Exception:out=dict(raw_output=raw.decode(),stderr=p.stderr.decode())
  receipt=put(D/(label+'-v1.json'),out)
  assert p.returncode==0,(label,p.returncode,out)
  results.append(dict(case=label,command=argv,returncode=p.returncode,output=receipt,wall_seconds=round(time.monotonic()-began,2)))
 assert (ROOT/'search-current.json').read_bytes()==(ROOT/config).read_bytes()and (ROOT/'search-manual.md').read_bytes()==(ROOT/manual).read_bytes()
 put(D/'native-route-v1.json',dict(schema='Theory433ActualNativeRouteReview-v1',status='PASS',current_configuration=pin(config),current_manual=pin(manual),alias_configuration=pin('search-current.json'),alias_manual=pin('search-manual.md'),cases=results,view=view,automatic_promotions=0,mathematical_replay=False,unchanged_native_receiver_new_configuration_integration=True))
 print(json.dumps(dict(status='PASS',cases=len(results))))
if __name__=='__main__':main()
