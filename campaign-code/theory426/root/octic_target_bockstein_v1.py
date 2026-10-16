"""Exact first 2-primary lifting defect on the literal Fermat target minus lattice."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent
p=D.parents[1]/'theory425/root/octic-target-integral-output-v1.json'
x=json.loads(p.read_text())
C=matrix(ZZ,256,512,{(i,j):v for i,j,v in x['constraints']['sparse']})
K=matrix(ZZ,300,512,{(i,j):v for i,j,v in x['kernel']['basis_sparse']})
F=GF(2);C2=C.change_ring(F);K2=K.change_ring(F)
assert K2.rank()==300 and C2.rank()==211
N=C2.right_kernel()
def bits(v):return sum(int(a)<<i for i,a in enumerate(v))
piv={}
def reduce_bits(x):
 while x:
  i=x.bit_length()-1
  if i not in piv:return x
  x^=piv[i]
 return 0
for v in K2.rows():
 r=reduce_bits(bits(v))
 if r:piv[r.bit_length()-1]=r
assert len(piv)==300
w2=next(v for v in N.basis() if reduce_bits(bits(v)));w=vector(ZZ,list(w2))
assert all(a%2==0 for a in C*w)
b=vector(ZZ,[a//2 for a in C*w]);b2=b.change_ring(F)
# Lifting w mod2 to a kernel element modulo4 requires C2*u=b2.
y=next(v for v in C2.left_kernel().basis() if v*b2)
assert y*C2==0 and y*b2==1
# Different representatives w+2u preserve the obstruction for arbitrary u.
for shift in [vector(ZZ,[(i%7)-3 for i in range(512)]),K.row(0),w]:
 bb=(C*(w+2*shift))/2
 assert y*vector(F,bb)==1
S=C.smith_form(transformation=False);nonzero=[abs(int(a))for a in S.diagonal()if a]
assert nonzero.count(2)==1 and nonzero.count(1)==211
out=dict(schema='Theory426OcticTargetBockstein-v1',status='PASS',receiver='Integral minus-character target in A7 tensor fourth power, not fourfold integral monodromy',
 constraint_rank=212,integral_kernel_rank=300,mod2_kernel_rank=301,
 smith_counts={'1':211,'2':1},
 nonliftable_mod2_vector=list(map(int,w)),half_boundary=list(map(int,b)),mod2_obstruction_functional=list(map(int,y)),
 proof='C*w is even; y*C=0 mod2 and y*(C*w/2)=1 mod2. Therefore no w+2u lies in ker(C mod4). Integral kernel reduction has codimension1 in ker(C mod2).',
 exact_sequence='0 -> ker(C)/2 -> ker(C mod2) -> coker(C)[2] -> 0; final term Z/2',
 changed_representative_controls=3,source=dict(path=str(p.relative_to(D.parents[2])),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()),
 remaining='Full fourfold integral transfer/invariant lattice, native T, original24/Pham marking, and Smith factors remain uncomputed.',automatic_promotions=0)
(D/'octic-target-bockstein-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',new_defect='one nonliftable mod2 target direction',mod4_hostile='PASS')))
