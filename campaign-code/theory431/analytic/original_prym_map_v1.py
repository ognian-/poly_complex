from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
oldpath='campaign-code/theory430/root/cm-carrier-probe-output-v1.json';old=json.loads(Path(oldpath).read_text())['CM3'];V=matrix(ZZ,old['V']);Vi=matrix(ZZ,old['inverse']);E=matrix(ZZ,old['polarization']);S=matrix(ZZ,old['sqrt_minus3_action']);assert V*Vi==identity_matrix(ZZ,4)
N=matrix(ZZ,[[0,1],[-1,0]]);NN=block_diagonal_matrix(N,N);U=NN*Vi;Eorig=Vi.transpose()*E*Vi;Sorig=V*S*Vi;Sd=NN*S*NN.inverse();Z=QuadraticField(-3,'s',embedding=CC(0,3**.5));R=RealBallField(224);C=ComplexBallField(224)
Omega=R(QQ(1)/6).gamma()*R(QQ(1)/2).gamma()/(3*R(QQ(2)/3).gamma());zeta=(C.pi()*C.gen(0)/3).exp();rows=[]
for filename in ['cm-public-original-output-v2.json','cm-public-changed-output-v2.json']:
 out=json.loads((D/filename).read_text());B=matrix(ZZ,out['transfer_intersection_matrix']);T=matrix(Z,out['trace_matrix']);kap=QQ(out['target_k']);q=QQbar(abs(kap))**(QQ(1)/6)
 if kap<0:q*=QQbar(3).sqrt()/2+QQbar(-1).sqrt()/2
 # If the second map's chosen sign reverses the offdiagonal trace, reverse its two transferred cycles.
 sign=1 if NN.transpose()*B*NN==E else -1;adjust=diagonal_matrix(ZZ,[1,1,sign,sign]);UU=adjust*U
 assert UU.det()in[-1,1] and UU.transpose()*B*UU==Eorig and Sd*UU==UU*Sorig
 periods=matrix(C,2,4)
 for j in range(2):
  for i in range(2):
   periods[j,2*i]=C(T[i,j])*C(Omega)/C(q)*zeta;periods[j,2*i+1]=-C(T[i,j])*C(Omega)/C(q)
 originalperiods=periods*UU
 # Independently compose through the old O² coordinates, N, optional actual map-sign and trace.
 through=matrix(C,2,4)
 for j in range(2):
  for i in range(2):
   scale=C(T[i,j])*[1,sign][i]*C(Omega)/C(q);through[j,2*i]=scale;through[j,2*i+1]=scale*zeta
 check=through*Vi
 assert all(originalperiods[i,j].overlaps(check[i,j])for i in range(2)for j in range(4))
 rows.append(dict(profile=out['request']['profile'],map_pair=out['request']['map_pair'],target_k=str(kap),sixth_root=str(C(q)),map_sign_adjustment=sign,original_H1_to_actual_transfer_cycles=[list(map(int,r))for r in UU.rows()],inverse=[list(map(int,r))for r in UU.inverse().rows()],determinant=int(UU.det()),exact_CM_action_intertwining=True,exact_restricted_polarization_pullback=True,original_cycle_periods_of_pulled_back_elliptic_differentials=[[str(x)for x in r]for r in originalperiods.rows()],independent_period_composition_overlap=True,actual_transfer_producer=pin(D/filename)))
result=dict(schema='Theory431OriginalCM3ToActualPrym-v1',status='PASS',rows=rows,original_polarization=[list(map(int,r))for r in Eorig.rows()],original_sqrtminus3_action=[list(map(int,r))for r in Sorig.rows()],transfer_sqrtminus3_action=[list(map(int,r))for r in Sd.rows()],construction='Original chosen CM3 compact torus -> E1² through430V^-1 and actual arc marking N; twist E1->Ek by(q²,q³), q principal sixthroot; then sum of the two actual degree3 elliptic pullbacks into the connected Prym. Integral matrix U is expressed in the four actual transfer cycles, now a basis by the written Prym-isomorphism proof.',authority='Exact integer comparison and certified periods, conditional on root admission of the written Prym isomorphism argument. No source-JacC basis coordinates or original DGR projective coordinates are asserted.',remaining=['The compared original object has the chosen430CM3 complex structure; the old open arrangement and real metric are not preserved by definition.','The restricted Jacobian polarization is compared exactly. The DGR surface O(D) polarization still needs an explicit identification, despite equal type.','Coordinates in a pre-existing JacC basis, original surface equations, deleted divisor, dynamics, physical clock and primitiveCM15 tensor/cycle map remain.'],inputs=[pin(oldpath),pin('campaign-code/theory430/root/cm3-curve-maps-output-v1.json'),pin(D/'derivations-v1.md')],automatic_promotions=0,native_composable=False,root_adjudicated=False)
(D/'original-prym-map-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
