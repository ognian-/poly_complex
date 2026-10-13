"""New source constructors, damped Gram and compactified objective probes."""
from sage.all import QQ,ZZ,RealBallField,ComplexBallField,RealIntervalField,matrix,vector,PolynomialRing
from pathlib import Path
import json,itertools,math,heapq
D=Path(__file__).parent;R=RealIntervalField(180);B=RealBallField(200);C=ComplexBallField(200)
def enc(v):v=R(v);return[str(v.lower().exact_rational()),str(v.upper().exact_rational())]
def save(n,v):v.update(automatic_promotions=0,native_composition=False);(D/(n+'-output-v1.json')).write_text(json.dumps(v,indent=2,default=str)+'\n')

# Weighted radix construction provides actual intervals of positive volume.
p=[QQ(5)/9,QQ(4)/9];leaves={():[QQ(0),QQ(1)]}
for k in range(6):
 for w in list(leaves):
  if len(w)!=k:continue
  l,r=leaves[w];m=l+(r-l)*p[0];leaves[w+(0,)]=[l,m];leaves[w+(1,)]=[m,r]
for w,(l,r)in leaves.items():assert r-l==math.prod(p[b]for b in w)
# Underdensity2x, F=x² and physicalinterval[sqrtl,sqrtr] has exactly r-l mass.
preimage=[{'word':''.join(map(str,w)),'CDF_interval':list(map(str,leaves[w])),'physical_preimage':'[sqrt(%s),sqrt(%s)]'%tuple(map(str,leaves[w])),'weighted_mass':str(leaves[w][1]-leaves[w][0])}for w in leaves if len(w)==4]
# Changed tilt couples disjoint primitive streams: streamA positions0,2;B1,3.
joint={}
for w in itertools.product(range(2),repeat=4):
 u=2*w[0]+w[2];v=2*w[1]+w[3];joint[u,v]=math.prod(p[b]for b in w)*(1+w[0]*w[1])
