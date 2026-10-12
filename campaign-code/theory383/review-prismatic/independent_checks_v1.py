"""Independent two-step symbolic reconstruction and direct transport guards."""
from pathlib import Path
import hashlib, importlib.util, json, subprocess, sys
from fractions import Fraction
R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent
P=R/'campaign-code/theory383/root/prismatic'
sp=importlib.util.spec_from_file_location('reviewed_prismatic_checker',P/'cm_nygaard_divisors_v1.py')
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(name,data):
 p=D/name;b=(json.dumps(data,indent=2,sort_keys=True)+'\n').encode()
 if p.exists():assert p.read_bytes()==b
 else:p.write_bytes(b)
 return p
def question(r,s):return dict(schema=m.INPUT,curve=m.CURVE,coefficient_model='Ainf-CM-companion-symbolic',cut=r,iteration=s,twist_direction='inverse-Frobenius')
checks=[]
for r in range(1,17):
 for s in range(1,65):
  out=m.solve(question(r,s));a=s//2
  for row in (0,1):
   # T^2 is diagonal: -(xi_0^r xi_1^(r-1)) in row 0;
   # -(xi_0^(r-1) xi_1^r) in row 1.  Iterate this diagonal
   # phi^-2 operator, then multiply the final T on the RIGHT.
   es=[]
   for j in range(a):es.extend([r-row,r-1+row])
   sg=(-1)**a; col=row
   if s%2:es.append(r-row);sg*=1 if row==0 else -1;col=1-row
   got=out['matrix_rows'][row]
   assert got['inverse_frobenius_divisor_exponents']==es
   assert got['sign']==sg and got['column']==col
   assert got['witt_3adic_exponent']==sum(es)
   val=sum((Fraction(e,3**j) for j,e in enumerate(es)),Fraction())
   assert Fraction(*got['mod3_normalized_valuation'])==val
   # Geometric series for each two-step block, independent of period equation.
   limit=(Fraction(r-row)+Fraction(r-1+row,3))*Fraction(9,8)
   assert limit==Fraction(*got['limiting_normalized_valuation'])
   assert Fraction(*got['positive_remaining_valuation'])==limit-val>0
  assert out['witt_length']==s*(2*r-1)
  checks.append({'r':r,'s':s})
cases=[('positive',json.dumps(question(1,1)),0),('changed',json.dumps(question(16,64)),0)]
for name,key,value in [('bad-schema','schema','wrong'),('bad-curve','curve','other'),('bad-model','coefficient_model','W'),('wrong-twist','twist_direction','Frobenius'),('cut-zero','cut',0),('cut-large','cut',17),('bool','cut',True),('float','iteration',2.0),('iteration-zero','iteration',0),('iteration-large','iteration',65)]:
 q=question(1,2);q[key]=value;cases.append((name,json.dumps(q),2))
q=question(1,2);q['extra']=0;cases.append(('unknown-field',json.dumps(q),2))
q=question(1,2);del q['cut'];cases.append(('missing-field',json.dumps(q),2))
cases.extend([('duplicate-key',json.dumps(question(1,2))[:-1]+',"cut":2}',2),('nonfinite',json.dumps(question(1,2)).replace('"cut": 1','"cut": NaN'),2),('malformed','{',2),('non-object','[]',2)])
rows=[]
for name,body,code in cases:
 p=D/(name+'-request.json');p.write_text(body+'\n')
 z=subprocess.run([sys.executable,str(P/'cm_nygaard_divisors_v1.py'),'--input',str(p)],capture_output=True,text=True,timeout=10)
 assert z.returncode==code,(name,z.returncode,z.stderr)
 out=json.loads(z.stdout);assert out['status']==('checked' if code==0 else 'guard-rejected')
 rows.append({'case':name,'request':pin(p),'exit_code':code,'output':out})
# These are direct entrypoint checks. Public dispatcher may normalize JSON;
# no stronger duplicate-key guarantee is attributed to that outer transport.
seal_checks=[]
for name in ['primary-seal-v1.json','complete-seal-v1.json']:
 o=json.loads((P/name).read_text())
 for x in o['files']:
  p=R/x['path'];assert pin(p)==x,(name,x['path'])
  seal_checks.append(x)
out={'schema':'Theory383IndependentPrismaticChecks-v1','status':'PASS','automatic_promotions':0,'two_step_matrix_cases':len(checks),'direct_invocations':rows,'sealed_input_pins_checked':len(seal_checks),'native_ports':0,'public_dispatcher_tested':False,'does_not_prove_geometric_adapter_or_construct_periods':True,'implementation':pin(P/'cm_nygaard_divisors_v1.py')}
save('independent-checks-v1.json',out)
print(json.dumps({'status':'PASS','matrix_cases':len(checks),'direct_invocations':len(rows),'pins':len(seal_checks)}))
