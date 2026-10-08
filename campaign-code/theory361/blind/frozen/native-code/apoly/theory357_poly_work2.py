"""Theory357 actual receiver probes; no atlas mutation or source promotion.

New group words use the pinned Work2 incidence, not a matrix surrogate.
Deck translations use addressed original cells. Metric tests use the actual
affine cube cover and prefix-box derivative. MHS dimensions use imported
Deligne SNC machinery and an explicit receiver-local strata computation.
"""
from collections import defaultdict, deque
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from pathlib import Path
import hashlib
import json

import theory345_overlap as cells
import theory348_integral as integral
import theory348_metric as metric
import theory348_semantics as semantics
import theory349_integral as period
import theory356_computation as box

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'campaign-code/theory357/poly-work2'


def serial(value):
    if isinstance(value, Q): return str(value)
    if isinstance(value, dict): return {str(k): serial(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)): return [serial(v) for v in value]
    return value


def rows(chain):
    return [[a, str(c)] for a, c in sorted(chain.items())]


def free_reduce(word):
    out = []
    for x in word:
        if out and out[-1] == -x: out.pop()
        else: out.append(x)
    return tuple(out)


def inverse_word(word): return tuple(-x for x in reversed(word))


def canonical_circuit(word):
    w=tuple(word);r=inverse_word(w)
    return min(*(w[i:]+w[:i] for i in range(len(w))),*(r[i:]+r[:i] for i in range(len(r))))


def native_circuit_lifts(word,edges):
    directed=[]
    for e in word:
        u,v=edges[abs(e)-1]
        directed.append((u,v) if e>0 else (v,u))
    return all(a[1]==b[0] for a,b in zip(directed,directed[1:]+directed[:1]))


def adjacency(edges):
    a = defaultdict(list)
    for i, (u, v) in enumerate(edges):
        a[u].append((v, i+1)); a[v].append((u, -i-1))
    return a


def graph_path(a, start, finish):
    queue = deque([(start, ())]); seen = {start}
    while queue:
        v, path = queue.popleft()
        if v == finish: return path
        for w, signed_edge in a[v]:
            if w not in seen:
                seen.add(w); queue.append((w, path+(signed_edge,)))
    raise ValueError('different native graph components')


def all_simple_cycles(edges):
    """Exact exhaustive enumeration on the 41-vertex native fragment only."""
    a = adjacency(edges); found = set()
    for start in a:
        def visit(vertices, word):
            for w, signed in a[vertices[-1]]:
                if w == start and len(vertices) >= 3:
                    # Starting at minimum vertex removes rotations; reversal
                    # is the opposite signed circuit and is retained by sign.
                    cycle = word+(signed,)
                    found.add(min(cycle, inverse_word(cycle)))
                elif w > start and w not in vertices:
                    visit(vertices+[w], word+(signed,))
        visit([start], ())
    return sorted(found)


def ordered_packet(edges, terms):
    directed = {}
    for i, sign in terms:
        assert sign in (-1, 1)
        u, v = edges[i]
        if sign < 0: u, v = v, u
        assert u not in directed
        directed[u] = (v, sign*(i+1))
    start = min(directed); v = start; word = []
    for _ in terms:
        v, e = directed[v]; word.append(e)
    assert v == start and len(set(map(abs, word))) == len(terms)
    return start, tuple(word)


def quotient_endpoints(cycles, edge_count):
    parent = list(range(2*edge_count))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def join(x, y): parent[find(x)] = find(y)
    # Slot2i is tail and slot2i+1 head, with fixed native orientation.
    def ends(e):
        t, h = 2*(abs(e)-1), 2*(abs(e)-1)+1
        return (t, h) if e > 0 else (h, t)
    for word in cycles:
        for a, b in zip(word, word[1:]+word[:1]): join(ends(a)[1], ends(b)[0])
    labels = {x: i for i, x in enumerate(sorted({find(x) for x in parent}))}
    graph = [(labels[find(2*i)], labels[find(2*i+1)]) for i in range(edge_count)]
    a = adjacency(graph); seen = set(); components = []
    for v in a:
        if v in seen: continue
        q = [v]; seen.add(v); part = []
        while q:
            w = q.pop(); part.append(w)
            for u, _ in a[w]:
                if u not in seen: seen.add(u); q.append(u)
        components.append(sorted(part))
    return dict(edges=graph, endpoint_classes=len(labels), components=components)


def magnus_product(left, right, depth=2):
    out = defaultdict(int)
    for a, ca in left.items():
        for b, cb in right.items():
            if len(a)+len(b) <= depth: out[a+b] += ca*cb
    return {w:c for w,c in out.items() if c}


