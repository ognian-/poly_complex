from pathlib import Path
import json,sys
from sage.all import matrix,vector,ZZ,gcd
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent;j=json.load(open('campaign-code/theory390/integral-history/ordinary-torsor-chain-lift-v1.json'))
def dec(k):
 q=j[k];return matrix(ZZ,*q['shape'],{(i,h):v for i,h,v in q['entries']})
P,S,T=dec('projection'),dec('section'),dec('native_top_action');L=matrix.identity(ZZ,324)+S*(T-1)*P
sd=matrix.zero(ZZ,324,486);od=matrix.zero(ZZ,324,486)
for h in range(324):
 v,I=C.decode_cell(3,h)
 for r,axis in enumerate(I):
  J=I[:r]+I[r+1:];w=list(v);w[axis]=(w[axis]+1)%3;sg=(-1)**r
  sd[h,C.cell_address(tuple(w),J)]+=sg*(-1 if axis==0 and v[axis]==2 else 1);sd[h,C.cell_address(v,J)]-=sg
  od[h,C.cell_address(tuple(w),J)]+=sg;od[h,C.cell_address(v,J)]-=sg
Ds,U,V=sd.smith_form();rank=sd.rank();Ui=U.inverse().change_ring(ZZ);B=U*od;Lt=U*L*Ui;Z=matrix.zero(ZZ,486,324);cases=[];obstructions=[]
for dj in sorted(set(abs(int(Ds[i,i]))for i in range(rank))):
 cols=[i for i in range(rank)if abs(Ds[i,i])==dj];mods=[(abs(int(Ds[i,i]))if i<rank else 32)for i in range(324)];mods=[gcd(x,32)//gcd(gcd(x,32),dj)for x in mods];ri=[i for i,m in enumerate(mods)if m>1];CC=B.matrix_from_rows(ri).augment(matrix.diagonal(ZZ,[mods[i]for i in ri]));DD,UU,VV=CC.smith_form();rr=CC.rank();target=-Lt.matrix_from_rows_and_columns(ri,cols);YY=UU*target;bad=[(i,k,int(YY[i,k]),int(DD[i,i])if i<rr else 0)for i in range(len(ri))for k in range(len(cols))if (YY[i,k]%DD[i,i]if i<rr else YY[i,k])]
 print('signeddiag',dj,'constraints',len(ri),'rank',rr,'bad',len(bad),flush=True)
 cases.append(dict(signed_input_diagonal=dj,columns=cols,constrained_rows=ri,moduli=[int(mods[i])for i in ri],smith=[int(DD[i,i])for i in range(rr)],bad_count=len(bad)))
 if bad:
  i,k,value,mod=bad[0];a=UU.row(i);assert all(v%mod==0 for v in a*CC) and value%mod
  obstructions.append(dict(input_column=cols[k],modulus=mod,value=value,constrained_rows=ri,annihilator=list(map(int,a)),annihilates_all_ordinary_homotopy_and_signed_lower_variations=True))
 else:
  W=matrix.zero(ZZ,CC.ncols(),len(cols))
  for i in range(rr):
   for k in range(len(cols)):W[i,k]=YY[i,k]//DD[i,i]
  sol=VV*W;assert CC*sol==target
  for k,col in enumerate(cols):Z[:,col]=sol[:486,k]
enc=lambda M:dict(shape=list(M.dimensions()),entries=[[i,k,int(v)]for(i,k),v in M.dict().items()if v])
if obstructions:
 status='No ordinary top null-homotopy and no signed lower correction can solve this fixed cohomology-action lift modulo32.';extra={}
else:
 H=Z*U;Lp=L+od*H;Y=U*Lp*sd;X=matrix.zero(ZZ,486,486)
 for i in range(rank):
  dd=ZZ(Ds[i,i]);g=dd.gcd(32)
  for k in range(486):assert Y[i,k]%g==0;X[i,k]=(Y[i,k]//g)*pow(int(dd//g),-1,int(32//g))%(32//g)
 assert all(v%32==0 for v in Y[rank:,:].list());L2=V*X;assert all(v%32==0 for v in(Lp*sd-sd*L2).list());status='Changed ordinary top representative has a signed degree2 lift modulo32';extra=dict(ordinary_homotopy=enc(H),changed_top=enc(Lp),signed_lower=enc(L2))
out=dict(schema='Theory392OrdinaryHomotopySignedLift-v1',tests=[46],status=status,cases=cases,obstructions=obstructions,proof='Write U sd V=Ds, B=U od, Lt=U L U^-1 and Z=H U^-1. The equation (L+odH)sd=sdL2 mod32 becomes (Lt+BZ)Ds=DsQ. For each diagonal sourcecolumn dj and row i this is BZ_ij=-Lt_ij modulo gcd(Ds_ii,32)/gcd(gcd(Ds_ii,32),dj), with Ds_ii=0 interpretedmod32. Columns are independent. ExactSmith of [B_rows|diag(moduli)] decides the full ordinaryhomotopy freedom, not a bounded numericalsearch.',guard='The original ordinary cohomology action and signedlocal system are fixed; any obstruction applies to this entireordinarynullhomotopy class. It does not ruleout differentcohomologyactions, coefficientchanges or the broader2540-parameter parent.',automatic_promotions=0,**extra)
(D/'top-nullhomotopy-signed-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2,default=int)+'\n')
