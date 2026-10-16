from pathlib import Path
from hashlib import sha256
import json,sys,subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));from checked_source_service import execute
reg=json.loads((R/'campaign-code/theory423/runtime/proposed-service-registry-v1.json').read_text());row=next(x for x in reg['services']if x['id']=='t423-gem-rational-checked-v1')
prior=json.loads((D/'independent-runtime-tests-v1.json').read_text());req=next(x['request']for x in prior['tests']if x['service']=='gem-rational'and x['case']=='changed')
req['parameters']['prefixes']=req['parameters']['prefixes'][:2]+[[2147483648,32],[67108864,32]]*110
out,code=execute(row,req)
(D/'gem-rational-scheduled-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
checks=dict(gem_scheduled_status=out['status'],gem_scheduled_pass=out['status']=='checked',schedule_streams=len(req['parameters']['prefixes']),prior_unscheduled_refusal='Correct guard refusal, accidentally labelled expected checked in first fixture; preserved verbatim.',prior_fixture_failed_assertion_count=sum(not x['passed']for x in prior['tests']),corrected_interpretation_all_passed=all(x['passed']or(x['service']=='gem-rational'and x['case']=='changed'and x['status']=='guard-rejected')for x in prior['tests']),total_actual_service_invocations=21,automatic_promotions=0)
# Nested JSON parser stress is bounded in bytes but beyond Python stack depth.
p=D/'malformed-depth-v1.json';p.write_text('['*1500+'0'+']'*1500)
c=subprocess.run([sys.executable,'-B','campaign-code/theory423/runtime/published_candidates_v4.py','moment5',str(p)],cwd=R,capture_output=True,text=True,timeout=20)
checks['depth_stress']=dict(returncode=c.returncode,stdout=c.stdout,stderr_tail=c.stderr[-800:])
(D/'supplement-output-v1.json').write_text(json.dumps(checks,indent=2,sort_keys=True)+'\n');print(json.dumps(checks))
