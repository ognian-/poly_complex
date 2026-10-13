from sage.all import QQ,RealIntervalField,RealBallField,matrix,vector
from pathlib import Path
import numpy as np
from scipy.optimize import root
import json,math
D=Path(__file__).parent;R=RealIntervalField(220);B=RealBallField(240)
f=json.load(open(D/'richer-family-discovery-v1.json'));ms=list(map(QQ,json.load(open(D/'moment-probe-output-v1.json'))['moments']));old=json.load(open('campaign-code/theory397/review-analytic/corrected-regular-moment-output-v2.json'));p1,p2=[R(*map(QQ,x['interval']))for x in old['rows']]
T=2/R.pi().sqrt()*R(5*(B.euler_constant()+B(QQ(3)/4).log()/2)).exp();qs=list(map(QQ,[0,1,2,3,4,5]))+[-QQ(5)/2,-QQ(3)/2,-QQ(1)/2];tar=vector(R,ms[:6]+[T,3*T*p1,T*p2]);cv=vector(R,[QQ(round(x*10**15))/10**15 for x in f['inverse_scales'][:4]+f['tilted_weights']]);
def fields(v):return list(v[:4])+[R(25)],list(v[4:])
def fun(v):z,w=fields(v);return vector(R,[sum(ww*zz**q for ww,zz in zip(w,z))-t for q,t in zip(qs,tar)])
def jac(v):
 z,w=fields(v);return matrix(R,9,9,lambda i,j:w[j]*qs[i]*z[j]**(qs[i]-1)if j<4 else z[j-4]**qs[i])
rows=[];allz=None;allw=None;allpi=None;all7=None;maxcon=QQ(0);basecv=cv;N=8
p1whole,p2whole=p1,p2
for ii in range(N):
 for jj in range(N):
  pa,pb=p1whole.lower().exact_rational(),p1whole.upper().exact_rational();qa,qb=p2whole.lower().exact_rational(),p2whole.upper().exact_rational()
  p1=R(pa+(pb-pa)*ii/N,pa+(pb-pa)*(ii+1)/N);p2=R(qa+(qb-qa)*jj/N,qa+(qb-qa)*(jj+1)/N);tar=vector(R,ms[:6]+[T,3*T*p1,T*p2]);tt=np.array([float(x.center())for x in tar]);qq=np.array(list(map(float,qs)))
  def nf(v):zz=np.r_[v[:4],25.];ww=v[4:];return (np.sum(ww[:,None]*zz[:,None]**qq,axis=0)-tt)/tt
  rr=root(nf,np.array([float(x.center())for x in basecv]),tol=1e-11);assert max(abs(rr.fun))<1e-9
  cv=vector(R,[QQ(round(x*10**15))/10**15 for x in rr.x]);C=matrix(QQ,9,9,[x.center().exact_rational()for x in jac(cv).list()]).inverse().change_ring(R);res=C*fun(cv);rads=[2*QQ(abs(x).upper())+QQ(1)/10**12 for x in res];box=vector(R,[x+R(-rad,rad)for x,rad in zip(cv,rads)]);defect=matrix.identity(R,9)-C*jac(box);con=max(sum(abs(defect[i,j]).upper()*rads[j]/rads[i]for j in range(9))for i in range(9));assert con<QQ(1)/2,(ii,jj,con);maxcon=max(maxcon,con)
  z,w=fields(box);assert all(x.lower()>0 for x in z+w);assert all(z[j].upper()<z[j+1].lower()for j in range(4));seventh=sum(ww*zz**6 for ww,zz in zip(w,z));pi=[ww*zz**(-QQ(5)/2)/T for ww,zz in zip(w,z)]
  allz=z if allz is None else [a.union(b)for a,b in zip(allz,z)];allw=w if allw is None else [a.union(b)for a,b in zip(allw,w)];allpi=pi if allpi is None else [a.union(b)for a,b in zip(allpi,pi)];all7=seventh if all7 is None else all7.union(seventh)
  rows.append({'p1':[str(p1.lower().exact_rational()),str(p1.upper().exact_rational())],'p2':[str(p2.lower().exact_rational()),str(p2.upper().exact_rational())],'center':[str(x.center().exact_rational())for x in cv],'radii':list(map(str,rads)),'contraction':str(con)})
z,w,pi,seventh,con,p1,p2=allz,allw,allpi,all7,maxcon,p1whole,p2whole;literal=R(ms[6])
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory398SixResidueTwoMomentPositiveFamily-v1','tests':[13,14,41],'parameter_cells':rows,'method':'64 interval contractions cover the entire rigorous corrected p1,p2 rectangle. Radius_j=2|(C F(center))_j|+1e-12 and weighted defect norm<1/2 prove self-map and uniqueness in every target fibre.','physical_strip':'-1/2<Re(p)<5/2','positive_components':5,'fixed_inverse_scale':'25','inverse_scale_intervals':[enc(x)for x in z],'tilted_weight_intervals':[enc(x)for x in w],'ordinary_probability_intervals':[enc(x)for x in pi],'center':[str(x.center().exact_rational())for x in cv],'radii':list(map(str,rads)),'contraction':enc(con),'p1':enc(p1),'p2':enc(p2),'T':enc(T),'matched':['normalization','first six simple right Mellin residues','actual original regular p1','actual original regular p2'],'seventh_candidate':enc(seventh),'seventh_literal':str(ms[6]),'seventh_disjoint':not seventh.overlaps(literal),'identifiability':'Nodes strictly ordered and separated, every ordinary probability positive, fixed fifth node25; contraction gives local identified chart for the two actual regular parameters. This does not identify the entire original law or all possible parameter charts.','whole_law':False,'native_composition':False,'automatic_promotions':0}
(D/'richer-family-certificate-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('seventh',seventh,'target',literal,'disjoint',not seventh.overlaps(literal))
