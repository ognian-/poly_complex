from pathlib import Path
import sys,json,math
sys.path.insert(0,str(Path('campaign-code/theory395/analytic').resolve()))
from law_tools_v1 import law,enc,R,B
from sage.all import QQ,matrix,vector,PolynomialRing
import numpy as np
from scipy.optimize import root
D=Path(__file__).parent
PR=PolynomialRing(QQ,'v');v=PR.gen()
b=[0]+[(-1)**(k+1)*QQ(4)**k/3**k*math.factorial(2*k)/(2*k) for k in range(1,7)]
co=[QQ(1)]
for n in range(1,7):co.append(sum(-5*k*b[k]*co[n-k] for k in range(1,n+1))/n)
mm=[(-1)**k*co[k]*math.factorial(k)/(math.prod(QQ(3)+j for j in range(k))*math.prod(QQ(5)/2+j for j in range(k))) for k in range(1,7)]
assert mm[:4]==[QQ(8)/9,QQ(272)/189,QQ(23680)/5103,QQ(14279168)/505197]
T=2/R.pi().sqrt()*(5*R(B.euler_constant()+B(QQ(3)/4).log()/2)).exp()
old=json.load(open('campaign-code/theory393/analytic/thorin-output-v1.json'));pL,pH=map(QQ,old['original_regular_moment'])
qs=[QQ(1),QQ(2),QQ(3),QQ(4),-QQ(5)/2,-QQ(3)/2]
def fields(v):return list(v[:3])+[R(20)],[v[3],v[4],1-sum(v[3:]),v[5]]
def fun(v,p):
 z,w=fields(v);return vector(R,[sum(wi*zi**q for zi,wi in zip(z,w))-tar for q,tar in zip(qs,list(mm[:4])+[T,3*T*p])])
def jac(v):
 z,w=fields(v);return matrix(R,6,6,lambda i,j:w[j]*qs[i]*z[j]**(qs[i]-1) if j<3 else z[[0,1,3][j-3]]**qs[i]-z[2]**qs[i])
def numeric(v,p):
 z=list(v[:3])+[20.];w=[v[3],v[4],1-sum(v[3:]),v[5]];targets=list(map(float,mm[:4]))+[float(T.center()),3*float(T.center())*p]
 return np.array([sum(wi*zi**float(q) for zi,wi in zip(z,w))-t for q,t in zip(qs,targets)])/np.array(targets)
N=2400;center=np.array([.216,.83,4.03,.1873,.7588,.000086]);rows=[];range5=None;range2=None
for k in range(N):
 pa=pL+(pH-pL)*k/N;pb=pL+(pH-pL)*(k+1)/N;pr=R(pa,pb)
 o=root(lambda v:numeric(v,float(pr.center())),center,tol=1e-11);assert np.linalg.norm(o.fun)<1e-8,(k,o.fun);center=o.x
 cv=vector(R,[QQ(round(float(x)*10**15))/10**15 for x in center]);C=matrix(QQ,6,6,[x.center().exact_rational() for x in jac(cv).list()]).inverse().change_ring(R)
 residual=C*fun(cv,pr);rads=[2*QQ(abs(x).upper())+QQ(1)/10**12 for x in residual];box=vector(R,[x+R(-r,r) for x,r in zip(cv,rads)]);z,w=fields(box)
 assert all(x.lower()>0 for x in z+w)
 defect=matrix.identity(R,6)-C*jac(box);con=max(sum(abs(defect[i,j]).upper()*rads[j]/rads[i] for j in range(6)) for i in range(6));assert con<QQ(1)/2,(k,con)
 fifth=sum(ww*zz**5 for ww,zz in zip(w,z));p2=sum(ww*zz**(-QQ(1)/2) for ww,zz in zip(w,z))/T
 # E B^-2 =1 for BetaPrime(5/2,1/2); ordinary pi=w*z^-5/2/T.
 range5=fifth if range5 is None else range5.union(fifth);range2=p2 if range2 is None else range2.union(p2)
 rows.append({'p1_cell':[str(pa),str(pb)],'center':[str(x.center().exact_rational()) for x in cv],'radii':list(map(str,rads)),'contraction':enc(con),'sixth_residue_tilted_moment':enc(fifth),'candidate_p2':enc(p2)})
out={'schema':'Theory397FiveResidueFamily-v1','tests':[13],'fixed_inverse_scale':'20','physical_strip':'-1/2<Re(p)<5/2','positive_components':4,'parameter_cells':rows,'matched':['normalization','first five simple right residues','actual p1 in inherited rigorous interval'],'literal_tilted_moments':list(map(str,mm)),'sixth_candidate_range':enc(range5),'sixth_literal':str(mm[4]),'sixth_disjoint':not range5.overlaps(R(mm[4])),'candidate_independent_regular_p2':enc(range2),'new_regular_comparison':'Candidate p2 now bounded; original p2 comparison separately executed below.','whole_law':False,'automatic_promotions':0,'native_composition':False}
(D/'five-residue-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('2400 certified four-scale cells; sixth',range5,'literal',mm[4],'p2',range2)