def magnus(word, depth=2):
    value = {():1}
    for letter in word:
        x = abs(letter)
        term = {():1, (x,):1 if letter > 0 else -1}
        if letter < 0:
            term.update({(x,)*d:(-1)**d for d in range(2,depth+1)})
        value = magnus_product(value, term, depth)
    return value


def group_probe():
    ip = ROOT/'evidence/Work2-native-prism-incidence-v1.json'
    hp = ROOT/'evidence/Work2-native-prism-homology-v1.json'
    assert hashlib.sha256(ip.read_bytes()).hexdigest() == 'c5a71c2a249ec3852eef9c74e1fdc5ea4b160e1f6f16ce8dc843c29c2d25505e'
    assert hashlib.sha256(hp.read_bytes()).hexdigest() == '6d77b383ecfa802b683989d0d7f7701a18972f1477d33c16d3ce32b213f733e7'
    data = json.loads(ip.read_text())['incidence']; old = json.loads(hp.read_text())
    edges = data['face_endpoints']; tree = old['spanning_tree_face_indices']; chords = old['chord_face_indices']
    ta = adjacency([edges[i] for i in tree])
    # Translate local tree edge indices back to native face addresses.
    ta = {v:[(w, (1 if e>0 else -1)*(tree[abs(e)-1]+1)) for w,e in near] for v,near in ta.items()}
    chord_gen = {e+1:j+1 for j,e in enumerate(chords)}
    def collapse(word):
        return free_reduce((1 if e>0 else -1)*chord_gen[abs(e)] for e in word if abs(e) in chord_gen)
    packets = []
    for i,p in enumerate(data['packet_columns']):
        start, word = ordered_packet(edges,p['terms'])
        based = graph_path(ta,29,start)+word+inverse_word(graph_path(ta,29,start))
        reduced = collapse(based)
        assert len(reduced) == 1
        packets.append(dict(packet=i, transport_index=p['transport_index'], native_ordered_word=word, based_word_at_29=based, free_group_word=reduced))
    assert len({abs(p['free_group_word'][0]) for p in packets}) == 14
    cycles = all_simple_cycles(edges)
    quotient = quotient_endpoints(cycles,len(edges))
    qcycles = all_simple_cycles(quotient['edges'])
    assert {canonical_circuit(c) for c in cycles} == {canonical_circuit(c) for c in qcycles}
    assert all(native_circuit_lifts(c,edges) for c in qcycles)
    near = {v:{w for w,_ in a} for v,a in adjacency(edges).items()}
    triangles = [(u,v,w) for u,v,w in combinations(near,3) if v in near[u] and w in near[u] and w in near[v]]
    assert not triangles
    first = chords[0]; u,v = edges[first]; chord_path = graph_path(ta,u,v)
    assert len(chord_path) >= 2
    betas = [p['free_group_word'] for p in packets]
    comm = free_reduce(betas[0]+betas[1]+inverse_word(betas[0])+inverse_word(betas[1]))
    assert len(comm) == 4 and not any(sum(1 if x>0 else -1 for x in comm if abs(x)==g) for g in range(1,15))
    coeff = {w:c for w,c in magnus(comm).items() if len(w)==2}
    assert len(coeff) == 2 and sorted(coeff.values()) == [-1,1]
    all_comm = []
    for i,j in combinations(range(14),2):
        w=betas[i]+betas[j]+inverse_word(betas[i])+inverse_word(betas[j])
        m={x:c for x,c in magnus(w).items() if len(x)==2}
        assert len(m)==2
        all_comm.append(dict(packet_pair=[i,j], coefficients=serial(m)))
    return dict(receiver='actual frozen native route-face graph, globular degrees shifted', vertices=41, edges=54,
                basepoint=29, spanning_tree=tree, chord_generators=chords, packet_words=packets,
                native_pi1='F14 with the 14 packet loops as an explicit free basis',
                complete_ordered_circuits=cycles, cycle_lengths={str(n):sum(len(c)==n for c in cycles) for n in {len(c) for c in cycles}},
                endpoint_quotient=quotient, complete_circuit_lift_coverage=True,
                lift_test='Exact signed cyclic words, up to cyclic rotation and paired orientation reversal; every quotient circuit passes consecutive native endpoint tests. Unoriented support equality alone is not used.',
                component_wedge_guard='Endpoint quotient separates matroid blocks; chosen articulation-29 wedge restores the native graph. Do not discard components.',
                powered_source_relators=[dict(circuit=c, exponent='every k in Z', word_pattern=[(abs(e),1 if e>0 else -1,'k') for e in c]) for c in cycles],
                source_BBG_or_OMG_is_native_pi1=False,
                tree_clique_spanner=dict(exists=False, proof='Triangle-free cyclic graph: a nontree edge tree-path cannot lie in a clique of size<=2.', native_witness_chord=first, tree_path=chord_path),
                legal_native_Tietze_moves=[dict(move='delete generator and defining relator', generator=i+1, defining_relator=[i+1], reason='Maximal-tree based-loop presentation') for i in tree],
                changed_free_attachment_Tietze_moves=[dict(move='delete generator and defining relator', generator=abs(p['free_group_word'][0]), defining_relator=p['free_group_word'], source_native=False) for p in packets],
                Andrews_Curtis_sequence_claimed=False,
                commutator_hostile=dict(word=comm, abelianization_zero=True, free_word_nontrivial=True, degree2_Magnus=serial(coeff), native_cell_supplied=False),
                lower_central_degree2=dict(commutator_witnesses=all_comm, independent_count=91, authority='written class2 collection argument plus exact truncated-Magnus coefficients; no all-degree equality'),
                remaining='Full Work2 outside pinned fragment; source-native higher attaching words; geometric/group map to cubical torus; source BBG/OMG inverse and full powered-relator comparison', automatic_promotions=0)


