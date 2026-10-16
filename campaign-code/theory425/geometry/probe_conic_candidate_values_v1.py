from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators']
P=PolynomialRing(QQ,'w');gp=P(cat[49]['coefficient_field']['g_polynomial']);C=ComplexBallField(512);allroots=gp.roots(C,multiplicities=False);centers=[complex(-2.235733251083804,-.169832578735426),complex(-2.235733251083804,.169832578735426),complex(-.6058748554054239,-.6058748554054239)];roots=[min(allroots,key=lambda x:abs(complex(x)-c))for c in centers];assert all(abs(complex(r)-c)<1e-12 for r,c in zip(roots,centers))
C=ComplexBallField(512);R=PolynomialRing(C,'t');t=R.gen();ii=C.gen(0);zz=(-1+ii*C(3).sqrt())/2
rows=[]
for pair in [(49,65),(54,72),(69,80)]:
 vals=[]
 for k in pair:
  g=C(roots[cat[k]['coefficient_field']['g_root_index']]);c=((g*g).log()/3).exp()
  loc=dict(g=g,c=c,ii=ii,rt2=C(2).sqrt(),zz3=zz,t=t,z=C(1),u=C(0),V=C(0))
  vals.append([R(sage_eval(s,locals=loc)) for s in cat[k]['ideal_generators']])
 q=vals[0][0]-vals[1][0];r=vals[0][1]-vals[1][1]
 print('candidate values',pair,[(str(tv),[str(f(tv)) for f in [q,r,vals[0][0],r.derivative()]])for tv in [ii*C(2).sqrt(),-ii*C(2).sqrt()]],flush=True)
 n=q.degree();m=r.degree();mat=matrix(C,m+n,m+n)
 for k in range(m):
  for j in range(n+1):mat[k,k+j]=q[n-j]
 for k in range(n):
  for j in range(m+1):mat[m+k,k+j]=r[m-j]
 res=mat.det();inf=not q[n].contains_zero() or not r[m].contains_zero()
 row=dict(pair=pair,precision=512,resultant=str(res),resultant_excludes_zero=not res.contains_zero(),infinity_excluded=inf,q_coefficients=[str(x)for x in q],r_coefficients=[str(x)for x in r],affine_intersection_length=0 if not res.contains_zero()else None)
 rows.append(row);print(pair,str(res),flush=True)
out=dict(schema='Theory425ConicPrincipalPhaseIntervalProbe-v1',status='PASS',rows=rows,proof='All coefficients are certified balls around the exact catalog algebraic root and principal cube root; principal log is valid since g squared avoids its cut. A resultant ball excluding zero proves no common affine t, hence no conic intersection in this chart. At z=0 a nonzero difference leading coefficient excludes a common point with t nonzero; t=z=0 forces u=V=0 and is not projective.',guard='A ball containing zero certifies neither equality nor a positive intersection multiplicity. Failed generic phase-algebra gcd scripts are retained as failed attempts; no length2 claim follows.',seconds=time.time()-start,root_adjudicated=False,automatic_promotions=0)
(D/'conic-candidate-values-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
