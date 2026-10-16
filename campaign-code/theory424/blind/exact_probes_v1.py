"""New exact hostile sentinels; elementary receiver models, no benchmark discharge."""
from fractions import Fraction as F
from itertools import combinations,product
from functools import reduce
from math import gcd
import json,pathlib
OUT=pathlib.Path(__file__).resolve().parent

def rank(matrix):
 a=[[F(v) for v in row] for row in matrix]; r=0
 for c in range(len(a[0])):
  piv=next((j for j in range(r,len(a)) if a[j][c]),None)
  if piv is None:continue
  a[r],a[piv]=a[piv],a[r]; v=a[r][c];a[r]=[x/v for x in a[r]]
  for j in range(len(a)):
   if j!=r:
    v=a[j][c];a[j]=[x-v*y for x,y in zip(a[j],a[r])]
  r+=1
 return r

# Formal six-generator lattice with the published3x3 pairing block.
B=[[-2]*3 for _ in range(3)]
J=[[0]*3+B[i] for i in range(3)]+[[2]*3+[0]*3 for i in range(3)]
minors=[J[a][c]*J[b][d]-J[a][d]*J[b][c] for a,b in combinations(range(6),2) for c,d in combinations(range(6),2)]
g1=reduce(gcd,(abs(x) for row in J for x in row));g2=reduce(gcd,map(abs,minors))
assert rank(J)==2 and (g1,g2)==(2,4)
h=dict(cross_pairing_matrix=B,cross_rank=rank(B),cross_nonzero_smith_factors=[2],conditional_alternating_model=J,conditional_rank=2,conditional_radical_rank_in_free_presentation=4,conditional_determinantal_divisors=[g1,g2],conditional_nonzero_smith_factors=[g1,g2//g1],cross_pairing_ideal_generator=g1,conclusion='Every pairing between an integral combination of the first triple and an integral combination of the second triple is even. These cross combinations cannot produce pairing1.',guard='The full six-generator alternating model additionally assumes within-triple pairings vanish; that assumption is not extracted from the published3x3 cross block. No independence, full H1 marking, or index in ambient H1 is inferred. Additional cycles or saturation may repair this.')

# Same Q^2 carrier, same diagonal and5-jet, distinct positive response.
k=5;t=F(1,2);off=t**(k+1);det=1-off*off
assert off==F(1,64) and det==F(4095,4096)
c=dict(carrier='Q^2 with real parameter |t|<=1/2',response0='I2',response1='[[1,t^6],[t^6,1]]',matched_jet_order=k,matched_diagonal=True,witness_parameter=str(t),off_diagonal_witness=str(off),determinant_at_witness=str(det),uniform_determinant_lower_bound=str(det),positive_definite=True,conclusion='Diagonal equality and a5-jet do not determine the full off-diagonal response even on the same carrier.',guard='This is an elementary response model, not a categorical Kahler morphism or the published cellular L-infinity receiver.')

# Compact integral shears vs a noncompact diagonal overQ2 on residue lines.
pts=[v for v in product(range(2),repeat=3) if any(v)]
def mv(m,v):return tuple(sum(a*b for a,b in zip(row,v))%2 for row in m)
shears=[]
for i,j in [(0,1),(1,0),(1,2),(2,1)]:
 m=[[int(a==b) for b in range(3)] for a in range(3)];m[i][j]=1
 images=[mv(m,v) for v in pts];assert set(images)==set(pts)
 shears.append(dict(indices=[i,j],distinct_images=len(set(images))))
diag=[[2,0,0],[0,1,0],[0,0,1]];fibers={}
for v in pts:fibers.setdefault(str(mv(diag,v)),[]).append(v)
assert len(fibers)==4 and len(fibers[str((0,0,0))])==1
l=dict(receiver='P^2(F2) residue lines of the standard Q2 lattice',compact_shears=shears,noncompact_diagonal=diag,fibers=fibers,undefined_residue_lines=1,nonzero_image_lines=3,conclusion='The noncompact diagonal is not a total permutation of this fixed residue receiver: it kills one representative line and identifies three pairs.',guard='This does not rule out a building-level map with changed lattice or a nonlocal correspondence. No identification with a published423 finite boundary model is asserted.')

# New growing-window witness for ordinary localization vs inverse limit.
rows=[]
for N in range(1,13):
 rational=[F(1,2**n) for n in range(N+1)]
 integral=[2**(N-n) for n in range(N+1)]
 assert all(rational[n]==2*rational[n+1] for n in range(N))
 assert all(integral[n]==2*integral[n+1] for n in range(N))
 assert rational[-1].denominator==2**N
 rows.append(dict(depth=N,min_common_denominator=2**N,integral_lift_first=integral[0]))
p=dict(tower='M_n=Z; transition M_(n+1)->M_n is multiplication by2',coefficient_change='ordinary tensor withQ',windows=rows,integral_limit='0',rationalized_limit='Q via q -> (q/2^n)',exchange='Q tensor_Z lim M_n =0 -> lim(Q tensor_Z M_n)=Q is not surjective',proof='An integral compatible sequence has x0 divisible by every2^n, so x0=0 and hence all xn=0. OverQ, x_n=q/2^n is the unique compatible sequence with x0=q. Each transition is injective overZ and an isomorphism after ordinary tensor withQ.',guard='No claim about completed or solid tensor under its actual hypotheses. The finite twelve-window computation alone does not prove the infinite statement; the elementary argument does.')
result=dict(schema='Theory424BlindExactProbes-v1',automatic_promotions=0,authority='Computationally checked finite witnesses plus explicit elementary derivations, advisory pending root adjudication',classical_hodge=h,categorical_kahler=c,discrete_lie=l,condensed_perfectoid=p,hard_gates_discharged=0)
(OUT/'exact-probes-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({k: v.get('conclusion',v.get('exchange')) for k,v in result.items() if isinstance(v,dict)},indent=2))