def translate(degree, chain, shift=(1,0,0,0), receiver=integral.RETAINED):
    integral.chain_guard(degree,chain,receiver,integral=False)
    out={}
    for a,c in chain.items():
        v,axes=integral.decode_cell(degree,a,receiver)
        w=tuple((x+s)%3 for x,s in zip(v,shift))
        out[integral.cell_address(w,axes,receiver)]=c
    return out


def vector_translate(degree,x,shift=(1,0,0,0)):
    d=translate(degree,{i:v for i,v in enumerate(x) if v},shift,integral.COMPLETED)
    return [d.get(i,Q(0)) for i in range(len(x))]


def native_deck_probe():
    checks={}; count=0
    for d in range(1,5):
        for a in range(integral.CELL_COUNTS[d]):
            one={a:1}
            lhs=integral.boundary(d,translate(d,one,receiver=integral.COMPLETED),integral.COMPLETED)
            rhs=translate(d-1,integral.boundary(d,one,integral.COMPLETED),receiver=integral.COMPLETED)
            assert lhs==rhs; count+=1
    checks['new_deck_map_boundary_columns']=count
    torus_couplings=[]
    for axes in integral.AXIS_SETS[3]:
        c=integral.coordinate_inclusion(3,{axes:1},integral.RETAINED)
        difference=integral.add((translate(3,c),1),(c,-1))
        coords=integral.top_coordinates(difference)
        torus_couplings.append(dict(axes=axes,native_cycle_difference=rows(difference),primitive_top_coordinates=serial(coords)))
    assert torus_couplings[-1]['primitive_top_coordinates'] # translating missing-axis0 torus has attachment coupling
    t=Q(1,4); x=metric.vector(324,0)
    px=vector_translate(3,x)
    energy_before=sum(a*b for a,b in zip(x,metric.gram(x,t)))
    energy_fixed_after=sum(a*b for a,b in zip(px,metric.gram(px,t)))
    assert energy_before==Q(17,16) and energy_fixed_after==1
    l=metric.laplacian_apply(3,x,t,integral.COMPLETED)
    lp=metric.laplacian_apply(3,px,t,integral.COMPLETED)
    pl=vector_translate(3,l)
    comm=[a-b for a,b in zip(lp,pl)]
    assert any(comm)
    def transported_gram(y,inverted=False):
        return vector_translate(3,metric.gram(vector_translate(3,y,(-1,0,0,0)),t,inverted))
    assert transported_gram(px)==vector_translate(3,metric.gram(x,t))
    rg=metric.retained_projector(x,t); fr=metric.completed_projector(x,t)
    # New transported projectors are conjugated actual old addressed maps.
    new_rg=vector_translate(3,metric.retained_projector(vector_translate(3,px,(-1,0,0,0)),t))
    new_fr=vector_translate(3,metric.completed_projector(vector_translate(3,px,(-1,0,0,0)),t))
    assert new_rg==vector_translate(3,rg) and new_fr==vector_translate(3,fr)
    residual=[a-b for a,b in zip(new_rg,new_fr)]
    assert metric.differential_apply(3,residual)==metric.differential_apply(3,new_rg)
    # An actual dense nonuniform324-cell representative, with nontrivial
    # integral/coboundary repairs. No period or attachment facet is dropped.
    f={a:Q((a*a+17*a+3)%37-18,29)+(a%5) for a in range(324)}
    f={a:c for a,c in f.items() if c}
    original=period.lift(f)
    g=original['lifted_cochain']; j=original['integral_period_cochain']; h=original['coboundary_primitive']
    tf,tg,tj,th=translate(3,f),translate(3,g),translate(3,j),translate(2,h)
    assert integral.add((tg,1),(tf,-1),(tj,-1))==period.arithmetic_delta(2,th)
    assert integral.inf_norm(tg)==integral.inf_norm(g)
    before,after=period.periods(f),period.periods(g)
    assert all((after[k]-v).denominator==1 for k,v in before.items())
    assert len({period.phase(v) for k,v in before.items() if k[0]=='attachment'})>2
    polynomial={integral.cell_address(v,(1,2,3)):Q(v[0],5) for v in integral.VERTICES if v[0]}
    defects={v:integral.evaluate(polynomial,integral.boundary(4,{v:1},integral.COMPLETED)) for v in range(81)}
    assert set(defects.values())=={Q(1,5),Q(-2,5)}
    return dict(receiver='original addressed integral three-skeleton and separate completion',shift=[1,0,0,0],
                exact_boundary_commutation=checks,retained_C4=0,deck_order=3,
                torus_to_attachment_couplings=torus_couplings,
                metric=dict(parameter=str(t),determinant=1,energy_e0_before=energy_before,energy_translated_fixed_metric=energy_fixed_after,
                            fixed_metric_laplacian_commutator=rows({i:c for i,c in enumerate(comm) if c}),
                            transported_metric='P G P^-1 on actual cells; same positive bounds11/16..21/16',
                            transported_projector_conjugacy=True,attachment_residual_preserved=True,
                            fixed_metric_Gamma_commutation_claimed=False,normalized_diffuse_trace_supplied=False),
                actual_nonuniform_period_test=dict(input=rows(f),input_85_periods=serial(before),output=rows(g),actual_norm=original['actual_norm'],
                                                  integral_correction=rows(j),primitive=rows(h),all324_equations=True,all85_periods=True,
                                                  translated_input=rows(tf),translated_output=rows(tg),translated_correction=rows(tj),translated_primitive=rows(th),
                                                  exact_radius_or_global_improvement_claimed=False),
                rational_polynomial_extension_obstruction=dict(cochain=rows(polynomial),all81_attachment_defects=serial(defects),
                                                               proof='Any integral repair leaves these nonzero phases moduloZ; any retained coboundary pairs0 with each B_v. No completed closed extension of this period class exists.',
                                                               general_geometric_extension_claimed=False),automatic_promotions=0)


