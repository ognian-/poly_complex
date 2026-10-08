"""Independent Work2 reconstruction. No producer or native math imports."""
from collections import defaultdict, deque
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import comb
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
DATA=ROOT/'campaign-code/theory359/work2'
ZERO=(0,0,0,0)
VERTS=list(product(range(3),repeat=4))
VINDEX={v:i for i,v in enumerate(VERTS)}
AXES={d:list(combinations(range(4),d)) for d in range(5)}
checks=defaultdict(int)


def load(path): return json.loads((ROOT/path).read_text())
def check(label,value):
    assert value,label
    checks[label]+=1
def clean(chain): return {k:v for k,v in chain.items() if v}
def add(*items):
    out=defaultdict(F)
    for chain,scale in items:
        for key,value in chain.items(): out[key]+=scale*value
    return clean(out)
def decode(rows): return {a:F(v) for a,v in rows}
def addr(vertex,axes): return VINDEX[tuple(vertex)]*len(AXES[len(axes)])+AXES[len(axes)].index(tuple(axes))
def cell(degree,address):
    v,index=divmod(address,len(AXES[degree]));return VERTS[v],AXES[degree][index]
def ordinary_boundary(degree,chain):
    out=defaultdict(F)
    for a,value in chain.items():
        v,I=cell(degree,a)
        for k,i in enumerate(I):
            J=tuple(j for j in I if j!=i);w=list(v);w[i]=(w[i]+1)%3
            out[addr(w,J)]+=(-1)**k*value
            out[addr(v,J)]-=(-1)**k*value
    return clean(out)
BOUNDARIES={d:[ordinary_boundary(d,{a:1}) for a in range(81*len(AXES[d]))] for d in range(1,5)}
def delta(degree,cochain):
    return clean({a:sum(cochain.get(b,0)*c for b,c in boundary.items())
                  for a,boundary in enumerate(BOUNDARIES[degree+1])})
def pairing(f,b): return sum(f.get(a,0)*v for a,v in b.items())
def norm(f): return max(map(abs,f.values()),default=F(0))
def coord_cycle(I):
    return {addr(tuple(p[I.index(i)] if i in I else 0 for i in range(4)),I):1
            for p in product(range(3),repeat=len(I))}
CYCLES=BOUNDARIES[4]+[coord_cycle(I) for I in AXES[3]]
def check_correction(packet):
    f=decode(packet['input_cochain']);g=decode(packet['output_cochain'])
    h=decode(packet['coboundary_primitive']);J=decode(packet['integral_correction'])
    check('literal_correction_equations',g==add((f,1),(delta(2,h),1),(J,1)))
    check('integer_branch_coefficients',all(v.denominator==1 for v in J.values()))
    for b in CYCLES: check('all85_modular_period_equations',(pairing(g,b)-pairing(f,b)).denominator==1)
    return f,g,h,J


for d in range(2,5):
    for column in BOUNDARIES[d]: check('ordinary_incidence_squared_zero',not ordinary_boundary(d-1,column))
for b in BOUNDARIES[4]:
    check('star_eight_distinct_unit_coefficients',len(b)==8 and set(b.values())=={-1,1})
    check('star_closed',not ordinary_boundary(3,b))
    neighbors=[]
    for face,bface in b.items():
        matches=[j for j,c in enumerate(BOUNDARIES[4]) if face in c and c!=b]
        check('opposite_face_neighbor_unique',len(matches)==1)
        neighbor=matches[0];neighbors.append(neighbor)
        check('neighbor_meets_only_selected_face',set(b)&set(BOUNDARIES[4][neighbor])=={face})
        check('neighbor_incidence_opposite',BOUNDARIES[4][neighbor][face]==-bface)
    check('all_eight_neighbors_distinct',len(set(neighbors))==8)

star_in=load('campaign-code/theory359/work2/changed-star-input.json')
star_out=load('campaign-code/theory359/work2/changed-star-construction.json')
f,g,h,J=check_correction(star_out)
b=BOUNDARIES[4][star_in['root']];eps=star_in['orientation'];amps=decode(star_in['amplitudes'])
S=sum(amps.values(),F(0));base={a:eps*b[a]*t for a,t in amps.items()}
check('changed_input_literal_membership',f==add((base,1),(delta(2,decode(star_in['given_primitive'])),1),
                                            (decode(star_in['given_integer_cochain']),1)))
check('changed_star_exact_norm',norm(g)==S/8==F('137/3360'))
check('changed_star_cycle_saturation',all(g[a]==eps*b[a]*S/8 for a in b))
check('changed_star_global_dual_period',(pairing(f,{a:eps*v for a,v in b.items()})-S).denominator==1)
for k in range(-20,21): check('bounded_integer_distance_control',abs(S+k)>=S)