Z=sum(joint.values());joint={k:v/Z for k,v in joint.items()};mA=[sum(joint[u,v]for v in range(4))for u in range(4)];mB=[sum(joint[u,v]for u in range(4))for v in range(4)]
MI=sum(R(z)*(R(z/(mA[u]*mB[v]))).log()for(u,v),z in joint.items());assert MI.lower()>0
entropy=lambda masses:-sum(R(x)*R(x).log()for x in masses if x)
HU=entropy(mA);HV=entropy(mB);HUV=entropy(joint.values());assert (HU+HV-HUV-MI).contains_zero()
carry=[sum(z for(u,v),z in joint.items()if(u+v)//4==c)for c in [0,1]]
ac=[sum(z for(uu,v),z in joint.items()if uu==u and(u+v)//4==c)for u in range(4)for c in[0,1]]
HAC=entropy(ac)
a,b,c=QQ(3)/5,QQ(11)/4,QQ(13)/5;EX=a/(b-1);EY=a/(c-1);EXY=a*(a+1)/((b-1)*(c-1));cov=EXY-EX*EY;assert cov>0
save('streams',{'tests':[8,49,65],'declared_geometric_receiver':'[0,1], density2x dx; weightedradix Bernoulli4/9 coordinate via F(x)=x²','four_digit_preimages':preimage,'positive_volume':True,'stopping':'finiteprefix event declared by constructor; original-12event and prescribed dynamics absent','unconditioned_disjoint_streams':'even/odd primitive digits independent; exact prefixconditionalunusedtail remains iid','tilted_joint':[{'u':u,'v':v,'mass':str(z),'carry':(u+v)//4}for(u,v),z in joint.items()],'tilt_normalizer':str(Z),'mutual_information':enc(MI),'carry_masses':list(map(str,carry)),'entropy_joint':enc(HUV),'conditional_entropy_B_given_A':enc(HUV-HU),'conditional_entropy_B_given_A_carry':enc(HUV-HAC),'joint_A_carry':list(map(str,ac)),'Gamma_DAG':{'means':list(map(str,[EX,EY])),'joint_first_product':str(EXY),'covariance':str(cov),'primitive_partition':'A,B,C requirethreeindependentunusedstreams;A deliberately shared inbothratios'},'physical_event_map':False,'native_random_port':False})

# New law family: Beta ratio of independent Gamma variables, with totalindependence.
a,b=QQ(2)/7,QQ(5)/11
mom=[QQ(1)]
for n in range(1,10):mom.append(mom[-1]*(a+n-1)/(a+b+n-1))
rows=[]
for n in range(8):
 stein=n*(mom[n]-mom[n+1])+a*mom[n]-(a+b)*mom[n+1]
 biased=math.prod((a+1+j)/(a+b+1+j)for j in range(n))
 assert stein==0 and mom[n+1]==a/(a+b)*biased
 rows.append({'n':n,'Stein_residual':str(stein),'sizebias_residual':'0'})
save('beta-family',{'tests':[14],'family_id':'beta-ratio-total-gamma-independent-v1','parameters':list(map(str,[a,b])),'new_construction':'U=A/(A+B),T=A+B for independentGamma(a),Gamma(b),commonrate1','Jacobian':'(A,B)=(UT,(1-U)T), determinantT; densityfactorizes intoBeta(a,b)timesGamma(a+b)','routes':['Jacobianthenbeta integrationbyparts','independentGamma sizeshift thenBeta sizebias'],'exact_checks':rows,'moment_domain':'Re q>-a forE[U^q]; boundary term x^a(1-x)^b f(x)→0 needed forStein','hostile_exponent':{'s':str(a+QQ(1)/10),'test':'f=x^-s','rejected':'nonintegrable lowerboundary term'},'dependency_hostile':'ReplacingA/(A+B) byA/(A+C) whilekeepingT=A+B destroys theJacobian factorization; sharedA remainsdependent.','independent_family_count':1,'root_policy_evaluation':'notrunhere; freeze familybeforeanyfit','native_random_port':False})

# Literal time5 transforms, with Arb finite integral and explicitpositive tail.
c0=B.euler_constant()+B(QQ(3)/4).log()/2;cut=220
cache={}
def law(c):
 c=QQ(c)
 if c in cache:return cache[c]
 rat=QQ(3)*c/4
 integ=lambda f:C.integral(f,0,cut,abs_tol=B(2)**-175,rel_tol=B(2)**-175).real()
 rr=integ(lambda x,analytic:(-x).exp()*(1+QQ(4)/(3*c)*x*x).log(analytic=analytic)/2)
 rr=rr.add_error(B(QQ(2)/(3*c)*(cut*cut+2*cut+2))*(-B(cut)).exp())
 psi=5*(c0+B(c).log()/2+rr)
 k=integ(lambda x,analytic:QQ(15)/8*(-x).exp()/(x*x+rat));k=k.add_error(B(QQ(15)/8)/rat*(-B(cut)).exp())
 sec=integ(lambda x,analytic:QQ(45)/32*(-x).exp()/(x*x+rat)**2);sec=sec.add_error(B(QQ(45)/32)/rat**2*(-B(cut)).exp())
 cache[c]=(R((-psi).exp()),R(k),R(sec));return cache[c]

# Match bothfirstresidues with BetaPrime(5/2,beta), then inspectstrip andregularmoment.
alpha=QQ(5)/2;target=(-5*c0).exp()
def amp(beta):beta=B(beta);theta=3*(alpha+beta)/8;return (beta+alpha).gamma()/beta.gamma()/theta**alpha
lo=QQ(1)/100000;hi=QQ(1)/2;assert amp(lo)<target and amp(hi)>target
for _ in range(80):
 mid=(lo+hi)/2;v=amp(mid)
 if v<target:lo=mid
 elif v>target:hi=mid
 else:break
bet=R(lo,hi);theta=3*(alpha+bet)/8;regular=bet/((alpha-1)*theta)
old=json.load(open('campaign-code/theory393/analytic/thorin-output-v1.json'));orig=R(*map(QQ,old['original_regular_moment']))
assert not regular.overlaps(orig)
third=(alpha+bet)*(alpha+bet+1)/(2*theta**2);literal_third=QQ(544)/63
assert literal_third not in third
save('two-residue',{'tests':[13],'candidate':'theta*BetaPrime(5/2,beta), theta=3(5/2+beta)/8','beta_interval':enc(bet),'theta_interval':enc(theta),'first_residue_equation':'theta^(-5/2) Gamma(5/2+beta)/Gamma(beta)=exp(-5c0)','second_residue_ratio':'(5/2+beta)/theta=8/3 exactly','uniqueness':'Derivative logamplitude=digamma(beta+alpha)-digamma(beta)-alpha/(beta+alpha)>0 fromtrigamma(x)>1/x; thus unique positivefit.','regular_p1_candidate':enc(regular),'regular_p1_original':enc(orig),'regular_disjoint':True,'third_residue_ratio_candidate':enc(third),'third_residue_ratio_literal':str(literal_third),'third_residue_disjoint':True,'right_poles':'candidate simple at5/2+n; firstthree literalpoles are simple byits firstthreeLaplace asymptoticcoefficients; thirdresidue differs','physical_strip':'candidateRe p>-beta versus literalRe p>-1/2;beta<1/2 so tailordersalreadydifferent','whole_FoxH_question_open':True})

# Three-feature source two-leg observer; independentcopyGram differs.
cs=[QQ(1)/7,QQ(5)/4,QQ(3)];ks={c:law(c)[1]for c in cs}
G=matrix(R,3,3,lambda i,j:(lambda L,k,s:L*(k*k+s-(ks[cs[i]]+ks[cs[j]])*k+ks[cs[i]]*ks[cs[j]]))(*law(cs[i]+cs[j])))
assert all(G[:n,:n].det().lower()>0 for n in [1,2,3])
save('three-leg-gram',{'source_action':28,'tests':[13,14,49,65],'damping':list(map(str,cs)),'sharedcopyGram':[[enc(G[i,j])for j in range(3)]for i in range(3)],'principal_determinants':[enc(G[:n,:n].det())for n in[1,2,3]],'independentcopy_entries':'0 by exact centeredSteinmean, providedcopiesprimitiveindependent','tail_guard':'xexp(-cx) bounded; s/(1+cs)<=1/c andThorinmass5/2 justifybothiteratedintegrals','undamped_first_moment_guard':'infinite, rejectc0','finite_feature_envelope_only':True})

# Compactification and allboundary strata, objectiveconstant omitted consistently.
cs=[QQ(1)/3,QQ(2)/3,QQ(4)/3];Ls=[law(2*c)[0]for c in cs];ys=[law(2*c)[1]for c in cs]
phi=lambda u,c:u/(1+(c-1)*u)
def objective(w,u,v):return sum(L*(w*phi(u,c)+(1-w)*phi(v,c)-y)**2 for L,y,c in zip(Ls,ys,cs))
M=matrix(R,[[1,-c*y,c-c*c*y]for c,y in zip(cs,ys)]);Mc=matrix(M);Mc.set_column(2,vector(R,ys));P=Mc.det()/M.det();assert P.upper()<0
# Oneatom derivative numerator: positive denominators, Bernstein signvariation1.
PR=PolynomialRing(R,'u');u=PR.gen();ds=[1+(c-1)*u for c in cs]
num=sum(2*Ls[i]*(u-ys[i]*ds[i])*math.prod(ds[j]**3 for j in range(3)if j!=i)for i in range(3));degree=num.degree();bern=[sum(num[j]*QQ(math.comb(k,j))/math.comb(degree,j)for j in range(k+1))for k in range(degree+1)]
signs=[-1 if v.upper()<0 else 1 if v.lower()>0 else 0 for v in bern];variations=sum(a!=b for a,b in zip(signs,signs[1:])if a and b)
assert 0 not in signs and variations==1
lo,hi=QQ(0),QQ(1)
for _ in range(70):
 mid=(lo+hi)/2;v=num(R(mid))
 if v.upper()<0:lo=mid
 elif v.lower()>0:hi=mid
 else:break
root=R(lo,hi);onevalue=objective(R(0),root,root)
# Outward lower bounds over everycompactboundary box. Midpoint upperbounds are actualadmissibleboundaryvalues.
def boundary(name,budget=5000):
 def ev(box):
  w=R(box[0],box[1]);v=R(box[2],box[3]);return objective(w,R(0),v)if name=='s0'else objective(w,v,R(1))
 queue=[];serial=0;box=(QQ(0),QQ(1),QQ(0),QQ(1));heapq.heappush(queue,(ev(box).lower(),serial,box));best=R(100);bestpoint=None
 for it in range(budget):
  lb,_,box=heapq.heappop(queue)
  if lb>best.upper():continue
  w=(box[0]+box[1])/2;v=(box[2]+box[3])/2;val=ev((w,w,v,v))
  if val.upper()<best.upper():best=val;bestpoint=(w,v)
  widths=[box[1]-box[0],box[3]-box[2]];j=0 if widths[0]>=widths[1]else 2;mid=(box[j]+box[j+1])/2
  for side in [0,1]:
   new=list(box);new[j+1 if side==0 else j]=mid;new=tuple(new);val=ev(new)
   if val.lower()<=best.upper():serial+=1;heapq.heappush(queue,(val.lower(),serial,new))
  if not queue:break
 lower=min([v[0]for v in queue]+[best.lower()]);return{'stratum':name,'boxes_split':it+1,'remaining_boxes':len(queue),'lower_bound':str(lower.exact_rational()),'upper_bound':str(best.upper().exact_rational()),'best_parameter_w_u_or_v':list(map(str,bestpoint))}
strata=[boundary('s0'),boundary('tinf')]
assert QQ(strata[1]['upper_bound'])<QQ(strata[0]['lower_bound']) and R(QQ(strata[1]['upper_bound'])).upper()<onevalue.lower()
global_lo=min([R(QQ(x['lower_bound'])).lower()for x in strata]+[onevalue.lower()]);global_hi=min([R(QQ(x['upper_bound'])).upper()for x in strata]+[onevalue.upper()])
save('compact-objective',{'tests':[41],'parameters':'u=s/(1+s),v=t/(1+t),0<=u<=v<=1,0<=w<=1','objective':'sum L(2c)(kappa(c)-Psi5prime(2c))²; same omittedconstantallcomparisons','positive_interior_interpolation_P':enc(P),'oneatom':{'Bernstein_signs':signs,'unique_root_u':enc(root),'unique_root_s':enc(root/(1-root)),'value':enc(onevalue)},'other_boundary_strata':strata,'global_infimum_nonconstantpart_interval':[str(global_lo.exact_rational()),str(global_hi.exact_rational())],'coverage':'w0/w1 andu=v areoneatom;s0 andtinf fullycoveredincludingcorners. NointeriorstationarysinceP<0. Compactcontinuousminimum thereforelies oncoveredboundary.','global_infimum_not_attained_at_finite_positive_parameters':True,'all_compactified_minimizers_on_infinite_support_stratum':True,'exact_optimizer_claim':False,'residual':'Refinewinnerstratumandisolateitsfullstationarypoint for exact optimizer; originalFisher/KSD equality and unrestrictedsourcefamily remainopen.'})
print('laws_streams:weightedcylinders betaStein tworesidues threefeatureGram compactboundaries')
