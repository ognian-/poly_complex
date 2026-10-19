"""New exact source-formula and hostile receiver controls, no old replay."""
from pathlib import Path
import json
from sage.all import CyclotomicField,PolynomialRing,matrix,prod
P=Path(__file__).resolve().parent
E=CyclotomicField(16,'eta');eta=E.gen();z=eta**2
R=PolynomialRing(E,6,'x');x=R.gens();F=x[0]**8+x[1]**8-x[2]**8+x[3]**8+x[4]**8-x[5]**8
def nf(f):return R({a:c for a,c in f.dict().items()if max(a)<7})
q=[]
for a in range(1,16,2):
 slopes=(eta**a,z**a,1);ff=[];gg=[]
 for j,(lam,sign)in enumerate(zip(slopes,(1,-1,1))):
  xx,yy=x[2*j:2*j+2];ff.append(xx-lam*yy)
  gg.append(sign*sum(xx**(7-k)*(lam*yy)**k for k in range(8)))
 assert sum(f*g for f,g in zip(ff,gg))==F
 hs=[f for pair in zip(ff,gg)for f in pair]
 actual=matrix(R,[[f.derivative(xx)for xx in x]for f in hs]).det()
 formula=-512*prod(sum(lam**(k+1)*x[2*j]**(6-k)*x[2*j+1]**k for k in range(7))for j,lam in enumerate(slopes))
 assert actual==formula;q.append(actual)
Q=sum(q);obs=nf(x[3]**4*x[4]**4*Q)
assert nf(x[0]**4*x[1]**4*Q)==0
assert obs.monomial_coefficient(x[0]*x[1]**5*x[2]**6*x[3]**4*x[4]**4*x[5]**6)==4096
wrong=F.subs({x[0]:z*x[1],x[2]:x[3],x[4]:x[5]})
assert wrong==2*x[1]**8 and wrong!=0
out={'schema':'Theory440OcticReceiverControls-v1','status':'PASS','automatic_promotions':0,'native_ports':0,
 'literal_interleaved_Jacobian_determinants':8,'factorization_equals_actual_signed_F':True,
 'exact_tangent_obstruction_coefficient':4096,'wrong_eta_phase_ambient_remainder':str(wrong),
 'independent_review':False,'role':'self-validation with explicit Jacobian reconstruction; source theorem remains a separate dependency'}
(P/'receiver-controls-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS eight literal Jacobians, nonzero tangent and wrong-phase controls')
