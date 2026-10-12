"""Execute a frozen candidate through actual core transport under host Python.
This does not manufacture the root admission required by the public CLI.
"""
from pathlib import Path
import json,sys,argparse
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
p=argparse.ArgumentParser();p.add_argument('service');p.add_argument('--input',required=True);a=p.parse_args()
reg=json.loads((R/'campaign-code/theory391/review-runtime/proposed-service-registry-v3.json').read_text());rows=[r for r in reg['services'][177:]if r['id']==a.service]
if len(rows)!=1:raise ValueError('exact new candidate identity')
r=rows[0]
for q in [r['implementation'],*r['dependencies'],*r['evidence']]:core.read_pin(q)
result,code=core.execute(r,qualified.strict_input(Path(a.input).read_bytes()));result=qualified.qualify_result(result,None)
print(json.dumps(result,sort_keys=True));raise SystemExit(code)
