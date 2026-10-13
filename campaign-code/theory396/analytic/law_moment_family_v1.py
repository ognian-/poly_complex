"""Changed fourth-residue and regular-moment family; certified source convex hull."""
from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path('campaign-code/theory395/analytic').resolve()))
from law_tools_v1 import law,enc,R,B
from sage.all import QQ,matrix,vector,PolynomialRing
import numpy as np
from scipy.optimize import root
D=Path(__file__).parent
m=[QQ(8)/9,QQ(272)/189,QQ(23680)/5103];T=2/R.pi().sqrt()*(5*R(B.euler_constant()+B(QQ(3)/4).log()/2)).exp();qs=[QQ(1),QQ(2),QQ(3),-QQ(5)/2,-QQ(3)/2]
old=json.load(open('campaign-code/theory393/analytic/thorin-output-v1.json'));pL,pH=map(QQ,old['original_regular_moment'])
def values(v,p,interval=False):
 z=v[:3];w=[v[3],v[4],1-v[3]-v[4]]
 targets=[*m,T,3*T*p]
 return vector(R,[sum(wi*zi**q for zi,wi in zip(z,w))-tar for q,tar in zip(qs,targets)])
def jac(v):
 z=v[:3];w=[v[3],v[4],1-v[3]-v[4]]
 return matrix(R,5,5,lambda i,j:w[j]*qs[i]*z[j]**(qs[i]-1)if j<3 else z[j-3]**qs[i]-z[2]**qs[i])
def fn(v,p):
 z=v[:3];w=[v[3],v[4],1-v[3]-v[4]];tar=[*map(float,m),float(T.center()),3*float(T.center())*p]
 return [sum(wi*zi**float(q)for zi,wi in zip(z,w))-t for q,t in zip(qs,tar)]
# Each parameter cell includes its endpoints; actual unknown p1 is in their union.
N=800;rows=[];cent=np.array([.2208,.8852,4.9461,.2019,.7641]);fifthlo=None;fifthhi=None
for k in range(N):
 pa=pL+(pH-pL)*k/N;pb=pL+(pH-pL)*(k+1)/N;pr=R(pa,pb)
 o=root(lambda v:fn(v,float(pr.center())),cent,tol=1e-11);assert np.linalg.norm(o.fun)<1e-9;cent=o.x
 cv=vector(R,[QQ(round(float(x)*10**14))/10**14 for x in cent]);J=jac(cv);C=matrix(QQ,5,5,[x.center().exact_rational()for x in J.list()]).inverse().change_ring(R)
 residual=C*values(cv,pr);err=max(abs(t).upper()for t in residual);rads=[2*QQ(abs(t).upper())+QQ(1)/10**10 for t in residual];rad=max(rads)
 box=vector(R,[t+R(-r,r)for t,r in zip(cv,rads)]);assert min(t.lower()for t in box[:3])>0 and box[3].lower()>0 and box[4].lower()>0 and (1-box[3]-box[4]).lower()>0
 defect=matrix.identity(R,5)-C*jac(box);con=max(sum(abs(defect[i,j]).upper()*rads[j]/rads[i] for j in range(5)) for i in range(5));assert con<QQ(1)/2,(k,con,err,rad)
 z=box[:3];w=[box[3],box[4],1-box[3]-box[4]];m4=sum(wi*zi**4 for zi,wi in zip(z,w))
 fifthlo=m4.lower()if fifthlo is None else min(fifthlo,m4.lower());fifthhi=m4.upper()if fifthhi is None else max(fifthhi,m4.upper())
 rows.append({'p1_parameter':[str(pa),str(pb)],'center':[str(x.center().exact_rational())for x in cv],'coordinate_radii':list(map(str,rads)),'contraction':enc(con),'preconditioned_residual':enc(err),'fourth_tilted_moment':enc(m4)})
