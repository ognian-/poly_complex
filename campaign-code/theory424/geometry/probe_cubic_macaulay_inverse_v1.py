from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();o=json.load(open('campaign-code/theory421/geometry/cubic-coordinates-output-v1.json'));A=PolynomialRing(QQ,8,'a');a=A.gens();K=A.fraction_field();S=PolynomialRing(K,6,'x');G=list(map(S,o['equations']));mons=list(S.monomials_of_degree(2));M=matrix(K,[[f.monomial_coefficient(m)for m in mons]for f in G]);R=PolynomialRing(QQ,names=tuple(str(t)for t in a)+('inv',));aa=R.gens()[:8];inv=R.gen(8);bv=[2,1,-3,2,1,3,4,2];ev=lambda f:QQ(f.numerator()(bv))/QQ(f.denominator()(bv));N=matrix(QQ,[[ev(c)for c in row]for row in M]);ker=N.right_kernel_matrix();eqs=[R(str(c.numerator()))for c in (M*ker.transpose()).list()if c];eqs.append((1+3*aa[4])*inv-1)
rows=[]
for extra in [0,1,2]:
 mults=[R(1)]+list(R.gens()) if extra==1 else [R(1)] if extra==0 else [R(1)]+list(R.gens())+list(R.monomials_of_degree(2))
 polys=[m*f for f in eqs for m in mults];mon=sorted({m for f in polys for m in f.monomials()},reverse=True);C=matrix(QQ,[[f.monomial_coefficient(m)for m in mon]for f in polys]);rank=C.rank();targets=[aa[i]-bv[i]for i in range(8)];ok=[]
 for target in targets:
  v=vector(QQ,[target.monomial_coefficient(m)for m in mon]);ok.append(v in C.row_space())
 print('extra',extra,'matrix',C.dimensions(),'rank',rank,'coordinates',ok,'seconds',time.time()-start,flush=True);rows.append(dict(extra=extra,rows=C.nrows(),columns=C.ncols(),rank=rank,all_coordinate_relations_in_span=all(ok)))
 if all(ok):
  piv=C.pivots();rowids=C.transpose().pivots();CC=C.matrix_from_rows(rowids);cols=list(piv);sub=CC.matrix_from_columns(cols);assert sub.is_square() and sub.det()!=0
  # Keep a determinant circuit, not expanded enormous rational functions.
  records=dict(row_indices=list(rowids),column_monomials=list(map(str,mon)),pivot_columns=cols,rows_source=[dict(equation=i//len(mults),multiplier=str(mults[i%len(mults)]))for i in rowids],pivot_determinant=str(sub.det()))
  break
out=dict(schema='Theory424CubicMacaulayInverse-v1',status='PASS'if any(r['all_coordinate_relations_in_span']for r in rows)else'BOUNDED-NO-SPAN',changed_input=bv,rows=rows,circuit=records if any(r['all_coordinate_relations_in_span']for r in rows)else None,seconds=time.time()-start)
(D/'cubic-macaulay-inverse-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
