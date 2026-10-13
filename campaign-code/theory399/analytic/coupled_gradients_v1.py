"""Receiver-local remaining tangent directions at the previous one-line minimum."""
from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import json,itertools
D=Path(__file__).parent;R=RealIntervalField(210);q=QQ(2)/5;lam=QQ(17)/10
ps=[QQ(3)/10,QQ(2)/5,QQ(1)/2];etas=[QQ(3)/5,QQ(7)/10,QQ(4)/5];pairs=[(j,k)for j in range(3)for k in range(j+1,3)]
old=json.load(open('campaign-code/theory398/analytic/coupled-stationary-output-v1.json'));lo,hi=map(QQ,old['bracket']);tm=(lo+hi)/2
blocks=[];olddirs=[]
for r in range(2):
 pp=ps if r==0 else[1-p for p in ps];used=set();br=[];dr=[]
 for n,(i,j)in enumerate(pairs):
  aa=9*i+j;bb=9*j+i;used|={aa,bb};off=-etas[n]*AA(pp[i]*pp[j]).sqrt()/27;br.append(([aa,bb],matrix(AA,[[AA(pp[j])/27,off],[off,AA(pp[i])/27]])))
 for ix in range(27):
  if ix not in used:br.append(([ix],matrix(AA,[[AA(pp[ix%3])/27]])))
 for inds,A in br:
  H=matrix(AA,len(inds))
  for j,ix in enumerate(inds):H[j,j]=QQ((-1)**r)*[-1,1,0][ix%3]/27
  if len(inds)==2:H[0,1]=H[1,0]=-QQ((-1)**r)/27
  dr.append(H)
 blocks.append(br);olddirs.append(dr)
def spectral(A,H):
 if A.nrows()==1:return matrix(R,[[R(A[0,0]).log()]]),matrix(R,[[R(H[0,0])/R(A[0,0])]])
 es=A.eigenvalues();Id=matrix.identity(AA,2);P=[((A-es[1-i]*Id)/(es[i]-es[1-i])).change_ring(R)for i in range(2)];logs=[R(x).log()for x in es];L=sum((logs[i]*P[i]for i in range(2)),matrix(R,2));dl=sum((((1/R(es[i]))if i==j else(logs[i]-logs[j])/(R(es[i])-R(es[j])))*P[i]*H*P[j]for i,j in itertools.product(range(2),repeat=2)),matrix(R,2));return L,dl
def tangent(name):
 out=[]
 for r,br in enumerate(blocks):
  row=[]
  for k,(inds,A)in enumerate(br):
   H=matrix(AA,len(inds))
   if name[0]=='population':
    for j,ix in enumerate(inds):H[j,j]=QQ((-1)**r)*int(ix%3==name[1])/27
   elif r==name[1] and k==name[2]:H[0,1]=H[1,0]=QQ(1)/27
   row.append(H)
  out.append(row)
 return out
def evaluate(t,dirs,s=QQ(0)):
 As=[[A+t*olddirs[r][k]+s*dirs[r][k]for k,(_,A)in enumerate(blocks[r])]for r in range(2)]
 D0=R(0);D1=R(0);I=R(0);Ip=R(0);floor=min(e for row in As for A in row for e in A.eigenvalues());assert floor>0
 for r in range(2):
  for k,(_,_)in enumerate(blocks[r]):
   A=As[r][k];H=dirs[r][k];L,dl=spectral(A,H);L+=R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows());Ar=A.change_ring(R);Hr=H.change_ring(R);D0+=(Ar*L).trace();D1+=(Hr*L).trace()
   G=lam*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(q if r==0 else 1-q)*(As[0][k]+As[1][k]).change_ring(R)
   GH=lam*(Hr-matrix.diagonal(R,Hr.diagonal()))+Hr-R(q if r==0 else 1-q)*(dirs[0][k]+dirs[1][k]).change_ring(R)
   I+=(G*L).trace();Ip+=(GH*L+G*dl).trace()
 return I/D0,(Ip*D0-I*D1)/D0**2,floor
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for name in [('population',j)for j in range(3)]+[('coupling',r,j)for r in range(2)for j in range(3)]:
 dirs=tangent(name);center=evaluate(tm,dirs);left=evaluate(lo,dirs);right=evaluate(hi,dirs)
 sign=1 if center[1].lower()>0 else -1 if center[1].upper()<0 else 0
 step=-QQ(sign)/10000;changed=evaluate(tm,dirs,step) if sign else center
 rows.append({'direction':list(name),'at_bracket_midpoint':enc(center[1]),'old_bracket_endpoint_derivatives':[enc(left[1]),enc(right[1])],'step':str(step),'base_ratio':enc(center[0]),'changed_ratio':enc(changed[0]),'changed_positive_floor':enc(changed[2]),'strict_improvement':changed[0].upper()<center[0].lower()})
assert any(r['strict_improvement']for r in rows)
out={'schema':'Theory399ActualCoupledRemainingGradients-v1','tests':[45,9],'old_one_direction_bracket':[str(lo),str(hi)],'changed_base':str(tm),'receiver':'Same54blocks inM9 tensorM3 tensorC2, same pinching, resetq2/5 andlambda17/10; tracefixed. Three independent population tangents andsix independent reset-corner coupling tangents.', 'rows':rows,'conclusion':'The prior one-line stationary bracket doesnot imply all-direction stationarity. Actual additional directions give certified finite positive improvements; solving allgradients and originalangular transport remainpending.','authority':'outward finite entropy and Frechetlog differentiation, not tangent-onlyBKM or globaloptimum','automatic_promotions':0,'native_composition':False}
(D/'coupled-gradients-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('directions',len(rows),'strict improvements',sum(r['strict_improvement']for r in rows))
