from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;k=GF(3);F=matrix(k,3);V=matrix(k,3);F[1,0]=1;V[2,0]=1
assert F.rank()==V.rank()==1 and F*V==V*F==F*F==V*V==0
assert F.augment(V).rank()==2
FD=V.transpose();VD=F.transpose();assert FD.augment(VD).rank()==1
# Changed basis checks are real F3 forms, not just geometric isomorphisms.
changed=[]
for P in [matrix(k,[[1,1,0],[0,1,1],[0,0,1]]),matrix(k,[[0,1,0],[1,0,0],[1,1,1]])]:
 A=P.inverse()*F*P;B=P.inverse()*V*P
 x=next(vector(k,t)for t in k**3 if A*vector(k,t)!=0 and B*vector(k,t)!=0)
 C=matrix(k,[x,A*x,B*x]).transpose();assert C.is_invertible();assert C.inverse()*A*C==F and C.inverse()*B*C==V
 changed.append(dict(input_F=[[int(v)for v in r]for r in A],input_V=[[int(v)for v in r]for r in B],constructed_basis=[[int(v)for v in r]for r in C]))
def rows(A):return [[int(v)for v in r]for r in A]
out=dict(schema='Theory414ActualCM11KernelDieudonne-v1',status='PASS',receiver='Three-primary kernel K of actual f:J(y2=x7-1)->Res_F27/F3(Eprime), degf=3^3*7^2; principal-polarization dual fdagger.',field='F3',convention='Contravariant finite Dieudonne functor of Dembele Theorem10.5; M/FM is cotangent, Cartier dual swaps transposedF,V. Columns are images on orderedbasis(x,y,z).',K_f=dict(F=rows(F),V=rows(V),a_number=1,Lie_dimension=2,rank=27,killed_by=3),K_fdagger=dict(F=rows(FD),V=rows(VD),a_number=2,Lie_dimension=2,rank=27,killed_by=3),proof=['The actual degree and Cartier comparison give both differential ranks1, hence both kernel Lie dimensions2.','Consequently rankF=rankV=1 on the3-dimensional contravariant module. Both operators are nilpotent because both kernels are connected.','K embeds J7, so Hom(alpha3,K) injects Hom(alpha3,J7), whose dimension is1. Thus a(K)<=1. But dim M/(FM+VM)>=1, forcing a(K)=1 and independentF,Vimages.','Nilpotent rank1 F,V square tozero; FV=VF=0. Their common kernel is the plane FM+VM.','OverF3 choose any x outside that plane; y=Fx,z=Vx are independent, yielding the displayed basis overF3 itself.','Cartier duality gives the displayed module ofker(fdagger); its a-number is2.'],changed_valid_bases=changed,hostile='The old AS3 kernel E0[3] x alpha3 has a=2, so it cannot embed as K_f in actual J7 witha=1. Equalorder27 andLiedimension2 do not identify the receivers.',authority='Actual-base group-scheme isomorphism type via source anti-equivalence and receiver-local proof; independentreview required.',remaining='Embedded subgroup coordinates in original J7/B crystals, actualhalfmap, named7points, polarization/Cartier pairing labels and delta7/detector remain.',automatic_promotions=0,native_composable=False)
(D/'CM11-kernel-Dieudonne-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualF3 order27 dualkernel types andchangedbasis reconstruction')