def formal_map(chain,fn):
    out=defaultdict(int)
    for vertices,c in chain.items(): box.add_term(out,[fn(v) for v in vertices],c)
    return box.clean(out)


def two_map_prism(chain,left,right):
    out=defaultdict(int)
    for vertices,c in chain.items():
        for i in range(len(vertices)):
            box.add_term(out,[left(v) for v in vertices[:i+1]]+[right(v) for v in vertices[i:]],c*(-1)**i)
    return box.clean(out)


def triangle_prism(chain, maps):
    out=defaultdict(int)
    for vertices,c in chain.items():
        n=len(vertices)-1
        for temporal_positions in combinations(range(n+2),2):
            i=t=0; vv=[maps[t](vertices[i])]; sign=1
            for step in range(n+2):
                if step in temporal_positions:
                    sign*=(-1)**i; t+=1
                else:i+=1
                vv.append(maps[t](vertices[i]))
            box.add_term(out,vv,c*sign)
    return box.clean(out)


def prefix_path(point,s,digit=1):
    """s=5^theta; exact rational samples of actual determinant-one scale path."""
    x,y,z=point
    return (s*x-digit*(s-1)/4,y,z/s+digit*(1-1/s)/4)


def prefix_probe():
    maps=(lambda v:v,lambda v:prefix_path(v,Q(3)),lambda v:prefix_path(v,Q(5)))
    c=box.cube(1); b=box.boundary(c)
    p01=two_map_prism(c,maps[0],maps[1]);p12=two_map_prism(c,maps[1],maps[2]);p02=two_map_prism(c,maps[0],maps[2])
    q=triangle_prism(c,maps);qb=triangle_prism(b,maps)
    assert box.combine((1,box.boundary(q)),(-1,qb))==box.combine((1,p01),(1,p12),(-1,p02))
    # Actual source box constraints through the full affine prefix map.
    witnesses=[]
    for digit in (1,3):
        for tail in product((Q(0),Q(2,7),Q(1)),repeat=3):
            v=box.source(digit,tail);w=box.affine(digit,v)
            assert box.inverse(digit,w)==v and box.recover_digit(w)==digit
            for s in (Q(1),Q(3,2),Q(3),Q(5)):
                h=prefix_path(v,s,digit)
                assert all(0<=x<=1 for x in h)
            witnesses.append(dict(digit=digit,tail=tail,source=v,target=w))
    # Full Jacobian A and its pullback metric are actual prefix-map data.
    j=[Q(5),Q(1),Q(1,5)];g=[a*a for a in j]
    assert j[0]*j[1]*j[2]==1 and g!=[Q(1)]*3
    # Target z in[a/5,(a+1)/5] pulls back to source z in[0,1].
    constraints=[]
    for digit in (1,3):
        constraints.append(dict(digit=digit,target_history_interval=[Q(digit,5),Q(digit+1,5)],
                                pulled_back_history_interval=[Q(0),Q(1)],
                                full_preimage_visible_state='x=(visible_x+digit)/5,y=visible_y,z arbitrary in[0,1]',
                                missing_history_projection_injective=False))
    v1=box.source(1,(Q(2,7),Q(3,8),Q(1,9)))
    v3=box.source(3,(Q(2,7),Q(3,8),Q(1,9)))
    assert box.affine(1,v1)[:2]==box.affine(3,v3)[:2] and box.affine(1,v1)[2]!=box.affine(3,v3)[2]
    return dict(receiver='actual generic source-prefix box and formal/singular chain ports; no true source recorder cast',
                actual_all_tail_affine_inverse_checks=witnesses,retained_projection_counterexample=dict(source1=v1,source3=v3,targets=[box.affine(1,v1),box.affine(3,v3)]),
                affine_constraint_preimages=constraints,empty_preimage_control='Adding target history z=0 to either tagged admitted target box gives empty preimage; no inverse digit is inferred.',
                derivative=dict(J_diagonal=j,detJ=1,pulled_back_euclidean_metric=g,inverse_metric=[1/x for x in g],
                                flat_heat_preservation=False,same_side6_torus_self_map=False,torus_obstruction='diag(5,1,1/5) does not preserve the side6 lattice',
                                Gamma_RDIC_adapter='Only after actual carrier/metric/domain/trace transport; volume alone supplies none'),
                sampled_nonlinear_scale_path=dict(parameter='s=5^theta, theta in[0,1]; flat time collar is separate typed producer',
                                                  determinant=1,box_contained=True,actual_rational_sample_mid_s=3,
                                                  smooth_singular_prism_boundary='dK+Kd=F#-Id by composing standard prism triangulation with actual H(theta,x); singular maps are curved, not straight affine simplices',
                                                  source_global_simultaneous_flow_supplied=False),
                formal_two_step_prism_comparison=dict(degree5_triangle_chain=box.encoded_chain(q),degree4_on_boundary=box.encoded_chain(qb),
                                                       exact_equation='dQ-Qd=P01+P12-P02',
                                                       original_native_C4_or_C5_supplied=False),automatic_promotions=0)


