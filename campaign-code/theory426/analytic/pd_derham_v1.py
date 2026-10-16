"""Ordinary versus PD de Rham on the actual singular target; no Nygaard promotion."""
from sage.all import *
from service_common_v1 import run
P=PolynomialRing(GF(3),names=('t','d'));t,d=P.gens()
def trunc(f):return P(sum(c*t**ij[0]*d**ij[1]for ij,c in P(f).dict().items()if ij[1]<27))
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','c_coefficients'} or z['schema']!='Theory426PDDerhamRequest-v1' or z['receiver']!='F3[t,d]/d27-PD-ideal-d9':raise ValueError('exact schema and singular PD target required')
 cs=z['c_coefficients']
 if type(cs)is not list or not 1<=len(cs)<=40 or any(type(x)is not int or x not in [0,1,2]for x in cs)or(len(cs)>1 and cs[-1]==0):raise ValueError('canonical F3 polynomial coefficient list required')
 c=sum(GF(3)(x)*t**j for j,x in enumerate(cs));cp=c.derivative(t)
 residual=trunc(cp*d**18);samples=[]
 for a in [P(1),t+d,1+t*t+d**4]:
  x=trunc(a*d**9);gamma3=trunc(a**3*c*d**18);gamma2=trunc(x*x/2)
  dt=trunc(gamma3.derivative(t)-gamma2*x.derivative(t));dd=trunc(gamma3.derivative(d)-gamma2*x.derivative(d));assert dt==trunc(a**3*residual)and dd==0
  samples.append(dict(a=str(a),dt_relation=str(dt),dd_relation=str(dd)))
 # The additional differential ideal: r=c'(t)d18 dt, dr=0 since18=0 in F3.
 assert trunc(residual.derivative(d))==0
 return dict(schema='Theory426PDDerhamOutput-v1',status='PASS',request=z,c=str(c),c_derivative=str(cp),ordinary_PD_differential_compatible=cp==0,extra_degree1_relation=str(residual)+' dt',extra_degree2_relation=str(residual)+' dt wedge dd',exact_module_presentation='Omega_PD^1=(B dt directsum B dd)/(cprime(t)d18 dt); Omega_PD^2=B dt wedge dd/(cprime(t)d18 dt wedge dd)',PD_filtration={'J1':'(d9)','J2':'(d18)','J3':'('+str(c*d**18)+')','J4':'0'},Frobenius_kills_J=True,filtration_guard='All c have the same underlying Frobenius annihilating J, while J^[3] varies. Underlying Frobenius alone does not recover the chosen PD filtration.',ordinary_compatibility_criterion='c(t) belongs to F3[t^3]',identity_map_c_to_zero_is_PD=bool(c==0),identity_map_c_to_other='identity underlying-ring map preserves the chosen gamma3 exactly iff c equals other modulo annihilator d18; for c(t) this is literal polynomial equality',changed_coefficient_controls=samples,source='Stacks07GK PD axioms and Stacks07HQ universal PD derivation and divided-power filtration, independently applied to the pinned actual family',remaining='This is a classical PD de Rham quotient, not the universal PD envelope or a derived crystalline/Nygaard/solid comparison; positive Witt V kernel remains.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
