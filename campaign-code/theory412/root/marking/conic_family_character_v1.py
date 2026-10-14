"""Order12 character of the actual original odd-sextic family."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
K=CyclotomicField(12);zeta=K.gen();ii=zeta**3
R=PolynomialRing(K,names=('t','u','z','V','a'));t,u,z,V,a=R.gens()
P=t*z*(t*t-z*z)*(t*t-a*a*z*z);F=V*V+u**6-P
assert F(t=-t,u=zeta*u,V=ii*V)==-F
assert (-zeta)/ii==zeta**4
rows=[];traces=[22]
for k in range(1,12):
 alpha=(-1)**k;beta=zeta**k;gamma=ii**k
 assert F(t=alpha*t,u=beta*u,V=gamma*V)==(-1)**k*F
 # Every u!=0 fixed point has t=z=0: neither other base eigenvalue equals beta.
 assert beta!=1 and beta!=alpha and gamma==beta**3
 u_axis_points=2
 if k%2:
  # On u=0 only t-axis and z-axis are projectively fixed, both have V=0.
  assert gamma!=1 and gamma!=alpha**3
  base=dict(kind='two_axis_branch_points',points=2,euler=2)
 elif gamma==1:
  # Entire smooth double cover of P1 branched at six distinct points.
  base=dict(kind='genus2_curve_u_zero',genus=2,euler=-2)
 else:
  assert gamma==-1
  base=dict(kind='six_branch_points_u_V_zero',points=6,euler=6)
 euler=base['euler']+u_axis_points;trace=euler-2;traces.append(trace)
 rows.append(dict(power=k,order=int(12//gcd(12,k)),base_fixed_locus=base,u_axis_points=u_axis_points,fixed_euler=euler,H2_trace=trace))
ds=[1,2,3,4,6,12]
ram=lambda d,k:sum(moebius(d//g)*g for g in divisors(gcd(d,k)))
A=matrix(QQ,[[ram(d,k)for d in ds]for k in range(12)])
m=A.solve_right(vector(QQ,traces));assert A*m==vector(QQ,traces) and list(m)==[4,2,2,0,2,2]
assert sum(euler_phi(d)*c for d,c in zip(ds,m))==22
assert euler_phi(3)*m[2]==4
# Polynomial CRT projector onto the only rational character containing H20.
Q=PolynomialRing(QQ,'X');X=Q.gen();phi=Q(cyclotomic_polynomial(3));other=(X**12-1)//phi
projector=(other*other.inverse_mod(phi))%(X**12-1)
assert (projector**2-projector)%(X**12-1)==0
assert projector%phi==1 and projector%other==0
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
pins=[pin('campaign-code/theory398/root/mathematical-adjudication-v2.md'),pin('campaign-code/theory398/geometry/geometry-derivations-v1.md'),pin('campaign-code/theory411/root/marking/joint-conic-family-output-v1.json')]
targets=[]
for n in [0,1]:
 p=f'campaign-code/theory410/root/marking/retained-target-{n}-actual-output-v1.json';d=json.load(open(p));assert d['smooth_conic'] and d['prime_saturated_multiplicity_one'] and d['degree']==2 and d['self_intersection']==-2
 pins.append(pin(p));targets.append(dict(target_index=n,original_integral22=d['original22'],degree=2,square=-2,line_bundle_cohomology=[1,0,0],local_algebraic_continuation=True,all_order_original_a_lift=True))
out=dict(schema='Theory412OriginalFamilyCharacterAndConicLift-v1',status='PASS',automatic_promotions=0,
 family='S_a: V^2+u^6=t*z*(t^2-z^2)*(t^2-a^2*z^2), a != 0,1,-1, characteristic0',
 automorphism='sigma(t,u,z,V)=(-t,zeta12*u,z,i*V)',H20_character='zeta12^4=zeta3',
 fixed_loci=rows,H2_traces=traces,cyclotomic_multiplicities={str(d):int(c)for d,c in zip(ds,m)},
 Phi3_dimension=4,always_Hodge_complement_rank=18,Phi3_rational_projector=str(projector),
 projector_denominator=int(lcm(c.denominator()for c in projector.list())),
 fixed_a2_Picard_rank=18,Picard_rank_authority='Previously root-adjudicated398 theorem; not inferred from a lower bound or rerun as new credit',
 conclusion='The actual two retained conic classes lie in the rank18 flat non-Phi3 part and remain(1,1); they have unique smooth conic lifts on an etale neighborhood of a=2.',
 targets=targets,source_pins=pins,
 hostile_excluded_parameters=['0','1','-1'],
 authority='Exact automorphism/character computation plus written Hodge and line-bundle deformation proof; not formal Lean',
 limits=['No global single-valued section, braid monodromy or descent to the original coefficient field.','No completed relative18/special84/original134 marking comparison.','The rational projector is not asserted integral.','Finite jets are supporting computations, not the reason for all-order continuation.'])
(D/'original-family-character-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS H2 character',list(m),'all-order conic lift requires written proof')
