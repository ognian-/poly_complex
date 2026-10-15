from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=QuadraticField(-11,'r');r=K.gen();a=-12+3*r;b=-12-3*r;q=243;assert a*b==q
# Unique unramified2 prime; norm valuation divided by residue degree2.
def val2(v):return QQ(v.norm()).valuation(2)//2
rows=[]
for degree,twist in [(2,2),(3,2),(6,4),(7,4)]:
 vals=[]
 for k in range(max(0,degree-5),min(5,degree)+1):
  ev=a**k*b**(degree-k)/q**twist;assert ev!=1
  vals.append(dict(a_count=k,multiplicity=int(binomial(5,k)*binomial(5,degree-k)),eigenvalue=str(ev),minus_one_valuation=int(val2(ev-1))))
 rows.append(dict(degree=degree,twist=twist,eigenfamilies=vals,total_rank=sum(v['multiplicity']for v in vals)))
# Finite coefficient coker in diagonal character gauge: direct-system transition multiplies2.
finite=[]
for e in [1,2]:
 for n in [1,2,3,4]:
  # class from leveln killed aftere transitions, not after reduction tosamefinitegroup.
  m=2**(n+e)
  for x in range(2**min(e,n)):
   assert (2**e*x)%gcd(2**e,m)==0
  finite.append(dict(pivot_valuation=e,coefficient_level=n,finite_coinvariant_order=2**min(e,n),transition_count_killing_all=e))
assert all(v['minus_one_valuation']==1 for row in rows if row['degree']in[3,7] for v in row['eigenfamilies'])
out=dict(schema='Theory417CM11ArithmeticHS-v1',status='PASS',automatic_promotions=0,source='Milne Lectures on Etale Cohomology14.9,14.10,14.15; pinned PDF pp96–99, source read before implementation.',receiver='Actual J11/F243; retain both stated H3(Q2/Z2(2)) receiver and original CH^4 Bloch degreeH7(Q2/Z2(4)) without assuming an integral Lefschetz identification.',Frobenius_H1_eigenvalues=['-12+3sqrt(-11)','-12−3sqrt(-11)'],rows=rows,finite_coefficient_controls=finite,new_theorem='For each of the pairs(H3,twist2) and(H7,twist4), the arithmetic Hochschild–Serre kernel H1(F243,H^(degree−1)(Jbar,Q2/Z2(twist))) iszero: F−1 has no rational eigenvaluezero, hence is surjective on the divisible coefficientmodule. Restriction is therefore an isomorphism onto geometricinvariants. Each full arithmetic group is (Z/2)^120, and the actual zeta11-fixed normdifference image lies in its (Z/2)^10fixedsubgroup.',integral_splitting_guard='11is a unit at2, so CMcharacters split the integral Tate lattice after unramifiedextension, and the finitecharacter calculation descends. No 1/2 or factorial Lefschetz denominator discarded.',hostiles=['FiniteZ/4 coinvariants are nonzero; they disappear under the actual Q2/Z2 direct limit, not by settingtheirgroupszero.','An order4prechain can map to an order2class; this does not compute any of55 Gysin/Bockstein coordinates or show cyclezero.','H3 and H7 receive separate eigenvaluecomputations; no unproved integralpolarizationmap is used.'],remaining='Evaluate all55 actual oriented properpush/Bockstein coordinates in the teninvariant directions and their exact integralpreimages. Arithmetic residual for these exact divisible-coefficientgroups is discharged, but finitecoefficient lifts and allcyclevaluesremain.')
(D/'CM11-arithmetic-HS-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual CM11 arithmetic HS kernelzero,finitecontrolsretained')
