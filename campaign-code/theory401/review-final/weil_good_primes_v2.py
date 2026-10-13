"""Actual CM15 good-prime arithmetic and nonsplit compact character probe."""
from sage.all import *
from pathlib import Path
import json, gzip, hashlib
OUT=Path(__file__).resolve().parent; ROOT=OUT.parents[2]
def read(p):
 b=(ROOT/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
old=read('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json')
sw=read('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz')
C=matrix(QQ,old['reference_chart']['matrix']); mats=[C,C.inverse()]
for v in sw['switches']:
 S=matrix(QQ,v['transport_matrix']);mats += [S,S.inverse()]
denoms=[ZZ(lcm(x.denominator()for x in M.list()))for M in mats]
bad=set(ZZ(2).prime_divisors())
for d in denoms: bad.update(d.prime_divisors())
E=CyclotomicField(15); z=E.gen();t=z+1/z;H=diagonal_matrix(E,[2,2,3-2*t])
bad.update(ZZ(E.discriminant()).prime_divisors());bad.update(ZZ(H.det().norm()).prime_divisors())
assert bad=={2,3,5,31}
classes=[]
for r in [1,2,4,7,8,11,13,14]:
 orbit=[];a=r
 while a not in orbit:orbit.append(a);a=(a*r)%15
 classes.append(dict(residue=r,subgroup=sorted(orbit),nonsplit_over_real_subfield=14 in orbit))
assert [v['residue']for v in classes if v['nonsplit_over_real_subfield']]==[14]

p=29; F=GF(p**2,'u');u=F.gen(); fp=GF(p)
zz=F.multiplicative_generator()**((p*p-1)//15)
assert zz.multiplicative_order()==15 and zz**p==1/zz
om=F.multiplicative_generator()**(p-1);assert om.multiplicative_order()==p+1
tau=u-u**p;assert tau and tau**p==-tau
I=identity_matrix(F,3)
bar=lambda M:M.apply_map(lambda a:a**p)
T1=diagonal_matrix(F,[om,1/om,1]);T2=diagonal_matrix(F,[1,om,1/om])
P=matrix(F,[[0,1,0],[0,0,1],[1,0,0]])
base=[]
for j in [0,1]:
 M=zero_matrix(F,3);M[j,j]=tau;M[2,2]=-tau;base.append(M)
for j in range(3):
 for k in range(j+1,3):
  A=zero_matrix(F,3);A[j,k]=1;A[k,j]=-1;base.append(A)
  B=zero_matrix(F,3);B[j,k]=tau;B[k,j]=tau;base.append(B)
assert len(base)==8
def vec(M):
 return vector(fp,[fp(c)for a in M.list()for c in a.polynomial().list()+[0]*(2-len(a.polynomial().list()))])
rows=[]
for a in [1,2,4,7]:
 tt=zz**a+zz**(-a); HH=diagonal_matrix(F,[2,2,3-2*tt]);assert bar(HH)==HH and HH.det()
 ds=[next(v for v in F if v and v**(p+1)==1/h)for h in HH.diagonal()]
 S=diagonal_matrix(F,ds);assert bar(S).T*HH*S==I
 bs=[S*B*S.inverse()for B in base]
 gs=[S*T*S.inverse()for T in [T1,T2,P]]
 assert all(bar(B).T*HH+HH*B==0 and B.trace()==0 for B in bs)
 assert all(bar(g).T*HH*g==HH and g.det()==1 for g in gs)
 differences=[vec(g*B*g.inverse()-B)for g in gs for B in bs]
 rank=matrix(fp,differences).rank();assert rank==8
 gram=matrix(fp,8,8,lambda j,k:fp((bs[j]*bs[k]).trace()))
 assert gram.rank()==8
 rows.append(dict(embedding_power=a,H_diagonal=list(map(str,HH.diagonal())),normalizing_diagonal=list(map(str,ds)),Lie_dimension=8,adjoint_difference_rank=rank,trace_Gram_rank=gram.rank()))

# Independently derive and check the unipotent commutator surjectivity.
J=matrix(F,[[0,0,1],[0,1,0],[1,0,0]])
def U(a,b):return matrix(F,[[1,a,b],[0,1,-a**p],[0,0,1]])
d=diagonal_matrix(F,[2,1,F(1)/2]);assert bar(d).T*J*d==J
tested=0
for aa in list(F)[:17]:
 for c in [F(0),tau,2*tau]:
  bb=-aa*aa**p/2+c
  # Desired (aa,bb), solve [d,U(a,b)]=U(aa,bb) with t=2.
  a=aa;b=(bb-a*a**p)/3
  assert b+b**p==-a*a**p
  v=U(a,b);assert bar(v).T*J*v==J and v.det()==1
  assert d*v*d.inverse()*v.inverse()==U(aa,bb)
  tested+=1
out=dict(schema='Theory401CM15UnramifiedCompactProbe-v1',question_freeze=pin('campaign-code/theory401/review-final/weil-good-prime-question-freeze-v1.json'),
 chart_denominators=list(map(int,denoms)),exact_bad_rational_primes=sorted(map(int,bad)),field_discriminant=str(E.discriminant()),norm_H_determinant=str(H.det().norm()),
 residue_class_table=classes,nonsplit_prime_description='p = 14 mod15; each real-subfield residue field is F_p and p>=29',actual_nonsplit_probe=rows,
 unitary_root_commutator=dict(form='antidiagonal Hermitian J',torus_parameter=2,formula='[diag(t,1,t^-1),U(a,b)] = U((t-1)a,(t^2-1)b+(t-1)a*bar(a))',surjectivity='For t=2 and odd p!=3, a=alpha, b=(beta-alpha*bar(alpha))/3; b+bar(b)=-a*bar(a).',changed_exact_samples=tested),
 conclusion='Exact arithmetic/probes support the separately written all-good-prime smooth-character proof; finite p29 samples alone do not prove every prime.',
 source_imports=['Steinberg Lemma64 generation by opposite unitary root groups','Existing actual circle-splitting and odd-prime standard Schwartz-line normalization'],
 inputs=[pin('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json'),pin('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz'),pin('campaign-code/theory376/geometry/cm15-commutator-proof-v1.md')],
 automatic_promotions=0,new_native_ports=0,actual_same_surface_H1_maps=False)
target=OUT/'weil-good-primes-output-v2.json';assert not target.exists();target.write_text(json.dumps(out,indent=2,default=lambda x:int(x))+'\n')
print('PASS: actual chart primes; sole nonsplit class14; four actual H/F29 embeddings with coinvariant rank8;51 root commutators.')
