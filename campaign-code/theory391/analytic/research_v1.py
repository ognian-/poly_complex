"""Theory391 exact analytic constructions. Advisory only, no atlas mutations."""
import json,sys,math,itertools
from pathlib import Path
import sympy as S
from sage.all import QQ,ZZ,matrix,vector,RealIntervalField,RealBallField,ComplexBallField,identity_matrix
R=RealIntervalField(192); B=RealBallField(192); C=ComplexBallField(192)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def pb():
 P=matrix(QQ,[[QQ(2)/3,QQ(1)/3],[QQ(2)/5,QQ(3)/5]]);pi=vector(QQ,[QQ(3)/7,QQ(4)/7]);stat=vector(QQ,[QQ(6)/11,QQ(5)/11]);assert stat*P==stat
 entropy=-sum(R(stat[i]*P[i,j])*R(P[i,j]).log()for i in range(2)for j in range(2));rows=[]
 for q in [QQ(101)/100,QQ(1001)/1000,QQ(10001)/10000]:
  Q=matrix(R,[[R(x)**q for x in row]for row in P]);res=(identity_matrix(R,2)-Q).inverse();v=vector(R,[R(x)**q for x in pi]);den=1+(v*res*vector(R,[1,1]))
  rr=[]
  for w in [(0,),(1,),(0,1),(1,0,1)]:
   mu=pi[w[0]]*math.prod(P[w[i-1],w[i]]for i in range(1,len(w)));num=R(mu)**q*(res*vector(R,[1,1]))[w[-1]];rr.append({'word':list(w),'mu':str(mu),'zeta_ratio':enc(num/den)})
  rows.append({'q':str(q),'ratios':rr})
 eig=[]
 for depth in range(3):
  for pref in itertools.product(range(2),repeat=depth):
   mu=QQ(1)if not pref else pi[pref[0]]*math.prod(P[pref[i-1],pref[i]]for i in range(1,depth));ps=list(pi)if not pref else list(P[pref[-1]]);lam=mu**(-4)/(ps[0]*ps[1])
   for a in range(depth):
    aa=pref[:a];ma=QQ(1)if not aa else pi[aa[0]]*math.prod(P[aa[i-1],aa[i]]for i in range(1,len(aa)));child=pref[:a+1];mc=pi[child[0]]*math.prod(P[child[i-1],child[i]]for i in range(1,len(child)));lam+=ma**(-3)/mc
   eig.append({'vertex':''.join(map(str,pref)),'mass':str(mu),'diameter':str(mu**2),'PB_lambda':str(lam)})
 assert eig[1]['PB_lambda']!=eig[2]['PB_lambda']
 return dict(canonical_state='mu exactly by Perron residue, proof in primary-proofs',dimension='1/2',diameter='mu(v)^2',entropy_rate=enc(entropy),zeta_checks=rows,PB_eigenvalues=eig,same_16k_spectrum=False,M81_finite_stage_obstruction='81 does not divide 2^N for any N; no unital star embedding into M_(2^N)',full_hyperfinite_embedding='Abstract M81 embeddings exist in a II1 factor, but this gives no expectation/generator-compatible embedding into the specified filtration')
def gamma():
 t,z=S.symbols('t z');N=5;rs=[None]+[S.Rational((-1)**(j+1)*math.factorial(2*j),2*j)*S.Rational(4,3)**j for j in range(1,N+1)];cs=[S.Integer(1)]
 for n in range(1,N+1):cs.append(S.expand(-t*sum(j*rs[j]*cs[n-j]for j in range(1,n+1))/n))
 series=S.series(S.exp(-t*sum(rs[j]*z**j for j in range(1,4))),z,0,4).removeO();assert all(S.expand(series.coeff(z,n)-cs[n])==0 for n in range(4))
 a=R(4).log();c=R(B.euler_constant())+R(QQ(3)/4).log()/2;res=[]
 for branch,b,d,tc in [('classical',2,1,QQ(1)/2),('matrix',4,3,QQ(1))]:
  for n in range(4):
   tm=tc-2*n;coef=R(QQ(str(cs[n].subs(t,S.Rational(str(tm))))));rr=R(QQ(d)/b)*(-c*tm).exp()*coef/a;res.append({'branch':branch,'horizontal_level':n,'real_pole':str(tm),'real_residue':enc(rr),'all_vertical_residues':'(d/b)*exp(-c*t_nm)*C_n(t_nm)/log4, t_nm=tc-2n+2*pi*i*m/log4; cancellations only when C_n vanishes'})
 return dict(r_coefficients=[str(v)for v in rs[1:]],exp_coefficients=[str(v)for v in cs],residues=res,remainder_bound='|r(lambda)-sum_(j=1)^N r_j lambda^-j| <= (2N+2)!/(2(N+1))*(4/(3lambda))^(N+1), lambda>0',full_meromorphic_continuation=True,representation='Finite complex-Gamma pole factors plus an explicit normally convergent correction in each enlarged half-plane; compatible N-dependent representations give entire meromorphic continuation. No unqualified infinite sum of factorial asymptotic coefficients.',finite_FoxH_identity=False,hostile='The formal factorial series has radius0: adjacent |r_(j+1)/r_j| grows ~16j²/3.')
