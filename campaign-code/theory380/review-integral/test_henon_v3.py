from pathlib import Path
import json,subprocess,importlib.util
from fractions import Fraction as Q
D=Path(__file__).resolve().parent;spec=importlib.util.spec_from_file_location('henon3',D/'eml_henon_recorder_v3.py');M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
def d(state,steps=0,budget=64,k=1):return dict(schema='EMLHenonRecorderInput-v1',state=state,coefficient=k,steps=steps,bit_budget=budget)
cases=[('changed-real-rational',d(['-4/9','7/13'],4,512,-3),0),('oversize-integer',d([2**600,0]),2),('oversize-string',d([str(2**600),0]),2),('initial-exceeds-budget',d([2**100,0]),2),('exponent-bomb',d(['1e999999999',0]),2),('bool-state',d([True,0]),2),('zero-denominator',d(['1/0',0]),2),('valid-negative-fraction',d(['-2/3','5/7'],5,512),0),('partial-state-budget',d([2,3],12,128),0),('serialization-large',d([2,3],12,20000),0)]
receipts=[]
for name,payload,expected in cases:
 ip=D/(name+'-input-v3.json');op=D/(name+'-output-v3.json');ip.write_text(json.dumps(payload)+'\n')
 proc=subprocess.run(['python3',str(D/'eml_henon_recorder_v3.py'),'--input',str(ip)],capture_output=True,text=True,timeout=30);assert proc.returncode==expected,(name,proc.stderr);op.write_text(proc.stdout);r=json.loads(proc.stdout)
 if expected==0:
  initial=tuple(map(Q,payload['state']));state=initial
  for row in r['rows']:
   state=state[1],12*payload['coefficient']*state[1]**2-state[0];assert tuple(map(Q,row['state']))==state
  assert tuple(map(Q,r['final_state']))==state and tuple(map(Q,r['recovered_initial']))==initial
  assert max(M.bits(q)for q in state)<=payload['bit_budget']
  J=[[Q(v)for v in row]for row in r['iterate_derivative']];g=[[Q(v)for v in row]for row in r['full_pullback_metric']]
  assert J[0][0]*J[1][1]-J[0][1]*J[1][0]==g[0][0]*g[1][1]-g[0][1]*g[1][0]==1
 receipts.append(dict(name=name,exit_code=proc.returncode,status=r['status'],completed_steps=r.get('completed_steps'),output_bytes=len(proc.stdout.encode())))
(D/'henon-v3-checks.json').write_text(json.dumps(dict(status='PASS',cases=receipts,automatic_promotions=0),indent=2)+'\n');print(json.dumps(receipts))
