"""Reconstruct full population x M9 x M3 density and actual channels.
Components are discovered from full matrix adjacency, not primary block records.
"""
from sage.all import AA,QQ,RealIntervalField,matrix,vector
from pathlib import Path
import json,itertools
D=Path(__file__).parent;R=RealIntervalField(210);d=54
prob=[QQ(3)/10,QQ(2)/5,QQ(1)/2];eta=[QQ(3)/5,QQ(7)/10,QQ(4)/5];q=[QQ(2)/5,QQ(3)/5]
rho=matrix(AA,d)
for pop,t,a in itertools.product(range(2),range(9),range(3)):
 ix=27*pop+3*t+a;rho[ix,ix]=(prob[a] if pop==0 else 1-prob[a])/27
for pop in range(2):
 for e,(a,b) in zip(eta,itertools.combinations(range(3),2)):
  i,j=27*pop+9*a+b,27*pop+9*b+a
  pa=prob[a]if pop==0 else 1-prob[a];pb=prob[b]if pop==0 else 1-prob[b]
  rho[i,j]=rho[j,i]=-e*AA(pa*pb).sqrt()/27
assert rho.trace()==1

def pin(X):
 return matrix(X.base_ring(),d,d,lambda i,j:X[i,j]if i//27==j//27 and (i%27)//9==(j%27)//9 else 0)
def pop(X):
 return matrix(X.base_ring(),d,d,lambda i,j:q[i//27]*(X[i%27,j%27]+X[27+i%27,27+j%27])if i//27==j//27 else 0)
sigma=pin(pop(rho));assert sigma==matrix.diagonal(AA,[q[i//27]/27 for i in range(d)])
assert pin(pop(rho))==pop(pin(rho));assert pin(pin(rho))==pin(rho);assert pop(pop(rho))==pop(rho)
# Discover connected support components of rho, and verify exact faithfulness.
unseen=set(range(d));components=[]
while unseen:
 stack=[min(unseen)]; comp=set()
 while stack:
  i=stack.pop()
  if i in comp:continue
  comp.add(i);stack.extend(j for j in unseen if rho[i,j]!=0 and j not in comp)
 unseen-=comp;components.append(sorted(comp))
assert sorted(map(len,components))==[1]*42+[2]*6
for ids in components:
 A=rho.matrix_from_rows_and_columns(ids,ids)
 assert A[0,0]>0 and A.det()>0
# Partial transpose ancilla, full matrices, explicit congruence vector.
pt=matrix(AA,d)
for i,j in itertools.product(range(d),repeat=2):
 pi,ii=divmod(i,27);pj,jj=divmod(j,27);ti,ai=divmod(ii,3);tj,aj=divmod(jj,3)
 pt[i,j]=rho[27*pi+3*ti+aj,27*pj+3*tj+ai]
for popidx in range(2):
 v=vector(AA,d)
 for a in range(3):v[27*popidx+10*a]=1/AA(prob[a]if popidx==0 else 1-prob[a]).sqrt()
 assert v*pt*v==QQ(-6)/5/27

def log_and_derivative(A,H):
 n=A.nrows()
 if n==1:return matrix(R,[[R(A[0,0]).log()]]),matrix(R,[[R(H[0,0])/R(A[0,0])]])
 # 2x2 roots reconstructed by the quadratic formula.
 tr=A.trace();disc=((A[0,0]-A[1,1])**2+4*A[0,1]**2).sqrt();eig=[(tr+disc)/2,(tr-disc)/2]
 I=matrix.identity(AA,2);Ps=[((A-eig[1]*I)/disc).change_ring(R),((eig[0]*I-A)/disc).change_ring(R)]
 lr=sum((R(eig[i]).log()*Ps[i]for i in range(2)),matrix(R,2));dr=matrix(R,2);Hr=H.change_ring(R)
 for i,j in itertools.product(range(2),repeat=2):
  dd=1/R(eig[i]) if i==j else (R(eig[i]).log()-R(eig[j]).log())/(R(eig[i])-R(eig[j]))
  dr+=dd*Ps[i]*Hr*Ps[j]
 return lr,dr
results=[]
for sw in [-1,1]:
 H=matrix(AA,d);direction=[-1,1,0]
 for i in range(d):H[i,i]=(-1)**(i//27)*QQ(direction[i%3])/27
 for pp in range(2):
  for a,b in itertools.combinations(range(3),2):
   i,j=27*pp+9*a+b,27*pp+9*b+a;H[i,j]=H[j,i]=(-1)**pp*QQ(sw)/27
 assert pin(pop(H)).is_zero() and H.trace()==0
 logr=matrix(R,d);dlog=matrix(R,d)
 for ids in components:
  L,DL=log_and_derivative(rho.matrix_from_rows_and_columns(ids,ids),H.matrix_from_rows_and_columns(ids,ids))
  for i,ii in enumerate(ids):
   for j,jj in enumerate(ids):logr[ii,jj]=L[i,j];dlog[ii,jj]=DL[i,j]
 lr=logr-matrix.diagonal(R,[R(sigma[i,i]).log()for i in range(d)]);rr=rho.change_ring(R);hh=H.change_ring(R)
 entropy=(rr*lr).trace();ed=(hh*lr).trace();coeff=[]
 for channel in [pin,pop]:
  gen=(rho-channel(rho)).change_ring(R);gh=(H-channel(H)).change_ring(R)
  production=(gen*lr).trace();pd=(gh*lr+gen*dlog).trace()
  coeff.append((pd*entropy-production*ed)/entropy**2)
 total=QQ(17)/10*coeff[0]+coeff[1]
 assert coeff[0].upper()<0 and total.upper()<0
 enc=lambda x:[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
 results.append({'swap':sw,'pinching_derivative':enc(coeff[0]),'reset_derivative':enc(coeff[1]),'total_at_17_10':enc(total)})
out={'schema':'Theory396IndependentTensorReview-v1','dimension':d,'full_fixed_algebra_dimension':3*9**2,'exact_trace_one':True,'exact_channels_and_fixed_reference':True,'faithful_components':len(components),'NPT_quadratic_value_each_population':'-2/45','directions':results,'status':'PASS','scope':'Fixed full expectation; local descent for lambda>=17/10, no optimality or angular transport.','automatic_promotions':0}
(D/'independent-tensor-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS full54 matrices, exact expectation/faithfulness/NPT, two interval-certified descent directions')