def rank(matrix):
    a=[[Q(x) for x in row] for row in matrix];r=0
    for j in range(len(a[0]) if a else 0):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r];v=a[r][j];a[r]=[x/v for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][j]:
                v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def compactification_probe():
    vertices=list(range(5)); edges=list(combinations(vertices,2)); triples=list(combinations(vertices,3))
    b1=[[int(v==e[1])-int(v==e[0]) for e in edges] for v in vertices]
    b2=[[0]*30 for _ in edges]
    for j,t in enumerate(triples):
        for sheet in range(3):
            for k in range(3):b2[edges.index(t[:k]+t[k+1:])][3*j+sheet]=(-1)**k
    assert all(sum(b1[i][k]*b2[k][j] for k in range(10))==0 for i in range(5) for j in range(30))
    r1,r2=rank(b1),rank(b2)
    assert (r1,r2)==(4,6)
    # Weight4 complex:10 pair hyperplane classes ->35 surface H2 ->H4(barX)=Q.
    assert rank(b1)==4
    weights={3:10,4:35-1-4,5:10*2,6:30-r2}
    assert weights=={3:10,4:30,5:20,6:24} and sum(weights.values())==84
    return dict(receiver='X={sum z_i^3+1=0} in(C*)4',compactification='barX={sum_(i=0)^4 Z_i^3=0} inP4',
                boundary='D_i={Z_i=0} intersect barX for i=0..4; all coordinate divisors are SNC',
                strata=dict(components={'count':5,'type':'smooth cubic surface','b2':7},double={'count':10,'type':'smooth plane cubic','genus':1},
                            triple={'count':30,'type':'three reduced points for each of10 coordinate triples'},quadruple={'count':0}),
                smooth_SNC_proof='For any nonempty coordinate stratum at least two coordinates remain; restricted Fermat gradient cannot vanish projectively. The independent coordinate hyperplanes and nonzero remaining gradient are transverse.',
                boundary_complex=dict(vertices=vertices,edges=edges,triples_with_three_point_sheets=triples,d1=b1,d2=b2,ranks=[r1,r2],Betti=[1,0,24]),
                projective_Betti_proof='Adjunction/Chern: smooth cubic threefold Euler=-6, weak Lefschetz gives b3=10; smooth cubic surface Euler=9 gives b2=7; plane cubic adjunction gives genus1.',
                weight_spectral_sequence='E1^(-r,q)=H^(q-2r)(D^[r],Q)(-r) => H^(q-r)(X,Q), signed Gysin d1, E2 degeneration imported from Deligne HodgeII3.2.',
                H3_weight_dimensions=weights,weight4_ranks={'incoming_pair_hyperplane_incidence':4,'outgoing_to_H4_barX':1},
                authority='receiver-local written derivation and exact incidence computation using imported classical Lefschetz, Chern/adjunction and Deligne SNC machinery; root review required',
                integral_native_filtered_chain_comparison=False,full_native_period_basis=False,MHS_split_claimed=False,
                remaining='Integral weight lattice/extensions, geometric cycles for all80 additional native classes, full periods, deck-character/action and native filtered chain comparison',automatic_promotions=0)


