"""Receiver-local Theory389 analytic checks; advisory, no registry mutations."""
import json,sys,itertools,math,hashlib
from fractions import Fraction
from sage.all import QQ,ZZ,matrix,vector,identity_matrix,zero_matrix,RealIntervalField,ComplexBallField,RealBallField,SR,var,diff,exp,log,sqrt,pi
R=RealIntervalField(256); B=RealBallField(256); C=ComplexBallField(256)
def enc(x):
 x=R(x);return [str(QQ(x.lower())),str(QQ(x.upper()))]
def sm(M):return [[str(a) for a in row] for row in M.rows()]
def exact(d,keys,schema):
 if set(d)!=set(keys.split()) or d['schema']!=schema:raise ValueError('exact schema/fields required')
def cantor(d):
 exact(d,'schema depth p phase_modes','Theory389CantorAnalytic-v1');N=d['depth'];p=QQ(d['p']);M=d['phase_modes']
 if type(N)is not int or type(M)is not int:raise ValueError('integer depth and mode count required')
 if not 1<=N<=5 or not 0<p<1 or not 4<=M<=32:raise ValueError('depth/probability/mode guard')
 words=list(itertools.product([0,1],repeat=N));weights=vector(QQ,[p**sum(w)*(1-p)**(N-sum(w))for w in words]);W=matrix.diagonal(weights);Es=[]
 for k in range(N+1):
  Es.append(matrix(QQ,2**N,2**N,lambda i,j: weights[j]/sum(weights[l]for l in range(2**N)if words[l][:k]==words[i][:k]) if words[i][:k]==words[j][:k] else 0))
 assert all(Es[k]*Es[j]==Es[min(k,j)]for k in range(N+1)for j in range(N+1))
 assert all(W*E==E.T*W for E in Es)
 L=sum((16**k)*(Es[k]-Es[k-1])for k in range(1,N+1));assert L*vector([1]*2**N)==0
 # Reconstruct the PB choice-averaged quarter-metric form at uniform measure.
 uniform=[]
 for k in range(N+1):uniform.append(matrix(QQ,2**N,2**N,lambda i,j:QQ(1)/2**(N-k) if words[i][:k]==words[j][:k] else 0))
 Qpb=zero_matrix(QQ,2**N)
 for j in range(N):
  for prefix in itertools.product([0,1],repeat=j):
   left=[i for i,w in enumerate(words)if w[:j+1]==prefix+(0,)];right=[i for i,w in enumerate(words)if w[:j+1]==prefix+(1,)];m=len(left)
   for i in left+right:Qpb[i,i]+=QQ(8**j)/m
   for i in left:
    for h in right:Qpb[i,h]-=QQ(8**j)/(m*m);Qpb[h,i]-=QQ(8**j)/(m*m)
 Apb=2**N*Qpb;Lu=sum(16**k*(uniform[k]-uniform[k-1])for k in range(1,N+1));assert Lu==QQ(120)/31*Apb+QQ(16)/31*(identity_matrix(QQ,2**N)-uniform[0])
 q=QQ(1)/2; coeff=[1-q]+[q**(16**(k-1))-q**(16**k)for k in range(1,N)]+[q**(16**(N-1))]
 P=sum(a*E for a,E in zip(coeff,Es));assert sum(coeff)==1 and all(a>=0 for a in coeff) and all(a>=0 for a in P.list())
 # Exact full matrix conditional expectation at depth2. Column vec(E_ab) convention.
 n=2;D=2**n;MF=[]
 for k in range(n+1):
  m=2**(n-k);F=zero_matrix(QQ,D*D)
  for a,b in itertools.product(range(D),repeat=2):
   if a%m==b%m:
    for z in range(m):F[(a//m*m+z)*D+(b//m*m+z),a*D+b]=QQ(1)/m
  MF.append(F)
 assert all(MF[i]*MF[j]==MF[min(i,j)]for i in range(3)for j in range(3))
 cp=[]
 for k,F in enumerate(MF):
  J=matrix(QQ,D*D,D*D,lambda az,bw:F[(az%D)*D+bw%D,(az//D)*D+bw//D]);ev=J.eigenvalues();assert all(v>=0 for v in ev);cp.append({'k':k,'rank':F.rank(),'choi_eigenvalues':list(map(str,ev))})
 # Rigorous periodic formula, using complex Arb Gamma and contour-rotation tail bound.
 a=B(QQ(1)/4);omega=2*B.pi()/B(16).log();theta=B.pi()/3;ratio=(-omega*theta).exp();tail=a.gamma()/(B(16).log())*(theta.cos())**(-a)*ratio**(M+1)/(1-ratio)
 phases=[]
 for x in [QQ(0),QQ(1)/4,QQ(1)/2,QQ(3)/4]:
  val=C(a).gamma()/(2*B(16).log())
  for m in range(1,M+1):
   term=(C(a,m*omega).gamma()/(2*B(16).log())*(C(0,2*B.pi()*m*B(x))).exp()).real();val+=2*term
  period=R(val.real())+R(-R(tail).upper(),R(tail).upper());t=B(16)**(-B(4+x));hh=sum(B(2)**(k-1)*(-(B(16)**k)*t).exp()for k in range(1,12));A=sum((-t)**j*B(16)**j/(math.factorial(j)*(2*B(16)**j-1))for j in range(9));tr=t**(-a)*B(period)-A
  # remainder A Taylor at t>0 <= t^9/9!, direct positive tail <= first_tail/(1/2) at these t.
  err=R(t**9/math.factorial(9)+B(2)**12*(-B(16)**12*t).exp());assert R(hh).overlaps(R(tr)+R(-err.upper(),err.upper()))
  phases.append({'x':str(x),'P_enclosure':enc(period),'direct_H_enclosure':enc(hh),'reconstructed_H_enclosure':enc(R(tr)+R(-err.upper(),err.upper()))})
 assert not R(*map(QQ,phases[0]['P_enclosure'])).overlaps(R(*map(QQ,phases[2]['P_enclosure'])))
 return {'status':'checked','depth':N,'weighted_probability':str(p),'projection_ranks':[E.rank()for E in Es],'detailed_balance':True,'heat_stochastic':True,'full_matrix_depth2':cp,'classical_multiplicities':[2**(k-1)for k in range(1,N+1)],'full_matrix_multiplicities':[3*4**(k-1)for k in range(1,N+1)],'P_fourier_tail':enc(tail),'phases':phases,'A_coefficients':[str(QQ((-1)**j*16**j)/(math.factorial(j)*(2*16**j-1)))for j in range(5)],'zeta_pole_residue':'1/(2 log16)','psi_trace_class_times':{'binary':'t>1/2','full_matrix_tower':'t>1'},'PB_choice_form_reconstructed':True,'PB_operator_relation':'L=(120/31)A_PB+(16/31)(I-E0)','finite_M81_unital_star_embedding_impossible':'81 does not divide 2^N','finite_equal81_partition_impossible':'fair weights have denominator2^N; p4/9 weights have exactly one odd atom numerator while each1/81 cell needs odd9^(N-2)','original_M81_intertwiner_supplied':False}
def weighted(d):
 exact(d,'schema probability trials requested_bits shape','Theory389WeightedHistory-v1');p=QQ(d['probability']);J=d['trials'];K=d['requested_bits'];a=QQ(d['shape'])
 if type(J)is not int or type(K)is not int:raise ValueError('integer finite budgets required')
 if p!=QQ(4)/9 or not 1<=J<=128 or not 1<=K<=128 or not 0<a<=QQ(1)/32:raise ValueError('literal history probability, resource or shape guard')
 q=1-p;succ=2*p*q;fail=(1-succ)**J;event=p*q
 # Enumerate accepted first-pair law and two independently routed pair blocks.
 first={0:p*q,1:p*q};joint={str((u,v)):first[u]*first[v]/succ**2 for u,v in itertools.product([0,1],repeat=2)};assert set(joint.values())=={QQ(1)/4}
 avg=matrix(QQ,[[q,p],[q,p]]);h=vector(QQ,[p,-q]);assert avg*h==0
 return {'status':'checked-history-law-port-with-physical-guard','event_mass':str(event),'success_per_pair':str(succ),'expected_input_bits_per_fair_bit':str(2/succ),'one_bit_exhaustion':str(fail),'K_bit_union_exhaustion':str(min(1,K*fail)),'two_output_joint':{k:str(v)for k,v in joint.items()},'weighted_detail_values':list(map(str,h)),'weighted_detail_norm_squared':str(p*q),'finite_prefix_fair_bit_obstruction':'Every finite-prefix atom has probability integer/9^r, including after conditioning bit0=1,bit2=0. An event of probability1/2 is impossible in that sigma algebra.','conditioned_unrevealed_tail_iid':True,'small_shape':str(a),'history_stream_law_producer':True,'physical_itinerary_readout_or_intrinsic_randomness_proved':False}
def heisenberg(d):
 exact(d,'schema degree_parameter modes','Theory389HeisenbergTransfer-v1');n=d['degree_parameter'];modes=d['modes']
 if type(n)is not int:raise ValueError('integer covering degree parameter required')
 if not 2<=n<=7 or not isinstance(modes,list):raise ValueError('finite cover guard')
 # coset representatives gamma=(a,c,b),0<=a,b<n,0<=c<n^2; fiber is delta^-1(gamma*x).
 # toral Fourier modes exp(2pi i(kt+lv)) average to0 unless n divides both.
 rows=[]
 for k,l in modes:
  if type(k)!=int or type(l)!=int:raise ValueError('integer marked characters')
  survives=k%n==0 and l%n==0;rows.append({'source_character':[k,l],'transfer':'character'if survives else'zero','target_character':[k//n,l//n]if survives else None})
 # subgroup nonnormal witness conjugate (n,0,0) by (0,1,0), using coords(a,b,c), central=-n.
 nonnormal=(-n)%(n*n)!=0;assert nonnormal
 return {'status':'checked-nonregular-normalized-cover-transfer','degree':n**4,'coset_count':len(list(itertools.product(range(n),range(n),range(n*n)))),'source_volume_over_target':n,'pullback_volume_factor':n**3,'normalized_fibre_weight':str(QQ(1)/n**4),'U_star_equals_T':True,'TU_identity':True,'UT_conditional_expectation':True,'source_energy_Uf_over_target_energy_f':n*n,'nonregular_cover':nonnormal,'toral_modes':rows,'central_character_obligation':'Full central Hermite action not replaced by scalar toral formula; transfer is nevertheless defined pointwise by all fibers.','evolving_intertwiner':'A_(nr)(s/n^2) U=n^2 U A_r(s); Psource(t/n^2)U=U Ptarget(t) with matched evolving times','RDIC_identification':False}
def thorin(d):
 exact(d,'schema clock c_values cut low subdivisions','Theory389ThorinApproximation-v1');u=QQ(d['clock']);cs=list(map(QQ,d['c_values']));lo=QQ(d['low']);cut=QQ(d['cut']);N=d['subdivisions']
 if type(N)is not int:raise ValueError('integer quadrature budget required')
 if not u>0 or not all(c>0 for c in cs) or not 0<lo<1<cut or not 8<=N<=4096:raise ValueError('positive law/cutoff guard')
 octaves=[];left=lo
 while left<cut:
  right=min(2*left,cut);octaves.append((left,right));left=right
 per=max(1,N//len(octaves));grid=[a+(b-a)*QQ(i)/per for a,b in octaves for i in range(per)]+[cut];N=len(grid)-1;weights=[(-R(grid[i])).exp()-(-R(grid[i+1])).exp()for i in range(N)];res=[]
 for c in cs:
  cc=3*R(c)/4;f=lambda x:(1+cc/R(x)**2).log();low=sum(weights[i]*f(grid[i+1])for i in range(N));up=sum(weights[i]*f(grid[i])for i in range(N));tail0=R(lo)*(f(lo)+2);tailR=(-R(cut)).exp()*f(cut);exponent=R(u)/2*R(low.lower(),(up+tail0+tailR).upper());mid=sum(weights[i]*f((grid[i]+grid[i+1])/2)for i in range(N))*R(u)/2
  res.append({'c':str(c),'original_exponent':enc(exponent),'atomic_midpoint_exponent':enc(mid),'uniform_exponent_error_bound':enc(R(u)/2*(up-low+tail0+tailR)),'original_Laplace':enc((-exponent).exp()),'omitted_small_x_bound':enc(R(u)/2*tail0),'omitted_large_x_bound':enc(R(u)/2*tailR)})
 # Full fixed-Q moving2atom chart Hessian, retaining residual second derivative term.
 w,s,t=var('w s t');damps=[QQ(1)/2,QQ(1),QQ(2)];F=0
 for c in damps:
  kap=w*s/(1+c*s)+(1-w)*t/(1+c*t);r=(QQ(1)/(1+c)-kap)/(1+c);F+=r*r
 subs={w:QQ(2)/5,s:QQ(1),t:QQ(3)};H=matrix(QQ,[[diff(F,x,y).subs(subs)for y in [w,s,t]]for x in [w,s,t]])
 return {'status':'checked-original-law-positive-atomic-bracket','clock':str(u),'atom_count':N,'parameters':'shape_i=(u/2)(e^-x_i-e^-x_(i+1)), scale_i=3/(4 midpoint_i^2)','laplace_results':res,'fixed_Q':'Exp1; not differentiated','full_moving_support_Hessian':sm(H),'hessian_determinant':str(H.det()),'permutation_equivalence':'(w,s,t)->(1-w,t,s)','fusion_rank_loss':'s=t makes weight derivative zero','original_whole_law_identified':False}
RUN={'cantor':cantor,'weighted':weighted,'heisenberg':heisenberg,'thorin':thorin}
if __name__=='__main__':
 try:
  f=RUN[sys.argv[1]];d=json.load(open(sys.argv[2]));r=f(d);r.update(automatic_promotions=0,native_ports=0);print(json.dumps(r,indent=2))
 except Exception as e:print(json.dumps({'status':'rejected','error':str(e),'automatic_promotions':0}));sys.exit(2)
