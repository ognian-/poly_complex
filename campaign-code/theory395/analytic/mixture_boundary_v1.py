"""New positive three-residue strip-matched law and exact boundary minimizer isolation."""
from sage.all import QQ,PolynomialRing,matrix
from pathlib import Path
import json,math
from law_tools_v1 import B,R,enc,law
D=Path(__file__).parent
# Two scale mixture of BetaPrime(5/2,1/2) with its original physical strip.
m=QQ(8)/9;v=QQ(272)/189-m*m;c0=R(B.euler_constant()+B(QQ(3)/4).log()/2);T=2/R.pi().sqrt()*(5*c0).exp()
def params(z):
 zp=m+v/(m-z);w=v/(v+(m-z)**2);f=w*z**(-QQ(5)/2)+(1-w)*zp**(-QQ(5)/2)-T
 return zp,w,f
lo,hi=QQ(3)/10,QQ(2)/5;assert params(R(lo))[2].lower()>0 and params(R(hi))[2].upper()<0
for _ in range(100):
 mid=(lo+hi)/2;val=params(R(mid))[2]
 if val.lower()>0:lo=mid
 elif val.upper()<0:hi=mid
 else:break
z=R(lo,hi);zp,w,_=params(z);prob=w*z**(-QQ(5)/2)/T
p1=(prob*z+(1-prob)*zp)/3
old=json.load(open('campaign-code/theory393/analytic/thorin-output-v1.json'));literal=R(*map(QQ,old['original_regular_moment']));assert not p1.overlaps(literal)
third=6*(w*z*z+(1-w)*zp*zp);assert QQ(544)/63 in third
fourth=10*(w*z**3+(1-w)*zp**3)
rs=[None]+[(QQ((-1)**(j+1)*math.factorial(2*j))/(2*j))*(QQ(4)/3)**j for j in range(1,4)];cs=[QQ(1)]
for n in range(1,4):cs.append(-5*sum(j*rs[j]*cs[n-j]for j in range(1,n+1))/n)
literal4=-cs[3]/(QQ(5)/2*QQ(7)/2*QQ(9)/2);assert literal4 not in fourth
out={'schema':'Theory395ThreeResidueMixture-v1','tests':[13],'candidate':'p theta1 BetaPrime(5/2,1/2)+(1-p) theta2 BetaPrime(5/2,1/2) as a positive mixture, theta_i=1/z_i','z1':enc(z),'z2':enc(zp),'tilted_weight':enc(w),'probability_weight':enc(prob),'existence':'Continuous scalar normalization has opposite endpoint signs on saved rational bracket; any root there gives the exact three matching residues. No global family uniqueness claimed.','normalization_equation':'w z1^-5/2+(1-w) z2^-5/2=T=2 exp(5c0)/sqrt(pi)','moments':'w z1+(1-w)z2=8/9 and w z1²+(1-w)z2²=272/189 exactly by parametrization','physical_strip':'-1/2<Re(p)<5/2, both components have it; positive mixture retains endpoints and pole simplicity at the first four right poles.','first_three_residues':'exactly matched by normalization and the two tilted moments','regular_p1':enc(p1),'literal_regular_p1':enc(literal),'fourth_ratio':enc(fourth),'literal_fourth_ratio':str(literal4),'positive_mixture_rejected_as_whole_law':True,'unrestricted_FoxH_question_open':True,'automatic_promotions':0,'native_composition':False}
(D/'three-residue-mixture-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# On the infinite-support boundary, eliminate w and isolate all stationary roots.
cc=[QQ(1)/3,QQ(2)/3,QQ(4)/3];Ls=[law(2*c)[0]for c in cc];ys=[law(2*c)[1]for c in cc]
PR=PolynomialRing(R,'u');u=PR.gen();ds=[1+(c-1)*u for c in cc];den=math.prod(ds)
# a_i=-(1-u)/(c_i d_i); A=(1-u)²N_A/den²; B=(1-u)N_B/den.
NA=sum(Ls[i]*math.prod(ds[j]for j in range(3)if j!=i)**2/cc[i]**2 for i in range(3));NB=-sum(Ls[i]*(1/cc[i]-ys[i])*math.prod(ds[j]for j in range(3)if j!=i)/cc[i]for i in range(3))
# Stationarity of C-NB²/NA: NB*(NB*NA'-2NB'*NA)=0.
N=NB*NA.derivative()-2*NB.derivative()*NA
# Robust polynomial divisions above are exact structural quotients on interval coefficients.
def bern(poly,a=QQ(0),b=QQ(1)):
 x=PR.gen();g=poly(a+(b-a)*x);d=g.degree();return[sum(g[j]*QQ(math.comb(k,j))/math.comb(d,j)for j in range(k+1))for k in range(d+1)]
def signs(b):return[-1 if c.upper()<0 else 1 if c.lower()>0 else 0 for c in b]
bs=signs(bern(N));print('Ndegree/sign',N.degree(),bs,flush=True)
# Recursively exclude zero-free intervals and isolate each sign variation-one branch.
pending=[(QQ(0),QQ(1))];roots=[];excluded=[]
while pending:
 a,b=pending.pop();sg=signs(bern(N,a,b));vari=sum(x!=y for x,y in zip(sg,sg[1:])if x and y)
 if 0 not in sg and vari==0:excluded.append([str(a),str(b)]);continue
 if 0 not in sg and vari==1 and N(R(a)).upper()*N(R(b)).lower()<0:
  roots.append([a,b]);continue
 if b-a<QQ(1)/2**20:raise AssertionError(('unresolved boundary',a,b,sg))
 m0=(a+b)/2;pending.extend([(a,m0),(m0,b)])
assert len(roots)==1
lo,hi=roots[0]
for _ in range(100):
 mid=(lo+hi)/2;val=N(R(mid));lv=N(R(lo))
 if val.contains_zero():break
 if (val.lower()>0)==(lv.lower()>0):lo=mid
 else:hi=mid
ur=R(lo,hi);ar=(1-ur)**2*NA(ur)/den(ur)**2;br=(1-ur)*NB(ur)/den(ur);wr=-br/ar;assert wr.lower()>0 and wr.upper()<1
phi=lambda v,c:v/(1+(c-1)*v)
val=sum(Ls[i]*(wr*phi(ur,cc[i])+(1-wr)/cc[i]-ys[i])**2 for i in range(3));C0=sum(Ls[i]*(1/cc[i]-ys[i])**2 for i in range(3))
# NB has no zero on [0,1], so eliminated derivative roots are complete.
assert all(x<0 for x in signs(bern(NB)))
# Earlier compact-boundary proof is a necessary input locating every global minimizer here.
previous=json.load(open('campaign-code/theory394/analytic/compact-objective-output-v1.json'));assert previous['all_compactified_minimizers_on_infinite_support_stratum']
out={'schema':'Theory395UniqueInfiniteBoundary-v1','tests':[41],'u_interval':enc(ur),'finite_support_s_interval':enc(ur/(1-ur)),'weight_interval':enc(wr),'objective_interval':enc(val),'stationarity_polynomial_degree':int(N.degree()),'Bernstein_signs_global':bs,'stationary_roots':1,'zero_free_intervals':excluded,'root_isolation_interval':[str(lo),str(hi)],'full_boundary_argument':'A>0, B<0, eliminate w=-B/A. The actual eliminated stationary polynomial has exactly one root in(0,1), with0<w<1. Prior independently checked compact-boundary localization makes it the unique global compactified minimizer.','finite_support_nonattainment':True,'finite_support_approximation_bound':'For t>=s and t>=1, phi_c(t/(1+t)) differs from1/c by <=1/(c²t). With residual |r_i|<=1/c_i+y_i, |F_t-F_infty| <=sum L_i[2(1/c_i+y_i)/(c_i²t)+1/(c_i^4 t²)]. Thus t>=K/epsilon gives an explicit cost; no finite t attains.','leading_error_bound_constant':enc(sum(Ls[i]*(2*(1/cc[i]+ys[i])/cc[i]**2+1/cc[i]**4)for i in range(3))),'same_omitted_source_constant':True,'Fisher_KSD_identification':False,'automatic_promotions':0,'native_composition':False}
(D/'boundary-minimizer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('mixture p1',p1,'boundary',ur,wr,val,flush=True)
