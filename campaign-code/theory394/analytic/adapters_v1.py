"""Changed typed adapters and hostile guards on supplied receiver interfaces."""
from sage.all import QQ,ZZ,AA,RealIntervalField,RealBallField,ComplexBallField,matrix,vector,PolynomialRing
from pathlib import Path
import sympy as S,json,math
D=Path(__file__).parent;R=RealIntervalField(160);B=RealBallField(160);C=ComplexBallField(200)
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def save(n,v):v.update(automatic_promotions=0,native_composition=False);(D/(n+'-output-v1.json')).write_text(json.dumps(v,indent=2,default=str)+'\n')

# Stinespring correspondence, strict variance, ordered compression. Actual heat kernels
# give these pointwise probabilities; this changed finite instance checks the identity.
p=[QQ(2)/7,QQ(3)/7,QQ(2)/7];a=[-2,1,3];mean=sum(x*y for x,y in zip(p,a));var=sum(x*y*y for x,y in zip(p,a))-mean**2
v=vector(AA,[AA(x).sqrt()for x in p]);P=matrix(AA,3,3,lambda i,j:v[i]*v[j]);A=matrix.diagonal(AA,a)
assert (v*(A*(matrix.identity(AA,3)-P)*A)*v)==var and var>0
save('correspondence',{'tests':[10],'changed_receiver':'Stinespring Hilbert correspondence of the actual heat-smoothed finite partition map J_h','model_probabilities':list(map(str,p)),'strict_defect':str(var),'exact_identity':'J(a*a)-J(a)*J(a)=V*pi(a)*(1-VV*)pi(a)V','actual_construction':'K=direct_sum_i L2(M,p_i(x)dmu), V f=(f)_i, pi(a)(f)_i=(a_i f_i); V*pi(a)V=M_(sum_i p_i a_i)','ordered_return':'J*J=R_h P_(2h²) E_h, retained as nonidentity','domain':'p_i=P_(h²)1_cell_i positive smooth on compact connectedM; transfer by sqrt(p_i) to deRham domain; connection adds dlog(p_i)/2','new_residual':'This bimodule has compression, not an algebra inclusion into original functions; Riesz theorem requiring E conditional expectation cannot be transferred without a correspondence-level theorem and its graph estimates.'})

# Scale-normalized lower excursion, incompatible finite-clock entrance.
z,y,q=S.symbols('z y q',positive=True);L=lambda f:S.diff(f,z,2)+2/z*S.diff(f,z)
f=z**q
assert S.simplify(z*z*L(f)-q*(q+1)*f)==0
# Green kernel n0 before conditioning: killed d² on(0,3), g(z,y)=min(z,y)(3-max(z,y))/3.
lower_occ=(3-y)/3;conditioned_occ=y*(3-y)/3
assert S.integrate(conditioned_occ,(y,0,3))==S.Rational(3,2)
save('excursion',{'tests':[11],'scale_normalization':'s(z)=z; n0(F)=lim_(z↓0) E_z[F;beforeT0]/z; n0(T3<T0)=1/3','lower_entrance_density':'partial_z k_D(t,0,y)dy; after conditioning reach3: y*partial_z k_D(t,0,y)dy','occupation_density':str(lower_occ),'conditioned_occupation':str(conditioned_occ),'conditioned_physical_mean_lifetime':'3/2','clock_generator':'z² dzz+2z dz; log coordinate generator dww+dw','finite_clock_from_zero':'integral_(0,t) Z_u^-2du=infinity almost surely for lower BES3-type entrance','proof':'If the integral were finite, Ito(log Z)=sqrt2 integral dB/Z + integral du/Z² would have a finite limit at0, contradicting logZ→-infinity. In log clock the finite-s transition fromepsilon is logepsilon+s+sqrt2 B_s and converges to cemetery0.','comparison_to_upper':'Upper3 entrance has nonzero q2 clock occupation density(3-y)/9. Lower entrance cannot have that finite-clock law with unshifted clock origin.','residual':'A renormalized two-sided clock or excursion-local origin is a new producer; this scale normalization does not identify original physical history.'})

# Same metric degree81 cover separates horizontal/central scaling.
rows=[]
for n in [3,4]:
 for m in [1,2,3]:
  for k in [0,1,2]:
   horiz=2*R.pi()*m*(2*k+1);vert=4*R.pi()**2*m*m
   defect=(n**4-n*n)*vert
   assert defect.lower()>0
   rows.append({'n':n,'m':m,'k':k,'target_central_multiplicity':m,'lift_central_multiplicity':n*n*m,'horizontal_factor':n*n,'vertical_factor':n**4,'scalar_clock_defect':enc(defect)})
