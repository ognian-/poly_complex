"""New good-prime SU3 calculations; earlier bad-prime proof is a necessary input."""
from sage.all import *
import json,pathlib,hashlib
P=pathlib.Path(__file__).resolve().parent
E=CyclotomicField(15);z=E.gen();t=z+1/z;H=diagonal_matrix(E,[2,2,3-2*t])
old=json.load(open('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json'))
C=matrix(QQ,old['reference_chart']['matrix'])
assert C.denominator()==2 and C.inverse().denominator()==9300
bad=sorted(set(ZZ(E.discriminant()).prime_divisors()+ZZ(abs(H.det().norm())).prime_divisors()+[2,3,5,31]))
assert bad==[2,3,5,31]
checks=[]
for q in [7,11,13]:
 k=GF(q*q,'u');bar=lambda a:a**q
 J=matrix(k,[[0,0,1],[0,1,0],[1,0,0]])
 dagger=lambda M:M.apply_map(bar).transpose()
 U=lambda a,b:matrix(k,[[1,-bar(a),b],[0,1,a],[0,0,1]])
 c=k(2);T=diagonal_matrix(k,[c,1,1/c]);assert dagger(T)*J*T==J and T.det()==1
 pairs=[(a,b)for a in k for b in k if b+bar(b)+bar(a)*a==0]
 assert len(pairs)==q**3
 images=[]
 for a,b in pairs:
  M=U(a,b);assert dagger(M)*J*M==J and M.det()==1
  A=(c-1)*a;B=(c*c-1)*b+(c-1)*bar(a)*a
  assert T*M*T.inverse()*M.inverse()==U(A,B)
  images.append((A,B))
 assert len(set(images))==len(pairs)
 # Centralizer equations: a small generating witness suffices to force scalars.
 constraint=[]
 for a,b in pairs[:]:
  M=U(a,b)
  for G in [M,J*M*J]:
   cols=[]
   for i in range(9):
    V=matrix(k,3,3);V[i//3,i%3]=1;cols.append((V*G-G*V).list())
   constraint+=list(matrix(k,cols).transpose().rows())
  if matrix(k,constraint).rank()==8:break
 assert matrix(k,constraint).right_kernel().dimension()==1
 checks.append(dict(q=q,U_order=q**3,commutator_map_bijective=True,centralizer_dimension=1))
N=2**23*3**10*5**15*31**10
out=dict(schema='Theory377CM15GoodPrimePerfectness-v1',field_discriminant=str(E.discriminant()),norm_det_H=str(H.det().norm()),bad_primes=list(map(int,bad)),reference_denominators=[2,9300],finite_exact_pilots=checks,universal_argument='cm15-global-proof-v1.md',global_sufficient_level=str(N),factorization='2^23 3^10 5^15 31^10',hostile_controls=dict(q3_torus_c_minus_plus1=False,full_U3_has_determinant_character=True,finite_pilots_are_not_universal_proof=True),automatic_promotions=0,native_ports=0)
(P/'CM15-global-good-prime-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
