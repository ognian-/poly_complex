"""Private actual-interpreter probe; no public admission or publication."""
from pathlib import Path
from hashlib import sha256
import argparse,copy,importlib.util,json,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'apoly/theory261_search.py').is_file());sys.path.insert(0,str(R/'apoly'))
p=argparse.ArgumentParser();p.add_argument('--case',required=True);a=p.parse_args()
spec=importlib.util.spec_from_file_location('private_router_launch415',R/'campaign-code/theory415/runtime/current_atlas_search_415.py');router=importlib.util.module_from_spec(spec);spec.loader.exec_module(router)
doc=json.loads((R/'campaign-code/theory415/runtime/native/candidate-admission-v1.json').read_bytes());router.validate_admission(doc,candidate=True)
C=router.component(doc);given=json.loads((R/'campaign-code/theory415/runtime/native/public-ready-given-v1.json').read_bytes());goal=json.loads((R/'campaign-code/theory415/runtime/native/public-ready-goal-v1.json').read_bytes());request=json.loads((R/'campaign-code/theory415/runtime/native/public-ready-request-v1.json').read_bytes())
given[0]['value'].update(left=2,right=11);budget=2
if a.case=='one-callback':budget=1
elif a.case=='local-three-steps':given[0]['value']['recorder_step_budget']=3
elif a.case=='wrong-receiver':given[1]['value']['receiver']='unadmitted-changed-receiver'
elif a.case!='changed-positive':raise ValueError('unknown case')
eng=C.engine(given);router.verify_engine(eng,doc);plan=eng.plan(eng.translate(request)['goal'],max_steps=2)
out=eng.execute(plan,goal=goal,reviewer='private-launcher-adapter-probe',evidence='followup/launch_probe_v1.py',checker_budget=budget);router.verify_engine(eng,doc)
expected={'changed-positive':'constructed','one-callback':'budget-stop','local-three-steps':'budget-stop','wrong-receiver':'no-certificate'}[a.case]
assert out['status']==expected,(a.case,out['status'])
if a.case=='changed-positive':assert out['result']['product']==22
print(json.dumps(dict(status=out['status'],case=a.case,checker_calls=out['checker_calls'],partial_constructions=len(out['partial_constructions']),engine_contract_digest=eng._rules_digest,interpreter=sys.version,executable=sys.executable,cwd=str(Path.cwd()),private_candidate_execution=True,public_admission=False,automatic_promotions=0),sort_keys=True))
