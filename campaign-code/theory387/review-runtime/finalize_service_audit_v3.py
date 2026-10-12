"""Retain completed75 probes; correct parser-vs-executor nesting boundary."""
from pathlib import Path
from hashlib import sha256
import json,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
rows=[json.loads(s) for s in(D/'service-probes-v1.jsonl').read_text().splitlines()];assert len(rows)==75 and len({(r['service'],r['case'])for r in rows})==75
parser=[]
for name,s in [('duplicate','{"schema":"x","schema":"y"}'),('nan','{"x":NaN}'),('infinity','{"x":Infinity}'),('recursion','['*3000+']'*3000)]:
 stage='strict input parse'
 try:
  data=qualified.strict_input(s.encode());stage='canonical input serialization';core.canonical(data);ok=False
 except(ValueError,RecursionError):ok=True
 parser.append(dict(case=name,rejected=ok,boundary=stage))
assert all(x['rejected']for x in parser if x['case']!='recursion')
out=dict(schema='Theory387ProposedServiceRuntimeAudit-v3',status='PASS'if all(r['expected_outcome_met']for r in rows)else'FAIL',services=25,cases=len(rows),rows=rows,parser_guards=parser,actual_executor=pin(R/'apoly/checked_source_service.py'),qualified_parser=pin(R/'apoly/checked_source_service_qualified.py'),registry=pin(D/'proposed-checked-service-registry-v1.json'),public_registry_load=False,forged_admission=False,global_mutations=0,automatic_promotions=0,evaluator_correction='V1 expected the JSON decoder to reject depth3000; this runtime decoder and canonical encoder both accept it. RecursionError handling is not an explicit nesting bound. No explicit nesting-bound claim is admitted. All75 completed service probes retained without replay.',qualification='Internal core execution of proposed rows is engineering evidence. Root must separately admit the contracts, and public commands require later qualified config validation.')
(D/'service-audit-v3.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=out['status'],cases=len(rows),parser=parser)))
