from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import json,itertools
D=Path(__file__).parent;R=RealIntervalField(200);q=QQ(2)/5;ps=[QQ(3)/10,QQ(2)/5,QQ(1)/2];etas=[QQ(3)/5,QQ(7)/10,QQ(4)/5];pairs=[(j,k)for j in range(3)for k in range(j+1,3)];blocks=[];directions=[]
for r in range(2):
 pp=ps if r==0 else[1-p for p in ps];used=set();br=[];hr=[]
 for n,(i,j)in enumerate(pairs):
  aa=9*i+j;bb=9*j+i;used|={aa,bb};off=-etas[n]*AA(pp[i]*pp[j]).sqrt()/27;br.append(([aa,bb],matrix(AA,[[AA(pp[j])/27,off],[off,AA(pp[i])/27]])))
 for ix in range(27):
  if ix not in used:br.append(([ix],matrix(AA,[[AA(pp[ix%3])/27]])))
 for inds,A in br:
  H=matrix(AA,len(inds));dv=[-1,1,0]
  for j,ix in enumerate(inds):H[j,j]=QQ((-1)**r)*dv[ix%3]/27
  if len(inds)==2:H[0,1]=H[1,0]=-QQ((-1)**r)/27
  hr.append(H)
 blocks.append(br);directions.append(hr)
def spectral(A,H):
 if A.nrows()==1:return matrix(R,[[R(A[0,0]).log()]]),matrix(R,[[R(H[0,0])/R(A[0,0])]])
 es=A.eigenvalues();Id=matrix.identity(AA,2);P=[((A-es[1-i]*Id)/(es[i]-es[1-i])).change_ring(R)for i in range(2)];logs=[R(x).log()for x in es];L=sum((logs[i]*P[i]for i in range(2)),matrix(R,2));dl=sum((((1/R(es[i]))if i==j else(logs[i]-logs[j])/(R(es[i])-R(es[j])))*P[i]*H*P[j]for i,j in itertools.product(range(2),repeat=2)),matrix(R,2));return L,dl
def evaluate(t):
 As=[[A+t*directions[r][k]for k,(_,A)in enumerate(blocks[r])]for r in range(2)];D0=R(0);D1=R(0);Is=[R(0),R(0)];Js=[R(0),R(0)];mineig=min(e for row in As for A in row for e in A.eigenvalues());assert mineig>0;witness=[]
 for r in range(2):
  full=matrix(AA,27)
  for k,(inds,_)in enumerate(blocks[r]):
   A=As[r][k];H=directions[r][k];L,dl=spectral(A,H);L-=R(q if r==0 else 1-q).log()*matrix.identity(R,A.nrows());L+=R(27).log()*matrix.identity(R,A.nrows());Ar=A.change_ring(R);Hr=H.change_ring(R);D0+=(Ar*L).trace();D1+=(Hr*L).trace()
   EA=matrix.diagonal(R,Ar.diagonal());EH=matrix.diagonal(R,Hr.diagonal());PA=R(q if r==0 else 1-q)*(As[0][k]+As[1][k]).change_ring(R);PH=R(q if r==0 else 1-q)*(directions[0][k]+directions[1][k]).change_ring(R)
   for j,(BA,BH)in enumerate([(Ar-EA,Hr-EH),(Ar-PA,Hr-PH)]):Is[j]+=(BA*L).trace();Js[j]+=(BH*L+BA*dl).trace()
   for ii,i in enumerate(inds):
    for jj,j in enumerate(inds):full[i,j]=A[ii,jj]
  tr=matrix(AA,27,27,lambda i,j:full[3*(i//3)+(j%3),3*(j//3)+(i%3)]);v=matrix(AA,27,1)
  for j in range(3):v[9*j+j,0]=1/AA((ps if r==0 else[1-z for z in ps])[j]).sqrt()
  witness.append((v.transpose()*tr*v)[0,0])
 I=QQ(17)/10*Is[0]+Is[1];Ip=QQ(17)/10*Js[0]+Js[1];return I/D0,(Ip*D0-I*D1)/D0**2,mineig,witness
lo,hi=QQ(1)/100,QQ(1)/20;left=evaluate(lo);right=evaluate(hi);assert left[1].upper()<0 and right[1].lower()>0
for j in range(20):
 mid=(lo+hi)/2;cur=evaluate(mid)
 if cur[1].upper()<0:lo=mid
 elif cur[1].lower()>0:hi=mid
 else:break
left,right=evaluate(lo),evaluate(hi);base=evaluate(QQ(0));assert all(AA(x)<0 for x in left[3]+right[3]);assert max(left[0].upper(),right[0].upper())<base[0].lower()
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
out={'schema':'Theory398CoupledInteriorStationary-v1','tests':[45],'receiver':'Actual original M9 threeM3 pinching tensorM3ancilla tensorC2 reset q2/5, fixed243-dimensional expectation; actual396 population/coupling direction retained.','lambda':'17/10','bracket':[str(lo),str(hi)],'endpoint_derivatives':[enc(left[1]),enc(right[1])],'endpoint_ratios':[enc(left[0]),enc(right[0])],'base_ratio':enc(base[0]),'endpoint_floors':[enc(left[2]),enc(right[2])],'endpoint_NPT_witnesses':[[enc(x)for x in z[3]]for z in [left,right]],'proof':'Affine matrix blocks positive at both endpoints are positive throughout. The fixed NPT witness is negative at both endpoints and therefore throughout. Continuity of the derivative and opposite endpoint signs give an interior stationary point. The objective attains an interior minimum on this interval since derivatives point inward; uniqueness not claimed.','authority':'Certified existence of a minimum along one actual coupled direction, at one actual rate. No all-direction stationary point, global optimum, or comparison to every older witness.','residual':'Solve remaining independent population/coupling gradients and original angular-to-finite-generator transport, while retaining this positive NPT bracket.','automatic_promotions':0,'native_composition':False}
(D/'coupled-stationary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('stationary bracket',lo,hi,'ratio',left[0])
