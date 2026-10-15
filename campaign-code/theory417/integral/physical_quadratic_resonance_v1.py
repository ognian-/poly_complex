from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(313,'z');z=K.gen();R=PolynomialRing(K,names=('A','Ap','App','U','Up','V','Vp','W','Wp'));A,Ap,App,U,Up,V,Vp,W,Wp=R.gens();F=R.fraction_field();pplus=(17+z)/8;pminus=(17-z)/8
b={K(0):F(-1)/2,K(3)/2:F(U),pplus:F(V),pminus:F(W),K(2):2*Ap/(13*A)};bt={K(0):F(0),K(3)/2:F(Up),pplus:F(Vp),pminus:F(Wp),K(2):2*(A*App-Ap**2)/(13*A**2)}
def add(dst,p,c):
 dst[p]=dst.get(p,F(0))+c
 if not dst[p]:del dst[p]
def dd(poly,n):return {p-n:c*prod(p-j for j in range(n))for p,c in poly.items()if prod(p-j for j in range(n))}
def shift(poly,s):return {p+s:c for p,c in poly.items()}
def term(dst,P,Q,sg=1,shiftby=0):
 for p,c in P.items():
  for q,d in Q.items():add(dst,p+q+shiftby,sg*c*d)
bp=dict(b);add(bp,K(0),F(1));forcing={K(1):2*A*A}
for p,c in dd(b,4).items():add(forcing,p,c)
for p,c in dd(bt,2).items():add(forcing,p,-c)
term(forcing,bp,dd(b,3),-1,-1);term(forcing,dd(b,1),dd(b,2),1,-1);term(forcing,bp,dd(b,2),2,-2);term(forcing,bp,dd(b,1),-2,-3)
res=[];nonres=[]
def P(s):return s*(s-K(3)/2)*(s-K(7)/2)
def Pd(s):return(s-K(3)/2)*(s-K(7)/2)+s*(s-K(7)/2)+s*(s-K(3)/2)
for e,c in sorted(forcing.items(),key=lambda x:float(x[0])):
 s=e+K(5)/2
 if P(s)==0:res.append({'forcing_exponent':str(e),'c_exponent':str(s),'forcing_coefficient':str(c),'log_coefficient':str(c/(2*A*Pd(s)))})
 else:nonres.append({'forcing_exponent':str(e),'c_exponent':str(s),'coefficient':str(c/(2*A*P(s)))})
print(res,flush=True)
assert forcing.get(K(-1),0)==0 # c exponent3/2 resonance absent.
assert forcing[K(1)]==2*A*A
assert set(e+K(5)/2 for e in forcing if P(e+K(5)/2)==0)<=set([K(0),K(7)/2])
# q0 logarithms only arise from c_log r^(7/2)logr; derivative of r^0logr has no log.
# q0 c part: c''''−c''t−(b+1)c'''/r+b''c'/r+2(b+1)c''/r²−2(b+1)c'/r³.
# Its coefficient at r^(-1/2)logr only uses b's constant−1/2 and four radial derivatives.
s=K(7)/2;clog=F(A)/7;coef=clog*(prod(s-j for j in range(4))-F(1)/2*s*(s-1)*(s-2)+s*(s-1)-s)
assert coef==3*A/4
# Other logarithmic terms fromb_p have exponentp−1/2; nonep0exceptthefixedconstant.
assert all(p!=0 for p in b if p!=K(0));assert K(3)/2!=K(-1)/2
out={'schema':'Theory417ActualTimeDependentQuadraticYObstruction-v1','status':'PASS-UNIVERSAL-ANSATZ-OBSTRUCTION','automatic_promotions':0,'receiver':'Original densityr=1+x>0 andforce(0,r−1), smoothtime-dependentstreampsi=A(t)r^(3/2)y²+b(r,t)y+c(r,t)onopenrinterval.','y2_solution':'OnA!=0,b=−1/2+U(t)r^(3/2)+V(t)r^((17+sqrt313)/8)+W(t)r^((17−sqrt313)/8)+(2Aprime/(13A))r².','q1_equation':'q1=F(r,t)−2A·[s(s−3/2)(s−7/2)]c_s r^(s−5/2); exactfiniteEuler forcinglisted.','resonances':res,'nonresonant_terms':nonres,'missing_resonance_at_c_power_3over2':True,'forced_r7over2_log_coefficient':'A/7','q0_rminus_half_log_coefficient':'3A/4','universal_contradiction':'Thegeneralq1solutionhasatmostlogtermsatcpowers0and7/2. Derivativesoflogr(power0)havenolog. Theforcedr^(7/2)logrtermcontributestheunique r^(-1/2)logr coefficient3A/4 inq0; allotherb modesproduce distinctexponents andtime derivativesproduce r^(3/2)logr. Linearindependenceofpower-logfunctionsforcesA=0,contradictingtheopenA!=0interval. Therefore every smoothsolutioninthisentirequadratic-y ansatz hasA identically0.','regularity_guard':'Enoughspatial/time differentiability for the displayedcurl andcoefficient equations; Acontinuousnonzeroatonepointgivesopeninterval. Theproofallowsarbitrarytime-dependenthomogeneousb coefficients andc.','hostile':'Retainingonlythe y2 equation falselyallows arbitraryA(t). The forcedresonantlog makesq0nonzero, evenwithallthreehomogeneousb modes.','remaining':'Generalhigher/nonpolynomialy dependence, A=0 time-dependentb,c branches, original12 initializedendpointmaps andonephysicalclock. Thisdoesnotproveunrestrictedfluidimpossibility.'}
(D/'physical-quadratic-resonance-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fulltime-dependentquadraticyforcesA=0',flush=True)
