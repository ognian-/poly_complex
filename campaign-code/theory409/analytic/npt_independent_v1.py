"""Six independent-corner rotations at the actual54-state continuation center."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
src=(ROOT/'campaign-code/theory407/analytic/npt_joint_v1.py').read_text();ns={'__file__':str(D/'npt_independent_v1.py')};exec(src[:src.index('\nbase=evaluate')],ns)
QQ,AA,R,matrix,blocks,spectral,q,lam,enc=[ns[k] for k in ['QQ','AA','R','matrix','blocks','spectral','q','lam','enc']]
def evaluate(ts):
 As=[]
 for r in range(2):
  row=[]
  for k,(_,A) in enumerate(blocks[r]):
   if k<3:
    t=ts[r][k];U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t);A=U*A*U.transpose()
   row.append(A)
  As.append(row)
 floor=min(e for br in As for A in br for e in A.eigenvalues());assert floor>0
 ent=R(0);prod=R(0)
 for r in range(2):
  for k,A in enumerate(As[r]):
   log=spectral(A,matrix(AA,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows())
   Ar=A.change_ring(R);G=lam*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(q if r==0 else 1-q)*(As[0][k]+As[1][k]).change_ring(R)
   ent+=(Ar*log).trace();prod+=(G*log).trace()
 pt=[]
 for r in range(2):
  C=matrix(AA,3)
  for i in range(3):
   ix=10*i;k=next(k for k,(ids,_) in enumerate(blocks[r]) if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=As[r][k][pos,pos]
  for k,(i,j) in enumerate(ns['ns']['ns']['ns']['pairs']):C[i,j]=C[j,i]=As[r][k][0,1]
  pt.append(min(C.eigenvalues()))
 return {'entropy':enc(ent),'production':enc(prod),'quotient':enc(prod/ent),'positive_floor':enc(floor),'NPT_minima':[enc(x) for x in pt],'NPT_verified':min(pt)<0}
center=[[QQ(21)/1000,QQ(21)/1000,-QQ(21)/1000] for _ in range(2)]
base=evaluate(center);B=R(*[QQ(x) for x in base['quotient']]);rows=[];selected=[row[:] for row in center]
for r in range(2):
 for k in range(3):
  candidates=[]
  for sign in [-1,1]:
   ts=[row[:] for row in center];ts[r][k]+=sign*QQ(1)/10000;res=evaluate(ts)
   val=R(*[QQ(x) for x in res['quotient']]);improve=val.upper()<B.lower()
   rows.append({'corner':r,'block':k,'step':str(sign*QQ(1)/10000),'parameters':[list(map(str,row)) for row in ts],'result':res,'strict_improvement':improve})
   if improve and res['NPT_verified']:candidates.append((val.upper(),sign))
  if candidates:selected[r][k]+=min(candidates)[1]*QQ(1)/10000
changed=evaluate(selected);assert changed['NPT_verified']
assert R(*[QQ(x) for x in changed['quotient']]).upper()<B.lower()
out={'schema':'Theory409ActualIndependentNPTCorners-v1','automatic_promotions':0,'receiver':'Original54-state center withq2/5,lambda17/10, constant over the literal original81-state L81','base':base,'independent_corner_tests':rows,'joint_selected_parameters':[list(map(str,row)) for row in selected],'joint_changed':changed,'new_result':'The six corner/block Cayley parameters are now independently varied. Every tested matrix remains positive and the direct partial-transpose witness is retained. The complete reset contribution is recalculated, because independent corner rotations are not a common isospectral generator symmetry. A combined changed rational step strictly lowers the quotient from the408 center.','guards':['This is a six-parameter restricted family, not all54-state or smooth-angular stationarity, global NPT optimum, or constrained PPT-boundary solution.','The constant field has exactly zero original L81 spatial production; it is not an identification with a smooth angular differential generator.'],'native_composable':False}
(D/'npt-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS12 independent corner tests andstrict combined NPT improvement')
