from sage.all import *
from pathlib import Path
import json,itertools
P=Path(__file__).parent;out={}
# Blow up the base origin, take strict transform by saturation of exceptional parameter.
R=PolynomialRing(QQ,names=('s','t','u','v','X','Y','W','a','b'));s,t,u,v,X,Y,W,a,b=R.gens()
old=s**6*Y**2*W-t**6*X**3-a*s**4*t**6*X*W**2-b*s**6*t**6*W**3
F=u**6*Y**2*W-X**3-a*t**4*u**4*X*W**2-b*t**6*u**6*W**3
G=Y**2*W-v**6*X**3-a*s**4*v**6*X*W**2-b*s**6*v**6*W**3
assert old(s=t*u)==t**6*F and old(t=s*v)==s**6*G
assert F(t=0,u=0)==-X**3 and G(s=0,v=0)==Y**2*W
out['flat_modified_rees']=dict(base='Bl_(0,0) A2_(s,t)',chart_s_eq_tu=str(F),chart_t_eq_sv=str(G),flatness='Every fibre is a nonzero homogeneous cubic: coefficients -1 of X^3 in firstchart and1 ofY^2W insecond. Relative Cartier hypersurface inP2 with constantdegree3 Hilbertpolynomial3n is flat.',projective=True,saturated_exceptional_factor=6,exceptional_generic_fibre='cuspidal cubic; normalizationP1; H1=0',special_fibres=['triplelineX=0','doublelineY=0 pluslineW=0'],all_central_fibres_integral=False,elliptic_response_recovered=False,log_canonical_degree_with_one_puncture=1,original_logCY_model=False)
# Actual equivariant stable sheaves and a genuine separating wall.
out['separating_theta']=dict(curve='C=E union_(O=O) E, E:y2=x3-x overC; constantfamily',invariant_polarization=[0,0],stable_multidegree=[0,0],rigidified_gluing='(L1,L2) rigidified atO; identifyfibres by1',graph_stabilizer='C2 acts byswap(L1,L2), lift squaredidentity',theta_line='pr1*O_E(O) tensorpr2*O_E(O) onJacE×E',theta_divisor='E×{O}+{O}×E',theta_squared=2,actual_swap_equivariant=True,wall='phi1=1/2,phi2=-1/2',changed_polarization=['3/4','-3/4'],changed_stable_multidegree=[1,-1],changed_family='(L1(O),L2(-O)), rigidifyagainandglue; movesJ0×J0 toJ1×J-1',nonseparating_theta_pairing_not_claimed=True)
# Full nilpotent extension complex: a cohomologically invisible nonnullhomotopic map.
p=3;n=3;k=2;D=matrix(GF(p),n,n,{(i+k,i):1 for i in range(n-k)});I=identity_matrix(GF(p),n);Z=zero_matrix(GF(p),n)
F0=I+D;F1=I;assert D*F0==F1*D and F0.is_invertible()
K=D.right_kernel_matrix().transpose();assert (F0-I)*K==0
assert F1-I==0
# R-linear homotopies multiply by h; dh=hd, hence their two endchanges must be equal.
assert F0-I != F1-I
out['nilpotent_ghost']=dict(ring='F3[e]/e^3',complex='R --e^2--> R in degrees-1,0',differential=[list(map(int,r))for r in D.rows()],comparison_degree_minus1=[list(map(int,r))for r in F0.rows()],comparison_degree0=[list(map(int,r))for r in F1.rows()],kernel_basis=[list(map(int,r))for r in K.rows()],kernel_dimension=2,cokernel_dimension=2,induced_kernel_identity=True,induced_cokernel_identity=True,actual_chain_isomorphism=True,homotopic_to_identity=False,proof='Every R-linear homotopyh has endpointchanges(h e2,e2 h), equal becauseRcommutative. The comparison changes(e2,0), unequal.',ghost_square_zero=True,retained_parallel_choices=3,original_native_comparison_supplied=False)
# Changed nonreduced implicit recursion; coefficient-correct Kummer target.
F=GF(4,'a');T=PolynomialRing(F,'e');e=T.gen();Q=T.quotient(e**2,'eps');eps=Q.gen();PS=PowerSeriesRing(Q,'x',default_prec=13);x=PS.gen();rhs=x+eps*x*x;y=PS(0)
for j in range(13):y=(rhs-y**3).add_bigoh(13)
assert (y+y**3-rhs).is_zero()
km=[]
for baseq,ambientq,exp in [(4,64,7),(16,4096,91)]:
 L=GF(ambientq,'b');beta=L.multiplicative_generator()**exp;a=beta**3
 assert a**baseq==a and beta**baseq/beta==a**((baseq-1)//3)
 assert a**((baseq-1)//3)!=1
 km.append(dict(base=baseq,splitting_field=ambientq,base_generator_order=int(a.multiplicative_order()),root_order=int(beta.multiplicative_order()),kummer_generator=str(a),root=str(beta),relative_Frobenius_cocycle=str(beta**baseq/beta),cocycle_order=3,absolute_Frobenius2_on_K1mod3=2,etale_Kummer_H1_rank_over_F3=1))
out['positive_characteristic']=dict(coefficient_ring='F4[eps]/eps^2',equation='Y+Y^3=X+eps X^2',series=str(y),order=12,derivative_at_constant_zero=1,critical_constant_one_equation='Z^2+Z^3=X+eps X^2; Xcoefficient0=1impossible',kummer=km,map='K1(Fq)/3=Fq*/(Fq*)^3 -> H1_et(Fq,mu3), a maps to torsorT^3=a',relative_differentials_over_F2_zero=True,nonzero_etale_class_not_deRham=True,real_EML_adapter_claimed=False)
# Concrete compact ball quotient input for CM15, not a nonzero theta cup.
K=CyclotomicField(15);z=K.gen();t=z+z**-1;c=3-2*t;RRR=RealIntervalField(100);signs=[]
for a in (1,2,4,7):
 v=RRR(3)-4*(2*RRR.pi()*a/15).cos();assert not v.contains_zero();signs.append(dict(embedding=a,value=str(v),sign=-1 if v<0 else 1))
assert [r['sign']for r in signs]==[-1,1,1,1]
out['CM15_actual_global_candidate']=dict(field='E=Q(zeta15),F=E+',V='diag(1,1,3-2(zeta15+zeta15^-1))',signature_rows=signs,lattice='O_E^3',group='SU(V)',principal_level=3,quotient='Gamma(3)\\B2',compactness='Definite at3realplaces=>Eanisotropic; arithmeticcocompactnessimport.',torsionfree='Restrictionofscalars realizesGamma(3) inprincipallevel3 ofGL24(Z); Minkowskitorsionlemma.',Schwartz_candidate='Characteristicfunctionofhat(O_E^3 tensor_OE M) forchosenintegralmultiplicitylatticeM',multiplicity_plane_not_fixed_by_this_V=True,full_Weil_stabilizer_not_computed=True,nonzero_theta_cup=False,rational_H1_maps=False,index625_and_isogeny2025_retained=True)
(P/'new-small-receivers-v1.json').write_text(json.dumps(dict(rows=out,automatic_promotions=0),indent=2,default=int));print('PASS',list(out))
