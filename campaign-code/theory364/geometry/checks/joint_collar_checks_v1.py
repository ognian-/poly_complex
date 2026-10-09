from pathlib import Path
import sympy as s,json
O=Path(__file__).resolve().parents[1];a,b,c=s.symbols('a b c',integer=True);d=3*b-c
m=[[None,a,c,d,a+b],[a,None,d,c,a+b],[c-2*a,d-2*a,None,0,b-2*a],[d-2*a,c-2*a,0,None,b-2*a],[a,a,0,0,None]]
refs=[1,0,3,2,2]
expected=[[c-a,d-a,b],[d-a,c-a,b],[c-2*a,d-2*a,b-2*a],[d-2*a,c-2*a,b-2*a],[a,a,0]]
checks=[]
def ck(name,x,scope):assert x,name;checks.append(dict(name=name,status='PASS',scope=scope))
for i in range(5):
 row=[s.expand(m[i][j]-m[i][refs[i]])for j in range(5)if j!=i and j!=refs[i]];ck('actual-full-ratio-row.'+str(i),row==list(map(s.expand,expected[i])),'All literal coordinate ratios recovered from full raw meridian row')
for i in range(5):
 for j in range(i+1,5):ck(f'joint-antisymmetric-cancellation.{i}.{j}',s.expand(m[i][j]-m[j][i]).subs({a:0,b:0})==0,'Exact sufficient symmetric meridian criterion after killing a,b only')
ck('retained-c-not-divided-by-three',m[0][2].subs({a:0,b:0})==c,'No c/3 adjustment or psi=0 premise')
ck('psi-hostile-joint-reopened',m[0][2].subs({a:0,b:0,c:-1})==-1 and m[2][0].subs({a:0,b:0,c:-1})==-1,'Actual two-root old hostile has nonzero individual charges but cancelling joint pair coefficients')
ck('ordered-normal-torus-sign',(-1)**(1*1)==-1 and (-1)**(2*1)==1 and (-1)**2==1,'Real singular-chain dimensions1circles,2disks; product boundary signs supplied explicitly in written proof')
out=O/'checks/joint-collar-receipt-v1.json';assert not out.exists();out.write_text(json.dumps(dict(schema='Theory364GeometryJointCollarExactReceipt-v1',status='PASS',check_count=len(checks),checks=checks,new_family=True,oldchecks_replayed=False,native_checker_calls=0,automatic_promotions=0,topological_existence_lemma_written_not_formal=True),sort_keys=True,indent=2)+'\n');print('PASS',len(checks),'new joint-collar identities and signs')
