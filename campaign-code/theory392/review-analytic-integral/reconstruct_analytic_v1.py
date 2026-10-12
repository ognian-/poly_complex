"""Independent review checks: changed finite depths and exact hostile cases only."""
from sage.all import QQ,AA,PolynomialRing,NumberField,matrix,vector,zero_matrix
from pathlib import Path
import json,sys,itertools,hashlib
R=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
x=PolynomialRing(QQ,'x').gen();K=NumberField(x*x-1609,'r',embedding=AA(1609).sqrt());r=K.gen()
P=matrix(K,[[(67-r)/36,(r-31)/36],[(3*r-41)/160,(201-3*r)/160]])
b=vector(K,[(1+13*r/1609)/2,(1-13*r/1609)/2]);e=vector(K,[(r-23)/30,(53-r)/30])
Q=matrix(QQ,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
assert b*P==b and e*P!=e
assert list(e*P-e)==[(11*r-433)/120,-(11*r-433)/120]
assert AA(b[0]*P[0,0]-b[0]**2)>0
assert b[0]*P[0,0]-b[0]**2==(3049-67*r)/6436
mu=vector(QQ,[QQ(3)/7,QQ(4)/7]);surv=Q**7*vector(QQ,[1,1]);init=vector(QQ,[mu[i]*surv[i] for i in range(2)]);init/=sum(init)
assert list(init)==[QQ(24446171365)/46539838462,QQ(22093667097)/46539838462]
rows=[]
for label,pi,N in [('bulk',b,2),('endpoint-initial',e,3)]:
 def mass(w):
  if not w:return K(1)
  v=pi[w[0]]
  for i in range(1,len(w)):v*=P[w[i-1],w[i]]
  return v
 leaves=list(itertools.product((0,1),repeat=N));ms=vector(K,[mass(w) for w in leaves]);L=zero_matrix(K,len(leaves))
 # Reconstruct directly from the generator's conditional mean at each ancestor.
 for i,v in enumerate(leaves):
  for k in range(N):
   a=v[:k];branch=v[:k+1];opposite=a+(1-v[k],);coef=mass(a)**(-3)/mass(branch)
   L[i,i]+=coef
   for j,w in enumerate(leaves):
    if w[:k+1]==opposite:L[i,j]-=coef*mass(w)/mass(opposite)
 W=matrix.diagonal(ms);assert W*L==(W*L).transpose()
 vals=[];H=[]
 for k in range(N):
  for a in itertools.product((0,1),repeat=k):
   h=vector(K,[mass(a+(1,))/mass(a) if v[:k+1]==a+(0,) else -mass(a+(0,))/mass(a) if v[:k+1]==a+(1,) else 0 for v in leaves])
   lam=(h*W*L*h)/(h*W*h)
   assert L*h==lam*h and AA(lam)>0
   expected=mass(a)**(-2)/(mass(a+(0,))*mass(a+(1,)))+sum(mass(a[:j])**(-3)/mass(a[:j+1]) for j in range(k))
   assert lam==expected;H.append(list(h));vals.append(str(lam))
 assert matrix(K,H+[[1]*len(leaves)]).rank()==len(leaves)
 assert all(L*vector(K,[1]*len(leaves))==0 for _ in [0])
 assert vals[0]==str(1609/K(360) if label=='bulk' else (707+19*r)/360)
 rows.append(dict(state=label,depth=N,rank=len(leaves),root_eigenvalue=vals[0],all_exact_eigenrelations=True,method='conditional opposing-child mean generator; Rayleigh quotients'))
# Import public wrapper only after independent reconstruction; new depths plus malformed guards.
sys.path.insert(0,str(R/'campaign-code/theory392/root'))
from quadratic_pb_service_v1 import execute
calls=[]
for f,n in [('pb-bulk-input-v1.json',2),('pb-endpoint-input-v1.json',3)]:
 d=json.loads((R/'campaign-code/theory392/analytic'/f).read_text());d['depth']=n;o=execute(d);calls.append(dict(case=f,changed_depth=n,accepted=o['status']=='exact-ordered-field-PB-checked',rank=o['eigenbasis_rank']))
base=json.loads((R/'campaign-code/theory392/analytic/pb-bulk-input-v1.json').read_text())
for name,mut in [('zero-denominator',lambda d:d['initial'][0].__setitem__(0,'1/0')),('symbolic-exponent',lambda d:d['initial'][0].__setitem__(0,'2**3')),('nested-depth',lambda d:d.__setitem__('depth',[2])),('state-swap',lambda d:d.__setitem__('state_label','endpoint-QSD-initial-Q-process'))]:
 d=json.loads(json.dumps(base));mut(d)
 try: execute(d)
 except (ValueError,TypeError,ZeroDivisionError) as err:calls.append(dict(case=name,rejected=True,reason=str(err)))
 else:raise AssertionError(name)
# Additional exact changes supporting proofs, independent of author save routines.
a=QQ(3)/5;bb=QQ(11)/4;c=QQ(13)/5
ex=a/(bb-1);ey=a/(c-1);cross=a*(a+1)/((bb-1)*(c-1));xx=a*(a+1)/((bb-1)*(bb-2));yy=a*(a+1)/((c-1)*(c-2))
Cov=matrix(QQ,[[xx-ex**2,cross-ex*ey],[cross-ex*ey,yy-ey**2]])
assert Cov.det()==QQ(118)/245 and Cov[0,1]==QQ(3)/14
eta=QQ(1)/10000;decrease=-QQ(44)/1000*eta+27*eta**2;assert decrease<0
v=max(QQ(21)/10000+QQ(1)/10000+QQ(273)/100000,QQ(21)/10000+QQ(1)/10000+QQ(189)/80000,QQ(273)/100000+QQ(189)/80000)
assert v==QQ(2037)/400000 and v*18==QQ(18333)/200000
out=dict(schema='Theory392IndependentAnalyticReviewChecks-v1',PB_reconstruction=rows,public_service_changed_checks=calls,endpoint_stationarity_defect=list(map(str,e*P-e)),bulk_covariance=str(b[0]*P[0,0]-b[0]**2),finite_horizon_initial=list(map(str,init)),Gamma_covariance_determinant=str(Cov.det()),certified_finite_descent_upper=str(decrease),angular_norm_bound=str(v),authority='exact finite reconstruction; written infinite arguments reviewed separately',automatic_promotions=0)
(D/'analytic-independent-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
