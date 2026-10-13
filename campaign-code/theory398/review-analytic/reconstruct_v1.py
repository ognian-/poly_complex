from sage.all import *
from pathlib import Path
import json,itertools,hashlib,math
D=Path(__file__).parent;A=D.parent/'analytic';R=RealIntervalField(270);B=RealBallField(290)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory398IndependentAnalyticReconstruction-v1','automatic_promotions':0}
# Polynomial exponential, not author's recurrence, reconstructs twelve exact moments.
P=PowerSeriesRing(QQ,'t',default_prec=13);t=P.gen()
logseries=sum(-5*(-1)**(k+1)*(QQ(4)/3)**k*factorial(2*k)/(2*k)*t**k for k in range(1,13))
coeff=logseries.exp();mom=[(-1)**k*coeff[k]*factorial(k)/(prod(QQ(3)+j for j in range(k))*prod(QQ(5)/2+j for j in range(k))) for k in range(13)]
assert list(map(str,mom))==json.loads((A/'moment-probe-output-v1.json').read_text())['moments']
# Cover proof is reconstructed from frozen rational boxes; no scipy, no author import/root search.
c=json.loads((A/'richer-family-certificate-v1.json').read_text());correct=json.load(open('campaign-code/theory397/review-analytic/corrected-regular-moment-output-v2.json'))
for j,k in enumerate(['p1','p2']):
 assert QQ(c[k][0])<=QQ(correct['rows'][j]['interval'][0]) and QQ(c[k][1])>=QQ(correct['rows'][j]['interval'][1])
T=2/R.pi().sqrt()*(5*(R(B.euler_constant())+R(QQ(3)/4).log()/2)).exp()
q=list(map(QQ,range(6)))+[QQ(-5)/2,QQ(-3)/2,QQ(-1)/2]
def evaluate(v):
 z=list(v[:4])+[R(25)];w=v[4:]
 return vector(R,[sum(wj*zj**e for wj,zj in zip(w,z)) for e in q])
def derivative(v):
 z=list(v[:4])+[R(25)];w=v[4:]
 return matrix(R,9,9,lambda i,j:q[i]*w[j]*z[j]**(q[i]-1) if j<4 else z[j-4]**q[i])
rows=[];coordinate_cells={};seventh=[]
for idx,r in enumerate(c['parameter_cells']):
 center=vector(R,list(map(QQ,r['center'])));rad=vector(QQ,list(map(QQ,r['radii'])));X=vector(R,[center[j]+R(-rad[j],rad[j]) for j in range(9)])
 J=derivative(center);C=matrix(QQ,9,9,[e.center().exact_rational() for e in J.list()]).inverse();assert C.det()!=0;C=C.change_ring(R)
 target=vector(R,[R(x) for x in mom[:6]]+[T,3*T*R(*map(QQ,r['p1'])),T*R(*map(QQ,r['p2']))])
 offset=C*(evaluate(center)-target);K=identity_matrix(R,9)-C*derivative(X)
 defect=max(sum(abs(K[i,j]).upper()*rad[j]/rad[i] for j in range(9)) for i in range(9))
 selfmap=max((abs(offset[i]).upper()+sum(abs(K[i,j]).upper()*rad[j] for j in range(9)))/rad[i] for i in range(9))
 assert defect<1 and selfmap<1
 z=list(X[:4])+[R(25)];w=X[4:];assert all(x.lower()>0 for x in z+list(w));assert all(z[j].upper()<z[j+1].lower() for j in range(4))
 m6=sum(wj*zj**6 for wj,zj in zip(w,z));assert not m6.overlaps(R(mom[6]));seventh.append(m6)
 coordinate_cells[(tuple(r['p1']),tuple(r['p2']))]=idx;rows.append({'cell':idx,'contraction':enc(defect),'selfmap_ratio':enc(selfmap),'seventh':enc(m6)})
p1parts=sorted(set(k[0] for k in coordinate_cells),key=lambda x:QQ(x[0]));p2parts=sorted(set(k[1] for k in coordinate_cells),key=lambda x:QQ(x[0]));assert len(p1parts)==len(p2parts)==8 and len(coordinate_cells)==64
for parts,key in [(p1parts,'p1'),(p2parts,'p2')]:
 assert parts[0][0]==c[key][0] and parts[-1][1]==c[key][1]
 assert all(parts[j][1]==parts[j+1][0] for j in range(7))
