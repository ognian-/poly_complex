"""Actual ramified SU elements acting on the current integral Lie lattice."""
from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t0=time.time();K=CyclotomicField(15);z=K.gen();bar=K.hom([z**-1])
H=diagonal_matrix(K,[2,2,3-2*(z+z**-1)])
old=json.load(open('campaign-code/theory393/geometry/ramified-cm-types-v1.json'))['CM15_ramified']
L=matrix(QQ,old['integral_Lie_basis']);piv=L.pivots();Li=L.matrix_from_columns(piv).inverse()
flat=lambda M:vector(QQ,sum((list(v)+[0]*(8-len(list(v)))for v in M.list()),[]))
basis=[matrix(K,3,[K(list(row[8*j:8*(j+1)]))for j in range(9)])for row in L]
def action(g):
 gi=g.inverse();rows=[]
 for X in basis:
  v=flat(g*X*gi-X);r=vector(QQ,[v[i]for i in piv])*Li;assert r*L==v;rows.append(r)
 return matrix(QQ,rows)
allg=[diagonal_matrix(K,[z,z**-1,1]),matrix(K,[[0,1,0],[-1,0,0],[0,0,1]])]
labels=['diag(z,z^-1,1)','swap first equal-norm coordinates with determinant correction']
for i,X in enumerate(basis):
 M=identity_matrix(K,3)-X
 if not M.det():continue
 g=(identity_matrix(K,3)+X)*M.inverse();det=g.det()
 if not det:continue
 g=diagonal_matrix(K,[1/det,1,1])*g
 assert g.det()==1 and g.transpose().apply_map(bar)*H*g==H
 allg.append(g);labels.append('det-corrected Cayley(X_%d)'%i)
ans=[]
for p,depth in [(3,1),(5,2)]:
 rows=[];rational_rows=[];used=[];skipped=[]
 for label,g in zip(labels,allg):
  den=lcm(x.denominator()for x in flat(g))+0
  den2=lcm(x.denominator()for x in flat(g.inverse()))
  if den%p==0 or den2%p==0:skipped.append(label);continue
  act=action(g)
  assert act.denominator()%p!=0
  rows.extend(act.change_ring(GF(p)).rows())
  rational_rows.extend(act.rows())
  used.append(dict(label=label,matrix=[[str(x)for x in r]for r in g.rows()],denominator=str(den)))
 C=matrix(GF(p),rows);Q=C.right_kernel().basis_matrix()
 RR=matrix(QQ,rational_rows);den=RR.denominator();assert den%p!=0
 SS=(den*RR).change_ring(ZZ).row_module().basis_matrix();assert SS.nrows()==32
 smith=SS.elementary_divisors();valuations=[int(ZZ(s).valuation(p))for s in smith];loss=max(valuations)
 ans.append(dict(prime=p,depth=depth,actual_elements=used,excluded_nonintegral_elements=skipped,
  Ad_minus_identity_rank=C.rank(),Lie_coinvariant_dimension=32-C.rank(),
  local_cokernel_Smith_valuations=valuations,commutator_Jacobian_loss=loss,
  character_trivial_depth_under_K0_extension=depth+loss,
  Hensel_guard='The product maps g_j exp(X_j)g_j^-1 exp(-X_j) have derivative sum(Ad(g_j)−I)X_j, containingp^loss L. Nonlinear terms improve after the loss whendepth>loss. Hence[K0,K_depth] containsK_(depth+loss).',
  surviving_dual_character_rows=[[int(x)for x in r]for r in Q.rows()],
  consequence='Any ratio character extending to these actual K0 elements is1 at the displayed commutator depth. At5 one order5 character coordinate remains allowed onK2/K3; it is not asserted to occur for the actual chart.',
  original_chart_K0_identification=False))
 print('prime',p,'rank',C.rank(),'elements',len(used),'seconds',time.time()-t0,flush=True)
P.joinpath('ramified-coinvariants-v1.json').write_text(json.dumps(dict(schema='Theory394RamifiedCoinvariants-v1',automatic_promotions=0,rows=ans,actual_Lie_basis_input='campaign-code/theory393/geometry/ramified-cm-types-v1.json',original_four_H1_maps=False),indent=2,default=int)+'\n')
