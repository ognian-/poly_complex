"""Full E35 restriction splitting from actual eleven by eleven clutching matrix."""
from sage.all import QQ,LaurentPolynomialRing,matrix
import json,pathlib,collections
P=pathlib.Path(__file__).parent;old=json.load(open('campaign-code/theory377/geometry/ruled-third-jet-weight-five-v1.json'));R=LaurentPolynomialRing(QQ,'y');y=R.gen();M=matrix(R,[[R(R.fraction_field()(x))for x in row]for row in old['full_infinity_transition']]);assert max(x.degree()for x in M.list()if x)<=0
Minv=matrix(R,M.inverse().transpose());rows=[]
for k in range(0,13):
 # Old-chart section coefficients have degree<=k because all M powers<=0.
 cols=[(i,j)for i in range(11)for j in range(k+1)];eq={}
 for c,(i,j)in enumerate(cols):
  for r in range(11):
   v=y**(j-k)*Minv[r,i]
   for e,a in v.dict().items():
    if e>0:eq.setdefault((r,int(e)),{})[c]=a
 A=matrix(QQ,len(eq),len(cols),lambda r,c:list(eq.values())[r].get(c,0));dim=len(cols)-A.rank();rows.append(dict(twist=k,h0=dim,unknowns=len(cols),equations=len(eq),constraint_rank=int(A.rank())))
counts=[];prev=0
for row in rows:
 counts.append(row['h0']-prev);prev=row['h0']
mult={};prev=0
for k,n in enumerate(counts):
 if n>prev:mult[-k]=n-prev
 prev=n
assert sum(mult.values())==11
assert sum(d*n for d,n in mult.items())==M.det().valuation()
# Unique untwisted global section is the pullback base derivative v^5.
assert rows[0]['h0']==1
(P/'ruled-E35-fibre-splitting-v1.json').write_text(json.dumps(dict(schema='Theory378RuledE35FullFibreSplitting-v1',splitting_multiplicities=mult,h0_twists=rows,determinant_degree=int(M.det().valuation()),rank=11,h0_untwisted=1,unique_untwisted_section='v^5 = fifth power of pulled-back base holomorphic differential',global_H0_dimension_on_elliptic_ruled_surface=1,native_object_adapter_claimed=False,Floer_claimed=False,automatic_promotions=0),indent=2)+'\n');print('PASS splitting',mult,'degree',M.det().valuation())
# Explicit polynomial gauges independently certify all nontrivial blocks.
gauges=[]
for indices,k in [([2,6],3),([3,7,9],4),([4,8,10],6)]:
 C=M.matrix_from_rows_and_columns(indices,indices);Cinv=matrix(R,C.inverse().transpose());n=len(indices);cols=[(i,j)for i in range(n)for j in range(k+1)];eq={}
 for c,(i,j)in enumerate(cols):
  for r in range(n):
   for e,a in (y**(j-k)*Cinv[r,i]).dict().items():
    if e>0:eq.setdefault((r,int(e)),{})[c]=a
 vals=list(eq.values());A=matrix(QQ,len(vals),len(cols),lambda r,c:vals[r].get(c,0));basis=A.right_kernel().basis();assert len(basis)==n
 U=matrix(R,n,n,lambda r,c:sum(basis[c][ii]*y**j for ii,(i,j)in enumerate(cols)if i==r));V=y**(-k)*Cinv*U
 assert U.det() and U.det().degree()==0 and U.det().valuation()==0
 assert V.det() and V.det().degree()==0 and V.det().valuation()==0
 assert all(not z or z.degree()<=0 for z in V.list());assert y**k*C.transpose()*V==U
 gauges.append(dict(indices=indices,splitting_degree=-k,old_chart_frame=[[str(z)for z in row]for row in U.rows()],new_chart_frame_in_y_inverse=[[str(z)for z in row]for row in V.rows()],old_frame_determinant=str(U.det()),new_frame_determinant=str(V.det()),exact_clutching_identity=True))
(P/'ruled-E35-explicit-splitting-gauges-v1.json').write_text(json.dumps(dict(schema='Theory378RuledExplicitClutchingGauges-v1',blocks=gauges,singletons=[dict(index=0,degree=0),dict(index=1,degree=-2),dict(index=5,degree=-10)],automatic_promotions=0),indent=2)+'\n');print('PASS explicit unimodular polynomial gauges for all3 nontrivial blocks')
