from pathlib import Path
import json,sys
from sage.all import ZZ,matrix,vector,gcd
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
old=json.load(open(R/'campaign-code/theory390/integral-history/ordinary-torsor-chain-lift-v1.json'))
def dec(k):
 q=old[k];return matrix(ZZ,*q['shape'],{(i,j):v for i,j,v in q['entries']})
P,S,T=[dec(k)for k in ['projection','section','native_top_action']];L=matrix.identity(ZZ,324)+S*(T-matrix.identity(ZZ,T.nrows()))*P
Ds0=matrix.zero(ZZ,324,486);Do=matrix.zero(ZZ,324,486)
for i in range(324):
 v,I=C.decode_cell(3,i)
 for k,ax in enumerate(I):
  J=I[:k]+I[k+1:];w=list(v);w[ax]=(w[ax]+1)%3;sign=(-1)**k
  # Independent seam sign: only first coordinate has -1 monodromy.
  Ds0[i,C.cell_address(tuple(w),J)]+=sign*(-1 if ax==0 and v[ax]==2 else 1)
  Ds0[i,C.cell_address(v,J)]-=sign
  Do[i,C.cell_address(tuple(w),J)]+=sign;Do[i,C.cell_address(v,J)]-=sign
Ds,U,V=Ds0.smith_form();assert U*Ds0*V==Ds
B=U*Do;Lt=U*L*U.inverse();record=json.load(open(R/'campaign-code/theory392/integral-history/top-nullhomotopy-signed-v1.json'));obs=record['obstructions'][0];col=obs['input_column'];d=abs(ZZ(Ds[col,col]));rank=Ds0.rank();mods=[gcd(abs(Ds[i,i]) if i<rank else 32,32) for i in range(324)];mods=[m/gcd(m,d) for m in mods];ri=[i for i,m in enumerate(mods)if m>1];assert ri==obs['constrained_rows']
a=vector(ZZ,obs['annihilator']);M=B.matrix_from_rows(ri).augment(matrix.diagonal(ZZ,[mods[i]for i in ri]));mod=obs['modulus'];target=-Lt.matrix_from_rows(ri).column(col)
assert all(v%mod==0 for v in a*M) and (a*target)%mod!=0 and a*target==obs['value']
out={'schema':'Theory392IndependentSignedObstructionReview-v1','signed_differential_shape':[324,486],'input_column':col,'row_constraint_count':len(ri),'modulus':mod,'annihilator_target_value':int(a*target),'annihilator_target_residue':int((a*target)%mod),'annihilates_every_ordinary_homotopy_and_modulus_column':True,'scope':'All ordinary top nullhomotopies and all signed lower corrections for the fixed cohomology action modulo32. No other cohomology action excluded.','automatic_promotions':0}
(D/'signed-obstruction-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
