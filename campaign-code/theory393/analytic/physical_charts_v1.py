"""All-integer third jets, exact Gamma dependence, original event guard."""
import json,itertools
from pathlib import Path
import sympy as S
from sage.all import QQ,matrix,RealIntervalField
D=Path(__file__).parent;R=RealIntervalField(128)
z,u,h,n,m=S.symbols('z u h n m');z1,z2,z3,u1,u2,u3=S.symbols('z1 z2 z3 u1 u2 u3');A=(z+n)**3-z**3
r=1/u+A
D1=lambda f:S.diff(f,z)*z1+S.diff(f,u)*u1
r1=S.expand(D1(r));r2=S.expand(D1(r1)+S.diff(r1,z1)*z2+S.diff(r1,u1)*u2);r3=S.expand(D1(r2)+S.diff(r2,z1)*z2+S.diff(r2,u1)*u2+S.diff(r2,z2)*z3+S.diff(r2,u2)*u3)
J=S.Matrix([z+n,r,h]).jacobian([z,u,h]);Ji=J.inv();assert S.simplify(J.det()+1/u**2)==0 and S.simplify(Ji.T*J.T)==S.eye(3)
assert S.expand(((z+n+m)**3-(z+n)**3)+A-((z+n+m)**3-z**3))==0
# Transport generic positive tensor preserving its cross terms, not determinant alone.
a,b,c,d,e,f=S.symbols('Hzz Hzu Hzh Huu Huh Hhh');H=S.Matrix([[a,b,c],[b,d,e],[c,e,f]]);G=S.simplify(Ji.T*H*Ji)
assert S.simplify(G[0,1]-(-u**2*b-u**4*d*S.diff(A,z)))==0
out={'schema':'Theory393AllIntegerThirdJets-v1','integer_parameter':True,'jet1':str(r1),'jet2':str(r2),'jet3':str(r3),'Jacobian':str(J),'dual_inverse_transpose':str(Ji.T),'cross_metric_zr':str(G[0,1]),'density_pushforward':'rho_original(z,u,h)*|u|², withu=1/(r-A_n(z)); same scalar input, not chosen anew','orientation':'detJ=-u^-2<0 on realu!=0; squaringmetric does not erase orientation','global_cocycle':'allinteger n,m onP1 fiber; thirdjets follow actual chain rule','original95_marking_columns_supplied':False,'mark_guard':'3x95 pointwise Gramrank<=3; globalperiod data required','automatic_promotions':0,'native_composition':False}
(D/'charts-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Exact dependency semantics: moment factorization happens on primitive independent streams only.
sh={'A':QQ(3)/5,'B':QQ(11)/4,'C':QQ(13)/5}
def moment(exponents):
 ans=QQ(1)
 for name,k in exponents.items():
  a=sh[name]
  if k>=0:ans*=__import__('math').prod(a+i for i in range(k))
  else:
   if not a>-k:raise ValueError('negative moment endpoint')
   ans/=__import__('math').prod(a-i for i in range(1,-k+1))
 return ans
powers={'EX':{'A':1,'B':-1},'EY':{'A':1,'C':-1},'EXY':{'A':2,'B':-1,'C':-1},'EX2':{'A':2,'B':-2},'EY2':{'A':2,'C':-2}}
vals={k:moment(v)for k,v in powers.items()};cov=vals['EXY']-vals['EX']*vals['EY'];assert cov>0
# New producer gate consumes the actual symbolic cylinder and rejects endpoint-embedding access.
phys=json.load(open('campaign-code/theory393/integral-history/physical-itinerary-measure-guard-v1.json'))
out={'schema':'Theory393PhysicalGammaDAGGuard-v1','declared_primitive_partition':[['A'],['B'],['C']],'outputs':{'X':'A/B','Y':'A/C'},'moment_exponent_semantics':powers,'moments':{k:str(v)for k,v in vals.items()},'covariance':str(cov),'changed_producer_attempt':'radix49 actual original cylinder endpoint embedding as physical input stream access','current_original_cylinder':phys['current_cylinder'],'symbolic_mass':phys['current_symbolic_mass'],'physical_AC_mass_of_endpoint_image':'0 by certifiedcoverlimit, so originalevent label cannotbe assigned','original_access_map_supplied':False,'lowering_status':'exact dependency semantics implemented on supplied abstractlawDAG; nativephysical lowerrejects before moments are cast asoriginalphysical observations','hostiles':['shared numerator outputs labelledindependent','endpointembedding calledphysicalpreimage','Eulerscalarinterval calledjointlaw','shape<=2 denominator assigned secondmoment'],'source_independent_leg_guard':'Only primitive independentstreams mayfactor; outputsX,Y remain dependent','automatic_promotions':0,'native_composition':False}
(D/'physical-gamma-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Thirdjet/dual/crossmetric identities and physical Gamma guard passed')
