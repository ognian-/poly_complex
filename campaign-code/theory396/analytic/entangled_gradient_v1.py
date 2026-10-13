"""Actual pinching/reset finite NPT state, coupledpopulation-ancilla gradient."""
from sage.all import QQ,AA,RealIntervalField,matrix
from pathlib import Path
import itertools,json
D=Path(__file__).parent;R=RealIntervalField(180);q=QQ(2)/5;ps=[QQ(3)/10,QQ(2)/5,QQ(1)/2];etas=[QQ(3)/5,QQ(7)/10,QQ(4)/5];pairs=[(j,k)for j in range(3)for k in range(j+1,3)]
# Build independent2x2blocks plus leftoverdiagonalentries; H uses nonstationarypopulationvector and ancillary swap.
blocks=[]
for r in range(2):
 pp=ps if r==0 else[1-p for p in ps];used=set();br=[]
 for n,(i,j)in enumerate(pairs):
  aa=9*i+j;bb=9*j+i;used|={aa,bb};off=-etas[n]*AA(pp[i]*pp[j]).sqrt()/27
  br.append(([aa,bb],matrix(AA,[[AA(pp[j])/27,off],[off,AA(pp[i])/27]])))
 for ix in range(27):
  if ix not in used:br.append(([ix],matrix(AA,[[AA(pp[ix%3])/27]])))
 blocks.append(br)
assert [b[0]for b in blocks[0]]==[b[0]for b in blocks[1]]
def spectral(A,H):
 if A.nrows()==1:return matrix(R,[[R(A[0,0]).log()]]),matrix(R,[[R(H[0,0])/R(A[0,0])]])
 es=A.eigenvalues();P=[(A-es[1]*matrix.identity(AA,2))/(es[0]-es[1]),(A-es[0]*matrix.identity(AA,2))/(es[1]-es[0])];P=[p.change_ring(R)for p in P];L=sum((R(e).log()*p for e,p in zip(es,P)),matrix(R,2,2));H=H.change_ring(R)
 dl=sum((((1/R(es[i]))if i==j else(R(es[i]).log()-R(es[j]).log())/(R(es[i])-R(es[j])))*P[i]*H*P[j]for i,j in itertools.product(range(2),repeat=2)),matrix(R,2,2));return L,dl
rows=[]
for direction in [(1,-1,0),(0,1,-1),(1,0,-1),(-1,1,0)]:
 for swap in [-1,0,1]:
  allH=[]
  for r in range(2):
   h=[]
   for inds,A in blocks[r]:
    B=matrix(AA,len(inds),len(inds))
    for j,ix in enumerate(inds):B[j,j]=QQ((-1)**r)*direction[ix%3]/27
    if len(inds)==2:B[0,1]=B[1,0]=QQ((-1)**r)*swap/27
    h.append(B)
   allH.append(h)
  Ent=R(0);dD=R(0);I=[R(0),R(0)];dI=[R(0),R(0)]
  for k in range(len(blocks[0])):
   for r in range(2):
    A=blocks[r][k][1];H=allH[r][k];L,dl=spectral(A,H);Lrel=L-R(q if r==0 else 1-q).log()*matrix.identity(R,A.nrows())+R(27).log()*matrix.identity(R,A.nrows());Ar=A.change_ring(R);Hr=H.change_ring(R)
    Bpin=Ar-matrix.diagonal(R,Ar.diagonal());Hpin=Hr-matrix.diagonal(R,Hr.diagonal());Bpop=Ar-R(q if r==0 else 1-q)*(blocks[0][k][1]+blocks[1][k][1]).change_ring(R);Hpop=Hr-R(q if r==0 else 1-q)*(allH[0][k]+allH[1][k]).change_ring(R)
    Ent+=(Ar*Lrel).trace();dD+=(Hr*Lrel).trace()
    for j,(BB,HH)in enumerate([(Bpin,Hpin),(Bpop,Hpop)]):I[j]+=(BB*Lrel).trace();dI[j]+=(HH*Lrel+BB*dl).trace()
  der=[(dI[j]*Ent-I[j]*dD)/Ent**2 for j in range(2)]
  rows.append({'population_direction':direction,'swap_direction':swap,'pinching_derivative_coefficient':[str(der[0].lower().exact_rational()),str(der[0].upper().exact_rational())],'reset_derivative_coefficient':[str(der[1].lower().exact_rational()),str(der[1].upper().exact_rational())],'negative_for_all_lambda_ge17over10':bool((QQ(17)/10*der[0]+der[1]).upper()<0 and der[0].upper()<0)})
selected=[r for r in rows if r['swap_direction'] and r['negative_for_all_lambda_ge17over10']];assert selected
out={'schema':'Theory396EntangledPopulationGradient-v1','tests':[45],'population':list(map(str,ps)),'couplings':list(map(str,etas)),'rows':rows,'selected':selected,'actual_reference':'sigma_r=q_r I27/27 fixed, fullfixedalgebradimension243. TheoppositediagonalH incrementsensureEpinEpopH=0.','faithfulness':'Each2x2det=p_i p_j(1-eta_ij²)/27²>0; finitecontinuousperturbationretainsstrictpositivity.','NPT':'Partialtranspose3corneriscongruenttoI minusweightedcompletegraph; alloneshas3-2sumeta=-6/5. Congruencebydiag(sqrtp_i)retainsnegativeinertia, bothpopulationcorners.','derivation':'d(I/D)=[(Tr LH(logrho-logsigma)+Tr Lrho Dlogrho(H))*D-I*TrH(logrho-logsigma)]/D². Spectraldivideddifferences ofeachactual2x2blockareenclosedoutward.','result':'A certifiednegativefirstderivativealongcouplednonstationarypopulationandancillaryoffblockdirection, for everyactualpinchingrate lambda>=17/10; nooptimalityoroldthresholdimprovementclaim.','angular_transport':'Nooriginalangular-to-thisfixedreferencegeneratortransportisidentified.','automatic_promotions':0,'native_composition':False}
(D/'entangled-gradient-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('coupleddescentdirections',len(selected))
