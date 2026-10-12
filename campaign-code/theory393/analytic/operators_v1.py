"""Exact changed operator, clock, Clifford and metric guards."""
import json,math,itertools
from pathlib import Path
import sympy as S
from sage.all import QQ,RealIntervalField,matrix,vector,identity_matrix,zero_matrix
D=Path(__file__).parent;R=RealIntervalField(160)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def save(n,o):o.update(automatic_promotions=0,native_composition=False);(D/(n+'-output-v1.json')).write_text(json.dumps(o,indent=2,default=str)+'\n');return o

def sector():
 theta=3*R.pi()/8;small=1/theta.cos()*(24+R.pi()**2*36/48).exp();large=R(1).exp()*R(768)**R(QQ(3)/4)*(1+QQ(32)/3)
 assert small.upper()<10**15 and large.upper()<10000 and theta.cos().lower()>QQ(1)/3 and (R.pi()/8).sin().lower()>QQ(1)/3
 return save('sector',dict(thorin_signed_Levy_TV_upper='2',bounded_remainder_cb_norm_upper='4',bounded_time_radius=6,small_time_bound=enc(small),large_time_kernel_bound=enc(large),complete_sector_bound=10**15,resolvent_sector='pi/4',resolvent_cb_bound=3*10**15,metric_comparison='H in[I,(3724/3721)I], normalized density in[1/M,M]',Nash_constant=1024,amplification_uniform=True,original_E81_core_intertwiner_supplied=False,proof='sector-entropy-proofs-v1.md'))

def cir():
 z,y=S.symbols('z y',positive=True);rp=S.Integer(2);rm=S.Integer(-1);u=z**rp/(3-z);v=(z**rm-3**(rm-rp)*z**rp)/(3-z)
 L=lambda f:S.factor(z*z*(S.diff(f,z,2)-2*S.diff(f,z)/(3-z)))
 assert S.factor(L(u)-2*u)==0 and S.factor(L(v)-2*v)==0
 wr=S.factor((3-z)**2*(S.diff(u,z)*v-u*S.diff(v,z)));assert wr==3
 entrance=S.limit(v,z,3,dir='-');assert entrance==S.Rational(1,3)
 density=S.factor(u.subs(z,y)*entrance/wr*(3-y)**2/y**2);assert S.factor(density-(3-y)/9)==0
 assert S.integrate(density,(y,0,3))==S.Rational(1,2)
 vals=[{'epsilon':str(ep),'entrance_E_exp_minus2_tau':str(S.factor(entrance/v.subs(z,ep)))}for ep in [S.Rational(1,4),S.Rational(1,8),S.Rational(1,16)]]
 return save('cir',dict(entrance='z=3; limit of normalized h-transform with h(z)=3-z; initial excursion orientation must be retained',physical_entrance_kernel='q_t(3,y)=-(3-y)partial_z k_D(t,3,y), plus absorbing atom0',clock='s(t)=integral0^t Z_u^-2 du; inverse finite clock never reaches0',q2_left_solution=str(u),q2_right_solution=str(v),Wronskian=str(wr),entrance_resolvent_density=str(density),entrance_resolvent_mass='1/2=1/q, confirms infinite clock lifetime',hitting_checks=vals,FDD_comparison='For t1<...<tk physical preabsorption law is product of q kernels. Clock FDD uses kernels determined by G_q=u(min)v(max)/sqrt(1+4q) against speed(3-y)^2/y²dy; occupation identity with exp(-q integralZ^-2) proves the pathwise time-change relation.',no_stationary_probability='speed measure infinite at0 is not an obstruction to a probability entrance law at3',original_physical_excursion_identification=False))

