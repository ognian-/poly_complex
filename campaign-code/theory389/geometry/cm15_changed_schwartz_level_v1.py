"""Actual CM15 common matrix receiver for the changed N=101 odd Schwartz input.
This computes all 72 OE-linear action coefficients, not a CRT surrogate.
The actual unitary/standard metaplectic splitting comparison remains explicit.
"""
from sage.all import *
from pathlib import Path
import json,gzip,time
P=Path(__file__).parent;t0=time.time();old=json.load(gzip.open('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz'));chart=json.load(open('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json'));grad=json.load(open('campaign-code/theory387/geometry/CM15-actual-gradient-tail-v1.json'))
E=CyclotomicField(15);z=E.gen();C=matrix(QQ,chart['reference_chart']['matrix']);I=identity_matrix(QQ,48);trans=[I]+[matrix(QQ,s['transport_matrix']) for s in old['switches']];charts=[S.inverse()*C for S in trans];inverses=[B.inverse() for B in charts];rows=[];D=ZZ(1)
for i in range(3):
 for j in range(3):
  for k in range(8):
   mul=matrix(QQ,8,8,lambda a,b:(z**(k+b)).vector()[a]);R=zero_matrix(QQ,48)
   for w in range(2):R[8*(2*i+w):8*(2*i+w+1),8*(2*j+w):8*(2*j+w+1)]=mul
   ds=[(B*R*Bi).denominator()for B,Bi in zip(charts,inverses)];D=lcm([D]+ds);rows.append({'i':i,'j':j,'z_power':k,'chart_denominators':list(map(int,ds))})
N=ZZ(grad['chosen_period']);assert N==101
# m^2 suffices for lower/upper chirps on support Zhat / Fourier support m^-1Zhat.
# Include source principal3 and level29 to retain its nonsplit local phase input.
M=8*N*N;native=lcm([3,29,D*M]);old_bound=ZZ(chart['source_principal3_deepening'])*N*N*29;assert old_bound%native==0
for r in rows:assert all(native%(M*d)==0 for d in r['chart_denominators'])
# A genuine local SU(V) element at every required place, using equal first two norms.
# This is a local p-adic witness; it is not an OE-integral global arithmetic generator.
a=(1-native**2)/(1+native**2);b=2*native/(1+native**2);G=matrix(E,[[a,b,0],[-b,a,0],[0,0,1]]);hv=diagonal_matrix(E,[2,2,3-2*(z+z**-1)]);assert G.transpose()*hv*G==hv and G.det()==1
R=zero_matrix(QQ,48)
for i in range(3):
 for j in range(3):
  mul=matrix(QQ,8,8,lambda a,b:(G[i,j]*z**b).vector()[a])
  for w in range(2):R[8*(2*i+w):8*(2*i+w+1),8*(2*j+w):8*(2*j+w+1)]=mul
places=sorted(set([2,3,5,29,31,101]+list(native.prime_divisors())));local=[]
for p in places:
 vals=[]
 for B,Bi in zip(charts,inverses):
  X=B*R*Bi-I;vals.append(min(x.valuation(p) for x in X.list() if x))
 local.append({'p':int(p),'native_depth':int(native.valuation(p)),'requested_standard_depth':int(M.valuation(p)),'actual_nontrivial_local_SU_chart_depths':list(map(int,vals)),'local_denominator_unit':bool((1+native**2)%p!=0)})
# Independently check the exact chirp guard at 101 on all Fourier residues.
# psi_p(M y^2/2)=1 for y=r/101; weakening 101^2 to101 fails r=1.
assert all((QQ(M)*r*r/(2*N*N)).denominator()%101!=0 for r in range(101))
hostile=QQ(101)/(2*101**2);assert hostile.denominator()%101==0
out={'schema':'Theory389ActualCM15ChangedSchwartzMatrixLevel-v1','automatic_promotions':0,'prior_actual_data_retained':{'V':old['actual_V_form'],'multiplicity_forms':'Both literal rank-two switches and their four CM line factors from the retained Theory374 input; no invented rank-three extension.','nested_lattices':old['multiplicity_common_superlattice']['actual_nesting'],'nesting_index_5':25,'nesting_increment_31':961,'tensor_index':old['multiplicity_common_superlattice']['full_tensor_index_over_standard']},'changed_input':'Actual Theory387 nonzero odd theta-gradient source uses period101, not the earlier spherical/period3 reference.','new_exact_receiver_pass':rows,'minimal_uniform_linear_coefficient_denominator':int(D),'chosen_odd_period':int(N),'sufficient_standard_symplectic_level':int(M),'sufficient_native_OE_matrix_level':int(native),'native_factorization':str(factor(native)),'old_rough_bound_extended_to_changed_input':int(old_bound),'exact_denominator_improvement_factor':int(old_bound/native),'local_actual_SU_witness':{'a':str(a),'b':str(b),'matrix':'[[a,b,0],[-b,a,0],[0,0,1]]','global_integrality_claimed':False,'reason':'Denominator1+native^2 is a unit at the listed places, but may introduce other primes; use only as a local matrix witness.'},'local_depth_checks':local,'standard_Weil_vector_proof':'For each line odd coset function supported in Zp^12 and invariant under101Zp^12, Fourier support lies in101^-1Zp^12. Lower chirps with integral half-quadratic form and upper chirps divisible101^2 act trivially; A=I mod101 preserves each coset. The level8 guard at2 retains the standard theta lift. Apply conjugation through the two exact switch matrices and the reference chart. Gauss elimination inside deep principal Sp congruence reduces to these three actions.','hostiles':['The 101-depth1 upper chirp gives nontrivial phase at Fourier point1/101.','The opposite central lift above identity still negates a nonzero vector.','A local rational SU element is not an OE-integral global arithmetic generator.','Finite Schwartz/H1 gradient data do not identify rational Betti H1 on a common surface.'],'all_four_transformed_inputs_common_matrix_subgroup':True,'common_actual_unitary_Weil_stabilizer_numeric':False,'remaining_scalar_problem':'Compare the actual source unitary splitting with the standard deep theta lift at2,3,5,29,31,101 and any remaining chart bad prime. Their ratio on the common subgroup is a character; congruence matrices alone do not compute it.','new_phase_reduction':'Both actions are genuine representations on their common domain, so their scalar ratio is a character. It is trivial on the commutator subgroup. Thus every product of actual local commutators in the computed common matrix stabilizer fixes the input for the actual unitary action. An explicit open commutator depth or its generators is still needed for a numeric full principal cover.','actual_rational_same_surface_H1_map':False,'next_operand':'Use these actual local congruence depths to compute the scalar character or an open commutator-depth certificate. Then extract a nonzero ordered cup and four rational Betti H1 maps on the one actual surface. Both switches,12 directions, integral5 gluing and target isogeny2025 remain.','seconds':time.time()-t0}
(P/'CM15-actual-changed-Schwartz-level-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',D,native,factor(native),'seconds',time.time()-t0,flush=True)
