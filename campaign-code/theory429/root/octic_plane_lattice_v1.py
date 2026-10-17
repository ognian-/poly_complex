"""Intersection and integral relation tests on the actual moving plane family."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
p=ROOT/'campaign-code/theory429/geometry/octic-moving-planes-output-v1.json';j=json.loads(p.read_bytes())
labels=list(product(range(8),repeat=3));n=len(labels)
G=matrix(ZZ,n,n,lambda i,k:(1-(-7)**sum(a==b for a,b in zip(labels[i],labels[k])))//8)
J=ones_matrix(ZZ,8);A=J-8*identity_matrix(ZZ,8)
assert 8*G==ones_matrix(ZZ,512)-A.tensor_product(A).tensor_product(A)
# The formula diagonalizes on the tensor product of constant and sum-zero spaces.
assert G*G==64*G and G.trace()==64*344
W=zero_matrix(QQ,6,512)
for r,b in enumerate(j['basis']):
 for a in b['plane_weights']:
  assert labels[a['index']]==tuple(a['root_exponents'])
  W[r,a['index']]=QQ(a['coefficient'])
assert all(sum(r)==0 for r in W.rows())
Gram=W*G*W.T;assert Gram.rank()==6 and Gram.is_positive_definite()
# Explicit geometric pencil relations: fixing two roots and summing the eight remaining planes gives h².
relations=[]
for axis in range(3):
 for b,c in [(0,0),(1,3),(7,7)]:
  row=vector(ZZ,512)
  for a in range(8):
   lab=[b,c];lab.insert(axis,a);row[labels.index(tuple(lab))]=1
  assert row*G==vector(ZZ,[1]*512)
  relations.append(row)
assert all((r-relations[0])*G==0 for r in relations)
# A 343-element rectangular difference basis and its pairing (the full discriminant is a separate question).
diff=matrix(ZZ,7,8,lambda i,k:1 if i==k else -1 if k==7 else 0)
T=diff.tensor_product(diff).tensor_product(diff)
assert T*G==64*T and T.rank()==343
pairden=lcm(x.denominator()for x in (W*G).list())
inputden=[int(lcm(QQ(x).denominator()for x in b['original64_weights']))for b in j['basis']]
out=dict(schema='Theory429MovingOcticPlaneCupLattice-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',
 input=dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()),
 source='Villaflor1812.03964v5 Corollary8.3, intersection formula for linear cycles in a smooth even-dimensional hypersurface.',
 intersection_by_shared_root_count=[0,1,-6,43],plane_Gram_rank=344,primitive_plane_span_rank=343,
 exact_operator_identity='G²=64G',six_marked_class_Gram=[[str(x)for x in r]for r in Gram.rows()],
 six_Gram_determinant=str(Gram.det()),pairing_with_each_integral_plane_denominator=int(pairden),
 original64_coefficient_denominators=inputden,explicit_rational_plane_coefficient_denominators=[int(lcm(x.denominator()for x in r))for r in W.rows()],
 pencil_relation='Fixing two roots and summing the eight choices of the third gives h² as an actual complete linear section cycle.',
 primitive_projection='[P]−h²/8; 8[P]−h² is integral primitive.',
 primitive_lattice_discriminant_group='Z/8 for the full integral primitive H4 lattice, from unimodular middle cohomology and primitive h² of square8.',
 minimal_denominator_of_single_plane_primitive_projection=8,
 guards=['The rank343 concerns only this fixed pairing of coordinates, not all octic planes or all Hodge classes.','Integral pairings with these planes alone do not prove saturation in the full H4 lattice.','Rational six-class weights are not declared integral merely because their Gram matrix is integral.','The full primitive discriminant quotient and the Milnor invariant/norm quotient both have order8; no original24/Pham identification follows from this coincidence.'],
 automatic_promotions=0,root_adjudicated=False)
(D/'octic-plane-lattice-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:out[k]for k in ['status','six_marked_class_Gram','six_Gram_determinant','pairing_with_each_integral_plane_denominator','original64_coefficient_denominators']}))
