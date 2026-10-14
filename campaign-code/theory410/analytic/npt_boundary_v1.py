"""Actual54state dephasing path and its exact PPT boundary."""
from pathlib import Path
import json
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
s=(ROOT/'campaign-code/theory409/analytic/npt_independent_v1.py').read_text();ns={'__file__':str(D/'npt_boundary_v1.py')};exec(s[:s.index('center=')],ns)
QQ,AA,R,matrix,blocks,spectral,q,lam,enc=[ns[k]for k in['QQ','AA','R','matrix','blocks','spectral','q','lam','enc']]
from sage.all import PolynomialRing
old=json.loads((ROOT/'campaign-code/theory409/analytic/npt-independent-output-v1.json').read_text());ts=[[QQ(x)for x in row]for row in old['joint_selected_parameters']]
As=[]
for r in range(2):
 row=[]
 for k,(_,A)in enumerate(blocks[r]):
  if k<3:
   t=ts[r][k];U=matrix(AA,[[1-t*t,-2*t],[2*t,1-t*t]])/(1+t*t);A=U*A*U.transpose()
  row.append(A)
 As.append(row)
P=PolynomialRing(AA,'h');h=P.gen();Cs=[];roots=[]
for r in range(2):
 C=matrix(P,3)
 for i in range(3):
  ix=10*i;k=next(k for k,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);C[i,i]=As[r][k][pos,pos]
 for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=h*As[r][k][0,1]
 # All other partialtranspose blocks are positive scalar diagonalentries.
 rr=[a for a,m in C.det().roots()if 0<a<1]
 assert len(rr)==1;crit=rr[0];assert min(C(0).eigenvalues())>0 and min(C(1).eigenvalues())<0
 Cs.append(C);roots.append(crit)
critical=min(roots)
lo=QQ((critical*10**8).floor())/10**8;hi=lo+QQ(1)/10**8
assert lo<critical<hi
def evaluate(a):
 ent=R(0);prod=R(0);arr=[]
 for r in range(2):
  row=[]
  for A in As[r]:
   B=matrix.diagonal(AA,A.diagonal())+a*(A-matrix.diagonal(AA,A.diagonal()));row.append(B);assert min(B.eigenvalues())>0
  arr.append(row)
 for r in range(2):
  for k,A in enumerate(arr[r]):
   log=spectral(A,matrix(AA,A.nrows()))[0]+R(QQ(27)/(q if r==0 else 1-q)).log()*matrix.identity(R,A.nrows());Ar=A.change_ring(R)
   G=lam*(Ar-matrix.diagonal(R,Ar.diagonal()))+Ar-R(q if r==0 else 1-q)*(arr[0][k]+arr[1][k]).change_ring(R)
   ent+=(Ar*log).trace();prod+=(G*log).trace()
 return {'amplitude':enc(a),'quotient':enc(prod/ent),'entropy':enc(ent),'production':enc(prod),'PPT':a<=critical,'determinant_balls':[str(R(C(a).det()))for C in Cs]}
rows=[evaluate(AA(1)),evaluate(AA(hi)),evaluate(AA(lo)),evaluate(AA(lo/2))]
assert not rows[0]['PPT']and not rows[1]['PPT']and rows[2]['PPT']and rows[3]['PPT']
out={'schema':'Theory410ActualNPTBoundary-v1','automatic_promotions':0,'receiver':'Actual409sixindependentcornercenter,54states, originalq2/5 lambda17/10, constantoveroriginalL81','corner_boundary_amplitudes':[enc(r)for r in roots],'full_PPT_boundary_amplitude':enc(critical),'boundary_rational_bracket':[str(lo),str(hi)],'checks':rows,'exact_proof':'Convexdephasing A(h)=diagA+h(A-diagA),0<=h<=1 preservesstrictpositivity andnormalization. ThefullM9|M3 partialtranspose consists oftwoactual3x3 blocks andpositive scalars. Eachblock determinant hasone rootin(0,1); positiveoffdiagonalPerron normalization and exact determinantroot isolation establish thecommonPPTinterval0<=h<=minroot. Beyondit,thefirstcornerisNPT. Fullpinching/reset productionandentropy are recomputed.','restricted_rotation_objective':'Forfixedspectra each2x2corner A_r=m_rI+v_r dot sigma has logA_r=c_rI+d_r v_r dot sigma with d_r>0. Theangledependent production is sum_r2lambda d_r|v_r|²sin²phi_r -2[(1-q)d_1+q d_0]|v_0||v_1|cos(phi_0-phi_1), plusconstant. Itsunconstrainedglobalminimum isatbothvectorsparallelonthediagonalaxis, hencePPT. Thisdoesnotclassifylocalstationarypoints orprove theNPTconstrainedoptimumliesonthecomputeddephasingpath.','guards':['Exactboundaryonlyforthisactualdephasingpath; all54state/globalNPToptimization remains.','Thecurveofstates isnotisospectral; fullentropy/resetterms arerecomputed.','No smoothangularmetric orphysicalclock identification follows.'],'native_composable':False}
(D/'npt-boundary-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact2cornerPTboundaries; full54statePPTtransition')
