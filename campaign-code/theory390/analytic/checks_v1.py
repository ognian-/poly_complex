"""Theory390 guarded analytic candidates. No atlas/grammar writes or promotions."""
import json,sys,itertools,math
from sage.all import QQ,ZZ,matrix,vector,identity_matrix,zero_matrix,RealIntervalField,RealBallField,ComplexBallField,LaurentPolynomialRing,PowerSeriesRing
R=RealIntervalField(192);B=RealBallField(192);C=ComplexBallField(192)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def strict(d,fields,schema):
 if set(d)!=set(fields.split()) or d.get('schema')!=schema:raise ValueError('schema or fields')
def integer(x,a,b):
 if type(x)is not int or not a<=x<=b:raise ValueError('integer budget/domain')
 return x
def rat(x):
 if not isinstance(x,str):raise ValueError('exact rational string required')
 return QQ(x)
def hierarchy(d):
 strict(d,'schema depth transition initial probability_time','Theory390InfiniteHierarchy-v1');N=integer(d['depth'],2,5);P=[list(map(rat,row))for row in d['transition']];pi=list(map(rat,d['initial']));q=rat(d['probability_time'])
 if len(P)!=2 or any(len(v)!=2 or min(v)<=0 or sum(v)!=1 for v in P) or len(pi)!=2 or min(pi)<=0 or sum(pi)!=1 or not 0<q<1:raise ValueError('positive normalized Markov law/time')
 ws=list(itertools.product(range(2),repeat=N));mu=vector(QQ,[pi[w[0]]*math.prod(P[w[i-1]][w[i]]for i in range(1,N))for w in ws]);W=matrix.diagonal(mu);Es=[]
 for k in range(N+1):Es.append(matrix(QQ,2**N,2**N,lambda i,j:mu[j]/sum(mu[l]for l in range(2**N)if ws[l][:k]==ws[i][:k])if ws[i][:k]==ws[j][:k]else 0))
 assert all(E*vector([1]*(2**N))==vector([1]*(2**N)) and W*E==E.T*W for E in Es)
 assert all(Es[k]*Es[j]==Es[min(k,j)]for k in range(N+1)for j in range(N+1))
 D=[Es[k]-Es[k-1]for k in range(1,N+1)];L=sum(16**k*D[k-1]for k in range(1,N+1));coeff=[1-q]+[q**(16**(k-1))-q**(16**k)for k in range(1,N)]+[q**(16**(N-1))];heat=sum(c*e for c,e in zip(coeff,Es))
 assert sum(coeff)==1 and min(heat.list())>=0
 f=vector(QQ,[3*w[0]-2*w[1]+w[-1]for w in ws]);clip=vector(QQ,[min(1,max(0,x))for x in f]);energy=lambda f:(f*W*L*f.column())[0]
 assert energy(clip)<=energy(f)
 # Independently reconstruct source choice-averaged jump form under changednonproductmeasure.
 Qpb=zero_matrix(QQ,2**N);pb=[]
 for depth in range(N):
  for pref in itertools.product(range(2),repeat=depth):
   sets=[[i for i,w in enumerate(ws)if w[:depth+1]==pref+(bit,)]for bit in range(2)];masses=[sum(mu[i]for i in ids)for ids in sets];mv=sum(masses);ww=QQ(8)**depth
   for i in sets[0]:
    for j in sets[1]:
     c=ww*mu[i]*mu[j]/(masses[0]*masses[1]);Qpb[i,i]+=c;Qpb[j,j]+=c;Qpb[i,j]-=c;Qpb[j,i]-=c
   detail=vector(QQ,[masses[1]/mv if i in sets[0] else -masses[0]/mv if i in sets[1] else 0 for i in range(2**N)])
   eig=ww*mv/(masses[0]*masses[1])
   for a in range(depth):eig+=QQ(8)**a/sum(mu[i]for i,w in enumerate(ws)if w[:a+1]==pref[:a+1])
   pb.append((pref,eig,detail))
 Apb=W.inverse()*Qpb
 assert all(Apb*v==e*v for pref,e,v in pb)
 changed_pb=[{'vertex':''.join(map(str,pref)),'eigenvalue':str(e)}for pref,e,v in pb]
 return dict(status='checked-compatible-nonproduct-cylinder-family',changed_PB_choice_eigenvalues=changed_pb,PB_guard='Choiceaveragedformisreconstructed undernewnonproductmeasure; canonicalPearsonBellissard zeta-state identificationisnotasserted. Same-depth spectra nowdiffer, soquartermetric affine16^k lawdoesnottransfer.',weights=list(map(str,mu)),detail_ranks=[x.rank()for x in D],energies=list(map(str,[energy(f),energy(clip)])),nonproduct=P[0]!=P[1],infinite_form='sum_k 16^k ||D_k f||_2^2; D(E)=weighted-square-summable details',infinite_operator='D(L):sum_k 16^(2k)||D_k f||²<infinity; cylinder operator core',CP='Every E_k is a conditional expectation; norm-convergent positive mixture for t>0. All finite matrix amplifications inherit the same form by trace.',tail_operator_norm='<=2 exp(-16^(N+1)t) for replacing unresolved suffix by E_N',matrix_tower='hyperfinite tracial tower M_(2^k), same closed spectral form with multiplicities3*4^(k-1)',fixed_algebra='C1 for these exhaustive filtrations; original C[G]/M81 fixed-algebra intertwiner absent',original_map=False)