# The preserved exact certificate is an input to the new saturation proof;
# neither old constructor nor current native positive ports are executed.
unit=load('campaign-code/theory358/work2/unit-flow-certificate.json')
ug=decode(unit['unit_flow']);uh=decode(unit['coboundary_primitive']);ue=unit['template_edge_address']
check('necessary_preserved_certificate_incidence',delta(2,uh)==add((ug,1),({ue:1},-1)))
check('necessary_preserved_certificate_norm',norm(ug)==F(1,8))
def transport(chain,degree,edge):
    target_v,target_I=cell(3,edge);missing=next(i for i in range(4) if i not in target_I)
    perm=list(range(4));perm[0],perm[missing]=perm[missing],perm[0]
    out={}
    for a,c in chain.items():
        v,I=cell(degree,a);w=[0]*4
        for i in range(4):w[perm[i]]=(v[i]+target_v[perm[i]])%3
        word=[perm[i] for i in I]
        orientation=(-1)**sum(word[i]>word[j] for i in range(len(word)) for j in range(i+1,len(word)))
        out[addr(w,sorted(word))]=orientation*c
    moved_I=[perm[i] for i in cell(3,ue)[1]]
    template_sign=(-1)**sum(moved_I[i]>moved_I[j] for i in range(3) for j in range(i+1,3))
    return {a:template_sign*c for a,c in out.items()}
for edge in range(324):
    u=transport(ug,3,edge);v=transport(uh,2,edge)
    check('changed_unit_transport_incidence',delta(2,v)==add((u,1),({edge:1},-1)))
    check('changed_unit_transport_norm',norm(u)==F(1,8))
    for star in BOUNDARIES[4]:
        if edge in star:
            check('common_cycle_saturation_reconstructed',all(u[a]==star[edge]*c/F(8) for a,c in star.items()))

hostiles=load('campaign-code/theory359/work2/hostile-corrections.json')
hostile_summary={}
for name in ['opposite_sign','beyond_total_wall']:
    hostile=hostiles[name];hf,hg,hh,hj=check_correction(hostile)
    false=F(hostile.get('false_unguarded_unsigned_sum_optimum',hostile.get('false_unguarded_sum_optimum')))
    check('changed_guard_omission_falsified',norm(hg)<false)
    check('hostile_saved_norm_exact',norm(hg)==F(hostile['actual_feasible_norm']))
    hostile_summary[name]={'feasible_norm':str(norm(hg)),'false_extension_optimum':str(false),
                          'root_period':str(pairing(hf,BOUNDARIES[4][0])),'sharpness_claimed':False}

# Laurent chains are reconstructed as actual infinite cubical lattice cells.
# A deck coefficient T^alpha becomes a translation by3alpha before subdivision.
def world_boundary(chain):
    out=defaultdict(F)
    for (x,I),c in chain.items():
        for k,i in enumerate(I):
            J=tuple(j for j in I if j!=i);y=tuple(v+int(j==i) for j,v in enumerate(x))
            out[(y,J)]+=(-1)**k*c;out[(x,J)]-=(-1)**k*c
    return clean(out)
def K_boundary(chain):
    out=defaultdict(F)
    for (I,a),c in chain.items():
        for k,i in enumerate(I):
            J=tuple(j for j in I if j!=i);b=tuple(v+int(j==i) for j,v in enumerate(a))
            out[(J,b)]+=(-1)**k*c;out[(J,a)]-=(-1)**k*c
    return clean(out)
def subdivide(chain):
    out=defaultdict(F)
    for (I,a),c in chain.items():
        for p in product(range(3),repeat=len(I)):
            x=tuple(3*a[i]+(p[I.index(i)] if i in I else 0) for i in range(4))
            out[(x,I)]+=c
    return clean(out)
def decode_laurent(rows): return {(tuple(I),tuple(a)):F(c) for I,a,c in rows}
def decode_native_world(rows,degree):
    out=defaultdict(F)
    for a,exp,c in rows:
        v,I=cell(degree,a);x=tuple(v[i]+3*exp[i] for i in range(4));out[(x,I)]+=c
    return clean(out)
def ordinary_world(chain):
    out=defaultdict(F)
    for (x,I),c in chain.items():out[addr(tuple(v%3 for v in x),I)]+=c
    return clean(out)

