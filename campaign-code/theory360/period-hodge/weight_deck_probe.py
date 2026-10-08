from sage.all import *
from itertools import combinations
import json
import theory348_integral as n
K=CyclotomicField(3);z=K.gen();x=json.load(open('campaign-code/theory360/period-hodge/full84-actual-period-matrix.json'));old=json.load(open('campaign-code/theory359/periods/actual-full-period-matrix.json'))
P=matrix(K,[[sum(K(c)*z**i for i,c in enumerate(e))for e in row]for row in x['matrix']]);C=matrix(ZZ,x['native_columns']).transpose()
# Since actual columns span rational homology, the unique functional rows are
# reconstructed by exact solve, not by ignoring possible torus coupling.
Q=C.transpose().solve_right(P.transpose()).transpose();assert Q*C==P
labels=n.top_labels();basis=n.top_basis();Ds=[]
for axis in range(4):
 cols=[]
 for l in labels:
  chain={}
  for address,coef in basis[l].items():
   v,a=n.decode_cell(3,address);vv=tuple((v[j]+int(j==axis))%3 for j in range(4));new=n.cell_address(vv,a);chain[new]=chain.get(new,0)+coef
  cc=n.top_coordinates(chain);cols.append([cc.get(k,0)for k in labels])
 Ds.append(matrix(ZZ,cols).transpose())
assert all(d**3==identity_matrix(ZZ,84)for d in Ds)
assert all(a*b==b*a for a,b in combinations(Ds,2))
chars=[]
for I,h in old['old_forms']:
 aa=[0]*5
 if h:
  k,e=[i for i in range(5)if i not in I];aa[k]=-h;aa[e]=h
 chars.append(tuple(c%3 for c in aa))
for pair,f in old['new_forms']:chars.append(tuple(f*int(i not in pair)%3 for i in range(5)))
for r in x['missing40_residue_rows']:chars.append(tuple(c%3 for c in r['homogeneous_exponents']))
weights=[6 if not any(a)else 8-sum(c!=0 for c in a)for a in chars]
for axis,D in enumerate(Ds):
 assert Q*D==diagonal_matrix(K,[z**a[axis+1]for a in chars])*Q
# Cohomology row lattices: convert K constraints to exact QQ coordinates.
steps=[];gradebases=[]
def rational_rows(A):return matrix(QQ,[[(row[j][i])for j in range(84)]for row in A.rows()for i in range(2)])
def saturated_row_span(A):
 R=rational_rows(A).row_space().basis_matrix()
 # Primitive integer lattice in spanQ: kernel of primitive orthogonal constraints.
 orth=R.right_kernel_matrix()
 den=lcm(c.denominator()for c in orth.list())if orth.nrows()else 1
 return (orth*den).change_ring(ZZ).right_kernel_matrix()
for w in (3,4,5,6):
 A=matrix(K,[list(Q.row(j))for j,v in enumerate(weights)if v<=w]);B=saturated_row_span(A)
 assert B.rank()==A.rank() and B.row_space().change_ring(K)==A.row_space()
 # Rank-one elementary divisor entries certify primitiveness in nativeZ84.
 E,U,V=B.smith_form();assert U*B*V==E;smith=[int(E[i,i])for i in range(B.nrows())];assert all(d==1 for d in smith)
 steps.append({'cohomological_weight':w,'rank':int(B.rank()),'primitive_smith':smith,'basis':[[int(c)for c in row]for row in B.rows()]})
 Agrade=matrix(K,[list(Q.row(j))for j,v in enumerate(weights)if v==w]);gradebases.extend(list(saturated_row_span(Agrade).rows()))
for a,b in zip(steps,steps[1:]):
 assert all(r in matrix(ZZ,b['basis']).row_module()for r in matrix(ZZ,a['basis']).rows())
G=matrix(ZZ,gradebases);E,U,V=G.smith_form();assert U*G*V==E
out={'schema':'Theory360NativeIntegralDeckAndWeightComparison-v1','full_deck_matrices':[[[int(c)for c in row]for row in d.rows()]for d in Ds],'chain_basis_translations':336,'deck_order3_and_commuting':True,'actual_period_character_checks':4*84*160,'all_period_characters_intertwined':True,'native_cohomology_functionals':[[[str(q[i])for i in range(2)]for q in row]for row in Q.rows()],'rational_weight_steps':steps,'rational_SNC_weight_premise':'Inherited smooth projective Fermat compactification rational SNC spectral sequence and primitive-character sectors; exact lattice intersection newlycomputed','separate_pure_weight_integral_lattice_smith':[int(E[i,i])for i in range(84)],'separate_pure_weight_integral_lattice_index':int(abs(G.det())),'integral_MHS_extension_split':False,'automatic_promotions':0}
open('campaign-code/theory360/period-hodge/integral-weight-deck-comparison.json','w').write(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k not in('full_deck_matrices','native_cohomology_functionals','rational_weight_steps')},indent=2));print('weightsteps',[(s['cohomological_weight'],s['rank'])for s in steps])