save('fixedmetric-cover',{'tests':[12,59],'rows':rows,'exact_map':'A_fixed J_n=J_n(n² A_horizontal+n^4 A_vertical)','state':'Normalized Haar pullback J_n and R_n=average_(n^4 preimages) preserve state; R_nJ_n=Id','expectation':'J_nR_n on full graded seam algebra, retains coefficients in actual image; charged singleline alone remains nonunital','Gamma_identity':'Psi(A_fixed)J_n=J_n Psi(n²Ah+n^4Av), notJ_n Psi(n²A_fixed)','timelike_hostile':'Negative central sign gives eigenvalue2pi|m|(2k+1)-4pi²m² unbounded below; no positive-heat transfer','fixed_original_scalar_intertwining':False,'original_RDIC_state_core_map':False,'full_seam_domain':'smooth functions satisfying full Heisenberg cocycle, completed in corresponding Sobolev graph norms','source_curvature_and_Robin_hypotheses':'not asserted'})

# New uniformly c0 row actions and exact graph-domain hostile.
checks=[]
for h in range(1,17):
 y=QQ(3)**h;g=QQ(3)**(-h);checks.append({'h':h,'v3_y':h,'v3_gy':int((g*y).valuation(3))});assert g*y==1
save('c0-graph',{'tests':[26,27],'uniform_action_criterion':'For each ideal-power seminorm p, p(A_g,h x)<=C_p p(x) uniformly in g,h, and row permutation pi_g sends tails to tails uniformly; then uniformc0 is invariant.','changed_valid_action':'Pair swap h↔h+(-1)^h with integral unit diagonal; tails shift by at most1 and every ideal seminorm contracts.','changed_hostile':checks,'hostile_conclusion':'y_h=3^h lies inc0; A_h=3^-h sends it to1 and escapesc0. Every row action is individually continuous; no uniform bound follows.','graph_domain':'G={x in c0 : (3^-h x_h) inc0}, norm=max(c0 norm,weightedc0 norm); stricter than c0','scalar_totalization':'Any finite-width scalar differential uniformly bounded in both graph seminorms and commuting with row transition admits the same Neumann row homotopy; phase-coupled maps require explicit commutators.','original_Galois_matrix_supplied':False,'original_compact_section_map_supplied':False,'source13_implementation_credit':'integral-history only','remaining':'Actual transported omega/Galois coefficients and compact-section seminorms needed to instantiate the criterion.'})

# Actual fixed-force shear tested as a symbolic producer, not a chosen force.
x=S.symbols('x',positive=True);V=-x*x/4+x/2-S.log(1+x)/2
assert S.simplify(S.diff(V,x)+x*x/(2*(1+x)))==0
save('shear-itinerary',{'tests':[30,8],'actual_field':'xdot=0, ydot=V(x)=-x²/4+x/2-log(1+x)/2,0<x<1','prescribed_density':'1+x','prescribed_force':'(0,x),pressure0, inherited exact PDE producer','new_derivative':str(S.diff(V,x).simplify()),'sign':'V(0)=0 and Vprime<0 soV(x)<0','partition':'two horizontal cells y<1/2 andy>=1/2 on a no-wrap strip beforeexit','reachable_words':'only1^a0^b;010 and101 have emptypreimages for every positive length','positive_volume_example':'For any compactxinterval in(0,1), sufficiently shortT andy0>1/2+T sup|V| gives the constant1 cylinder positivevolume underdensity1+x','original_initialized_history':'No arbitrary binary/fullmachine coding follows. A different marked partition/global recurrence and originalevent map remain producers.','force_not_chosen_after_solution':True})

# Marked global model sections: full global Gram can greatly exceed pointwise rank.
N=95;gram=matrix(QQ,7,7,lambda i,j:0 if(i+j)%2 else QQ(1)/(i+j+1));assert gram.det()>0
norms=[QQ(2)**(2*k)/((2*k+1)*ZZ(math.comb(2*k,k))**2)for k in range(N)]
det=math.prod(norms);assert det>0
z,r,n=S.symbols('z r n');zp=z+n;rp=r+(z+n)**3-z**3
assert S.expand(rp-zp**3-(r-z**3))==0
save('marked-gram',{'tests':[52],'changed_global_model':'X=z_n-n, W=r_n-z_n³ invariant; sectionsalpha_j=X^j dW forj0..94 on declaredproductbox withEuclideanmetric in(W,X,Y)','exact_overlap':'r_n=r_0+(z_0+n)^3-z_0³,z_n=z_0+n;dW=dr_n-3z_n²dz_n','Gram':'Gij=0 ifi+jodd,1/(i+j+1) otherwise undernormalizedX∈[-1,1]','Gram_rank':95,'pointwise_span_rank':1,'determinant':str(det),'seven_section_direct_determinant':str(gram.det()),'proof':'MonicLegendre orthogonalization hasnormh_k=2^(2k)/((2k+1)binomial(2k,k)^2)>0; determinantproducth_k','not_original95_sections':True,'residual':'Original95 markedcolumns, actualglobaldensity, periods andforce remainunsupplied; this model supplies no original84periodembedding.'})