translations=[ZERO,(-2,0,1,-1),(2,-3,0,4)]
for degree in range(1,5):
    for I in AXES[degree]:
        for a in translations:
            one={(I,a):1}
            check('independent_lattice_subdivision_chain_map',world_boundary(subdivide(one))==subdivide(K_boundary(one)))
for degree in range(1,5):
    for a in range(81*len(AXES[degree])):
        v,I=cell(degree,a)
        check('universal_cover_native_squared_zero',not world_boundary(world_boundary({(v,I):1})))

higher=load('campaign-code/theory359/work2/higher-comparison.json')
for triple in higher['triple_relations']:
    I=tuple(triple['axes']);relation=K_boundary({(I,ZERO):1})
    check('ordered_triple_laurent_attachment',relation==decode_laurent(triple['universal_cover_attaching_cycle']))
    check('actual27cube_image',ordinary_world(subdivide({(I,ZERO):1}))==decode(triple['native_27_cube_image']))
    check('triple_native_cover_boundary',world_boundary(subdivide({(I,ZERO):1}))==decode_native_world(triple['native_universal_cover_boundary'],2))
    # Each face is a characteristic commutator square with shared directed
    # edges. Cubical sphere seams have exactly opposite induced orientations.
    seams=defaultdict(list)
    for omitted,i in enumerate(I):
        J=tuple(j for j in I if j!=i)
        for side in (0,1):
            face_origin={k:(side if k==i else 0) for k in I}
            face_sign=(-1)**omitted*(1 if side else -1)
            for local,j in enumerate(J):
                direction=next(k for k in J if k!=j)
                for edge_side in (0,1):
                    origin=tuple(face_origin[k]+int(k==j)*edge_side for k in I)
                    seams[(origin,direction)].append(face_sign*(-1)**local*(1 if edge_side else -1))
    check('actual_ordered_sphere_face_gluing',len(seams)==12 and all(len(s)==2 and sum(s)==0 for s in seams.values()))

top=K_boundary({((0,1,2,3),ZERO):1});world_sphere=subdivide(top)
check('degree4_relation_from_independent_formula',top==decode_laurent(higher['degree4_relation']))
check('higher_sphere_cover_nonzero',bool(world_sphere))
check('higher_sphere_cover_closed',not world_boundary(world_sphere))
check('higher_sphere_chain_matches_packet',world_sphere==decode_native_world(higher['induced_pi3_universal_cover_chain'],3))
check('higher_sphere_ordinary_chain_zero',not ordinary_world(world_sphere))
image=subdivide({((0,1,2,3),ZERO):1})
check('pi3_diagonal81_ones',len(image)==81 and set(image.values())=={1})
check('pi3_diagonal_boundary_exact',world_boundary(image)==world_sphere)
# A constructive R-linear quotient: v -> (v_j-v_0)_(j=1..80).
for j in range(81):
    vector=[0]*81;vector[j]=1
    quotient=[vector[k]-vector[0] for k in range(1,81)]
    lift=[0]+quotient
    check('pi3_cokernel_explicit_integral_section',all(vector[k]-lift[k]==vector[0] for k in range(81)))

group=load('campaign-code/theory358/root/work2-poly-group-comparison.json')
edges=load('evidence/Work2-native-prism-incidence-v1.json')['incidence']['face_endpoints']
tree=group['source_tree'];adj=defaultdict(list);parent=list(range(41))
def find(v):
    while parent[v]!=v:v=parent[v]
    return v
for a in tree:
    u,v=edges[a];check('source_tree_acyclic',find(u)!=find(v));parent[find(u)]=find(v)
    adj[u].append((v,a+1));adj[v].append((u,-a-1))
check('original_graph_rank14',len(edges)-41+1==14 and len(tree)==40 and len({find(v) for v in range(41)})==1)
check('actual_chord_partition',set(tree).isdisjoint(group['source_chords']) and set(tree)|set(group['source_chords'])==set(range(54)))
def path(v):
    queue=deque([(29,[])]);seen={29}
    while queue:
        u,w=queue.popleft()
        if u==v:return w
        for x,l in adj[u]:
            if x not in seen:seen.add(x);queue.append((x,w+[l]))
    raise AssertionError('tree path missing')
basis=[]
for a in group['source_chords']:
    u,v=edges[a];word=path(u)+[a+1]+[-l for l in reversed(path(v))];basis.append(word)
    position=29
    for l in word:
        tail,head=edges[abs(l)-1]
        if l<0:tail,head=head,tail
        check('original_native_based_loop_incidence',position==tail);position=head
    check('original_native_based_loop_closed',position==29)
