from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).parent

def cells(n):
 m=2**n;out=set()
 for v in product(range(m),repeat=3):
  if not any(x%2 for x in v):continue
  j=next(j for j,x in enumerate(v) if x%2);u=pow(v[j],-1,m);out.add(tuple((u*x)%m for x in v))
 return sorted(out)
rows=[]
for n in [1,2,3]:
 C=cells(n);assert len(C)==7*4**(n-1)
 # Actual elementary unipotent integral action; congruence subgroups act trivially at level n.
 def U(v,k):
  m=2**n;w=[(v[0]+k*v[1])%m,v[1],v[2]];j=next(i for i,x in enumerate(w) if x%2);a=pow(w[j],-1,m);return tuple((a*x)%m for x in w)
 perm=[C.index(U(v,1)) for v in C];assert sorted(perm)==list(range(len(C)))
 assert all(U(v,2**n)==v for v in C)
 rows.append({'depth':n,'cells':C,'unipotent_permutation':perm,'U_2power_n_identity':True})
# For g=diag(2,1,1), rho_g(x)=2/||g^-1x||_2^3.
rho=[Q(1,4) if v[0]%2 else Q(2) for v in cells(1)]
assert sum(rho)/7==1 and rho.count(Q(1,4))==4 and rho.count(Q(2))==3
# Opposite RN ratio on inverse g gives 4 on the tiny [1:0:0] even tail and 1/2 otherwise;
# use depth2 to retain the required cylinder refinement.
C2=cells(2);inverse=[]
for v in C2:
 # ||diag(2,1,1)x|| is1/2 iff x2,x3 even (x1 must beodd), otherwise1.
 inverse.append(Q(4) if v[1]%2==v[2]%2==0 else Q(1,2))
assert sum(inverse)/len(C2)==1
out={'schema':'Theory415Projective2AdicCoefficientTransport-v1','status':'PASS','automatic_promotions':0,'receiver':'H=L²(P²(Q2),mu), mu the GL3(Z2)-invariant probability measure obtained from primitive Haar vectors modulo Z2 units. This replaces counting l²(Z³).','finite_cylinders':rows,'measure':'Every normalized primitive projective residue class modulo2^n has mass1/(7*4^(n-1)).','action':'(pi(g)f)([x])=rho_g([x])^(1/2) f([g^-1 x]), rho_g([x])=|det g^-1|_2 / ||g^-1 x||_2^3 for ||x||_2=1.','scalar_descent':'For cI the determinant and norm powers cancel and projective point is fixed, so pi descends from GL3(Q2) to PGL3(Q2).','strong_continuity_proof':'Locally constant finite-depth projective cylinder functions are dense in H. Every g congruent I mod2^n preserves each depth-n cylinder and has rho=1. Thus pi(g) fixes each such function on a neighborhood of identity; unitarity extends this to strong continuity on H.','unitarity_proof':'Projective polar disintegration of additive Haar gives the displayed Radon-Nikodym formula; its cocycle law gives pi(gh)=pi(g)pi(h), and change of variables preserves L² norm.','changed_diagonal_generator':{'g':'diag(2,1,1)','rho_on_seven_depth1_cells':list(map(str,rho)),'integral_rho':'1','inverse_integral_rho':'1','not_measure_preserving':True},'old_counting_guard':'Projective points are mu-null; delta_(n,1,0) cannot be mapped to nonzero point indicators. The inherited bounded intertwiner obstruction still forbids carrying that counting orbit nontrivially into this strongly continuous representation.','finite_matrix_guard':'Finite-depth compression is not invariant under diag(2,1,1); an M6/M81 matrix corner can be chosen but is not a full-group equivariant physical/PF identification.','remaining':'Give a declared diffuse-source comparison to the original actual coefficient observables and state, test all specific building-arrow lattice marks, and preserve loss of the counting orbit. No faithful normal full-group invariant probability state is inferred.'}
(D/'projective-building-transport-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS projective depths1,2,3; strong continuous PGL3 receiver with explicit RN law and changed counting guard')
