"""Exact group/gluing analysis of proposed geometric loop permutations."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
from collections import Counter,deque
from itertools import permutations
import json
D=Path(__file__).parent
cp=D/'anti-monodromy-candidate-v2.json';op=D/'anti-monodromy-outer-candidate-v1.json';gp='campaign-code/theory415/root/marking/ns-gluing-probe-v1.json'
cs=json.load(open(cp))['results'];outer=json.load(open(op))['results'][0];glue=json.load(open(gp))
ids=cs[0]['all_catalog_indices'];pp=[Permutation([ids.index(i)+1 for i in row['all_catalog_images']]) for row in cs]
PG=PermutationGroup(pp);GG=matrix(ZZ,glue['NS_Gram']);H=matrix(ZZ,glue['saturation_basis']);K=matrix(ZZ,glue['orthogonal_complement_basis'])
S=H.stack(K);Sinv=S.inverse();assert abs(S.det())==16
Ms=[matrix(ZZ,row['NS18_matrix']) for row in cs]
def restrict(B,M):
 R=matrix(ZZ,[B.solve_left(v) for v in B*M]);assert R*B==B*M;return R
def rows(M):return [[int(a) for a in row] for row in M]
generators=[]
for row,M in zip(cs,Ms):
 MH=restrict(H,M);MK=restrict(K,M);assert M*GG*M.T==GG
 assert Sinv*block_diagonal_matrix(MH,MK)*S==M
 generators.append(dict(center=row['center'],NS18=rows(M),rank10=rows(MH),rank8=rows(MK),NS_character=str(M.charpoly().factor()),rank10_character=str(MH.charpoly().factor()),rank8_character=str(MK.charpoly().factor()),gluing_integral=True))
# Enumerate words as well as abstract permutations; preserve actual representations.
I=identity_matrix(ZZ,18);queue=deque([(I,[])]);words={tuple(I.list()):[]};matrices={tuple(I.list()):I}
while queue:
 M,word=queue.popleft()
 for j,N in enumerate(Ms):
  P=M*N;key=tuple(P.list())
  if key not in words:words[key]=word+[cs[j]['center']];matrices[key]=P;queue.append((P,words[key]))
assert len(words)==PG.order()==144
ker=[M for M in matrices.values() if H*M==H];assert len(ker)==16
Qpair=None
for A in ker:
 if A*A==I or A**4!=I:continue
 for B in ker:
  if B*B==A*A and B.inverse()*A*B==A.inverse():
   group={tuple((A**a*B**b).list()) for a in range(4) for b in range(2)}
   if len(group)==8:Qpair=(A,B);break
 if Qpair:break
assert Qpair is not None
QA,QB=Qpair;QZ=QA*QA
assert QA**4==I and QB*QB==QZ and QB.inverse()*QA*QB==QA.inverse()
outerM=matrix(ZZ,outer['NS18_matrix']);positive_infinity=outerM.inverse()
products=[]
for order in permutations(range(3)):
 P=I
 for j in order:P=P*Ms[j]
 if P==outerM:products.append([cs[j]['center'] for j in order])
assert products
KP=PermutationGroup([g for g in PG if all(g(i)==i for i in range(97,121))])
invariants=matrix(QQ,[[0]*18])
fixed=matrix(ZZ,0,18)
for M in Ms:fixed=fixed.stack(M.T-I)
fixed_basis=fixed.right_kernel().basis_matrix()
degree=144;orders=[3,2,3,6];two_g_minus_two=degree*(-2+sum(QQ(1)-1/QQ(n) for n in orders));assert two_g_minus_two==96
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
o=dict(schema='Theory416FullNSMonodromyGroupCandidates-v1',status='EXACT_GROUP_CONDITIONAL_ON_PATH_CERTIFICATES',automatic_promotions=0,pins=[pin(cp),pin(op),pin(gp),pin(__file__)],generators=generators,group_order=144,group_id=str(PG.gap().IdGroup()),group_structure=str(PG.gap().StructureDescription()),group_center_order=int(PG.center().order()),rank10_quotient_order=9,rank10_kernel_order=16,kernel_id=str(KP.gap().IdGroup()),kernel_structure=str(KP.gap().StructureDescription()),kernel_element_orders={str(k):int(v) for k,v in Counter(g.order() for g in KP).items()},kernel_center_order=int(KP.center().order()),gluing_group='(C2)^4 of index16; distinct from the nonabelian order16 monodromy kernel',outer_positive_matrix=rows(outerM),positive_infinity_matrix=rows(positive_infinity),positive_infinity_character=str(positive_infinity.charpoly().factor()),outer_generator_orders=products,inertia_orders=orders,conditional_minimal_connected_NS_marking_cover_degree=degree,conditional_compactified_cover_genus=int(1+two_g_minus_two/2),global_fixed_NS_rank=int(fixed_basis.nrows()),global_fixed_NS_basis=rows(fixed_basis),Q8=dict(generator_words=[words[tuple(QA.list())],words[tuple(QB.list())]],NS_generators=[rows(QA),rows(QB)],E8_generators=[rows(restrict(K,QA)),rows(restrict(K,QB))],central_involution_E8=rows(restrict(K,QZ)),central_character=str(restrict(K,QZ).charpoly().factor()),relations='i^4=1, j²=i², j^-1 i j=i^-1',actual_group_order=8,guard='Exact subgroup of the proposed geometric monodromy; no original Work2 cellular/bar/cup/deRham map is supplied.'),limits=['Geometric authority and marking-cover interpretation require all actual loop certificates and their topological generator convention.','GAP group ID is supplementary; explicit matrices, words, orders and exact relations carry evidence.','Minimal NS marking cover is not a trivialization of the transcendental local system.','The nonabelian monodromy kernel must not be identified with the abelian index16 discriminant-gluing group.'])
(D/'monodromy-group-probe-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print(json.dumps({k:o[k] for k in ['status','group_order','kernel_structure','global_fixed_NS_rank','outer_generator_orders']}),flush=True)
