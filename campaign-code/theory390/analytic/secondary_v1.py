"""Exact changed CIR, prismatic, quartic and domain probes; advisory."""
import json,sys,math,itertools
from pathlib import Path
import sympy as S
from sage.all import QQ,ZZ,matrix,vector,identity_matrix,RealIntervalField,RealBallField
R=RealIntervalField(192);B=RealBallField(192)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def cir():
 z,w,beta,t=S.symbols('z w beta t',positive=True);v=(1-S.exp(-beta*t))/beta;ez=S.exp(-beta*t/2);k=S.exp(-(w-ez*z)**2/(4*v))/S.sqrt(4*S.pi*v);kd=k-k.subs(w,-w);entrance=S.simplify(S.exp(beta*t/2)*w*S.diff(kd,z).subs(z,0));expected=w*w*S.exp(-w*w/(4*v))/(2*S.sqrt(S.pi)*v**S.Rational(3,2));assert S.simplify(entrance-expected)==0
 return {'status':'proved-singular-boundary-and-nonzero-b-interface','nonzero_b':'2/3','A':'3/2','z_generator':'dzz+(2/z-z/3)dz','OU_absorbing_kernel':'k(t,z,w)-k(t,z,-w), v=(1-exp(-2t/3))/(2/3), mean=exp(-t/3)z','radial_kernel':'exp(t/3)*(w/z)*k_abs','entrance_density_dw':str(expected.subs(beta,S.Rational(2,3))),'entrance_normalization':'integral0infinity w²exp(-w²/(4v))/(2sqrt(pi)v^(3/2))dw=1','positive_time_clock_scale':'w=sqrt(v)*y; entrance mass is scale invariant, kernel has1/sqrt(v) density','finite_upper_boundary_B':'h_a(z)=integral_z^B s^-2 exp(beta*s²/4)ds /integral_a^B s^-2 exp(beta*s²/4)ds','singular_mass_limit':'h_a(z)/a -> integral_z^B s^-2 exp(beta*s²/4)ds','conditioned_zero_limit':'Doob transform by h0(z)=integral_z^B s^-2 exp(beta*s²/4)ds on0<z<B; continuous killed kernel plus absorbing0 atom; unconditioned event haszero probability','inverse_radius_clock':'On paths hitting0, integral dt/z² diverges: finite clock would make Ito log(z) finite at hit, contradiction. Do not inherit interior clock formula at endpoint.','actual_original_excursion_identification':False}
def prismatic():
 p=3;r=3;n=4;depth=5;rows=[]
 for j in range(2):
  es=[r-((h+j)%2)for h in range(depth)];T=matrix(ZZ,depth,depth+1)
  for h,e in enumerate(es):T[h,h]=1;T[h,h+1]=-p**e
  # Actual finite-window Roos 1-transition map on basis of principal ideal slots.
  ker=vector(ZZ,[p**sum(es[i:])for i in range(depth)]+[1]);assert T*ker==0
  rows.append({'row':j,'alternating_exponents':es,'specialized_Roos_matrix':[list(map(int,row))for row in T],'finite_kernel_basis':list(map(int,ker)),'surjective_finite_differential':T.rank()==depth,'specialization':'Ainf generator xi_h maps to3; transition xi_h^e maps to3^e'})
 # Nontrivial unbounded complex: one finite free term in each nonpositive degree, zero d.
 # Degreewise derived3completion commutes here, and scalar direct-sum completion is c0.
 witnesses=[]
 for k in [2,4,7]:witnesses.append({'modulus':3**k,'geometric_sequence_modulus':[3**j%(3**k)for j in range(k+2)],'uniform_tail_from_index':k})
 return {'status':'checked-actual-Roos-differential-specialization-and-completion','thickness':n,'weight_r':r,'rows':rows,'Ainf_lift':'On actual principal ideals I_(s,j), d((x_s))=(x_s-inclusion(x_(s+1))). In trivializations transition is xi_s^(r-(s+j mod2)); coefficient map carries every finite matrix entry to3^exponent. This supplies differential-level compatible lift, not infinite tensor/product interchange.','twist':'phi(q_g)^r on transported divided target; reducing standard Witt coordinates commutes with map. omega_n powered source charts are not these coordinates.','completed_scalar':'Mhat=lim_n direct_sum_j Z/3^n=c0(Z3); sequence(3^j) belongs Mhat and now lies in completed source, so its old cokernel class dies.','completed_scalar_cone':'0 in degreewise derived3-adic coefficient comparison; M has3torsionfree flat degree0 and reductions are ML.','unbounded_changed_scalar':'P=direct_sum_(k>=0) Z3[k], zero differential (unbounded below cohomologically). Each degree one free module; degreewise completion recovers P. P tensor^L M completes degreewise to direct_sum_k c0(Z3)[k].','uniform_family_estimate':'For every modulus3^n and all cohomological degrees k, tails j>=n of(3^j) vanish. A family with entries1 at j=k fails this uniform tail condition.','witnesses':witnesses,'retained_original_cohomology':'H0=W(k)^2,H1=Bhat; derivedmod3 retains Bhat[3] and Bhat/3. Completion of the displayed scalar defect does not kill Bhat.','full_solid_tensor_interchange_or_analytic_basechange':False,'precise_missing_input':'Comparison of completed tensor with original infinite Roos products on all compact solid sections, preserving Ainf model, Galois action and transition topology.'}
