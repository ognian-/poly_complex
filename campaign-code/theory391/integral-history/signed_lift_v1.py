from pathlib import Path
import json,sys
from sage.all import matrix,vector,ZZ
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent
j=json.load(open('campaign-code/theory390/integral-history/ordinary-torsor-chain-lift-v1.json'))
def dec(k):
 q=j[k];return matrix(ZZ,*q['shape'],{(i,h):v for i,h,v in q['entries']})
P,S,T=dec('projection'),dec('section'),dec('native_top_action');L=matrix.identity(ZZ,324)+S*(T-1)*P
sd=matrix.zero(ZZ,324,486)
for h in range(324):
 v,I=C.decode_cell(3,h)
 for r,axis in enumerate(I):
  J=I[:r]+I[r+1:];w=list(v);w[axis]=(w[axis]+1)%3
  sd[h,C.cell_address(tuple(w),J)]+=(-1)**r*(-1 if axis==0 and v[axis]==2 else 1)
  sd[h,C.cell_address(v,J)]-=(-1)**r
print('Smith start',flush=True);dia,U,V=sd.smith_form();rank=sd.rank();Y=U*L*sd;bad=[]
for i in range(Y.nrows()):
 for h in range(Y.ncols()):
  g=ZZ(dia[i,i]).gcd(32)if i<rank else 32
  if Y[i,h]%g:bad.append((i,h,int(Y[i,h]),int(g)))
print('rank',rank,'obstructions',len(bad),flush=True)
if bad:
 i,h,value,mod=bad[0];obs=list(map(int,U.row(i)));assert all(x%mod==0 for x in U.row(i)*sd)and value%mod
 out=dict(status='no lower correction exists for this fixed L3 modulo32',witness=dict(row=i,column=h,observer=obs,modulus=mod,paired_value=value,source_boundary=[[a,int(v)]for a,v in enumerate(sd.column(h))if v],target_image=[[a,int(v)]for a,v in enumerate(L*sd.column(h))if v]),proof='The displayed observer annihilates every signed boundary modulo its divisor of32, but not L3 applied to the displayed signed boundary. Thus L3*sd=sd*L2 has no solution for any lowerL2, including nonidentity corrections. This is stronger than the prior loweridentity failure, but fixes the specified ordinaryL3 representative; changingL3 by an ordinarynullhomotopy remains a separate lifting problem.')
else:
 X=matrix.zero(ZZ,486,486)
 for i in range(rank):
  d=ZZ(dia[i,i]);g=d.gcd(32)
  for h in range(486):X[i,h]=(Y[i,h]//g)*pow(int(d//g),-1,int(32//g))%(32//g)
 L2=V*X;assert all(a%32==0 for a in(L*sd-sd*L2).list());out=dict(status='degree2 correction solved',L2_sparse=[[i,h,int(v%32)]for(i,h),v in L2.dict().items()if v%32],remaining='Continue with degree1 compatibility and inverse; degree2 solution alone notfullchainautomorphism.')
out.update(schema='Theory391SignedLowerCorrection-v1',tests=[46],signed_rank=rank,Smith_diagonal=[int(dia[i,i])for i in range(rank)],obstruction_entries=len(bad),automatic_promotions=0)
(D/'signed-lower-correction-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n')
