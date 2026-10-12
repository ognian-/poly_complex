"""Consolidate successful repaired validation; failed deployment remains separate."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;R=next(p for p in D.parents if(p/'apoly/checked_source_service_qualified.py').is_file())

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
new=json.loads((D/'v2/review-v1.json').read_bytes());old=json.loads((D/'failed-public-deployment-v1.json').read_bytes());assert new['status']=='PASS'and old['status']=='FAIL-PRESERVED'
new.update(schema='Theory387PublishedManualValidation-v2',corrected_validation=pin(D/'v2/review-v1.json'),previous_failed_deployment=pin(D/'failed-public-deployment-v1.json'),previous_deployment_public_attempts=old['total_actual_public_invocations'],previous_deployment_successful_read_only_calls=old['literal_successes'],previous_deployment_child_checker_executions=0,overall_observed_public_calls=new['actual_public_invocations']+old['total_actual_public_invocations'],current_validation_only_in_success_counts=True,repair_scope='Root admission schema and versioned configuration/manual routing only. Prior eight successful queries and six rejected service/discovery attempts remain evidence of the failed deployment; no dispatcher or mathematical implementation changed.',automatic_promotions=0)
p=D/'review-v1.json';assert not p.exists();p.write_text(json.dumps(new,sort_keys=True,indent=2)+'\n')
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps(dict(schema='Theory387PostpublicationManualValidationSeal-v1',status='SEALED',files=files,automatic_promotions=0),indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',literal_commands=new['literal_fenced_commands'],new_checked_calls=len(new['checked_invocations']),current_validation_public_calls=new['actual_public_invocations'],separately_preserved_failed_deployment_attempts=old['total_actual_public_invocations'],overall_observed_public_calls=new['overall_observed_public_calls'])))