def core():
 return {'status':'constructed-actual-smooth-spectral-core-and-rejected-two-sided-return','receiver':'original compact smooth3torus with H=I+Re(a a*), |64+sum z|>=61, geometric state mu=sqrt(detH)/Z','actual_operator':'A=-9 mu^-1 div(mu H^-1 grad); positive selfadjoint smooth uniformly elliptic closure','core':'Cinf(T3)=intersection_(m>=1)D(A^m); includes literal cos(u1), rational A cos and A^j cos for everyj. Finite spectral sums core in every graph norm; Cinf is algebra and deck stable.','Psi_core':'Same Cinf is a core for Psi(A): spectral truncation converges in Psi graph norm since Psi grows logarithmically. Matrix and finite deck extensions preserve it.','resolvent_new_element':'g=(1+A)^-1 cos(u1) inCinf; Ag=cos(u1)-g, ||g||infty<=1,||Ag||infty<=2','L2_sector_bound':'||z(z-A)^-1||2<=1/sin(theta) outsideSigma_theta,0<theta<=pi/2; same forPsi(A). This is explicitly not aninftybound.','candidate_CP_maps':'J_s(f)=exp(-sA)f tensorI2; R=id tensortau2. Both unitalCP, mu preserving, R J_s=P_s.','new_element_complete_error':'||g-RJ_s g||infty<=s||Ag||infty<=2s. Matrix amplification has the identical estimate.','two_sided_hostile':'For h=1 tensor diag(1,-1), J_s R h=0, ||h-J_sRh||=1 for everys; thus no two-sided source C1 approximate order return onfullCliffordalgebra.','original_metric_algebra_embedding':'J_0(f)=f tensor1 andR genuine state-preserving algebra/expectation pair, but sourceflatDirac cannotbe identified withvariablemetricA bythis inclusion.','weakstar_sector_missing':'Uniform infinity contourconstant and sourcecompatibleCliffordderivations. SmoothL2 corealone doesnot prove them.','original_E81':'Finite-group expectation remains separate; no removal of C[G] fixedalgebra.'}
def entropy():
 r=S.symbols('r',positive=True); # scalar inequality derivation uses log(r)<=r-1.
 rows=[]
 for N in [8,12,20]:
  delta=R(-4*N).exp();energy=R(64)*R(3*N).exp();bound=delta*energy/(2*R(QQ(7)/1152));rows.append({'N':N,'small_subordinator_cutoff':enc(delta),'conservative_quadratic_energy_envelope':enc(energy),'smalljump_production_bound':enc(bound)})
 return {'status':'proved-state-sensitive-pair-bound-and-diagonal-cusp-pass','pair_bound':'(a-b)(log a-log b)<=(sqrt(a)-sqrt(b))²[4+|log(a/b)|], a,b>0.','proof':'For r=sqrt(a/b)>=1, ratio=2(r+1)log(r)/(r-1)=2logr+4logr/(r-1)<=2logr+4.','matrix_extension':'Separate spectral decompositions produce nonnegative overlapweights; sum the exactscalar inequality at everyfinitematrixamplification.','bounded_amplitude':'If c<=a,b<=M, factor<=4+log(M/c), replacing M/c quadraticsensitivity bylogarithmicweight on square-rootenergy.','actual_cusp':'f(r)=1/[r log(1/r)^p],2<p<=3, smoothlycapped at r=exp(-N), with fixedfaithfulmatrixreference andnormalizeddensity. Coefficientbounds and cutoff yield E_A(rho_N,rho_N)<=C exp(3N); use C64 onlyfor a unitcoefficient scalar chart, actualmetric constant retained symbolically.','clock_smalljump':'nu(ds)<=ds/(2s), since totalThorinmass1/2. Thus I_(s<delta)(rho_N)<=delta E_A(rho_N,rho_N)/(2c).','diagonal_limit':'delta_N=exp(-4N) gives bound C exp(-N)/(2c) ->0; arbitrarymatrixfactor replacesC byits finite traceHilbertSchmidtconstant.','comparison_chart_rows':rows,'comparison_rows_are_original_metric_certificate':False,'joint_uniform_limit':'NOTproved. Bound C delta exp(3N) isnotuniform inN; square-root weightedenergy andtimeintegratedUI remain exactproducers.','infinite_initial_production_retained':True,'LlogL_chain_rule':False}