literal4=QQ(14279168)/505197;assert fifthhi<literal4
out={'schema':'Theory396FourResidueRegularMomentFamily-v1','tests':[13],'parameter_p1':list(map(str,[pL,pH])),'parameter_cells':rows,'positive_components':3,'family':'Positive scale mixture of BetaPrime(5/2,1/2), z_i=1/theta_i, ordinary probability pi_i=w_i z_i^-5/2/T.','matched_exactly':['normalization','physical_strip -1/2<Re p<5/2','first_four_simple_right_Mellin_residues','actual_original_regular_Mellin_value_at_p1'],'verification':'Each entire p1 cell has contraction self-map on saved positive five-variable box, so its unique root defines a positive three-scale mixture for every p1 in the inherited original interval. Exact targets are m1=8/9,m2=272/189,m3=23680/5103,T and3T*p1.','fifth_residue_disproof':{'candidate_fourth_tilted_moment':enc(R(fifthlo,fifthhi)),'literal_fourth_tilted_moment':str(literal4),'disjoint':True},'pole_multiplicities':'Finite positive BetaPrime mixtures have simple poles on both endpoint progressions; farther literal logarithmic poles remain independent whole-law constraints.','authority':'interval-certified existence family; root adjudication required','whole_law':False,'automatic_promotions':0,'native_composition':False}
(D/'four-residue-moment-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Exposed-face certificate for the whole convex hull of compactified atoms.
prev=json.load(open('campaign-code/theory395/analytic/boundary-minimizer-output-v1.json'));u0=R(*map(QQ,prev['u_interval']));w0=R(*map(QQ,prev['weight_interval']));cc=[QQ(1)/3,QQ(2)/3,QQ(4)/3];Ls=[law(2*c)[0]for c in cc];ys=[law(2*c)[1]for c in cc]
phi=lambda u,c:u/(1+(c-1)*u)
v=[w0*phi(u0,c)+(1-w0)/c for c in cc];rr=[v[i]-ys[i]for i in range(3)];g0=-sum(Ls[i]*rr[i]*v[i]for i in range(3));coef=-g0/u0**2
assert g0.lower()>0 and coef.upper()<0
PR=PolynomialRing(R,'u');u=PR.gen();ds=[1+(c-1)*u for c in cc];den=math.prod(ds)
poly=sum(Ls[i]*rr[i]*(u*math.prod(ds[j]for j in range(3)if j!=i)-v[i]*den)for i in range(3))
out={'schema':'Theory396AllAtomicObjective-v1','tests':[41],'g0_interval':enc(g0),'leading_factor_C':enc(coef),'numerator_coefficients':[enc(x)for x in poly.list()],'exact_factorization':'D(u) g(u)=C(u-u0)^2(u-1), C<0, D(u)=product_i(1+(c_i-1)u)>0 on[0,1]. Stationarity supplies double rootu0, weight derivative supplies both support zerosu0,1, degree<=3 makes factorization exact.','result':'The395 two-atom boundary optimizer is the unique probability measure minimizer among ALL probability laws of compactified atoms[0,1], finite or infinite support.','proof':'g>=0 pointwise; F(v_new)-F(v*)=2integral g dnu+||v_new-v*||_L²>=0. Equality forces support{u0,1}; distinct atom vectors force the original weight.','finite_positive_support_nonattainment':True,'derivative_tail':'phi derivative orderk in physical atom s equals(-1)^(k+1) k! c^(k-1)/(1+cs)^(k+1), k>=1; uniform c>=1/3 supplies Ck*s^(-k-1).','hostile':'No derivative/Fisher/RKHS objective identity; only the literal three-observer squared-mean objective with its unchanged omitted constant.','automatic_promotions':0,'native_composition':False}
(D/'all-atomic-objective-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('certified fourth-residue family',N,'fifth range',R(fifthlo,fifthhi),'literal',literal4,'all-atomic g0',g0)
# New decreasing damping: polynomially damped feature weights, not a lower damping floor.
cs=[QQ(1)/3,QQ(1)/5,QQ(1)/9,QQ(1)/17];ks=[law(c)[1]for c in cs]
G=matrix(R,4,4,lambda i,j:(lambda L,k,s:L*(k*k+s-(ks[i]+ks[j])*k+ks[i]*ks[j]))(*law(cs[i]+cs[j])))
assert all(G[:k,:k].det().lower()>0 for k in range(1,5))
out={'schema':'Theory396VanishingDamping-v1','tests':[14,49],'new_family':'c_n=1/(n+1), h_n=2^(-n/2)exp(-c_nx)(x-kappa(c_n)), n>=0','uniform_kernel_bound':'sum|h_n(x)|² <=12(1/e+5/2)² by |exp(-cx)(x-kappa)|<=(1/e+5/2)/c.','trace_bound':'same12(1/e+5/2)², infinite rank by distinct exponentials','changed_finite_c':list(map(str,cs)),'Gram_minors':[enc(G[:k,:k].det())for k in range(1,5)],'sharp_trace_threshold':'For c_n=(n+1)^(-a), squared feature coefficient(n+1)^(-p), trace finite iff p>1+3a/2, from actual time5 law variance asymptotic(5sqrt3pi/16)(2c)^(-3/2). Uniform pointwise bound p>1+2a is sufficient, not necessary.','source_guard':'Finite Thorin mass5/2 retained; undamped first moment infinite, no undamped feature or arbitrary RKHS theorem.','automatic_promotions':0,'native_composition':False}
(D/'vanishing-damping-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
