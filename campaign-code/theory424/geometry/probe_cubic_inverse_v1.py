from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();o=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');a=A.gens();K=A.fraction_field();S=PolynomialRing(K,6,'x');G=list(map(S,o['equations']));mons=list(S.monomials_of_degree(2));M=matrix(K,[[f.monomial_coefficient(m)for m in mons]for f in G]);piv=list(M.pivots());J=M.matrix_from_columns(piv);N=J.inverse()*M
rows=[]
for i in range(4):
 for j in range(21):
  f=N[i,j]
  if f not in QQ:rows.append((len(f.numerator().monomials())+len(f.denominator().monomials()),i,j,str(f)))
print('piv',piv,'det',J.det(),flush=True)
for r in sorted(rows)[:35]:print(r,flush=True)
(D/'cubic-normalized-chart-v1.json').write_text(json.dumps(dict(schema='Theory424CubicNormalizedChart-v1',pivot_columns=piv,monomials=list(map(str,mons)),pivot_determinant=str(J.det()),normalized_rows=[list(map(str,r))for r in N],seconds=time.time()-start),indent=2)+'\n')