def roos():
 rows=[]
 for r in [3,4]:
  for n in [2,4,7]:
   mod=3**n;N=(n+min(r-1,2)-1)//min(r-1,2);es=[r-(h%2)for h in range(20)];ys=[(7*h*h+3*h+1)%mod for h in range(20)];xs=[]
   for h in range(10):
    val=0;co=1
    for k in range(N+1):val+=co*ys[h+k];co*=3**es[h+k]
    xs.append(val%mod)
   assert all((xs[h]-3**es[h]*xs[h+1]-ys[h])%mod==0 for h in range(9));rows.append(dict(r=r,modulus=mod,terms=N+1,solution_prefix=xs))
 return dict(modular_checks=rows,compact_sections='C(S,Z3) for each compact profinite S; uniform p-adic norm',inverse='x_h=sum_(k>=0)3^(e_h+...+e_(h+k-1))*y_(h+k), e_h>=2',tail='remainder after k=K divisible by3^(2K), uniformly in h,S,cohomological degree and scalar index',scalar='P^(-k)=direct_sum_(j>=0) Z3 for every k>=0, zero differential; genuinely infinite rank in every nonpositive degree',term_defect='Completion of M tensor product_h Z3 is uniform-c0 in j across h; product_h completion(M) is pointwise-c0. Diagonal unit a_hj=1_(h=j) survives their quotient modulo every3^n.',row_cone='Despite nonzero term quotient, 1-T has the same uniformly convergent inverse on uniform-c0, pointwise-c0 and their quotient. This specialized row comparison cone is acyclic.',original_total_Bhat_closed=False,Ainf_product_exchange_proved=False)
def physical():
 # Positive density from H=I+Re(aa*), ||a||²<=3/61², so 1<=mu<=1+3/61².
 bound=1+QQ(3)/61**2;N=28;K=8;bad=QQ(2)*(2**K-1)*bound/(2**N)
 return dict(density_ratio_upper=str(bound),actual_coordinate_itinerary='i_n(s1)=floor(2^n*s1)-2*floor(2^(n-1)*s1), outside dyadic null set; s1=sum i_n/2^n',conditional_decoder='U=F_E(sum i_n/2^n), E={s0<4/9,s2>=4/9}, same original geometric density',prefix_bits=N,extracted_bits=K,finite_prefix_ambiguity_mass_upper=str(bad),bound_derivation='F_E derivative in [1/M,M], M=3724/3721. A prefix cell has width2^-N; each dyadic U threshold has ambiguous mass <=2 M 2^-N; union over2^K-1 cuts.',exact_word_probability='2^-K for every word under mu conditioned on E, by PIT. Disjoint digit subsequences give independent uniform streams as measurable functions of the same continuous coordinate.',original_TM_itinerary_identified=False,preserved_state='mu conditioned on E; unconditional state retains P(E) and complementary branch, not iid20/81',smooth_intertwiner_obstruction='The decoder is measurable; bit extraction is discontinuous and does not preserve smooth generator core or physical force. A deterministic first-order recorder still has rank0 carré.')
def resolvent():
 return dict(theta='3*pi/4',complete_infinity_constant='sqrt(2)',operator='Both original A and Psi(A), every finite matrix amplification',proof='For Re(z)<0, (z-B)^-1=-integral_0^infty exp(tz) exp(-tB)dt weak-star. Markov complete contraction gives ||zR||cb<=|z|/(-Re z)<=sqrt2 outside sector3pi/4.',new_element='g=(1+Psi(A))^-1 cos(u1); ||g||infty<=1, ||Psi(A)g||infty<=2, g nonconstant',source_analyticity=False,remaining='A sector angle strictly below pi/2 with uniform infinity/complete bounds; source analyticity cannot follow from this half-plane bound.',Clifford_repair='Preserving full ancilla with J_s=P_s tensor id and R=id gives convergence for smooth matrix-valued core, including traceless constants, but is an endomorphism of the original amplified algebra, not a finite Clifford approximation or source Dirac intertwiner.',ordered_adjoint='Riesz factor adjoint remains -E T Pi; modular compatibility must be supplied.')
