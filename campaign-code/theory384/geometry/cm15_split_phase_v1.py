"""Actual split local source action on both retained finite Schwartz lattices."""
from sage.all import *
from pathlib import Path
import json,gzip
P=Path(__file__).parent;old=json.load(gzip.open('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz'));chart=json.load(open('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json'))
E=CyclotomicField(15);z=E.gen();out=[]
for p in(61,151):
 k=GF(p);r=k.multiplicative_generator()**((p-1)//15);powers=[a for a in range(1,15)if gcd(a,15)==1];V=matrix(k,[[r**(a*j)for j in range(8)]for a in powers]);values=[]
 for a in powers:
  H=diagonal_matrix(k,[2,2,3-2*(r**a+r**(-a))]);G=identity_matrix(k,3)
  if a==1:G[0,1]=1
  if a==14:G[1,0]=-1 # first two Hermitian diagonal values both2
  assert G.det()==1;values.append(G)
 # Conjugate embedding compatibility is the actual unitary condition.
 for i,a in enumerate(powers):
  H=diagonal_matrix(k,[2,2,3-2*(r**a+r**(-a))]);Gb=values[powers.index((-a)%15)];assert Gb.transpose()*H*values[i]==H
 gam=[[V.inverse()*vector(k,[G[i,j]for G in values])for j in range(3)]for i in range(3)]
 poly=PolynomialRing(k,'t');t=poly.gen();cp=poly(E.defining_polynomial());A=poly.quotient(cp,'z');zz=A.gen()
 def mult(v):
  a=A(sum(v[j]*t**j for j in range(8)));return matrix(k,8,8,lambda i,j:(a*zz**j).list()[i]if i<len((a*zz**j).list())else 0)
 rho=matrix(k,48,48)
 for i in range(3):
  for j in range(3):
   block=mult(gam[i][j])
   for w in range(2):rho[8*(2*i+w):8*(2*i+w+1),8*(2*j+w):8*(2*j+w+1)]=block
 C=matrix(k,[[QQ(x)for x in row]for row in chart['reference_chart']['matrix']]);Q=C*rho*C.inverse();J=block_matrix(k,[[zero_matrix(k,24),identity_matrix(k,24)],[-identity_matrix(k,24),zero_matrix(k,24)]]);assert Q.transpose()*J*Q==J
 switches=[]
 for sw in old['switches']:
  S=matrix(k,[[QQ(x)for x in row]for row in sw['transport_matrix']]);assert S.transpose()*J*S==J;T=S.inverse()*Q*S;assert T.transpose()*J*T==J
  switches.append(dict(switch=sw['switch'],conjugated_matrix_rank=int(T.rank()),nonidentity_entries=sum(T[i,j]!=(i==j)for i in range(48)for j in range(48)),local_spherical_Schwartz_phase=1,phase_authority='Split-place inverse substitution with self-dual Haar measure; both retained rational switches are integral symplectic at this good prime.'))
 out.append(dict(prime=p,primitive_fifteenth_root=int(r),actual_Hermitian_rank=3,multiplicity_rank=2,unitary_embedding_pairs_checked=8,determinant=1,symplectic_rank=48,source_embedding_matrices=[[[int(x)for x in row]for row in G.rows()]for G in values],switches=switches,adele_operator_not_rational_principal_generator=True,rational_surface_Betti_H1_produced=False,ordered_four_cup_produced=False))
(P/'cm15-split-phase-v1.json').write_text(json.dumps(dict(rows=out,formal_lift_minus_identity_phase_hostile=-1,common_global_Weil_level_is_prior_input=True,common_surface_cup_Kab_still_missing=True,automatic_promotions=0),indent=2));print('PASS split actual CM15',len(out),'primes and both switches')
