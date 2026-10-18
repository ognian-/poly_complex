from pathlib import Path
from hashlib import sha256
import json,importlib.util,time
D=Path(__file__).resolve().parent;R=D.parents[2];p=D/'reviewed_frontier_qualified_433.py';s=importlib.util.spec_from_file_location('v433',p);M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
c=json.loads((R/'theory427-search-current-v2.json').read_text());c['reviewed_frontier']['entrypoint']='apoly/reviewed_frontier_qualified_433.py';owner=M.QualifiedReviewedFrontier(c)
prior=json.loads((R/'campaign-code/theory427/review-publication/public-execution-review-v2.json').read_text());rows=[]
for r in prior['checks']:
 if 'query'in r['command'] and 'reviewed_frontier'in str(r['command']):
  path=R/r['stdout']['path'];raw=path.read_bytes();assert len(raw)==r['stdout']['bytes']and sha256(raw).hexdigest()==r['stdout']['sha256'];old=json.loads(raw)['matches'][0]['record'];w=time.perf_counter();out=owner.get(old['id']);owner.verify();elapsed=time.perf_counter()-w;assert out['record']==old,old['id'];rows.append(dict(id=old['id'],frozen_query_response=r['stdout'],new_get_elapsed_seconds=elapsed,old_cold_cli_seconds=r['seconds'],complete_record_equal=True))
owner.close();assert len(rows)==4
(D/'frozen427-compatibility-v1.json').write_text(json.dumps(dict(schema='Theory433Frozen427ExactIDCompatibility-v1',status='PASS',rows=rows,comparison='Four actual frozen427v2 response records checked by pins and compared byte-canonical semantic view; new433 owner uses same427data with only declaredentrypoint changed. No historical source check replayed.',full_dependency_verification=True,automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows))