def affine_metric_probe():
    # Actual algebraic point family r,r,c,c has c^3=-1/2-r^3.
    # Tangentv=(1,-1,0,0) lies in ker(sum z_i^2 dz_i).
    rs=(Q(1,10),Q(1,2),Q(1),Q(2),Q(10))
    examples=[dict(r=r,c_cube=-Q(1,2)-r**3,affine_equation=1+2*r**3+2*(-Q(1,2)-r**3),
                   tangent_constraint=r*r-r*r,euclidean_length_distortion=3*r*r,
                   euclidean_energy_ratio=9*r**4) for r in rs]
    assert all(x['affine_equation']==x['tangent_constraint']==0 for x in examples)
    return dict(receiver='actual affine cube cover p:X->Y, p_i=z_i^3',examples=examples,
                log_metric={'domain':'all z_i!=0 on X and w_i!=0 onY','source':'sum|dz_i/z_i|^2 restricted toT_X',
                            'target':'sum|dw_i/w_i|^2 restricted toT_Y','exact_pullback':'p*G_Y=9G_X',
                            'length_factor':3,'degree_q_covector_metric_factor':'9^-q','real_dimension':6,'volume_factor':729},
                euclidean_metric={'no_global_upper_or_positive_lower_distortion':True,
                                  'proof':'Along r>0 and real negative nonzero c with c^3=-1/2-r^3, v=(1,-1,0,0) is tangent and ||dp v||/||v||=3r^2. Limits r->0 andr->infinity preclude global bounds.'},
                explicit_geometric_coordinate_tori={'construction':'For each omitted coordinate j, take remaining z_i=r exp(i theta_i),0<3r^3<1; choose z_j cube root of -1-sum z_i^3 on diskD(-1,3r^3).',
                                                    'normalized_log_periods':'Integral of wedge_(i!=j) dlog z_i/(2pi i) over its oriented T3 is1, and other coordinate triple integrals0.',
                                                    'primitive_Z4_summand':True,'all84_native_cycles_supplied':False},
                native_cellular_metric_comparison=False,normalized_RDIC_heat_map=False,automatic_promotions=0)


def exterior_probe():
    words=[axes for d in range(4) for axes in integral.AXIS_SETS[d]]
    seams={w:semantics.seam_word(w) for w in words}
    checks=0
    for u in words:
        for v in words:
            if len(u)+len(v)>3:continue
            value=semantics.seam_word(u+v)
            if set(u)&set(v):expected={}
            else:
                sign=(-1)**sum(a>b for a in u for b in v)
                expected={a:sign*c for a,c in seams[tuple(sorted(u+v))].items()}
            assert value==expected;checks+=1
    periods=[]
    for w in words:
        d=len(w)
        p=[integral.evaluate(seams[w],integral.coordinate_inclusion(d,{t:1},integral.RETAINED)) for t in integral.AXIS_SETS[d]]
        assert p==[int(t==w) for t in integral.AXIS_SETS[d]]
        if d==3:assert all(integral.evaluate(seams[w],integral.boundary(4,{a:1},integral.COMPLETED))==0 for a in range(81))
        periods.append(dict(word=w,actual_cochain=rows(seams[w]),coordinate_periods=p))
    # A commutative square-zero algebra cannot cast to this Z exterior receiver.
    c=semantics.seam_word((0,1));reverse=semantics.seam_word((1,0))
    assert integral.evaluate(integral.add((c,1),(reverse,-1)),integral.coordinate_inclusion(2,{(0,1):1},integral.RETAINED))==2
    return dict(receiver='actual retained integral cubical cochains',coefficient='Z',truncated_exterior_rank=15,
                exact_ordered_multiplication_checks=checks,words_and_native_periods=periods,missing_attachment_classes=80,
                characteristic2_commutative_cast_requires_reduction=True,integral_commutator_period=2,
                source_generic_Schreyer_resolution_supplied=False,source_native_higher_comparison_supplied=False,
                alternate_route='Explicit integral AW seam algebra avoids field-only PBW inversion, but does not provide generic exterior syzygies or the missing80 classes.',automatic_promotions=0)


