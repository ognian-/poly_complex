"""Independent exact coefficients and actual finite crossed-address shadows."""
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path
from sage.all import CyclotomicField, matrix, diagonal_matrix, block_matrix, identity_matrix, zero_matrix
from itertools import product

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent/'exact-v1.json'
assert not OUT.exists()
K=CyclotomicField(3); omega=K.gen(); G=list(product(range(3),repeat=4)); index={g:i for i,g in enumerate(G)}
def add(g,h): return tuple((a+b)%3 for a,b in zip(g,h))
def perm(h):
    return matrix(K,81,81,{(index[add(g,h)],index[g]):1 for g in G},sparse=True)
char_checks=0
for g in G:
    for h in G:
        assert omega**(add(g,h)[0])==omega**g[0]*omega**h[0]
        char_checks+=1
D=diagonal_matrix(K,[omega**g[0] for g in G],sparse=True)
s=(1,0,0,0); h=(1,0,0,0); P=perm(s); U=perm(h); W=D*P
I=identity_matrix(K,81,sparse=True); Z=zero_matrix(K,81,81,sparse=True)
assert W*W.conjugate_transpose()==I and W.conjugate_transpose()*W==I
assert U*W*U.conjugate_transpose()==omega**(-1)*W
assert W.trace()==0
V=block_matrix([[Z,W],[W.conjugate_transpose(),Z]],sparse=True)
assert V==V.conjugate_transpose() and V*V==identity_matrix(K,162,sparse=True)
J=block_matrix([[I,Z],[Z,-I]],sparse=True); assert J*V*J==-V and V.trace()==0
Uh=block_matrix([[U,Z],[Z,U]],sparse=True); C=Uh*V-V*Uh
assert (C.conjugate_transpose()*C).trace()/162==3
coefficients=[]
for n in range(1,65):
    entropy=Q(1,2*n*(2*n-1)); production=Q(1,2*n-1); gap=production-2*entropy
    assert gap>=0 and (gap==0)==(n==1)
    coefficients.append({'n':n,'entropy':str(entropy),'production_over_rate':str(production),'gap':str(gap)})
a=Q(1,2); N=32
entropy=sum(Q(1,2*n*(2*n-1))*a**(2*n) for n in range(1,N+1))
production=sum(Q(1,2*n-1)*a**(2*n) for n in range(1,N+1))
entropy_tail=a**(2*N+2)/((2*N+2)*(2*N+1)*(1-a*a))
production_tail=a**(2*N+2)/((2*N+1)*(1-a*a))
assert production>=2*entropy and entropy_tail>0 and production_tail>0
assert Q(9,8)**6>2
proof=ROOT/'campaign-code/theory362/rdic-smooth/root-chiral-proof.md'
result={'schema':'Theory362ChiralExactShadow-v1','status':'PASS','character_checks':char_checks,'group_order':81,'chiral_matrix_size':162,'commutator_normalized_square':3,'series_coefficients':coefficients,'bounded_half_amplitude_entropy':[str(entropy),str(entropy+entropy_tail)],'bounded_half_amplitude_production_over_rate':[str(production),str(production+production_tail)],'asymmetric_hostile':{'density':['3/2','3/4','3/4'],'integer_separator':'9^6 > 2*8^6','lhs':9**6,'rhs':2*8**6,'global_rate2_inferred':False},'proof':{'path':str(proof.relative_to(ROOT)),'sha256':sha256(proof.read_bytes()).hexdigest()},'authority':'Exact finite address and coefficient shadow; actual smooth spectral/geometric/analytic proof is separate.','actual_geometric_eigenfunction_numerically_constructed':False,'native_benchmark_output':False,'automatic_promotions':0}
OUT.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print('PASS 6561 characters, actual81-address chiral algebra,64 exact coefficients and asymmetric entropy hostile')
