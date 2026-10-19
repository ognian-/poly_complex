from pathlib import Path
from sage.all import QQ,ZZ,matrix,vector
import json
P=Path(__file__).resolve().parent
j=json.loads((P/'galois-marking-output-v1.json').read_text())
M=matrix(QQ,j['Aoki_to_original_marked']);assert M.denominator()==1
H,U=matrix(ZZ,M).hermite_form(transformation=True,include_zero_rows=False)
assert H==matrix.identity(ZZ,4) and U*M==H
# Actual integral Aoki combinations whose rational e-projections give old A,B,C,D.
out={'schema':'Theory438OriginalMarkedIntegralPreimages-v1','automatic_promotions':0,'basis':['A','B','C','D'],'Aoki_coordinate_rows':[[int(q)for q in row]for row in U.rows()],'projection_identity':[[int(q)for q in row]for row in(H).rows()],'orientation':'actual x1/x3 permutation determinant -1; old/source Omega -1','warning':'These are integral classes before the rational e projector. This file alone does not prove the projected old basis integral.'}
(P/'marked-preimages-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS four integral preimages')