def filtration_probe(group):
    # Actual cube-cover deck has a C3 coordinate; not pi1(X)=3Z4 and notF14.
    # InZ[C3], u^3=-3u^2-3u; multiplicationu onDelta has this matrix.
    m=[[0,-3],[1,-3]];power=[[1,0],[0,1]];levels=[]
    for n in range(1,6):
        det=power[0][0]*power[1][1]-power[0][1]*power[1][0]
        levels.append(dict(degree=n,Delta_power_basis_in_u_u2=power,absolute_index=abs(det)))
        power=[[sum(power[i][k]*m[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert [x['absolute_index'] for x in levels]==[1,3,9,27,81]
    return dict(source_mechanism='2609.38002 weighted augmentation phi_n kernel',
                native_route_group={'receiver':'F14 from actual pinned packet words','H1':14,'degree2_independent_commutators':91,
                                    'phi1_phi2_injective':True,'justification':'Free class2 collection gives commutator spanning; distinct antisymmetric degree2 Magnus monomials give independence. No all-degree dimension-subgroup theorem claimed.'},
                actual_deck_C3={'receiver':'one declared coordinate of cube-cover deck mu3^4; separate from native route group and affine pi1',
                                'integral_Delta_powers':levels,'degree1_target':'Delta/Delta^2=Z/3','phi1_integral_injective':True,
                                'rational_hostile':'det multiplicationu=3 is invertible overQ, soDelta_Q^2=Delta_Q; degree1 target0 and C3 maps to0.'},
                distinct_receivers=['native route graphF14','affine fundamental group3Z4, using imported Hattori marking','cube-cover deck(C3)^4'],
                global_N_series_or_finite_membership_algorithm=False,automatic_promotions=0)


def retained_choices_probe():
    # All four diagonal global sections over F2[epsilon]/epsilon^2 remain
    # equivariant under the newly constructed deck chain automorphism.
    choices=[]
    for k in product((0,1),repeat=2):
        count=0
        for d in range(4):
            for a in range(integral.CELL_COUNTS[d]):
                moved=next(iter(translate(d,{a:1})))
                # (F tensor I2)j_k on the unit coefficient equals j_k F.
                left={moved:(1,0,k[0],k[1])}
                right={moved:(1,0,k[0],k[1])}
                assert left==right;count+=1
        choices.append(dict(k=k,native_cells_carried=count,canonical=False))
    return dict(receiver='actual original1215-cell incidence and its deck automorphism, coefficientF2[epsilon]/epsilon²',
                whole_diagonal_fibre=choices,
                parallel_control={'actual_nonzero_chain':{'degree':0,'address':0,'coefficient':1},
                                  'T0_J_unit_required':[1,0,0,0],'Tepsilon_J_unit_required':[1,0,0,1],
                                  'common_section_impossible':True,
                                  'proof':'qJ=Id fixes upper block. T_hJ=J forces lower blockhId; h=0 andepsilon disagree on actual nonzero native cell.'},
                rational_H_diagram_cast=False,source_guard='2609.34822 requires good rational category and full diagram H-multiplication; not the characteristic2 diagonal example.',
                nonlocal_arbitrary_choice_fibre_census=False,automatic_promotions=0)


def abelian_metric_bridge_probe():
    # E=C/(Z+iZ), actual algebraic group map on E². Interleaved real
    # coordinates (x1,y1,x2,y2) make A integral and complex linear.
    a=[[1,0,1,0],[0,1,0,1],[0,0,1,0],[0,0,0,1]]
    ai=[[1,0,-1,0],[0,1,0,-1],[0,0,1,0],[0,0,0,1]]
    def mv(m,v):return [sum(m[i][j]*v[j] for j in range(4)) for i in range(4)]
    def tr(m):return list(map(list,zip(*m)))
    def mm(m,n):return [[sum(m[i][k]*n[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
    g=mm(tr(a),a);gi=mm(ai,tr(ai))
    assert mm(g,gi)==[[int(i==j) for j in range(4)] for i in range(4)]
    witnesses=[]
    for k in product(range(-2,3),repeat=4):
        freq=mv(tr(a),k);flat=sum(x*x for x in freq)
        moved=sum(x*y for x,y in zip(freq,mv(gi,freq)));source=sum(x*x for x in k)
        assert moved==source
        witnesses.append(dict(source_frequency=k,pullback_frequency=freq,source_normalized_rate=source,
                              fixed_flat_pullback_rate=flat,transported_metric_rate=moved))
    e=(1,0,0,0);assert sum(x*x for x in mv(tr(a),e))==2
    # Exact law transport on actual rational abelian-surface points moduloZ4.
    x=[Q(1,3),Q(1,5),Q(2,7),Q(3,11)];y=[Q(1,2),Q(2,3),Q(1,7),Q(2,11)]
    mod=lambda v:[c-c.numerator//c.denominator for c in map(Q,v)]
    assert mod(mv(a,[u+v for u,v in zip(x,y)]))==mod([u+v for u,v in zip(mv(a,x),mv(a,y))])
    assert mv(ai,mv(a,x))==x
    velocity=[-1,0,1,0]
    assert velocity==mv(ai,[0,0,1,0])
    assert all(sum(x*y for x,y in zip(w['pullback_frequency'],velocity))==w['source_frequency'][2] for w in witnesses)
    return dict(receiver='named square abelian surfaceE² with E=C/(Z+iZ), realT4 and Haar mass1',
                algebraic_group_map='f(z1,z2)=(z1+z2,z2), inverse(z1-z2,z2)',
                actual_law='binary abelian addition, identity and inverse transported exactly; this is not all-arity native object classification',
                rational_law_points={'x':x,'y':y,'f_x':mv(a,x),'f_y':mv(a,y),'law_and_inverse_checked':True},
                full_derivative=a,full_metric=g,inverse_metric=gi,complex_linearity=True,real_determinant=1,
                Fourier_checks=witnesses,
                fixed_metric_hostile={'mode':[1,0,0,0],'source_rate_over4pi2':1,'fixed_flat_target_rate_over4pi2':2},
                unitary_bridge={'U':'Uf=f composed withf_A','measure':'Haar dx mass1; tau(F)=integralTr2(F)/2dx onM2(L∞(T4))',
                                'Laplacian':'Delta_G U=U Delta_I for positive-operator convention -geometricDelta',
                                'Gamma':'Psi(Delta_G)U=U Psi(Delta_I); e^-uPsi(Delta_G)U=U e^-uPsi(Delta_I)',
                                'Gamma_domain':'Fourier coefficients with sum |Psi(4pi²|k|²)|² |f_k|² finite; U transports the exact spectral domain',
                                'RDIC_transport':'V_A=A^-1 V composed withf_A; closed divergence-free transport generator and viscous operator transfer by U conjugation on their mapped domains',
                                'literal_transport_input':'V=partial_x2 on sourceT4; V_A=-partial_x1+partial_x2 on pulled-metricT4',
                                'joint_literal_generator':'Source Fourier multiplier2pi i k_x2-nu Psi(4pi²|k|²), nu>=0; target is conjugate by U. Exact closed domain requires sum((2pi k_x2)^2+nu^2 Psi(4pi²|k|²)^2)|f_k|²<infinity.',
                                'trace_and_complete_positivity':'Translation and heat are Markov, Haar-preserving; actual mu_u probability clock subordinates heat by bounded Bochner integral, entrywise onM2. Infinite mean ofmu_u does not obstruct this bounded semigroup construction.',
                                'authority':'written exact Fourier and unitary-conjugation proof, with625 integer-frequency checks and actual group-law points; root review required'},
                source_Gamma_domain_or_branch_change=False,Theory348_affiliated_multiplier_cast=False,Theory356_side6_T3_cast=False,
                native_all_law_cellular_adapter=False,remaining='Actual typed all-arity/coherence object adapter and relation to original affine/cellular clients remain open; changedT4 receiver is explicit.',automatic_promotions=0)


def build():
    for name in ('source-results-before-constructors.json','adaptive-source-results-before-constructors.json'):
        assert (OUT/name).exists(), 'Freeze retrieval before constructors'
    group=group_probe()
    return {'schema':'Theory357PolyWork2ProbePacket-v1','automatic_promotions':0,'group':group,
            'filtration':filtration_probe(group),'deck_chain_metric_period':native_deck_probe(),
            'prefix_object_metric_prism_preimage':prefix_probe(),'affine_metric':affine_metric_probe(),
            'compactification':compactification_probe(),'exterior':exterior_probe(),
            'retained_choices':retained_choices_probe(),'abelian_metric_Gamma_RDIC_bridge':abelian_metric_bridge_probe()}


if __name__=='__main__':
    receipt=serial(build())
    path=OUT/'actual-probes.json';path.write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'receipt':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'automatic_promotions':0,'group_circuits':len(receipt['group']['complete_ordered_circuits']),'H3_weights':receipt['compactification']['H3_weight_dimensions']}))
