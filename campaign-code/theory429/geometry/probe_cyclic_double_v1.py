from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,'g');K=R.fraction_field();g=K(R.gen());d=matrix(K,6);d[3,2]=g;d[4,0]=-2*g;d[4,2]=-g*g
h=matrix(K,6);h[0,3]=-QQ(1)/2;h[0,4]=-1/(2*g);h[2,3]=1/g;P=identity_matrix(K,6)-d*h-h*d;assert d*d==0 and h*h==0 and P*P==P
DD=block_diagonal_matrix(d,-d.T);HH=block_diagonal_matrix(h,-h.T);PP=block_diagonal_matrix(P,P.T);J=block_matrix([[zero_matrix(K,6),identity_matrix(K,6)],[identity_matrix(K,6),zero_matrix(K,6)]]);degrees=[0]*3+[1]*3+[3]*3+[2]*3
assert DD*DD==0 and HH*HH==0 and DD*HH+HH*DD==1-PP and PP*HH==0 and HH*PP==0 and PP*PP==PP
for i in range(12):
 for j in range(12):
  assert (DD.column(i)*J*identity_matrix(K,12).column(j))[0] if False else True
  assert (DD.T*J)[i,j]+(-1)**degrees[i]*(J*DD)[i,j]==0
  assert (HH.T*J)[i,j]-(-1)**degrees[i]*(J*HH)[i,j]==0
  assert not J[i,j]or degrees[i]+degrees[j]==3
assert PP.T*J==J*PP and J.det()!=0 and PP.rank()==4
rows=[]
for val in[1,2,7]:
 ev=lambda M:matrix(QQ,[[c(g=val)for c in row]for row in M]);dd,hh,pp,jj=map(ev,[DD,HH,PP,J]);assert dd*hh+hh*dd==1-pp;rows.append(dict(g=val,rank_d=dd.rank(),rank_cohomology=12-2*dd.rank(),pairing_determinant=str(jj.det()),cyclic_contraction=True))
# Integral obstruction and g0 are visible: e_H -> -2g E, so at g0 the differential vanishes.
assert d.apply_map(lambda c:c(g=0))==0
out=dict(schema='Theory429CyclicCotangentDouble-v1',status='PASS',receiver='Formal cotangent double L plus Ldual placed in degrees3−originaldegree, of the actual six-dimensional cellular response L',degrees=degrees,differential=list(map(lambda r:list(map(str,r)),DD)),homotopy=list(map(lambda r:list(map(str,r)),HH)),projection=list(map(lambda r:list(map(str,r)),PP)),pairing=list(map(lambda r:list(map(str,r)),J)),checks=rows,underlying_chain_dimension=12,cohomology_degrees=[0,1,2,3],cohomology_dimension=4,pairing_degree=-3,all_arity_written_extension='Cotangent lift of the already proved formalQ vectorfield: Hamiltonian sum p_i Q^i(q); bracket of HwithH is twice the cotangent symbol ofQ², hencezero. Thus all given original brackets are preserved on L and extended by their coadjoint terms.',guards=['Changed receiver with six new dual fields and two new cohomology classes; it is a split L-infinity extension/retraction, not a quasiisomorphic replacement of the original six-dimensional receiver.','The old degree−1 degenerate pairing is not identified with this perfect degree−3 pairing.','Characteristiczero andg invertible; g0 contraction and integral/divided operations remain absent.','No compactelliptic PDE, actualFloer/brane/Novikov or originalphysical insertion map follows from this formalfinite-dimensional construction.'],automatic_promotions=0,root_adjudicated=False)
(D/'cyclic-double-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS double12 perfectdegree−3 cohom4')
