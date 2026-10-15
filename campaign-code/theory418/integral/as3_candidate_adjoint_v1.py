from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;z=json.load(open(D/'as3-frobenius-residue-v1.json'));Z=Zmod(9);F=matrix(Z,z['rows'][-1]['F_mod9_candidate']);Q=matrix(QQ,json.load(open('campaign-code/theory417/integral/as3-polar-basis-v1.json'))['cup']).change_ring(Z);V=Q.inverse()*F.T*Q
assert F.T*Q*F==3*Q;assert F*V==V*F==3*identity_matrix(Z,6)
F3=F.change_ring(GF(3));V3=V.change_ring(GF(3));H=F3.right_kernel().intersection(V3.right_kernel());assert H.dimension()==2
counts=[]
for n in [1,2,3]:
 K=GF(3**n,'a'); count=1
 for yy in K:
  rhs=yy**4-yy**2
  for vv in K:
   if vv**3-vv==rhs:count+=1
 counts.append(count)
# Newton sums for charpoly coeff1..3 and functional equation q=3, genus3.
pows=[3**(i+1)+1-counts[i]for i in range(3)];c=[ZZ(1)]
for k in range(1,4):c.append(-sum(c[k-i]*pows[i-1]for i in range(1,k+1))/k)
c+= [3*c[2],9*c[1],27];R=PolynomialRing(ZZ,'x');x=R.gen();weil=sum(c[i]*x**(6-i)for i in range(7));assert F.charpoly()==weil.change_ring(Z)
out=dict(schema='Theory418AS3CandidateFVAdjunction-v1',status='PASS-EXACT-CANDIDATE-CONTROLS',automatic_promotions=0,Fmod9=[list(map(int,row))for row in F],Vmod9=[list(map(int,row))for row in V],cup=[list(map(int,row))for row in Q],FtransposeQF_equals3Q=True,FV_VF_equals3I=True,mod3_ranks=[F3.rank(),V3.rank()],a_number=H.dimension(),point_counts=counts,Weil_polynomial=str(weil),charpoly_mod9_matches=True,remaining='Residueprecision and sourceoverconvergence bound required before actualcohomologicalF/V admission; exact adjunction andpointcounts are independentnecessarychecks,not uniquenessproof.')
(D/'as3-candidate-adjoint-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS adjunction candidateF/V and actualpointcounts',counts,'weil',weil,flush=True)
