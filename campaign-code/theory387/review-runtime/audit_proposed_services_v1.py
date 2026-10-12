"""Exercise proposed rows through the real core executor without forged admission."""
from pathlib import Path
from hashlib import sha256
import json,sys,concurrent.futures
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
registry=json.loads((D/'proposed-checked-service-registry-v1.json').read_bytes());new=registry['services'][109:]

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())

def probe(arg):
 row,role=arg;ref=row[role+'_example'];raw=core.read_pin(ref);outpath=D/'service-probes'/f'{row["id"]}-{role}.json'
 try:
  result,code=core.execute(row,qualified.strict_input(raw));outpath.write_text(json.dumps(result,sort_keys=True)+'\n')
  status=result['status'];nested=result.get('output',{}).get('status')
  ok=(code==0 and status in ('checked','checked-partial'))if role!='hostile'else(code==2 and status=='guard-rejected')
  return dict(service=row['id'],case=role,input=ref,output=pin(outpath),returncode=code,status=status,nested_status=nested,expected_outcome_met=ok)
 except (ValueError,TypeError,KeyError)as e:
  result=dict(status='outer-rejected',reason=str(e),automatic_promotions=0);outpath.write_text(json.dumps(result)+'\n')
  return dict(service=row['id'],case=role,input=ref,output=pin(outpath),status='outer-rejected',reason=str(e),expected_outcome_met=role=='hostile')

(D/'service-probes').mkdir(exist_ok=True)
rows=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 for row in pool.map(probe,[(r,case)for r in new for case in ['positive','changed','hostile']]):
  rows.append(row)
  with (D/'service-probes-v1.jsonl').open('a')as f:f.write(json.dumps(row,sort_keys=True)+'\n')
  if not row['expected_outcome_met']:print('FAIL',json.dumps(row),flush=True)
parser=[]
for name,s in [('duplicate','{"schema":"x","schema":"y"}'),('nan','{"x":NaN}'),('infinity','{"x":Infinity}'),('recursion','['*3000+']'*3000)]:
 try:qualified.strict_input(s.encode());ok=False
 except(ValueError,RecursionError):ok=True
 parser.append(dict(case=name,rejected=ok))
assert all(x['rejected']for x in parser)
out=dict(schema='Theory387ProposedServiceRuntimeAudit-v1',status='PASS'if all(r['expected_outcome_met']for r in rows)else'FAIL',services=len(new),cases=len(rows),rows=rows,parser_guards=parser,actual_executor=pin(R/'apoly/checked_source_service.py'),qualified_parser=pin(R/'apoly/checked_source_service_qualified.py'),registry=pin(D/'proposed-checked-service-registry-v1.json'),public_registry_load=False,forged_admission=False,global_mutations=0,automatic_promotions=0,qualification='Internal core execution of proposed rows is engineering evidence. Root must separately admit the contracts, and public commands require later qualified config validation.')
(D/'service-audit-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(out['status'],len(rows))
