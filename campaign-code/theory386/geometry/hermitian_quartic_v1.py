"""Actual Hermitian quartic generators, integral pairing and discriminant form."""
from sage.all import *
from itertools import combinations,product
from pathlib import Path
import json,gzip,time
P=Path(__file__).parent;start=time.time();A=PolynomialRing(GF(3),'t');t=A.gen();F=GF(9,'a',modulus=t*t+1);els=list(F);lines=[];census=0
for piv in combinations(range(4),2):
 free=[(i,j) for i in range(2) for j in range(piv[i]+1,4) if j not in piv]
 for vals in product(els,repeat=len(free)):
  M=matrix(F,2,4)
  for i,j in enumerate(piv):M[i,j]=1
  for ij,v in zip(free,vals):M[ij]=v
  census+=1
  if M*M.apply_map(lambda x:x**3).transpose()==0:lines.append(M)
assert census==7462 and len(lines)==112
G=matrix(ZZ,112,112,lambda i,j:-2 if i==j else int(matrix(F,list(lines[i].rows())+list(lines[j].rows())).rank()==3))
S,U,V=G.smith_form();diag=[abs(int(S[i,i])) for i in range(112) if S[i,i]];rank=len(diag);assert rank==22 and diag==[1]*20+[3]*2
B=U[:rank,:]*G*U[:rank,:].transpose();assert abs(B.det())==9
assert U[rank:,:]*G==0
T,R,C=B.smith_form();Ri=R.inverse().change_ring(ZZ);Bi=B.inverse();inds=[i for i in range(rank) if abs(T[i,i])==3];qrows=[]
for a,b in product(range(3),repeat=2):
 r=Ri*vector(ZZ,[a if i==inds[0] else b if i==inds[1] else 0 for i in range(rank)]);v=Bi*r;q=v*B*v;q=q-2*(q/2).floor()
 qrows.append(dict(label=[a,b],dual_vector=list(map(str,v)),quadratic_mod_2=str(q)))
 assert (q==0)==(a==b==0)
assert all(B[i,i]%2==0 for i in range(rank))
raw=dict(field='F3[a]/(a^2+1)',lines=[[[[int(c) for c in x.polynomial().list()] for x in row] for row in M.rows()] for M in lines],gram=[list(map(int,r)) for r in G.rows()],unimodular_row_transform=[list(map(int,r)) for r in U.rows()],quotient_gram=[list(map(int,r)) for r in B.rows()],discriminant_form=qrows)
(P/'hermitian-q3-r2-certificate-v1.json.gz').write_bytes(gzip.compress(json.dumps(raw,separators=(',',':')).encode(),mtime=0))
out=dict(receiver='sum x_i^4=0 in P3 over F9, geometric algebraic closure',q=3,r=2,all_RREF_2plane_count=census,actual_line_count=112,intersection_formula='self -2, distinct 1 iff vector intersection dimension1 else0',rank=rank,smith=diag,quotient_gram_determinant=int(B.det()),discriminant_group=['Z/3','Z/3'],nonzero_isotropic_discriminant_elements=0,integral_saturation_argument='Even NS lattice has no proper overlattice of this fullrank22 line lattice because its discriminant quadratic form is anisotropic. K3 smooth quartic has b2=22; adjunction gives NS even.',NS_generated_integrally=True,changed_receiver=True,rational_coordinate_denominators_divide=3,characteristic_zero_CM_or_native_identification=False,elapsed_seconds=time.time()-start,automatic_promotions=0)
(P/'hermitian-q3-r2-result-v1.json').write_text(json.dumps(out,indent=2));print('PASS',out,flush=True)