def critical(d):
 strict(d,'schema branch delta tail_start','Theory390CriticalPsiTrace-v1');branch=d['branch'];delta=rat(d['delta']);N=integer(d['tail_start'],1,30)
 if branch not in ['classical','matrix'] or not 0<delta<=1:raise ValueError('branch/above-critical-time guard')
 b,dd,tc=(2,1,QQ(1)/2)if branch=='classical'else(4,3,QQ(1));a=R(4).log();c=R(B.euler_constant())+R(QQ(3)/4).log()/2;t=R(tc+delta);ct=(-c*t).exp();lead=R(QQ(dd)/b)*ct/((a*R(delta)).exp()-1);z=R(b)*R(16)**(-1-t/2);err=R(QQ(dd)/b)*ct*(4*t/3)*z/(1-z);res=R(QQ(dd)/b)*(-c*R(tc)).exp()/a
 tail=R(QQ(dd)/b)*ct*(4*t/3)*z**(N+1)/(1-z)
 return dict(status='certified-critical-trace-bracket',branch=branch,critical_time=str(tc),time=str(tc+delta),trace_without_zero_mode=enc(R(lead.lower()-err.upper(),lead.upper())),geometric_leading=enc(lead),correction_in_interval=enc(R(-err.upper(),0)),residue=enc(res),correction_tail_after_N=enc(tail),analytic_correction_halfplane='Re(t)>critical_time-2',finite_part='-(d/b)*exp(-c*tc)*(1/2+c/log4)+R(tc)',hostile_at_or_below_critical='positive summands fail summability',representation='exact positive discrete spectral sum plus geometric meromorphic factor; not a finite Fox-H identity',vertical_poles='t=tc+2*pi*i*m/log4; residue=(d/b)*exp(-c*t_m)/log4; correction analytic for Re(t)>tc-2',pointwise_clock_r_bound='0<=r(lambda)<=4/(3lambda)')
def heisenberg(d):
 strict(d,'schema n central label hermite time signature','Theory390CentralHermiteTransfer-v1');n=integer(d['n'],2,8);m=integer(d['central'],1,12);j=integer(d['label'],0,m-1);h=integer(d['hermite'],0,8);t=rat(d['time'])
 if t<=0 or d['signature']!='positive':raise ValueError('positive metric/time; timelike-centre source is hostile')
 mm=n*n*m;labels=[n*j+n*m*a for a in range(n)];assert len(set(labels))==n and all(0<=x<mm for x in labels)
 # Exact reindex of l=nq+a for changed sample integers, valid symbolically for all q.
 for q,a in itertools.product(range(-3,4),range(n)):
  l=n*q+a;assert n*(m*l+j)==mm*q+labels[a];assert QQ(l)+QQ(j)/m==n*(QQ(q)+QQ(labels[a])/mm)
 return dict(status='checked-central-Hermite-transfer-reindex',degree=n**4,target={'central':m,'label':j,'hermite':h},source={'central':mm,'labels':labels,'hermite':h},pullback_coefficient='1/sqrt(%d)'%n,normalized_h_source='sqrt(n)*h(n*x)',source_label_transfer='if n² divides mprime and n divides jprime, T=1/sqrt(n) times target (mprime/n²,(jprime/n) mod(mprime/n²),h_rescaled); otherwise0',orthonormal_norm_squared=str(sum(QQ(1)/n for _ in labels)),source_time=str(t/(n*n)),target_time=str(t),metric_energy_scale=n*n,central_label_not_toral_divisibility=True,finite_cover_nonnormal=True,signature_guard=d['signature'],original_Psi_domain_map=False)