def quartic():
 sig=[S.Rational(1,18),S.Rational(1,9),S.Rational(1,6)];x=S.symbols('x',positive=True);a,b,c=S.symbols('a b c',positive=True);vars=[a,b,c];edges=[(0,1),(1,2),(0,2)]
 def integ(powers):
  ff=S.prod((x+sig[i])**(-powers[i])for i in range(3));apart=S.apart(ff,x);primitive=S.integrate(apart,x);return S.simplify(S.limit(primitive,x,S.oo)-primitive.subs(x,0))
 costs=[integ([int(k==i)+int(k==j)for k in range(3)])for i,j in edges];D2=sum(co*v*v for co,v in zip(costs,vars));D3=-2*a*b*c*integ([1,1,1]);D4=sum(v**4*integ([2*int(k==i)+2*int(k==j)for k in range(3)])/2 for v,(i,j)in zip(vars,edges))+a*a*b*b*integ([1,2,1])+a*a*c*c*integ([2,1,1])+b*b*c*c*integ([1,1,2]);F=2+(D3+2*D4)/(D2+D3+D4)
 # Interval proof allpartial derivatives negative on narrowpositivebox.
 def interval(expr,subs):
  if expr.is_Number:return R(QQ(str(expr)))
  if expr in subs:return subs[expr]
  if expr.func==S.log:return interval(expr.args[0],subs).log()
  if expr.is_Add:return sum(interval(v,subs)for v in expr.args)
  if expr.is_Mul:return math.prod(interval(v,subs)for v in expr.args)
  if expr.is_Pow:return interval(expr.args[0],subs)**int(expr.args[1])
  raise ValueError(str(expr))
 base=[QQ(1)/500,QQ(13)/5000,QQ(9)/4000];upper=[v*QQ(21)/20 for v in base];box={v:R(lo,hi)for v,lo,hi in zip(vars,base,upper)};grad=[]
 # Use numerator polynomial expandedbeforeintervalevaluation toavoid dependencyloss.
 den=D2+D3+D4;num=D3+2*D4
 for v in vars:
  G=S.Poly(S.expand(S.diff(num,v)*den-num*S.diff(den,v)),a,b,c);ig=sum(interval(co,{})*math.prod(box[z]**ex for z,ex in zip(vars,es))for es,co in G.terms());assert ig.upper()<0, (str(v),str(ig));grad.append(enc(ig))
 vals={v:R(q)for v,q in zip(vars,upper)};ratio=interval(F,vals);rho=matrix(R,3,3,lambda i,j:R(QQ(str(sig[i])))if i==j else R(0))
 for v,(i,j)in zip(upper,edges):rho[i,j]=rho[j,i]=R(v)
 lo=min(QQ(str(sig[i]))-sum(upper[k]for k,(ii,jj)in enumerate(edges)if i in(ii,jj))for i in range(3));hi=max(QQ(str(sig[i]))+sum(upper[k]for k,(ii,jj)in enumerate(edges)if i in(ii,jj))for i in range(3));scale=(lo+hi)/2;Q0=identity_matrix(R,3)-rho/scale;rr=(hi-lo)/(hi+lo);power=identity_matrix(R,3);lg=identity_matrix(R,3)*R(scale).log();NN=192
 for k in range(1,NN+1):power*=Q0;lg-=power/k
 tail=R(rr)**(NN+1)/((NN+1)*(1-rr));ls=matrix.diagonal([R(QQ(str(v))).log()for v in sig]);D=(rho*(lg-ls)).trace();J=(matrix.diagonal([R(QQ(str(v)))for v in sig])*(ls-lg)).trace();err=R(QQ(1)/3)*tail;D+=R(-err.upper(),err.upper());J+=R(-err.upper(),err.upper());assert D.lower()>0
 return {'status':'certified-quartic-box-boundary-witness','reference_diagonal':list(map(str,sig)),'D2':str(D2),'D3':str(D3),'D4':str(D4),'stationarity_equations':'partial_i(D3+2D4)*D-(D3+2D4)*partial_iD=0, D=D2+D3+D4; constrainedconstantD2 adds multiplier partial_iD2','positive_box':[[str(a),str(b)]for a,b in zip(base,upper)],'quartic_gradient_numerators':grad,'quartic_constrained_box_minimizer':list(map(str,upper)),'quartic_ratio_at_box_min':enc(ratio),'actual_finite_matrix_ratio':enc(1+J/D),'actual_finite_D':enc(D),'actual_finite_reverse_D':enc(J),'faithful_eigenvalue_lower':str(lo),'complete_amplification':'Tensor with anyfaithfulancilla state leavesbothentropies unchanged; this isvalidamplification, not optimizedancilla.','actual_angular_sign_input':'q=991/200 positive sign is consumed; constantangulartriangle doesnot evaluate mixedangular directions.','full_three_amplitude_or_joint_angular_global_optimum':False}
RUN={'cir':cir,'prismatic':prismatic,'core':core,'entropy':entropy,'quartic':quartic}
if __name__=='__main__':
 try:
  out=RUN[sys.argv[1]]();out.update(automatic_promotions=0,authority='advisory-written-proof-and-local-computation',native_composition=False);print(json.dumps(out,indent=2,default=str))
 except Exception as e:print(json.dumps({'status':'rejected','error':str(e),'automatic_promotions':0}));sys.exit(2)
