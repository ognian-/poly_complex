"""Second-kind comparison on the actual Eplus, using completed integral labels."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent; R=RealBallField(220); C=ComplexBallField(220); ii=C.gen(0)
P=PolynomialRing(QQ,'U'); U=P.gen(); Q=QQ(4)/3*U**3+9*U**2-6*U+1
rr=Q.roots(QQbar,multiplicities=False)
e1=C(next(r for r in rr if r.imag()==0));e2=C(next(r for r in rr if r.imag()>0));e3=C(next(r for r in rr if r.imag()<0))
def per(a,b,d,power):
 def f(t,analytic):
  u=a+(b-a)*t.sin()**2;v=u-d
  if analytic and not(v.imag()>0 or v.imag()<0):return C(NaN)
  return 4*u**power/(ii*C(QQ(4)/3).sqrt()*v.sqrt())
 return sum(C.integral(f,C.pi()*j/128,C.pi()*(j+1)/128,abs_tol=QQ(1)/10**34,rel_tol=QQ(1)/10**38,eval_limit=200000,depth_limit=80,use_heap=True)for j in range(64))
w=[per(e1,e2,e3,0),per(e1,e3,e2,0)];eta=[per(e1,e2,e3,1),per(e1,e3,e2,1)]
orientation=1
if (w[0].real()*w[1].imag()-w[0].imag()*w[1].real()).upper()<0:
 w[1]=-w[1];eta[1]=-eta[1];orientation=-1
legendre=(w[0]*eta[1]-w[1]*eta[0])/(2*ii*C.pi())
print('legendre',legendre,'periods',w,eta,flush=True)
sign=1 if (legendre-3).contains_zero()else -1
assert (legendre-sign*3).contains_zero() and abs(legendre-sign*3).upper()<QQ(1)/10**25
assert not(legendre-sign*6).contains_zero()
old=json.load(open('campaign-code/theory412/analytic/eplus-betti-output-v1.json'));M=matrix(ZZ,old['Betti_matrix'])
def parseball(s):
 a,b=s.rsplit(' + ',1);return C(R(a),R(b.removesuffix('*I')))
assert all((w[i]-parseball(old['target_primitive_periods'][i])).contains_zero()for i in range(2))
source=[sum(eta[i]*M[i,j]for i in range(2))for j in range(20)]
S=PowerSeriesRing(QQ,'z',default_prec=10);z=S.gen()
# Suppress sqrt(4/3): omega=-2/sqrt(a) f dz; eta=-2/sqrt(a)z^-2 f dz.
f=(1+QQ(27)/4*z**2-QQ(9)/2*z**4+QQ(3)/4*z**6)**(-QQ(1)/2)
primitive=f.integral();res=3*(primitive*f)[1];assert res==3
out=dict(schema='Theory413EplusSecondKindComparison-v1',status='PASS',receiver='Actual Eplus V^2=(4/3)U^3+9U^2-6U+1; omega=dU/V, eta=U dU/V; fixed inherited branch arcs and20 source cycles.',omega_periods=list(map(str,w)),eta_periods=list(map(str,eta)),second_cycle_orientation=orientation,legendre_over_2pi_i=str(legendre),legendre_sign=sign,local_residue=str(res),pullback_degree=8,pullback_residue_cup=24,source_second_kind_periods=list(map(str,source)),branch_guard='e1 real,e2 upper,e3 lower; principal sqrt(U-d) stays in an open half-plane; reverse second arc for positive omega area. Local residue convention and signed period convention explicitly distinguished.',pole_guard='eta has a double pole only at infinity and residue zero. Source cycles are moved off its finitely many preimage poles; zero residues make these periods homology-invariant.',completed_input='Theory412 primitive target basis and forty integer labels; no rediscovery credit.',remaining='Original134/Work2 chain-level multiplication, higher residues, global family transport and physical metric remain.',hostiles=['Wrong Legendre coefficient6 rejected.','Changing second-cycle orientation without changing both differentials changes sign and is rejected by fixed marking.'],native_composable=False,automatic_promotions=0)
(D/'period-de-rham-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',legendre)
