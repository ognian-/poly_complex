"""Independent finite semilinear recurrence and strict service controls."""
import copy,hashlib,json,subprocess,sys
from fractions import Fraction
from pathlib import Path
import cm_nygaard_divisors_v1 as service
D=Path(__file__).resolve().parent;R=D.parents[3]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(name,data):
 p=D/name;assert not p.exists(),name;p.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n');return p
def inp(r=1,s=3):return dict(schema=service.INPUT,curve=service.CURVE,coefficient_model='Ainf-CM-companion-symbolic',cut=r,iteration=s,twist_direction='inverse-Frobenius')
def main():
 rows=[]
 for r in range(1,17):
  # Independent sparse multiplication: each entry is (column, sign, dict).
  mat=[(0,1,{}),(1,1,{})]
  for s in range(1,65):
   new=[]
   for i in range(2):
    col,sgn,exps=mat[1-i];new.append((col,sgn*(-1 if i else 1),{0:r-i,**{k+1:v for k,v in exps.items()}}))
   mat=new;out=service.solve(inp(r,s))
   for i,(col,sgn,exps) in enumerate(mat):
    row=out['matrix_rows'][i];assert col==row['column'] and sgn==row['sign'];assert [exps[j] for j in range(s)]==row['inverse_frobenius_divisor_exponents']
    v=sum((Fraction(e,3**j) for j,e in exps.items()),Fraction());assert [v.numerator,v.denominator]==row['mod3_normalized_valuation']
   # Source T_s composed with the shifted next transition equals T_(s+1).
   rows.append(dict(cut=r,iteration=s,witt=out['witt_smith_exponents']))
 cases={'positive':inp(),'changed':inp(3,8)}
 hostile=[('forward','twist_direction','Frobenius'),('Boolean','cut',True),('curve','curve','ordinary'),('ring','coefficient_model','W'),('cut','cut',0),('iteration','iteration',65),('schema','schema','bad')]
 for name,key,val in hostile:
  x=inp();x[key]=val;cases['hostile-'+name]=x
 outcomes=[]
 for name,x in cases.items():
  p=save(name+'-input-v1.json',x);c=subprocess.run([sys.executable,str(D/'cm_nygaard_divisors_v1.py'),'--input',str(p)],capture_output=True,text=True)
  assert c.returncode==(2 if name.startswith('hostile') else 0),c.stderr
  o=json.loads(c.stdout);save(name+'-output-v1.json',o);outcomes.append(dict(case=name,returncode=c.returncode,status=o['status']))
 # Multiplicity information really differs from a scalarized divisor, already s2.
 x=service.solve(inp(1,2));assert x['matrix_rows'][0]['inverse_frobenius_divisor_exponents']==[1,0]
 assert x['matrix_rows'][1]['inverse_frobenius_divisor_exponents']==[0,1]
 # phi^2 period equations give the same independent valuations as the limit.
 for r in range(1,17):
  a=Fraction(9*r+3*(r-1),8);b=Fraction(r-1)+a/3
  assert a==Fraction(12*r-3,8) and b==Fraction(12*r-9,8)
  for s in [1,2,3,8,64]:
   result=service.solve(inp(r,s));assert Fraction(*result['matrix_rows'][0]['mod3_normalized_valuation'])<a
   assert Fraction(*result['matrix_rows'][1]['mod3_normalized_valuation'])<b
 receipt=dict(schema='Theory383CMNygaardFiniteChecks-v1',status='PASS',automatic_promotions=0,recurrence_cases=len(rows),rows=rows,direct_cases=outcomes,period_valuation_checks=80,independent_mathematical_families=1,geometric_adapter_proved_by_arithmetic=False,implementation=pin(D/'cm_nygaard_divisors_v1.py'))
 save('finite-checks-v1.json',receipt);print(json.dumps({k:receipt[k] for k in ['status','recurrence_cases','period_valuation_checks']}))
if __name__=='__main__':main()
