"""Execute the documented native route in one explicitly authorized disposable sibling."""
from pathlib import Path
from hashlib import sha256
import json,shutil,subprocess,time
ROOT=Path(__file__).resolve().parents[3];OWN=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(v,m):
 if not v:raise AssertionError(m)
def main():
 cfg='theory432-search-current-v2.json';manual='theory432-search-manual-v2.md';before=[pin(cfg),pin(manual)]
 need((ROOT/'search-current.json').read_bytes()==(ROOT/cfg).read_bytes(),'current config alias')
 need((ROOT/'search-manual.md').read_bytes()==(ROOT/manual).read_bytes(),'current manual alias')
 view=ROOT.parent/'poly_complex-theory432-search-view';need(not view.exists(),'fresh owned sibling required')
 commands=[['python3','-B','campaign-code/theory424/review-publication-final/prepare_native_view_v1.py','--directory',str(view),'--config',cfg],['python3','apoly/policy_bound_search_417.py','run','--directory',str(view),'--','native','--given','campaign-code/theory417/runtime/native/public-ready-given-v2.json','--request','campaign-code/theory417/runtime/native/public-ready-request-v2.json','--goal','campaign-code/theory417/runtime/native/public-ready-goal-v2.json','--execute','--reviewer','Theory432-public-operator','--evidence',cfg,'--max-steps','2','--checker-budget','2']]
 commands.append(['python3','-B','campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py','validate'])
 ledger_before=pin('discovery-frontier/commitments-current-v1.json')
 results=[]
 try:
  for i,argv in enumerate(commands):
   start=time.monotonic();r=subprocess.run(argv,cwd=ROOT,capture_output=True,text=True,timeout=300)
   results.append(dict(argv=argv,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr,elapsed_seconds=time.monotonic()-start))
   need(r.returncode==0,'native recipe stage '+str(i)+' failed')
   if i==1:
    out=json.loads(r.stdout);need(out['execution_route']=='Recorder415-Continuation416-PrincipalProduct417-live-current-policy'and out['current_native_admission_checked_before_and_after']is True,'Exact retained live native route')
    need(out['result']['result']['result']['status']=='constructed','Native construction returned')
  need([pin(cfg),pin(manual)]==before,'config/manual changed')
 finally:
  if view.exists():
   need(view.parent==ROOT.parent and view.name=='poly_complex-theory432-search-view'and not view.is_symlink(),'owned view cleanup boundary');shutil.rmtree(view)
 out=dict(schema='Theory432IndependentNativeAliasReview-v1',status='PASS',current_configuration=before[0],current_manual=before[1],exact_aliases=True,commands=results,segmented_ledger_validation=True,ledger_pointer_at_validation=ledger_before,owned_disposable_view=str(view),owned_view_removed=not view.exists(),source_historical_full_view_claimed=False,authority_mutated=False,automatic_promotions=0)
 p=OWN/'native-installed-review-v1.json';p.write_text(json.dumps(out,sort_keys=True,ensure_ascii=False,indent=2)+'\n');print(json.dumps(pin(p)))
if __name__=='__main__':main()
