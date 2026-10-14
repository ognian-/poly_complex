"""Actual degree-eight Eplus Betti labels in an integral branch-cycle basis."""
from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent
R=RealBallField(220);C=ComplexBallField(220);ii=C.gen(0);z6=C(QQbar.zeta(6));c=C(3)**(QQ(1)/3)
t0=time.time()
PR=PolynomialRing(QQ,'U');U=PR.gen();Q=QQ(4)/3*U**3+9*U**2-6*U+1
rr=Q.roots(QQbar,multiplicities=False)
e1=C(next(r for r in rr if r.imag()==0));e2=C(next(r for r in rr if r.imag()>0));e3=C(next(r for r in rr if r.imag()<0))
def targetperiod(a,b,d):
 def f(t,analytic):
  val=a+(b-a)*t.sin()**2-d
  if analytic and not (val.imag()>0 or val.imag()<0):return C(NaN)
  return 4/(ii*C(QQ(4)/3).sqrt()*val.sqrt())
 return C.integral(f,0,C.pi()/2,abs_tol=QQ(1)/10**35,rel_tol=QQ(1)/10**40,eval_limit=200000,depth_limit=80,use_heap=True)
w1=targetperiod(e1,e2,e3);w2=targetperiod(e1,e3,e2)
# The second orientation is chosen so that target periods have positive area.
if (w1.real()*w2.imag()-w1.imag()*w2.real()).upper()<0:w2=-w2
area=w1.real()*w2.imag()-w1.imag()*w2.real();assert area.lower()>0
print('target primitive periods',w1,w2,flush=True)
vals=[]
roots=list(map(QQ,[-2,-1,0,1,2]))
for gap in range(4):
 row=[]
 for q,j in [(2,0),(4,1)]:
  def f(u,analytic):
   z=1-u;S=u**6+z**6;xx=roots[gap]+u**6/S
   if analytic and not S.real()>0:return C(NaN)
   ans=6*u**(5-q)*z**(5-q)*S**(QQ(q)/3-2)*xx**j
   for k in range(5):
    if k not in [gap,gap+1]:
     d=(xx-roots[k])if k<gap else(roots[k]-xx)
     if analytic and not d.real()>0:return C(NaN)
     ans*=d**(-QQ(q)/6)
   return ans
  val=C.integral(f,0,1,abs_tol=QQ(1)/10**35,rel_tol=QQ(1)/10**40,eval_limit=200000,depth_limit=80,use_heap=True)
  assert val.real().is_finite() and val.imag().contains_zero();row.append(val.real())
 vals.append(row);print('source gap',gap,time.time()-t0,flush=True)
M=matrix(ZZ,2,20);cert=[]
for gap in range(4):
 for k in range(5):
  z=C(0)
  for h,(q,j)in enumerate([(2,0),(4,1)]):
   coeff=QQ(2)/3*c if q==2 else -QQ(2)/3*c*c
   phase=(-ii*C.pi()*QQ(q)/6*(4-gap)).exp()
   z+=coeff*(1-z6**(-q))*z6**(-q*k)*phase*vals[gap][h]
  # dT/Z=-dU/V; negate target branch periods consistently with the differential.
  z=-z
  m=(z.real()*w2.imag()-z.imag()*w2.real())/area
  n=(w1.real()*z.imag()-w1.imag()*z.real())/area
  mi=ZZ(m.mid().round());ni=ZZ(n.mid().round())
  assert (m-mi).contains_zero() and (n-ni).contains_zero() and m.lower()>mi-1 and m.upper()<mi+1 and n.lower()>ni-1 and n.upper()<ni+1,(gap,k,m,n)
  M[0,5*gap+k]=mi;M[1,5*gap+k]=ni
  cert.append(dict(gap=gap,sheet=k,m_ball=str(m),n_ball=str(n),integer_pair=[int(mi),int(ni)]))
I=matrix(ZZ,json.load(open('campaign-code/theory410/analytic/curve-ribbon-output-v1.json'))['intersection_matrix'])
B=matrix(ZZ,json.load(open('campaign-code/theory411/analytic/elliptic-betti-output-v1.json'))['combined_Betti_matrix'])
T=matrix(ZZ,json.load(open('campaign-code/theory409/analytic/period-transport-output-v1.json'))['deck_matrix'])
E=M.stack(B);cup=-M*I.inverse()*M.T;cross=-M*I.inverse()*B.T
assert abs(cup[0,1])==8 and cross.is_zero() and M*(T**3-1)==0
assert E.rank()==10
mixed=[]
for j in range(4):
 A=M.stack(B[2*j:2*j+2]);mixed.append(dict(Eomega_index=[24,27,48,51][j],Smith=list(map(int,A.smith_form()[0].diagonal()[:4])),cup=[list(map(int,r))for r in(-A*I.inverse()*A.T).rows()]))
def ml(A):return[list(map(int,r))for r in A.rows()]
out=dict(schema='Theory412ActualMixedEplusBetti-v1',status='PASS',automatic_promotions=0,source='Actual lambda0 C6, upper-bank20 adjacent-sheet cycles',target='Z²=(T+2)(T³−3T+10/3); U=1/(T+2), V=Z/(T+2)²; dT/Z=−dU/V',target_cubic=str(Q),target_roots=list(map(str,[e1,e2,e3])),target_primitive_periods=list(map(str,[w1,w2])),target_basis='Double lifts of simple arcs e1→e2 and e1→e3, positive period area; integral intersection one, branch-tree proof.',source_integrals=[[str(v)for v in row]for row in vals],Betti_matrix=ml(M),period_certificates=cert,Smith_factors=list(map(int,M.smith_form()[0].diagonal()[:2])),cup=ml(cup),cross_cup=ml(cross),combined_Betti_matrix=ml(E),combined_Smith_factors=list(map(int,E.smith_form()[0].diagonal()[:10])),combined_cup=ml(-E*I.inverse()*E.T),mixed_pairs=mixed,even_sector_exact=True,original_P_target_mismatch_preserved=True,native_composable=False,elapsed_seconds=time.time()-t0)
(D/'eplus-betti-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS Eplus',out['Smith_factors'],'cup',cup,'combined',out['combined_Smith_factors'],flush=True)
