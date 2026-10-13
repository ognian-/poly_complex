"""Certify an entire three-observer rectangle, not a floating root."""
from sage.all import QQ,RealIntervalField,RealBallField,matrix,vector
from pathlib import Path
from scipy.optimize import root
import numpy as np,json
D=Path(__file__).parent;R=RealIntervalField(220);B=RealBallField(240)
seed=json.load(open(D/'six-scale-discovery-v1.json'));ms=list(map(QQ,json.load(open('campaign-code/theory398/analytic/moment-probe-output-v1.json'))['moments']))
old=json.load(open('campaign-code/theory397/review-analytic/corrected-regular-moment-output-v2.json'))
ps=[R(*map(QQ,json.load(open(D/'half-mellin-output-v1.json'))['interval']))]+[R(*map(QQ,x['interval']))for x in old['rows']]
T=2/R.pi().sqrt()*R(5*(B.euler_constant()+B(QQ(3)/4).log()/2)).exp()
qs=list(map(QQ,range(7)))+[-QQ(5)/2,-QQ(2),-QQ(3)/2,-QQ(1)/2];qf=np.array(list(map(float,qs)))
base=np.array(seed['inverse_scales'][:5]+seed['tilted_weights'])
def fields(v):return list(v[:5])+[R(30)],list(v[5:])
def fun(v,tar):
 z,w=fields(v);return vector(R,[sum(ww*zz**q for ww,zz in zip(w,z))-t for q,t in zip(qs,tar)])
def jac(v):
 z,w=fields(v);return matrix(R,11,11,lambda i,j:w[j]*qs[i]*z[j]**(qs[i]-1)if j<5 else z[j-5]**qs[i])
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
rows=[];failures=[];maxdepth=0
def certify(params,depth=0):
 global maxdepth
 tar=vector(R,ms[:7]+[T,3*R.pi()*T*params[0]/4,3*T*params[1],T*params[2]]);tt=np.array([float(t.center())for t in tar])
 def nf(v):
  z=np.r_[v[:5],30];w=v[5:];return (np.sum(w[:,None]*z[:,None]**qf,axis=0)-tt)/tt
 rr=root(nf,base,tol=1e-11);assert max(abs(rr.fun))<1e-8
 cv=vector(R,[QQ(round(float(x)*10**17))/10**17 for x in rr.x]);C=matrix(QQ,11,11,[x.center().exact_rational()for x in jac(cv).list()]).inverse().change_ring(R)
 res=C*fun(cv,tar);rads=[2*QQ(abs(x).upper())+QQ(1)/10**16 for x in res];box=vector(R,[x+R(-rad,rad)for x,rad in zip(cv,rads)])
 if any(x.lower()<=0 for x in box):con=R(1000)
 else:
  # Evaluate the preconditioned Jacobian by a centered Taylor polynomial,
  # retaining cross-equation cancellation before taking interval hulls.
  def g(k,z,zc,shift):
   delta=z-zc;value=R(0)
   for order in range(4):
    terms=[]
    for ii,qq in enumerate(qs):
     c=qq if shift else QQ(1);power=qq-shift
     for jj in range(order):c*=power-jj
     terms.append(C[k,ii]*c*(zc if order<3 else z)**(power-order))
    value+=sum(terms)*delta**order/[1,1,2,6][order]
   return value
  bz,bw=fields(box);cz,cw=fields(cv)
  pre=matrix(R,11,11,lambda i,j:bw[j]*g(i,bz[j],cz[j],1) if j<5 else g(i,bz[j-5],cz[j-5],0))
  defect=matrix.identity(R,11)-pre;con=max(sum(abs(defect[i,j]).upper()*rads[j]/rads[i]for j in range(11))for i in range(11))
 if con>=QQ(1)/2:
  assert depth<15,('depth budget',depth,con)
  axis=depth%3;v=params[axis];mid=v.center().exact_rational();left=list(params);right=list(params);left[axis]=R(v.lower(),mid);right[axis]=R(mid,v.upper());failures.append({'depth':depth,'contraction_bound':str(con),'split_axis':axis});certify(left,depth+1);certify(right,depth+1);return
 z,w=fields(box);assert all(x.lower()>0 for x in z+w) and all(z[j].upper()<z[j+1].lower()for j in range(5))
 eighth=sum(ww*zz**7 for ww,zz in zip(w,z));assert not eighth.overlaps(R(ms[7]))
 maxdepth=max(maxdepth,depth);rows.append({'parameters':[enc(x)for x in params],'center':[str(x.center().exact_rational())for x in cv],'radii':list(map(str,rads)),'contraction':str(con),'inverse_scales':[enc(x)for x in z],'tilted_weights':[enc(x)for x in w],'ordinary_weights':[enc(ww*zz**(-QQ(5)/2)/T)for ww,zz in zip(w,z)],'eighth':enc(eighth)})
certify(ps)
out={'schema':'Theory399SevenResidueThreeObserverCertificate-v1','parameter_names':['half','p1','p2'],'parameter_rectangle':[enc(x)for x in ps],'fixed_sixth_inverse_scale':'30','T':enc(T),'cells':rows,'cell_count':len(rows),'max_depth':maxdepth,'failed_coarser_bounds':failures,'method':'Centered cubic preconditioned-Jacobian enclosure and recursive rectangular bisection. At each final cell x-CF(x) has weighted derivative bound<1/2 and center residual <=radius/2. Full parameter rectangle covered; each fibre has a unique root in its stated box.','matched':['normalization','seven right Mellin residues','half regular value','p1 regular value','p2 regular value'],'eighth_target':str(ms[7]),'all_eighth_disjoint':True,'physical_strip':'-1/2<Re(p)<5/2','whole_law':False,'native_composition':False,'automatic_promotions':0}
(D/'six-scale-certificate-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('certified cells',len(rows),'failed coarser',len(failures),'maxdepth',maxdepth)