def cusp():
 vals=[]
 for p in [QQ(5)/2,QQ(3)]:
  for N in [60,120,240]:
   lo=R(N)/6;hi=R(N)/3;v=(hi.log()-lo.log())if p==3 else (hi**(3-p)-lo**(3-p))/(3-p);vals.append({'p':str(p),'N':N,'integral_without_positive_geometric_constant':enc(v)})
 return dict(receiver='Original smooth uniformly elliptic torus heat, literal R=sigma+epsilon(E04+E40), sigma=I3/3 tensor diag(1/6,1/3,1/2),0<epsilon<=1/144; critical one-coordinate cusp f(r)=1/[r log(1/r)^p] capped at r=exp(-N),2<p<=3',schedule='delta_N=exp(-N/3)',lower_bound='I_(s<delta_N)(rho_N)>=c integral_(N/6)^(N/3) m^(2-p) dm, c>0 independent ofN after fixed local chart and largeN',p3='c log2 >0',p_lt3='c [(1/3)^(3-p)-(1/6)^(3-p)] N^(3-p)/(3-p)',normalization='Cusp L1 normalizers stay bounded above/below; No-deck component has rho(x)=f(x)R and rho(y)=f(y)R, so logarithm difference is exactly scalar despite noncommuting reference.',initial_uniform_integrability=False,time_integrated_entropy_chain_rule_decided=False,checks=vals,proof_dependency='Local positive Gaussian lower bound for the actual smooth uniformly elliptic heat kernel, and actual Levy density >=c/s for s<=1. This is a written analytic proof, not a finite numerical heat-kernel certificate.')
def cir():
 z=S.symbols('z',positive=True);Bv=S.Rational(3);h=(Bv-z)/(Bv*z);dr=S.simplify(2/z+2*S.diff(h,z)/h);assert S.simplify(dr+2/(3-z))==0
 # exact expected absorbing0 probability using killed interval flux expansion; eventual0=1
 return dict(upper_boundary='B=3',original_A='3/2,b0',limiting_conditioned_generator='dzz-2/(3-z) dz',absorbing_atom='1-integral_0^3 (3-w)/(3-z) k_D(t,z,w)dw at0',lower_exit_mass='h_a(z)=a(3-z)/(z(3-a)); physical original probability tends0 linearly in a',time_change='For original clock ds=dt/z², conditioned paths reaching0 take infinite s; at each finite s the absorbing atom disappears under inverse time-change. Thus clock-before-limit and physical-time absorbing kernel are different measures.',explicit_changed_start='z=1, lower-exit mass=2a/(3-a)',source_excursion_normalization='Mass/a tends2/3 atz1; any finite excursion law must record this renormalization.',not_original_clock_identification=True)
def geometric_maps():
 n=3;P=matrix(QQ,[[1,2,0],[0,1,1],[1,0,2]]);assert P.det()==4
 return dict(contact_map_attempt='Integer toral cover diag(2,1) on the abelian toral sector multiplies kx frequency by2; first toral modes split4 and1, so no single clock rescales both. Central Heisenberg cover scales both horizontal frequencies n and central n²; it is a different map.',toral_hostile={'(1,0)':4,'(0,1)':1},Robin_product='h(x)h(y) conjugates shifted two-dimensional Robin Laplacian to the weighted Neumann product with shift2*pi²/9 and stateh(x)²h(y)²dxdy. This actual domain map cannot preserve contact central multiplicities.',heisenberg_original_attempt='Central-coordinate forgetful torus projection kills all central m!=0, including a retained mode m=n². It cannot be a faithful/state-unitary original central-mode adapter.',retained_cover={'n':n,'mprime':18,'jprime':9,'target_m':2,'target_j':1,'coefficient':'1/sqrt3'},killed_cover={'mprime':19,'jprime':9,'coefficient':0},pseudo_signature_hostile='With timelike center the central term is negative quadratic in m and dominates positive oscillator O(|m|), yielding unbounded-below spectrum; exp(-tA) cannot be a bounded conservative positive heat semigroup for t>0.')
RUN={'pb':pb,'gamma':gamma,'roos':roos,'physical':physical,'resolvent':resolvent,'cusp':cusp,'cir':cir,'maps':geometric_maps}
if __name__=='__main__':
 out=RUN[sys.argv[1]]();out.update(automatic_promotions=0,native_composition=False,authority='advisory-written-proof-and-local-computation');print(json.dumps(out,indent=2,default=str))