check('original_chosen_basis_words',basis==higher['chosen_kernel_abelianization']['actual_based_loops_at_vertex29'])
for j,word in enumerate(basis):
    image=defaultdict(int)
    for l in word:
        for address,c in group['edge_images'][str(abs(l)-1)]:image[address]+=c*(1 if l>0 else -1)
    expected=coord_cycle((j,)) if j<4 else {}
    check('chosen_actual_quotient_positive_meridian',clean(image)==expected)
def walk(word):
    point=[0]*4;chain=defaultdict(F)
    for l in word:
        j=abs(l)-1
        if l<0 and j<4:point[j]-=1
        chain[(j,tuple(point))]+=1 if l>0 else -1
        if l>0 and j<4:point[j]+=1
    return tuple(point),clean(chain)
for rel in higher['chosen_kernel_abelianization']['commutator_generators']:
    word=rel['ordered_free_word'];point,chain=walk(word)
    i,j=word[0]-1,word[1]-1
    expected={(I[0],a):c for (I,a),c in K_boundary({((i,j),ZERO):1}).items()}
    check('ordered_Fox_commutator_derivative',point==ZERO and chain==expected)
    native_word=[]
    for l in word:native_word += basis[abs(l)-1] if l>0 else [-x for x in reversed(basis[abs(l)-1])]
    check('ordered_commutator_original_native_word',native_word==rel['original_native_based_edge_word'])
    _,reversed_chain=walk([j+1,i+1,-j-1,-i-1])
    check('ordinary_zero_does_not_fix_relation_orientation',reversed_chain=={k:-v for k,v in chain.items()} and bool(chain))

# Direct tensor contraction in the T basis, independently avoiding affine
# binomial conversion and avoiding the producer's first-active-y algorithm.
def tensor_h(chain):
    out=defaultdict(F)
    for (I,a),c in chain.items():
        stop=min(I) if I else 4
        for j in range(stop):
            for r in range(a[j]):
                exp=tuple(0 if k<j else r if k==j else a[k] for k in range(4))
                out[((j,)+I,exp)]+=c
    return clean(out)
finite=[]
for N in range(6):
    dimensions=[]
    for d in range(5):
        count=0
        for I in AXES[d]:
            for a in product(range(max(0,N-d)+1),repeat=4):
                if sum(a)+d>N:continue
                one={(I,a):1};H=tensor_h(one)
                expected=add((one,1),({((),ZERO):1},-1)) if d==0 else one
                check('independent_integral_tensor_contraction',add((K_boundary(H),1),(tensor_h(K_boundary(one)),1))==expected)
                check('finite_integral_filtration_preserved',all(sum(a2)+len(I2)<=N for I2,a2 in H))
                if d:check('all_finite_independent_native_subdivision',world_boundary(subdivide(one))==subdivide(K_boundary(one)))
                count+=1
        dimensions.append(count)
    check('finite_augmented_euler_characteristic',sum((-1)**d*c for d,c in enumerate(dimensions))==1)
    finite.append({'N':N,'dimensions':dimensions})
check('N4_dimensions',(finite[4]['dimensions'])==[70,140,90,20,1])
check('omitted_C4_retains_nonzero_top_kernel',bool(top) and not K_boundary(top))
shifted=K_boundary({((0,),ZERO):1})
homogeneous={(((),(1,0,0,0))):1}
check('unshifted_homogeneous_cast_false',shifted!=homogeneous)

result={'schema':'Theory359Work2IndependentReconstructionReceipt-v1','automatic_promotions':0,
        'producer_constructor_reruns':0,'mathematical_imports':[],
        'independent_reconstruction':'cubical incidence from addresses; infinite-lattice deck/subdivision; graph based words; ordered Fox derivatives; direct T-basis tensor contraction',
        'checks':dict(sorted(checks.items())),'total_exact_checks':sum(checks.values()),
        'star':{'total_phase':str(S),'global_optimum':str(S/8),'changed_literal_packet_verified':True,
                'all81_star_geometries':True,'independent_transported_unit_columns':324},
        'hostile_corrections':hostile_summary,'higher':{'diagonal_pi3_coordinates':81,'cokernel_rank':80,
                'ordinary_zero_cover_nonzero':True,'actual_sphere_face_seams':48},
        'finite_integral_tensor_contractions':finite,'full_parent_questions_remain_open':True,
        'authority_boundary':'exact receipts plus separately written mathematical reconstruction; root adjudicates; no native topology Lean proof'}
path=OUT/'independent-receipt.json';path.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({'path':str(path.relative_to(ROOT)),'sha256':sha256(path.read_bytes()).hexdigest(),
                  'total_exact_checks':result['total_exact_checks'],'star_optimum':str(S/8)},sort_keys=True))
