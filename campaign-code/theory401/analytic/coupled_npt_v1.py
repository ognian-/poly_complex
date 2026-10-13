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
# New simultaneous nine-direction rational step, with full partial-transpose verification.
def ptfloor(As):
 vals=[]
 for r in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i;k=next(k for k,(inds,A)in enumerate(blocks[r])if ix in inds);pos=blocks[r][k][0].index(ix);C[i,i]=As[r][k][pos,pos]
  for k,(i,j)in enumerate(pairs):C[i,j]=C[j,i]=As[r][k][0,1]
  vals.append(min(C.eigenvalues()))
 return vals
names=[('population',j)for j in range(3)]+[('coupling',r,j)for r in range(2)for j in range(3)]
base=[[A+tm*olddirs[r][k]for k,(_,A)in enumerate(blocks[r])]for r in range(2)]
grad=[evaluate(tm,tangent(n))[1]for n in names]
signs=[1 if g.lower()>0 else -1 if g.upper()<0 else 0 for g in grad];assert all(signs)
dirs=[[matrix(AA,A.nrows())for _,A in br]for br in blocks]
for sign,name in zip(signs,names):
 H=tangent(name)
 for r in range(2):
  for k in range(len(dirs[r])):dirs[r][k]-=sign*H[r][k]
rows=[]
for step in [QQ(1)/100000,QQ(1)/10000,QQ(1)/1000]:
 start=evaluate(tm,dirs);end=evaluate(tm,dirs,step);As=[[base[r][k]+step*dirs[r][k]for k in range(len(base[r]))]for r in range(2)];pfs=ptfloor(As)
 assert start[1].upper()<0 and end[0].upper()<start[0].lower() and min(pfs)<0 and end[2]>0
 rows.append({'step':str(step),'signed_nine_direction':[-s for s in signs],'base_ratio':enc(start[0]),'changed_ratio':enc(end[0]),'directional_derivative':enc(start[1]),'positive_eigenvalue_floor':enc(end[2]),'partial_transpose_minima':[enc(x)for x in pfs],'strict_improvement_with_positive_NPT_state':True})
out={'schema':'Theory401SimultaneousPositiveNPTDescent-v1','tests':[9,45],'actual_base_parameter':str(tm),'base_partial_transpose_minima':[enc(x)for x in ptfloor(base)],'changed_valid':rows,'receiver':'The actual54-dimensional finite pinching/reset source, same q2/5 andlambda17/10, all three populations andsix couplings varied together by exact signed rational entries.','conclusion':'Allthree simultaneous steps retain positivity andNPT and strictlyimprove the original finite source quotient. The joint directionalderivative is certified negative. This extends earlier isolated improvements by proving entanglement survives their coupled composition.','remaining':'No all-direction stationary point, global optimum or identification with original angular-generator state/core is asserted. The bounded numerical searches remain inputs, not nonexistence theorems.','automatic_promotions':0,'native_ports':0}
(D/'coupled-npt-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(x['step'],x['changed_ratio'],x['partial_transpose_minima'])for x in rows])
