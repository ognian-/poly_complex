from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json,subprocess,time
D=Path(__file__).parent;cat=json.load(open(D/'integral-cycle-catalog-v1.json'));short=json.load(open(D/'short-divisor-output-v1.json'))
base=dict(schema='Theory408IntegralDivisorProductRequest-v1',source_marking=cat['source_marking'],elliptic_factor=1,NS_coordinates=list(map(int,cat['generators'][114]['NS_coordinates'])))
changed=dict(base,elliptic_factor=2,NS_coordinates=[int(a)+int(b)for a,b in zip(cat['generators'][114]['NS_coordinates'],cat['generators'][102]['NS_coordinates'])]);mat=cat['input_to_lattice_basis']
def mul(v):return[sum(Q(a)*Q(mat[i][j])for i,a in enumerate(v))for j in range(18)]
hostile=next(r for r in short['rows']if any(v.denominator!=1 for v in mul(r['NScoords'])))
cases={'positive':(base,0),'changed':(changed,0),'zero':(dict(base,NS_coordinates=[0]*18),0),'hostile-lattice':(dict(base,NS_coordinates=list(map(int,hostile['NScoords']))),2),'wrong-marking':(dict(base,source_marking='Theory407-rational'),2),'bool':(dict(base,NS_coordinates=[True]+[0]*17),2),'bound':(dict(base,NS_coordinates=[100001]+[0]*17),2)}
rows=[]
for name,(req,want)in cases.items():
 inp=D/('integral-'+name+'-input-v1.json');out=D/('integral-'+name+'-output-v1.json');inp.write_text(json.dumps(req,indent=2)+'\n');t=time.time();p=subprocess.run(['python3','-B',str(D/'integral_cycle_service_v1.py'),'--input',str(inp)],capture_output=True,timeout=30);out.write_bytes(p.stdout);assert p.returncode==want,(name,p.stderr,p.stdout[:500]);r=json.loads(p.stdout)
 if want==0:assert r['exact_constructed_class_identity'] and r['all_signed_coefficients_integral'] and all(type(c['coefficient'])is int for c in r['signed_ideal_cycles'])
 rows.append(dict(name=name,exit_code=p.returncode,status=r['status'],seconds=time.time()-t,cycles=len(r.get('signed_ideal_cycles',[])),response_bytes=len(p.stdout),input=str(inp),output=str(out)))
(D/'integral-public-controls-v1.json').write_text(json.dumps(dict(schema='Theory408IntegralProductControls-v1',status='PASS',actual_calls=len(rows),rows=rows,automatic_promotions=0),indent=2)+'\n');print('PASS',[(r['name'],r['cycles'],r['response_bytes'])for r in rows])
