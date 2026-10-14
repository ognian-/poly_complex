"""Full matrix NPT and complete production check, independent of T406 code."""
from pathlib import Path
from sage.all import QQ,AA,RealIntervalField,matrix
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=RealIntervalField(180)
q=QQ(2)/5;lam=QQ(17)/10;ps=[QQ(3)/10,QQ(2)/5,QQ(1)/2];eta=[QQ(3)/5,QQ(7)/10,QQ(4)/5]
pairs=[(0,1),(0,2),(1,2)]
paths=['campaign-code/theory398/analytic/coupled-stationary-output-v1.json','campaign-code/theory401/analytic/coupled-npt-output-v1.json','campaign-code/theory403/analytic/angular-continuation-output-v1.json','campaign-code/theory406/analytic/npt-rotation-output-v1.json']
data=[json.loads((ROOT/p).read_text())for p in paths]
tm=sum(map(QQ,data[0]['bracket']))/2
signs=data[1]['changed_valid'][-1]['signed_nine_direction']
steps=[(QQ(1)/1000,signs)]+[(QQ(row['step']),row['directions'])for row in data[2]['finite_changed_steps']]
blocks=[]
for r in range(2):
 pp=ps if r==0 else[1-p for p in ps];br=[];used=set()
 for k,(i,j)in enumerate(pairs):
  ids=[9*i+j,9*j+i];used.update(ids)
  off=-eta[k]*AA(pp[i]*pp[j]).sqrt()/27
  br.append((ids,matrix(AA,[[AA(pp[j])/27,off],[off,AA(pp[i])/27]])))
 for ix in range(27):
  if ix not in used:br.append(([ix],matrix(AA,[[AA(pp[ix%3])/27]])))
 for k,(ids,A)in enumerate(br):
  for pos,ix in enumerate(ids):A[pos,pos]+=tm*((-1)**r)*[-1,1,0][ix%3]/27
  if len(ids)==2:A[0,1]-=tm*((-1)**r)/27;A[1,0]=A[0,1]
  for size,directions in steps:
   for pos,ix in enumerate(ids):A[pos,pos]+=size*directions[ix%3]*((-1)**r)/27
   if len(ids)==2:A[0,1]+=size*directions[3+3*r+k]/27;A[1,0]=A[0,1]
 blocks.append(br)

def logsmall(A):
 if A.nrows()==1:return matrix(R,[[R(A[0,0]).log()]])
 mean=(A[0,0]+A[1,1])/2;delta=(((A[0,0]-A[1,1])/2)**2+A[0,1]**2).sqrt()
 lo,hi=R(mean-delta),R(mean+delta)
 c0=(hi.log()+lo.log())/2;c1=(hi.log()-lo.log())/(2*R(delta))
 return c0*matrix.identity(R,2)+c1*(A-mean*matrix.identity(AA,2)).change_ring(R)

def evaluate(t,k):
 U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
 full=[];logs=[];pt=[];floor=[]
 for r in range(2):
  A=matrix(AA,27);ell=matrix(R,27)
  for kk,(ids,orig)in enumerate(blocks[r]):
   cur=U*orig*U.transpose()if kk==k else orig
   assert cur.charpoly()==orig.charpoly()
   floor.extend(cur.eigenvalues())
   lg=logsmall(cur)
   for i,ii in enumerate(ids):
    for j,jj in enumerate(ids):A[ii,jj]=cur[i,j];ell[ii,jj]=lg[i,j]
  full.append(A);logs.append(ell)
  # Literal transpose of the M3 tensor factor in M9 tensor M3.
  PT=matrix(AA,27)
  for i in range(27):
   for j in range(27):
    ai,bi=divmod(i,3);aj,bj=divmod(j,3)
    PT[3*ai+bj,3*aj+bi]=A[i,j]
  C=PT.matrix_from_rows_and_columns([0,10,20],[0,10,20])
  assert C.det()<0
  pt.append(C.det())
 entropy=R(0);production=R(0);reset=R(0);pinch=R(0)
 for r in range(2):
  Ar=full[r].change_ring(R);qr=q if r==0 else 1-q
  logrel=logs[r]-R(qr/27).log()*matrix.identity(R,27)
  pin=lam*(Ar-matrix.diagonal(R,Ar.diagonal()));res=Ar-qr*(full[0]+full[1]).change_ring(R)
  entropy+=(Ar*logrel).trace();pinch+=(pin*logrel).trace();reset+=(res*logrel).trace()
 production=pinch+reset
 assert min(floor)>0
 return entropy,production,reset,pinch,pt
base=evaluate(QQ(0),0);assert base[0].lower()>0
enc=lambda x:[str(R(x).lower()),str(R(x).upper())]
reported=data[3];rows=[]
for row in reported['checks']:
 t=QQ(row['Cayley_parameter']);k=row['rotated_block'];out=evaluate(t,k)
 assert out[0].overlaps(base[0]) and out[2].overlaps(base[2])
 ratio=out[1]/out[0];delta=ratio-base[1]/base[0]
 old=R(*[QQ(v)for v in row['quotient']]);assert ratio.overlaps(old)
 improved=delta.upper()<0
 assert improved==row['improved']
 # Independent analytic block formula for the only changed production term.
 analytic=R(0)
 U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t)
 for r in range(2):
  A=blocks[r][k][1];B=U*A*U.transpose();m=(A[0,0]+A[1,1])/2
  rad=(((A[0,0]-A[1,1])/2)**2+A[0,1]**2).sqrt()
  c1=(R(m+rad).log()-R(m-rad).log())/(2*R(rad))
  analytic+=2*lam*c1*R(B[0,1]**2-A[0,1]**2)
 assert analytic.overlaps(out[1]-base[1])
 rows.append({'block':k,'parameter':str(t),'ratio':enc(ratio),'delta':enc(delta),'improved':improved,'full_partial_transpose_principal_determinants_negative':[bool(v<0)for v in out[4]],'analytic_production_delta_matches_full_matrix':True})
assert sum(r['improved']for r in rows)==6
out={'schema':'Theory406IndependentFullMatrixNPTReview-v1','checks':rows,'baseline_quotient':enc(base[1]/base[0]),'improvements':6,'input_pins':[{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()}for p in paths],'proof_depth':'Original state reassembled from frozen historical coefficients and directions; no Theory406 kernel import. Complete27x27 internal generator per corner and literal M9|M3 partial transpose, with negative3x3 principal determinant witnesses. The spatial field is constant so L81 contributes exactly zero.','automatic_promotions':0}
(D/'independent-npt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independently rebuilt full matrices; twelve positive NPT rotations; six improvements')