def hierarchy():
 # Exact M81 expectation: three M27 blocks amplify the source three M3 blocks.
 n=81;block=27;Z=matrix(QQ,n,n,lambda i,j:QQ((i+2)*(j+3)%11-5)/17);E=lambda X:matrix(QQ,n,n,lambda i,j:X[i,j]if i//block==j//block else 0)
 EZ=E(Z);assert E(EZ)==EZ
 tr=lambda X:sum(X[i,i]for i in range(n))/n
 assert tr(EZ)==tr(Z)
 # Tensor inclusion into M81 tensor M4, expectation is normalized partial trace.
 two=identity_matrix(QQ,4);J=Z.tensor_product(two)
 partial=matrix(QQ,n,n,lambda i,j:sum(J[4*i+k,4*j+k]for k in range(4))/4)
 assert partial==Z
 # The original finite fixed expectation remains an input, not the arbitrary9block example.
 return save('hierarchy',dict(construction='M=M81 tensor R_binary; A=B81 tensorI+I tensor Ltail; J(x)=x tensor1; R=id tensor trtail',original_parameter='B81=(2973/200)(I-E9) tensor idM9 on M9 tensorM9=M81, where E9 is the actual threeM3 block pinching; this is the source fixed-algebra amplification, not an unidentified original angularE81',identities=['RJ=id','R preserves normalized state','AJ=JB81','Psi(A)J=JPsi(B81)','kerA=kerB81 tensor1','E_fixed=E81 tensor trtail'],two_tail_levels=[{'level':1,'detail_dimension':'6561*3','eigenvalues':'Psi(beta_i+16)'},{'level':2,'detail_dimension':'6561*12','eigenvalues':'Psi(beta_i+256)'}],hostile='Psi(beta+16) is not Psi(beta)+Psi(16) for beta>0; strict concavity rejects additive post-subordination spectra',actual_M81_embedding_checked=True,normalized_partial_trace_checked=True,finite_explicit_example={'dimension':81,'block_size':27,'fixed_algebra_dimension':2187,'unamplified_fixed_dimension':27,'purpose':'actual sourceM9 pinching tensorM9; original angularE81 map remains separate'},original_fixed_algebra='source fixed algebra (M3 directsumM3 directsumM3) tensorM9, dimension2187; all27 source zero modes survive ancillary amplification',state_core='algebraic M81 tensor finite tail cylinders is a spectral form/operator core by diagonal truncation',original_B81_identified_with_Psi_geometry=False,source27fixedguard='M9 pinching source fixed algebra dimension27 is distinct from this fullM81 example'))

def contact():
 pi=R.pi();hc=(4-2/pi).sqrt();n=3;m=2;c=QQ(1);tor=[n*n,n*n];target=2*pi*m+4*pi*pi*c*m*m;lift=2*pi*(n*n*m)+4*pi*pi*(c/(n*n))*(n*n*m)**2;assert (lift-9*target).contains_zero()
 return save('contact',dict(changed_metric={'target_horizontal':'1','source_horizontal':'1','target_central':'1','source_central':'1/9','map':'delta3(x,y,z)=(3x,3y,9z)'},toral_factors=tor,central_m2_k0_target=enc(target),central_m18_k0_source=enc(lift),base_laplacian_scale=9,literal_Gamma_guard="Psi(A_source)J=J Psi(9 A_target), which differs from9 J Psi(A_target) because the literal Psi is strictly concave",central_charge_line_bundle='L_m with f(x+1,y)=exp(2pi i m y)f(x,y); pullback L2→L18',actual_graded_receiver='direct sum overm of smoothL_m sections, multiplication addsm; completion gives original positive Heisenberg function algebra',single_charge_RDIC_obstruction='A nonzero-charge line module has no nowhere-zero global unit since c1(L_m)=m. End(L_m) is unital but erases the charged oscillator. Thus a single charged module cannot be cast as the original unital Markov algebra.',retained_coefficients={'source':[18,9],'target':[2,1],'factor':'1/sqrt3'},killed_coefficients={'source':[19,9],'factor':0},normalized_cover_degree=81,normalized_entropy='Normalized Haar pullbackJ preserves matrix relative entropy of simultaneously pulled state/reference. R is the81-fibre average, normalUCP, and RJ=id; Sobolev seam cores pull back.',positive_metric_signature=True,pseudo_hostile='c<0 central term makes spectrum unbounded below; no bounded positive heat',contact_gap_crossing=enc(hc),gap_branches=['2pi+pi²h²','4pi²'],source_derivative_guard='Below crossing derivative2pi²h; above0, crossing notC1. Changed interval[1/2,1] remains on central branch.',Robin_domain='weighted Neumann conjugacy remains separate; no nilmanifold boundary imposed',original_RDIC_map_supplied=False))

def clifford():
 # Clifford multiplication in the actual orthonormal coframe is dimension3.
 I=S.I;g=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.Matrix([[1,0],[0,-1]])]
 assert all(g[i]*g[j]+g[j]*g[i]==(2*S.eye(2)if i==j else S.zeros(2))for i in range(3)for j in range(3))
 return save('clifford',dict(module='full geometric deRham/Clifford module L²(M,Lambda*T*M,mu); smoothed finite range acts by actual multiplication',commutator='[d+d*,M_f]=c(df); for M_n functions max_i||partial_i f||<=||c(df)||<=sqrt3 (sum_i||partial_i f||²)^(1/2)',smoothed_maps='J_h=P_(h²) E_h; R_h averages actualmu cells',actual_adjoint='J_h*=R_h P_(h²); J_h*J_h=R_h P_(2h²) E_h',strict_isometry_defect='||a||²_weight-||J_h a||²_mu >=(1-exp(-2h² lambda1(A)))Var_mu(E_h a)>0 for every nonconstant finitea',gap_lower_bound='lambda1(A)>=M^-2>1/4 by weighted Poincare',algebra_inclusion_obstruction='Every smooth scalar idempotent on connectedM is constant. A nontrivial finite partition algebra cannot inject unital multiplicatively into this smooth scalar algebra; smoothing produces only an operator system.',ordered_Riesz_guard='The source demands algebra inclusionJ withJ*=conditional expectation. R_h P_(h²) is UCP butJ*J!=I, so it is not that expectation.',state_defect=0,complete_returns='O(h), inherited with fixed dimension constants',original_native_Clifford_adapter=False))

if __name__=='__main__':
 import sys;print(json.dumps({'sector':sector,'cir':cir,'hierarchy':hierarchy,'contact':contact,'clifford':clifford}[sys.argv[1]](),indent=2,default=str))
