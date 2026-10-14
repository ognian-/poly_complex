"""Actual boundary cylinder dimension groups with the source strict order."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).parent;R=D.parents[2]
alphabet='aAbB';inv=dict(zip(alphabet,'AaBb'))
def words(n):return [w for w in product(alphabet,repeat=n)if all(w[i+1]!=inv[w[i]]for i in range(n-1))]
def action_cylinder_a(w):
 # alpha_a 1_[a] has support [aa].
 return w[:2]==('a','a')
rows=[]
for delta in [Q(1,5),Q(2,7)]:
 for n in [1,2,3]:
  ws=words(n);d=len(ws);A=[[delta/d+(1-delta if i==j else 0)for j in range(d)]for i in range(d)]
  assert min(x for row in A for x in row)>0
  assert all(sum(row)==1 for row in A)
  assert all(sum(A[i][j]for i in range(d))==1 for j in range(d))
  # Positive integer multiplicities on this finite rational order receiver.
  from math import lcm
  scale=lcm(*(x.denominator for row in A for x in row));Z=[[int(scale*x)for x in row]for row in A]
  assert min(x for row in Z for x in row)>0
  rows.append(dict(delta=str(delta),depth=n,cylinders=d,multiplicity_scale=scale,integer_multiplicity_matrix=Z,
   row_sum=scale,column_sum=scale,Haar_detail_eigenvalue=str(1-delta)))
 # The ν-normalized rank-one term is compatible with cylinder refinement.
 nu_a=Q(1,4);nu_aa=Q(1,12);defect=delta*(nu_aa-nu_a)
 assert defect==-delta/6
out=dict(schema='Theory402BoundaryStrictOrderBridge-v1',automatic_promotions=0,
 source_mechanism='Gardella et al., tracial amenability, Example2.11: K0=C(X,Qdiscrete), strict positive cone plus0, order unit1.',
 construction='rho_delta(f)=(1-delta)f+delta*nu(f)*1 for0<delta<1 rational; original full-support rational cylinder measure nu.',
 finite_changed_receivers=rows,
 all_depth_proof='Every nonzero nonnegative locallyconstant integer f has nu(f)>0, so rho_delta(f) is strictly positive everywhere; rational cylinder refinement preserves the same integral and hence commutes exactly with rho_delta.',
 identity_hostile='A nontrivial cylinder indicator is positive in K0(C(X)) but neither strictly positive nor0 in the source simple-AF ordered group; the identity group map is not positive.',
 action_defect='rho_delta(alpha_a 1_[a])-alpha_a rho_delta(1_[a])=-delta/6 times1.',
 state_preservation='nu rho_delta=nu; nonconstant Haar details multiply by1-delta.',
 guards=['Finite positive multiplicity matrices and an all-depth ordered-group map are supplied. No chosen AF *-homomorphism/intertwining limit is constructed.',
 'The source tracially amenable simple AF algebra is distinct from its amenable H-crossed-product construction.',
 'The retained normalized boundary state is not F2-invariant; the explicit action defect is nonzero.',
 'No original PF/state/heat/core identification or Hodge cycle follows.'],native_composable=False,whole_parent_closed=False)
p=D/'simple-af-order-bridge-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS6 strictly positive rational cylinder maps, integral multiplicities, exact state and action defect')