assert set(coordinate_cells)==set(itertools.product(p1parts,p2parts))
out['five_scale']={'cells':rows,'full_closed_rectangle_covered':True,'moment_exponential_independent':True,'max_selfmap':max(float(R(*map(QQ,x['selfmap_ratio'])).upper()) for x in rows),'seventh_literal':str(mom[6]),'seventh_hull':enc(R(min(x.lower() for x in seventh),max(x.upper() for x in seventh))),'local_not_global_identifiability':True}
# Independent finite chain matrices with singular, zero, invertible and nonsymmetric delta.
tail=[]
for delta in [matrix(QQ,[[0,0],[0,0]]),matrix(QQ,[[1,0],[0,0]]),matrix(QQ,[[2,3],[-1,4]]),matrix(QQ,[[0,1],[0,0]])]:
 for n in [1,3,6]:
  k=2;dd=matrix(QQ,k*(n+1),k*(n+1));dd[:k,:k]=delta
  for j in range(n):
   dd[j*k:(j+1)*k,(j+1)*k:(j+2)*k]=identity_matrix(QQ,k);dd[(j+1)*k:(j+2)*k,(j+1)*k:(j+2)*k]=-identity_matrix(QQ,k)
  p0=matrix(QQ,k,k*(n+1));p0[:k,:k]=identity_matrix(QQ,k);p1=matrix(QQ,k,k*(n+1))
  for j in range(n+1):p1[:,j*k:(j+1)*k]=identity_matrix(QQ,k)
  i0=p0.transpose();i1=i0;H=matrix(QQ,k*(n+1))
  for j in range(n):
   for ell in range(j+1,n+1):H[(j+1)*k:(j+2)*k,ell*k:(ell+1)*k]=-identity_matrix(QQ,k)
  assert p0*i0==p1*i1==identity_matrix(QQ,k)
  assert dd*i0==i1*delta and p1*dd==delta*p0
  assert dd*H==identity_matrix(QQ,k*(n+1))-i1*p1 and H*dd==identity_matrix(QQ,k*(n+1))-i0*p0
  assert p0*H==0 and H*i1==0
  assert dd.right_nullity()==delta.right_nullity() and dd.nrows()-dd.rank()==2-delta.rank()
  tail.append({'delta':list(map(str,delta.list())),'tail':n,'kernel_dimension':dd.right_nullity(),'cokernel_dimension':dd.nrows()-dd.rank(),'all_sdr_and_side_identities':True})
out['tail_cone']=tail
# Unequal-state exact noise, modular variance, and state-conjugation hostile.
K=QuadraticField(-1,'ii');ii=K.gen();e=matrix(K,[[0,1],[0,0]]);f=e.conjugate_transpose();rho=diagonal_matrix(K,[QQ(2)/7,QQ(5)/7]);phi=lambda X:(rho*X).trace();U=e+f;V=ii*(e-f)
assert phi(f*e)==QQ(5)/7 and phi(e*f)==QQ(2)/7;assert phi(U*V)==3*ii/7;assert U*V-V*U==2*ii*(f*e-e*f)
a=[QQ(1)/2,QQ(1)/4,-QQ(1)/8];lags=[sum(a[j]*a[j+h] for j in range(3-h)) for h in range(3)];assert lags==[QQ(21)/64,QQ(3)/32,-QQ(1)/16]
W=matrix(K,[[0,1],[1,0]]);X=e*f;unconjugated=phi(X);corrected=phi(W.conjugate_transpose()*X*W);assert unconjugated!=corrected
out['noise']={'rho':['2/7','5/7'],'row':'2/7','column':'5/7','UV':'3i/7','filter':list(map(str,lags)),'state_hostile':{'original_phi_X':str(unconjugated),'PhiW_X_and_phi_EgeoX':str(corrected),'requirement':'Use PhiW=mu tensorphi composed with AdWstar, as397, for conjugated receiver. Untwisted product phi is not generally preserved.'}}
# Direct Markov spectral calculation via right PF eigenvector (not source projector formula).
F=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=F.gen();Q=matrix(F,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);lp=(67+r)/150;lm=(67-r)/150;v=(Q-lp*identity_matrix(F,2)).right_kernel().basis()[0];P=matrix(F,2,2,lambda i,j:Q[i,j]*v[j]/lp/v[i]);assert P*vector(F,[1,1])==vector(F,[1,1]);pi=vector(F,[P[1,0],P[0,1]])/(P[1,0]+P[0,1]);M=matrix(F,2,2,lambda i,j:P[i,j]**(-3));rr=(AA(M.trace())+sqrt(AA(M.trace()**2-4*M.det())))/2;kappa=lm/lp
assert AA(kappa**5)*rr**2<1
checks=[]
for n in [2,4,7]:
 words=sum((pi[w[0]]*prod(P[a,b] for a,b in zip(w,w[1:])))**(-3) for w in itertools.product(range(2),repeat=n));transfer=vector(F,[a**-3 for a in pi])*M**(n-1)*vector(F,[1,1]);assert words==transfer;checks.append({'depth':n,'words':2**n,'equal':True})
out['survival']={'threshold':enc(R(rr).log()/(-2*R(kappa).log())),'algebraic_kappa5_rho2':enc(AA(kappa**5)*rr**2),'independent_words':checks,'convergence':'Strong resolvent via Mosco only; norm conclusion does not follow from integrated multiplier energy.'}
(D/'independent-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'cells':len(rows),'maximum_selfmap':out['five_scale']['max_selfmap'],'tail_models':len(tail),'state_hostile':out['noise']['state_hostile'],'transfer_checks':checks}))
