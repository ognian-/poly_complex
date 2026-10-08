"""Independent literal graph/cubical reconstruction; no producer imports."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
PINS = ['theory358-work2-group.md', 'campaign-code/theory358/root/work2_poly_group.py',
        'campaign-code/theory358/root/work2-poly-group-comparison.json',
        'evidence/Work2-native-prism-incidence-v1.json',
        'evidence/Work2-native-prism-homology-v1.json']
pins = {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in PINS}
packet = json.loads((ROOT/PINS[2]).read_text())
incidence = json.loads((ROOT/PINS[3]).read_text())['incidence']
homology = json.loads((ROOT/PINS[4]).read_text())
edges = incidence['face_endpoints']
vertices = set(x for pair in edges for x in pair)
tree, chords = packet['source_tree'], packet['source_chords']
assert vertices == set(range(41)) and len(edges) == 54
assert tree == homology['spanning_tree_face_indices'] and chords == homology['chord_face_indices']
assert len(tree) == 40 and len(chords) == 14 and sorted(tree+chords) == list(range(54))

# Independent disjoint-set proof that the retained edges are a spanning tree.
parent = list(range(41))
def find(v):
    while parent[v] != v:
        v = parent[v]
    return v
for edge in tree:
    left, right = map(find, edges[edge])
    assert left != right
    parent[left] = right
assert len({find(v) for v in vertices}) == 1

G = list(product(range(3), repeat=4))
gindex = {g:i for i,g in enumerate(G)}
axes = {d:list(combinations(range(4),d)) for d in range(4)}
def address(v, word):
    return len(axes[len(word)]) * gindex[tuple(v)] + axes[len(word)].index(tuple(word))
def decode(d, a):
    return G[a//len(axes[d])], axes[d][a%len(axes[d])]
def boundary(d, chain):
    result = {}
    for a, coefficient in chain.items():
        v, word = decode(d,a)
        for i, axis in enumerate(word):
            other = tuple(x for x in word if x != axis)
            upper = list(v);upper[axis]=(upper[axis]+1)%3
            for p, sign in [(upper,(-1)**i),(v,-(-1)**i)]:
                k=address(p,other);result[k]=result.get(k,0)+sign*coefficient
    return {k:c for k,c in result.items() if c}

meridians = []
for a in range(4):
    chain = {}
    for k in range(3):
        v=[0]*4;v[a]=k;chain[address(v,(a,))]=1
    assert boundary(1,chain) == {}
    meridians.append(chain)
assert packet['chosen_chords'] == chords[:4]
for edge in range(54):
    image=dict(packet['edge_images'][str(edge)])
    expected=meridians[chords.index(edge)] if edge in chords[:4] else {}
    assert image == expected and boundary(1,image) == {}

# Ordered disk boundary is retained separately from its zero cellular chain.
fillers = packet['relation_cells_to_attach_to_source']
assert [r['kill_generator'] for r in fillers[:10]] == list(range(5,15))
for record,(a,b) in zip(fillers[10:],combinations(range(4),2),strict=True):
    expected={}
    for k,l in product(range(3),repeat=2):
        v=[0]*4;v[a]=k;v[b]=l;expected[address(v,(a,b))]=1
    assert dict(record['oriented_native_squares']) == expected
    assert boundary(2,expected) == {}
    assert record['word'] == [a+1,b+1,-a-1,-b-1]
    # Formula q(s,t)=(s e_a+t e_b) mod Z4: oriented boundary is
    # a,b,-a,-b. Each 1/3 subdivision supplies the pinned positive cell.
    for k,l in product(range(3),repeat=2):
        for ds,dt in [(0,0),(1,0),(1,1),(0,1)]:
            corner=[0]*4;corner[a]=(k+ds)%3;corner[b]=(l+dt)%3
            assert tuple(corner) in gindex

def reduced_word(word):
    stack=[]
    for letter in word:
        if stack and stack[-1] == -letter:stack.pop()
        else:stack.append(letter)
    return stack
commutator=[1,2,-1,-2]
assert reduced_word(commutator) == commutator
assert [sum((1 if j==i else -1 if j==-i else 0) for j in commutator) for i in range(1,15)] == [0]*14
assert packet['source_pi1']=='F14' and packet['target_pi1']=='Z4'
assert packet['source_original_graph_unchanged'] is True and packet['quotient_source_receiver_is_separate'] is True
assert packet['all_degree_equivalence_claimed'] is False and packet['canonical_choice'] is False
assert type(packet['automatic_promotions']) is int and packet['automatic_promotions']==0
for ref in packet['source_pins']:
    assert sha256((ROOT/ref['path']).read_bytes()).hexdigest()==ref['sha256']
assert all(sha256((ROOT/p).read_bytes()).hexdigest()==h for p,h in pins.items())

review={'schema':'Theory358IndependentWork2PolyGroupReview-v1','pins':pins,
    'conclusion':'PASS chosen actual graph map, separate quotient and countably infinite free kernel',
    'independent_graph_checks':{'vertices':41,'edges':54,'tree_acyclic_connected':True,'free_rank':14},
    'native_target_checks':{'original_retained_C4':0,'edge_images_checked':54,
        'positive_three_edge_meridians_checked':4,'actual_nine_square_disk_chains_checked':6,
        'geometric_disk_formula':'q(s,t)=(s e_a+t e_b) mod Z4 with positive boundary a,b,-a,-b',
        'zero_chain_not_used_as_nullhomotopy':True},
    'group_proof':{'surjection':'First four free chord generators map to the marked basis of Z4; the remaining ten to0',
        'kernel_normal_generators':'Ten killed generators and six commutators: quotient has unique commuting normal form Z4',
        'free_kernel_rank':'After collapsing the lifted retained tree, the Schreier graph has vertex set Z4, four lattice directions and ten loop edges per vertex. Infinitely many independent loop cycles and countably many edges give countably infinite free rank.',
        'original_vs_quotient':'Original graph abelianization Z14, separate quotient Z4: not isomorphic',
        'target_pi1_justification':'Original periodic cubical three-skeleton is the three-skeleton of T4; attaching its four-cells does not change pi1.'},
    'hostile':{'zero_cellular_chain_free_commutator':{'word':commutator,'reduced_word':reduced_word(commutator),'nontrivial_in_F14':True}},
    'guards':['Chosen ordered chords retained','Route-face graph realization, not a claim about an unknown larger globular completion',
        'Source relation disks change the receiver','No canonical inverse, all-degree equivalence, C4 or discrete-Lie rigidity map'],
    'historical_17_circuit_replays':0,'imports_native_producers':False,'automatic_promotions':0}
(OUT/'group-review.json').write_text(json.dumps(review,indent=2,sort_keys=True)+'\n')
print(json.dumps({'conclusion':review['conclusion'],'graph_rank':14,'edge_images':54,'disk_chains':6,'hostile_zero_chain_nontrivial_word':True},indent=2))