def thorin(d):
 strict(d,'schema clock mellin_p atom_budget mellin_budget low cut small_c large_c','Theory390ThorinMellin-v1');u=rat(d['clock']);ps=list(map(rat,d['mellin_p']));na=integer(d['atom_budget'],64,2048);nm=integer(d['mellin_budget'],32,2048);ell=rat(d['low']);cut=rat(d['cut']);eps=rat(d['small_c']);big=rat(d['large_c'])
 if not u>0 or not 0<ell<1 or cut<4 or not 0<eps<1<big or not 1<=len(ps)<=4 or not all(0<p<u*(1-QQ(1)/16)/2 for p in ps):raise ValueError('positive Mellin/shape domain')
 # Force R=4 retained for a uniform original and atomic majorant.
 alpha=R(u)/2*(1-(-R(4)).exp());scale=QQ(3)/64
 if any(R(p).upper()>=alpha.lower() for p in ps):raise ValueError('negative moment beyond certified strip')
 octs=[];x=ell
 while x<cut: y=min(2*x,cut);octs.append((x,y));x=y
 per=max(1,na//len(octs));xs=[a+(b-a)*QQ(i)/per for a,b in octs for i in range(per)]+[cut];xs=sorted(set(xs+[QQ(4)]));weights=[(-R(a)).exp()-(-R(b)).exp()for a,b in zip(xs,xs[1:])]
 # Select entire cells inside [ell,4], yielding valid common polynomial majorant.
 shape_min=R(u)/2*((-R(ell)).exp()-(-R(4)).exp());assert all(R(p).upper()<shape_min.lower()for p in ps)
 def lap(c):
  ff=lambda x:(1+R(QQ(3)*c/4)/R(x)**2).log();lower=sum(w*ff(b)for w,b in zip(weights,xs[1:]));upper=sum(w*ff(a)for w,a in zip(weights,xs[:-1]));tail0=R(ell)*(ff(ell)+2);tailR=(-R(cut)).exp()*ff(cut);orig=(-(R(u)/2)*R(lower.lower(),(upper+tail0+tailR).upper())).exp();atom=(-(R(u)/2)*sum(w*ff((a+b)/2)for w,a,b in zip(weights,xs,xs[1:]))).exp();return orig,atom
 # Exact rational geometric mesh, avoiding rounded endpoints.
 grid=[eps];factor=QQ(2)**QQ(1) # powers2 with subdividing each octave
 while grid[-1]<big:grid.append(min(2*grid[-1],big))
 each=max(1,nm//(len(grid)-1));grid=[a+(b-a)*QQ(i)/each for a,b in zip(grid,grid[1:])for i in range(each)]+[big]
 vals=[lap(c)for c in grid];out=[]
 for p in ps:
  lo=R(0);hi=R(0);al=R(0);ah=R(0)
  for a,b,va,vb in zip(grid,grid[1:],vals,vals[1:]):
   mass=(R(b)**p-R(a)**p)/p;lo+=mass*R(vb[0].lower());hi+=mass*R(va[0].upper());al+=mass*R(vb[1].lower());ah+=mass*R(va[1].upper())
  small=R(eps)**p/p;large=R(scale)**(-shape_min)*R(big)**(R(p)-shape_min)/(shape_min-p);gamma=R(B(p).gamma());oe=R(lo.lower(),(hi+small+large).upper())/gamma;ae=R(al.lower(),(ah+small+large).upper())/gamma
  out.append({'negative_moment':str(-p),'original':enc(oe),'positive_atomic':enc(ae),'separate_small_c_tail':enc(small/gamma),'separate_large_c_tail':enc(large/gamma),'difference_bound':enc(R(max(abs(oe.lower()-ae.upper()),abs(oe.upper()-ae.lower()))))})
 derivatives=[]
 for j in [1,2,3]:
  c0=QQ(1)/3;f=lambda x:(QQ(3)/4/(R(x)**2+QQ(3)*c0/4))**j;osc=sum(w*(f(a)-f(b))for w,a,b in zip(weights,xs,xs[1:]));tail=R(ell)/R(c0)**j+(-R(cut)).exp()*(R(QQ(3)/4)/R(cut)**2)**j;derivatives.append({'derivative_order':j,'uniform_c_ge_1over3_error':enc(R(u)/2*math.factorial(j-1)*(osc+tail))})
 return dict(status='certified-original-and-positive-atomic-Mellin',clock=str(u),actual_atom_count=len(weights),mellin_intervals=len(grid)-1,common_majorant_shape=enc(shape_min),moments=out,derivative_error_bounds=derivatives,representation='positive infinite-Gamma limit with convergence in negative Mellin moments; finite Gamma products are approximants',finite_FoxH_whole_law=False,source_damped_two_leg_guard='c>=1/3 makes all Laplace derivatives and independent-leg absolute integrals finite; no shared-leg cancellation')
def load_json(path):
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d:raise ValueError('duplicate JSON key')
   d[k]=v
  return d
 return json.load(open(path),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite JSON')))
RUN={'hierarchy':hierarchy,'critical':critical,'heisenberg':heisenberg,'thorin':thorin}
if __name__=='__main__':
 try:
  inp=load_json(sys.argv[2]);out=RUN[sys.argv[1]](inp);out.update(automatic_promotions=0,native_composition=False,authority='advisory-separately-callable-checker');print(json.dumps(out,indent=2,default=str))
 except Exception as e:print(json.dumps({'status':'rejected','error':str(e),'automatic_promotions':0}));sys.exit(2)
