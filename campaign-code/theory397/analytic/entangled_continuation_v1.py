from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import itertools,json
D=Path(__file__).parent;R=RealIntervalField(180);q=QQ(2)/5;ps=[QQ(3)/10,QQ(2)/5,QQ(1)/2];etas=[QQ(3)/5,QQ(7)/10,QQ(4)/5];pairs=[(j,k)for j in range(3)for k in range(j+1,3)]
blocks=[];directions=[]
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
def logm(A):
 if A.nrows()==1:return matrix(R,[[R(A[0,0]).log()]])
 es=A.eigenvalues();Id=matrix.identity(AA,2);return sum((R(es[i]).log()*((A-es[1-i]*Id)/(es[i]-es[1-i])).change_ring(R)for i in range(2)),matrix(R,2))
def enc(x):x=R(x);return[str(x.lower().exact_rational()),str(x.upper().exact_rational())]
rows=[]
for t in [QQ(0),QQ(1)/1000,QQ(1)/100,QQ(1)/50,QQ(1)/20]:
 Arows=[[A+t*directions[r][k]for k,(inds,A)in enumerate(blocks[r])]for r in range(2)];Ent=R(0);Prod=[R(0),R(0)];pt=[];mineig=min(e for row in Arows for A in row for e in A.eigenvalues());assert mineig>0
 for r in range(2):
  full=matrix(AA,27)
  for k,(inds,_)in enumerate(blocks[r]):
   A=Arows[r][k];Ar=A.change_ring(R);L=logm(A)-R(q if r==0 else 1-q).log()*matrix.identity(R,A.nrows())+R(27).log()*matrix.identity(R,A.nrows());Ent+=(Ar*L).trace()
   Epin=matrix.diagonal(R,Ar.diagonal());Epop=R(q if r==0 else 1-q)*(Arows[0][k]+Arows[1][k]).change_ring(R)
   Prod[0]+=((Ar-Epin)*L).trace();Prod[1]+=((Ar-Epop)*L).trace()
   for ii,i in enumerate(inds):
    for jj,j in enumerate(inds):full[i,j]=A[ii,jj]
  # Partial transpose onancilla dimension3: index3*target+ancilla.
  trans=matrix(AA,27,27,lambda i,j:full[3*(i//3)+(j%3),3*(j//3)+(i%3)])
  v=matrix(AA,27,1)
  for j in range(3):v[9*j+j,0]=1/AA((ps if r==0 else[1-z for z in ps])[j]).sqrt()
  witness=(v.transpose()*trans*v)[0,0];assert witness<0;pt.append(enc(witness))
 rows.append({'t':str(t),'spectral_floor':enc(mineig),'NPT_witnesses':pt,'pinching_ratio':enc(Prod[0]/Ent),'reset_ratio':enc(Prod[1]/Ent),'ratio_at17over10':enc((QQ(17)/10*Prod[0]+Prod[1])/Ent)})
base=rows[0];improved=[]
for r in rows[1:]:
 dp=R(*map(QQ,r['pinching_ratio']))-R(*map(QQ,base['pinching_ratio']));dr=R(*map(QQ,r['reset_ratio']))-R(*map(QQ,base['reset_ratio']));ok=dp.upper()<0 and (QQ(17)/10*dp+dr).upper()<0
 if ok:improved.append(r['t'])
assert improved
out={'schema':'Theory397CoupledNPTFiniteContinuation-v1','tests':[45],'receiver':'SameactualM9pinching tensorM3ancilla tensorC2 resetq2/5; full243dimfixedalgebra andsigma_r=q_rI27/27 unchanged.','direction':'Actual396selectedpopulation(-1,1,0), swap=-1, opposite signsinresetcorners.','rows':rows,'strictly_improved_for_all_lambda_ge17over10':improved,'conclusion':'A changed exact finite step, not onlyaninfinitesimaldescent, improves the original396coupled witness with strictpositivity and NPT inbothresetcorners.','residual':'Stationarity inallcoupleddirections, globaloptimum and originalangular/coregeneratortransport remainunproved; this doesnotbeat a separately betterolderwitness.','automatic_promotions':0,'native_composition':False}
(D/'entangled-continuation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('exactNPTcontinuationsteps',improved)
