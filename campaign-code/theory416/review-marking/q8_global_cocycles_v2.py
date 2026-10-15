"""Independent all64 group-cocycle equations, avoiding presentation/Fox formulas."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
from collections import deque
import json,gzip
D=Path(__file__).parent;R=D.parent/'root'/'marking'
mp=R/'monodromy-group-probe-v1.json';cp=R/'work2-q8-NS-module-v1.json'
qp=Path('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz')
gp=Path('campaign-code/theory415/root/marking/ns-gluing-probe-v1.json')
mon=json.loads(mp.read_text());claim=json.loads(cp.read_text());original=json.load(gzip.open(qp,'rt'));glue=json.loads(gp.read_text())
for obj in [mon,claim]:
    for pin in obj['pins']:assert sha256(Path(pin['path']).read_bytes()).hexdigest()==pin['sha256']
rep={int(i):matrix(ZZ,A) for i,A in claim['right_representation'].items()};labels=sorted(rep)
left={g:matrix(ZZ,rep[g].inverse().transpose()) for g in labels};I=identity_matrix(ZZ,8)
T=matrix(ZZ,glue['orthogonal_complement_Gram'])/(-2)
assert all(x in ZZ for x in T.list()) and abs(T.det())==1
for a in labels:
    assert rep[a]*T==T*left[a]
    for b in labels:
        c=original['quotient_multiplication'][a][b]
        assert c in labels and rep[a]*rep[b]==rep[c] and left[a]*left[b]==left[c]
assert left[95]==-I
words={20:[],0:[0],5:[5],95:[0,0],15:[0,0,0],10:[5,5,5],45:[0,5],70:[0,0,0,5]}
F={}
for g,word in words.items():
    coefficient=zero_matrix(ZZ,8,16);prefix=I
    for letter in word:
        if letter==0:coefficient[:,:8]+=prefix
        else:coefficient[:,8:]+=prefix
        prefix=prefix*left[letter]
    assert prefix==left[g]
    F[g]=coefficient
constraints=matrix(ZZ,0,16)
for a in labels:
    for b in labels:
        c=original['quotient_multiplication'][a][b]
        constraints=constraints.stack(F[c]-F[a]-left[a]*F[b])
kernel=constraints.right_kernel()
Z=matrix(ZZ,claim['H1_cocycle_basis']);assert Z.row_module()==kernel
d0=(left[0]-I).stack(left[5]-I)
assert constraints*d0==0 and d0.rank()==8 and kernel.rank()==8
C=matrix(ZZ,Z.T.solve_right(d0));assert Z.T*C==d0
assert C==matrix(ZZ,claim['H1_coboundary_coordinate_matrix'])
smith=[int(abs(v)) for v in C.elementary_divisors()]
assert smith==[1,1,1,1,2,2,2,2]
fixed=(matrix(GF(2),left[0]-I).stack(matrix(GF(2),left[5]-I))).right_kernel()
assert fixed.dimension()==4
central_values=matrix(GF(2),F[95]*Z.T)
assert central_values.rank()==4
assert matrix(GF(2),d0)*central_values==0
# Integral identity expressing the independent central-element proof on every
# cocycle basis vector: 2 f(g)=(1-L(g)) f(z).
for g in labels:assert 2*F[g]*Z.T==(I-left[g])*F[95]*Z.T

# Reconstruct the full candidate matrix group and its rank10 kernel.
Ms={row['center']:matrix(ZZ,row['NS18']) for row in mon['generators']}
H=matrix(ZZ,glue['saturation_basis']);E=matrix(ZZ,glue['orthogonal_complement_basis'])
eye=identity_matrix(ZZ,18);queue=deque([eye]);elements={tuple(eye.list()):eye}
while queue:
    current=queue.popleft()
    for gen in Ms.values():
        product=current*gen;key=tuple(product.list())
        if key not in elements:elements[key]=product;queue.append(product)
assert len(elements)==144
ker=[M for M in elements.values() if H*M==H];assert len(ker)==16
for word,expected,small in zip(mon['Q8']['generator_words'],mon['Q8']['NS_generators'],mon['Q8']['E8_generators']):
    M=eye
    for letter in word:M*=Ms[letter]
    assert M==matrix(ZZ,expected) and H*M==H and E*M==matrix(ZZ,small)*E
z=matrix(ZZ,mon['Q8']['NS_generators'][0])**2
assert E*z==-E and H*z==H
orders=[3,2,3,6];degree=144
rh=degree*(-2+sum(QQ(1)-QQ(1)/e for e in orders));assert rh==96
relative=16*(9+3)*(QQ(1)-QQ(1)/2);assert relative==rh

def pin(p):return dict(path=str(p),sha256=sha256(p.read_bytes()).hexdigest())
out=dict(schema='Theory416Q8IndependentGlobalCocycleReview-v2',automatic_promotions=0,status='PASS_BOUNDED_EXACT_RECONSTRUCTION',
  pins=[pin(p) for p in [mp,cp,qp,gp,Path(__file__)]],all64_original_right_and_left_products=True,
  full64_group_cocycle_equations=512,presentation_fox_kernel_equals_global_cocycle_kernel=True,
  H0_rank=0,H1_smith_invariants=smith,H1_torsion=[2,2,2,2],H1_free_rank=0,
  mod2_fixed_dimension=4,central_evaluation_mod2_rank=4,central_cocycle_identity_checked_all8_elements=True,
  variance=dict(displayed='Associated left module of original right lattice: L(g)=R(g)^(-T).',
    literal_left_dual='Hom_Z(M,Z) has matrix R(g); the two are integrally conjugate by T=G/(-2).',
    unimodular_intertwiner=[[int(x) for x in row] for row in T]),
  candidate_group_order=144,rank10_kernel_order=16,Q8_word_embedding_checked=True,
  conditional_cover=dict(degree=144,inertia_orders=orders,genus=49,two_g_minus_two=96,
    relative_to_tau='Degree16 over genus1; relative inertia2 at9 points over0 and3 over infinity.'),
  limits=['Q8 module inflates to the preimage of Q8 in the original extension. Extension to the entire120 quotient is not provided.',
    'This computes group H1 only; no degree2/face, total H6, cup-product or geometric cochain comparison follows.',
    'Geometric group and cover interpretation remains conditional on all finite loop certificates and their topology.'])
(D/'q8-global-cocycles-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS all64 products and full cocycle equations, H1=(C2)^4, variance intertwiner, conditional genus49')