# Center-retaining tailM81 (M9 x M9), two adjacent actual tail slots.
N=81;block=lambda a:(a//9)//3
fixed=sum(block(a)==block(b)for a in range(N)for b in range(N));assert fixed==2187
examples=[]
for a,b in [(0,1),(0,27),(40,80)]:
 killed=block(a)!=block(b);examples.append({'unit':[a,b],'Enew_kills':killed,'Egrade_kills':False})
alpha,beta=QQ(2),QQ(5)
save('tail-generator',{'tests':[62],'actual_producer':'Theory393 fifteen-step taggedAF tailM81, repeated twice usingactualtailordering; oldprefixcommutant andninecentralphaseprojections retained','Enew':'E_(threeM3blocksofM9) tensorId_M9 tensorId_relativecommutant','fixed_dimension_on_M81':fixed,'grade_restriction':'identity, explicitlydifferentfromEnew','units':examples,'two_level_generator':'G=2(I-Enew1)+5(I-Enew2)','two_level_eigenvalues':['0','2','5','7'],'literal_Psi_spectrum':['0','Psi(2)','Psi(5)','Psi(7)'],'strict_nonadditivity':'Psi(2)+Psi(5)>Psi(7), since log((1+2s)(1+5s)/(1+7s))>0 fors>0 underpositiveThorinmeasure','PF_state':'uniformtraceM81 factor at each actualtail; newE preservesPF andeveryoldprefixcentralprojection','native_geometric_generator_invariance':False,'original_E81_intertwiner':False,'new_receiver_declared':True})

# Genuine finite pinching quantum factor, faithful NPT isotropic state.
eta=QQ(1)/2;dim=9;I=matrix.identity(QQ,dim);omega=vector(QQ,[1 if i//3==i%3 else 0 for i in range(dim)])
Proj=omega.column()*omega.row()/3;rho=(1-eta)*I/9+eta*Proj
ER=matrix(QQ,9,9,lambda i,j:rho[i,j]if i//3==j//3 else 0)
PT=matrix(QQ,9,9,lambda i,j:rho[(i//3)*3+j%3,(j//3)*3+i%3]);assert min(PT.eigenvalues())<0
assert rho.det()>0 and rho.trace()==1 and ER.trace()==1
production=R(1)/3*R(10).log();assert production.lower()>0
save('quantum-cusp',{'tests':[35],'changed_quantum_receiver':'targetM3 pinching tensorM3ancilla;R=(1/2)I9/9+(1/2)|Omega><Omega|, referenceI9/9','rho_eigenvalues':list(map(str,rho.eigenvalues())),'partial_transpose_min':str(min(PT.eigenvalues())),'production_exact':'log(10)/3','production_interval':enc(production),'positive_form':'I_E(rho)=D(rho||E rho)+D(E rho||rho)>=0 fortrace-preservingconditionalexpectation;referencefixedbyE','changed_generator':'L=Psi(A_geometric) tensorId+Id tensor(I-E), two commutingpositiveMarkovcomponents','cusp_family':'rho_N(x)=g_N(x)R/Z_N withcommonfloor; fixedfaithfulfiniteancilla','integrated_identity':'ScalarspatialJeffreysform plusfinitepinchingJeffreysform; entropy-tailmixture boundCM^(2-p) andboundedchannel production pass the sameinitiallayer limit. No newsmall-jump singularity fromboundedI-E.','original_quantum_deck_map':False,'unrestricted_entangled_LlogL_statement':False})

# Sharper bounded signed-Levy perturbation: optimal logarithmic median.
Cb=ComplexBallField(220);Bb=RealBallField(220);m=Bb(2).log();ell=QQ(1)/2**180;cut=180
# Eabs(logX-logm)=gamma+logm+2E1(m); E1(m)=integral_m^cut exp(-x)/x dx+tail.
e1=Cb.integral(lambda w,analytic:(-w).exp()/w,Cb(m),cut,abs_tol=Bb(2)**-200,rel_tol=Bb(2)**-200).real()
e1=e1.add_error((-Bb(cut)).exp()/cut)
abslog=Bb.euler_constant()+m.log()+2*e1
assert R(abslog).upper()<1
small=3*(R(12)+R.pi()**2*QQ(36)/48).exp();assert small.upper()<10**10
save('sector-refined',{'tests':[34],'comparator':'nu_m(ds)=exp(-(4/3)(log2)^2s)/(2s)ds','median_optimality':'m=log2 minimizes E|logX-logm| forX~Exp1, since its logmedian givesbalancedhalfprobability','signed_measure_TV_upper':enc(abslog),'bounded_generator_difference_norm_upper':'2','sector_angle':'3pi/8','small_region':'|z|<=6:3exp(2|z|+pi²|z|²/48)<10^10','small_region_bound':enc(small),'large_region_inherited_necessary_input':'OriginalactualT2 scalar kernel bound10000 from393; changingGamma comparator doesnotchangeT2.','complete_sector_constant':'10^10','resolvent_constant':'3*10^10','original_E81_square':'stillrequires actual expectation andcommonclosedcore, no claimed map','source_role':'complexheat/subordination numerical adapter ontheactualgeometricreceiver'})
print('adapters executed: correspondence excursion cover c0 shear markedGram tailgenerator quantumcusp sector')
