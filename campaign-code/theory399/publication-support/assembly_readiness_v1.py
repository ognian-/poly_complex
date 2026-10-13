"""Read-only current-root input inspection and exact installed serializer preview.

Does not decide mathematics, allocate effort, manufacture missing receipts,
admit services, or call a mutation stage. Outputs go to stdout only.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,subprocess,sys
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory399/'
SERIALIZER=D+'publication-engineering/assemble_authorized_inputs_v1.py'
ROLES={
 'selection':D+'root/selected-records-input-v1.json',
 'decisions':D+'root/publication-decisions-v1.json',
 'continuity':D+'continuity-review/advisory-packet-v1.json',
 'mathematics':D+'root/mathematical-adjudication-v1.md',
 'continuity_authority':D+'root/continuity-authority-v1.md',
 'candidate_contracts':D+'root/candidate-service-contracts-v1.json',
 'runtime_review':D+'review-runtime/review-v1.json',
 'trajectory':D+'review-runtime/trajectory/evaluation-v1.json'}
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=['missing','preview']);p.add_argument('--selection',default=ROLES['selection']);p.add_argument('--decisions',default=ROLES['decisions']);p.add_argument('--continuity-inputs',default=ROLES['continuity']);a=p.parse_args()
 roles=dict(ROLES,selection=a.selection,decisions=a.decisions,continuity=a.continuity_inputs)
 if a.stage=='missing':
  cap=json.loads((R/(D+'prep/predecessor-capture-v1.json')).read_bytes())
  print(json.dumps(dict(schema='Theory399PublicationReadiness-v1',status='GUIDANCE-NOT-VALIDATION',missing={k:v for k,v in roles.items()if not(R/v).is_file()},present={k:pin(v)for k,v in roles.items()if(R/v).is_file()},actual_capture=pin(D+'prep/predecessor-capture-v1.json'),inherited_counts=cap['counts'],inherited_checked_services=cap['previous_checked_service_count'],first_work=cap['first_work_number'],installed_serializer=pin(SERIALIZER),automatic_promotions=0,mathematics_inferred=False,repository_writes=0),indent=2,sort_keys=True));return
  
 cmd=[sys.executable,'-B',SERIALIZER,'all','--selection',a.selection,'--decisions',a.decisions,'--continuity-inputs',a.continuity_inputs]
 result=subprocess.run(cmd,cwd=R);raise SystemExit(result.returncode)
if __name__=='__main__':main()
