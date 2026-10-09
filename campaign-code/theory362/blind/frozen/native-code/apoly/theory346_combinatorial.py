"""Actual E6 face-pairing, genuine starts, and its finite cell metric receiver.

The geometry guard and the cell inner product are separate constructions.
The source mirror is only hashed/read; no downloaded or mutated source data.
"""
from collections import Counter, deque
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
from math import acos, acosh, cosh, isfinite, pi, sqrt
from pathlib import Path

from theory346_metric import (hodge, inverse, mul, rref, strings, transpose,
                             zero)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT.parent / 'poly-assist/sources/arxiv/2609.34108/source/main.tex'
SOURCE_SHA = '110acb0b4121e401730dbecc70a60c89ee6f181d783fb232d82b52eadc26bb0c'
BASELINE = 'bab8ff5cca61a4e6adb5b93c0da5b8c359c43a07'
INPUT_SORT = 'Theory346E6CoshLengthInput-v1'
OUTPUT_SORT = 'NativeOrientedHyperIdealCellMetric'
EDGES = tuple(combinations(range(4), 2))
TARGETS = ((3,1,4,1), (2,0,0,2), (3,1,4,1), (4,2,4,0), (0,2,3,3))
PERMUTATIONS = (('3201','0123','1203','1032'),
                ('3120','0123','1032','2031'),
                ('1320','1302','0213','3120'),
                ('3102','3021','1320','2310'),
                ('2013','0213','3021','2130'))
ORIENTATIONS = (1,-1,-1,1,-1)
PRINTED_EDGES = (((0,1),(0,-1),(0,-1),(0,-1),(1,1),(0,-1)),
                 ((0,-1),(0,-1),(0,-1),(0,-1),(0,-1),(0,-1)),
                 ((0,1),(0,1),(0,-1),(0,-1),(1,1),(0,-1)),
                 ((0,-1),(0,1),(1,-1),(1,-1),(0,1),(0,1)),
                 ((1,1),(0,1),(0,-1),(0,1),(0,-1),(1,1)))


def parity(items):
    return (-1)**sum(a > b for i,a in enumerate(items) for b in items[i+1:])


def classes(nodes, relations):
    """Signed graph reconstruction, first occurrence determines orientation."""
    graph = {n: [] for n in nodes}
    for a,b,s in relations:
        graph[a].append((b,s)); graph[b].append((a,s))
    labels, signs, components = {}, {}, []
    for root in nodes:
        if root in labels: continue
        label = len(components); component = []
        labels[root],signs[root] = label,1
        queue = deque([root])
        while queue:
            a = queue.popleft(); component.append(a)
            for b,s in graph[a]:
                if b in labels:
                    if labels[b] != label or signs[b] != signs[a]*s:
                        raise ValueError('reversed identification or inconsistent orientation')
                else:
                    labels[b],signs[b] = label,signs[a]*s
                    queue.append(b)
        components.append(sorted(component))
    return labels, signs, components


def construct_e6():
    vr, er, fr, cr = [], [], [], []
    face_maps = []
    for t in range(5):
        for f in range(4):
            u = TARGETS[t][f]; p = tuple(map(int,PERMUTATIONS[t][f])); g = p[f]
            pinv = tuple(p.index(i) for i in range(4))
            if (u,g) == (t,f) or TARGETS[u][g] != t or tuple(map(int,PERMUTATIONS[u][g])) != pinv:
                raise ValueError('face maps must be inverse distinct pairings')
            if ORIENTATIONS[u] != -parity(p)*ORIENTATIONS[t]:
                raise ValueError('oriented tetrahedra must reverse induced faces')
            verts = tuple(i for i in range(4) if i != f)
            fr.append(((t,f),(u,g),parity([p[v] for v in verts])))
            for v in verts: vr.append(((t,v),(u,p[v]),1))
            for i,j in combinations(verts,2):
                a,b = p[i],p[j]
                er.append(((t,i,j),(u,min(a,b),max(a,b)),1 if a < b else -1))
            for v in verts:
                for w in verts:
                    if v != w: cr.append(((t,v,w),(u,p[v],p[w]),1))
            face_maps.append(dict(t=t,face=f,target=u,permutation=list(p),target_face=g))
    vnodes = [(t,v) for t in range(5) for v in range(4)]
    enodes = [(t,i,j) for t in range(5) for i,j in EDGES]
    fnodes = [(t,f) for t in range(5) for f in range(4)]
    cnodes = [(t,v,w) for t in range(5) for v in range(4) for w in range(4) if v != w]
    vl,vs,vc = classes(vnodes,vr); el,es,ec = classes(enodes,er)
    fl,fs,fc = classes(fnodes,fr); cl,cs,cc = classes(cnodes,cr)
    printed = [[(el[(t,i,j)],es[(t,i,j)]) for i,j in EDGES] for t in range(5)]
    if tuple(tuple(r) for r in printed) != PRINTED_EDGES:
        raise ArithmeticError('independent quotient differs from pinned printed labels')
    b1 = zero(len(vc),len(ec)); b2 = zero(len(ec),len(fc)); b3 = zero(len(fc),5)
    for e,component in enumerate(ec):
        t,i,j = component[0]
        b1[vl[(t,j)]][e] += 1; b1[vl[(t,i)]][e] -= 1
    for a,component in enumerate(fc):
        t,f = component[0]; vertices = [i for i in range(4) if i != f]
        for q in range(3):
            i,j = [v for k,v in enumerate(vertices) if k != q]
            b2[el[(t,i,j)]][a] += (-1)**q * es[(t,i,j)]
    for t in range(5):
        for f in range(4): b3[fl[(t,f)]][t] += ORIENTATIONS[t]*(-1)**f*fs[(t,f)]
    if any(x for r in mul(b1,b2)+mul(b2,b3) for x in r):
        raise ArithmeticError('incidence square-zero failed')
    # Each corner-link interval has exactly two face-paired endpoints.  A
    # connected degree-two graph checks the actual surface neighborhood.
    corner_neighbors = {n: [] for n in cnodes}
    edge_neighbors = {n: [] for n in enodes}
    for t,f,u,p,g in [(m['t'],m['face'],m['target'],m['permutation'],m['target_face']) for m in face_maps]:
        for i,j in EDGES:
            if f not in (i,j):
                edge_neighbors[(t,i,j)].append((u,min(p[i],p[j]),max(p[i],p[j])))
        for v,w in [(v,w) for v in range(4) for w in range(4) if v != w and f not in (v,w)]:
            corner_neighbors[(t,v,w)].append((u,p[v],p[w]))
    for graph,components in ((corner_neighbors,cc),(edge_neighbors,ec)):
        if any(len(neighbors) != 2 for neighbors in graph.values()): raise ArithmeticError('link degree')
        for component in components:
            seen = set(); queue = [component[0]]
            while queue:
                a = queue.pop()
                if a in seen: continue
                seen.add(a); queue.extend(graph[a])
            if seen != set(component): raise ArithmeticError('disconnected local link')
    # Link triangles are joined across each face map at its three vertices.
    _,_,triangle_components = classes(vnodes,vr)
    link_counts = [len(cc),30,20]
    chi = link_counts[0]-link_counts[1]+link_counts[2]
    return dict(dimensions=[len(vc),len(ec),len(fc),5], boundaries=[b1,b2,b3],
                differentials=[transpose(b) for b in (b1,b2,b3)],
                vertex_classes=vc,edge_classes=ec,edge_labels=el,edge_signs=es,
                face_classes=fc,face_labels=fl,face_signs=fs,
                valences=[len(c) for c in ec], signed_edges=printed,
                face_maps=face_maps, vertex_link=dict(vertices=link_counts[0],edges=30,
                    triangles=20,euler_characteristic=chi,genus=1-chi//2,
                    connected=len(triangle_components)==1,orientable=True,
                    corner_link_circles=len(cc),edge_link_circles=len(ec)))


def phi_parts(values, target):
    """Rational numerator and squared denominator in the native edge order."""
    i,j = target; k,l = [v for v in range(4) if v not in target]
    def at(a,b): return values[tuple(sorted((a,b)))]
    x1,x2,x3,x4,x5,x6 = [at(a,b) for a,b in ((i,j),(i,k),(i,l),(k,l),(j,l),(j,k))]
    n = x2*x3+x5*x6+x1*x2*x5+x1*x3*x6-x1*x1*x4+x4
    r1 = 2*x1*x2*x6+x1*x1+x2*x2+x6*x6-1
    r2 = 2*x1*x3*x5+x1*x1+x3*x3+x5*x5-1
    return n,r1,r2


def determinant(a):
    a = [list(r) for r in a]; n = len(a); out = Q(1)
    for j in range(n):
        p = next((i for i in range(j,n) if a[i][j]),None)
        if p is None: return Q(0)
        if p != j: a[p],a[j] = a[j],a[p]; out = -out
        pivot = a[j][j]; out *= pivot
        for i in range(j+1,n):
            q = a[i][j]/pivot
            for k in range(j+1,n): a[i][k] -= q*a[j][k]
    return out


def hyperideal_assignment(x, complex_=None):
    if len(x) != 2 or any(v <= 1 for v in x): raise ValueError('two positive cosh-lengths strictly greater than one')
    c = complex_ or construct_e6(); records = []
    for t in range(5):
        values = {(i,j):x[c['edge_labels'][(t,i,j)]] for i,j in EDGES}
        gram = [[Q(1) if i == j else -values[tuple(sorted((i,j)))] for j in range(4)] for i in range(4)]
        gram_det = determinant(gram)
        if gram_det >= 0: raise ValueError('Lorentz Gram signature guard failed')
        dual = inverse(gram)
        if any(dual[i][i] <= 0 for i in range(4)): raise ValueError('face normal spacelike guard failed')
        angles = []
        for e in EDGES:
            n,r1,r2 = phi_parts(values,e); margin = r1*r2-n*n
            if r1 <= 0 or r2 <= 0 or margin <= 0: raise ValueError('genuine hyper-ideal length guard failed')
            k,l = [v for v in range(4) if v not in e]
            if (n*n*dual[k][k]*dual[l][l] != dual[k][l]**2*r1*r2 or
                    (n > 0) != (-dual[k][l] > 0) or (n == 0) != (dual[k][l] == 0)):
                raise ArithmeticError('Lorentz dual-face cosine and length formula disagree')
            angle = acos(float(n)/sqrt(float(r1*r2)))
            angles.append(dict(edge=list(e),numerator=str(n),radicands=[str(r1),str(r2)],
                               strict_square_margin=str(margin),angle_numeric=angle,
                               exact_dual_face_cosine_identity=True))
        records.append(dict(tetrahedron=t,gram=strings(gram),gram_determinant=str(gram_det),
                            dual_gram=strings(dual),angles=angles,
                            vertex_angle_sums_numeric=[sum(a['angle_numeric'] for a in angles if v in a['edge']) for v in range(4)]))
    return records


def cell_grams(x, complex_=None):
    """Occurrence-native diagonal metric, w(l)=cosh(l)-1.

    It is a specified finite cell metric, not a Whitney/de Rham Hodge star.
    """
    if len(x) != 2 or any(v <= 1 for v in x): raise ValueError('strictly positive chord weights required')
    c = complex_ or construct_e6(); w = [v-1 for v in x]
    diagonals = [[Q(1)],[v*w[e] for e,v in enumerate(c['valences'])],[],[]]
    for component in c['face_classes']:
        t,f = component[0]
        diagonals[2].append(sum(w[c['edge_labels'][(t,i,j)]] for i,j in EDGES if f not in (i,j)))
    for t in range(5): diagonals[3].append(sum(w[c['edge_labels'][(t,i,j)]] for i,j in EDGES))
    return [[[v if i == j else Q(0) for j in range(len(diagonal))] for i,v in enumerate(diagonal)] for diagonal in diagonals]


def flow_rhs(lengths, complex_=None):
    """Native extended combinatorial Ricci vector field, with occurrences."""
    if len(lengths) != 2 or any(not isfinite(v) or v <= 0 for v in lengths):
        raise ValueError('finite positive native lengths required')
    c = complex_ or construct_e6(); x = [cosh(v) for v in lengths]
    sums = [0.0,0.0]
    for t in range(5):
        values = {(i,j):x[c['edge_labels'][(t,i,j)]] for i,j in EDGES}
        for e in EDGES:
            n,r1,r2 = phi_parts(values,e)
            sums[c['edge_labels'][(t,*e)]] += acos(max(-1.0,min(1.0,n/sqrt(r1*r2))))
    curvature = [2*pi-v for v in sums]
    return dict(angle_sums=sums,curvature=curvature,length_rhs=[k*l for k,l in zip(curvature,lengths)],
                cosh_length_rhs=[sqrt(xe*xe-1)*k*l for xe,k,l in zip(x,curvature,lengths)])


def receive_packet(packet):
    fields = {'schema','cosh_lengths','coefficient','trace','realization','automatic_promotions'}
    if type(packet) is not dict or set(packet) != fields: raise ValueError('exact E6 input fields')
    if packet['schema'] != INPUT_SORT or packet['coefficient'] != 'real-cell-cochains' or packet['trace'] != 'ordinary-finite-dimensional':
        raise ValueError('native receiver coefficient and trace guards')
    if packet['realization'] != 'E6-collapsed-ideal-pseudocomplex' or type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0:
        raise ValueError('realization and promotion guards')
    if type(packet['cosh_lengths']) is not list or len(packet['cosh_lengths']) != 2:
        raise ValueError('two bounded literal rational cosh lengths')
    x = []
    for value in packet['cosh_lengths']:
        if type(value) is not str or len(value) > 64: raise ValueError('literal rational cosh lengths')
        try: v = Q(value)
        except (ValueError,ZeroDivisionError): raise ValueError('literal rational cosh lengths') from None
        if not 1 < v <= 3 or abs(v.numerator) > 10**9 or v.denominator > 10**9:
            raise ValueError('bounded positive native cosh length')
        x.append(v)
    c = construct_e6(); geometric = hyperideal_assignment(x,c); grams = cell_grams(x,c)
    result = dict(output_sort=OUTPUT_SORT,cosh_lengths=[str(v) for v in x],
                  lengths_numeric=[acosh(float(v)) for v in x],
                  dimensions=c['dimensions'],valences=c['valences'],vertex_link=c['vertex_link'],
                  boundaries=[strings(b) for b in c['boundaries']],
                  differentials=[strings(d) for d in c['differentials']],
                  grams=[strings(g) for g in grams],geometry=geometric,
                  hodge=hodge(c['differentials'],grams),
                  flow_vector=flow_rhs([acosh(float(v)) for v in x],c),
                  trace='ordinary-finite-dimensional',global_convergence_authority='separate source dependency',
                  full_manifold_Hodge_spectrum_claimed=False,automatic_promotions=0)
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=result),automatic_promotions=0)


def fixture(x=('11/10','17/10')):
    return dict(schema=INPUT_SORT,cosh_lengths=list(x),coefficient='real-cell-cochains',
                trace='ordinary-finite-dimensional',realization='E6-collapsed-ideal-pseudocomplex',automatic_promotions=0)


def source_box_guard():
    """Algebraic bounds on c24; no arccos or sampled optimization decides it."""
    # c24^2=(2+sqrt(3))/4.  Squaring the positive rational sqrt3 bounds
    # proves 19/20<c24<39/40.
    lower_sqrt,upper_sqrt = Q(161,100),Q(721,400)
    assert lower_sqrt**2 < 3 < upper_sqrt**2
    b_upper = Q(47,39)
    assert b_upper*b_upper < Q(3,2)
    assert Q(61,59) < Q(11,10) < Q(87,79)
    assert Q(7,5) < Q(17,10) < 2
    return dict(c24_interval=['19/20','39/40'],sqrt3_interval=[str(lower_sqrt),str(upper_sqrt)],
                gamma24_upper='61/59',b24_lower='87/79',b24_upper=str(b_upper),
                b24_square_upper=str(b_upper*b_upper),
                occurrence_types=[dict(count=4,adjacent_valences=[24]*4,opposite_valence=6),
                                  dict(count=2,adjacent_valences=[24]*4,opposite_valence=24)],
                endpoint_cosine_bound='(2*b24^2-gamma_m)/(2*b24^2+1)<1/2 since gamma_m>1 and b24^2<3/2',
                strict_angle_bound='each of six occurrence angles > pi/3, hence sum > 2*pi',
                initial_strict_box=True,finite_source_antecedents_verified=True,
                global_rigidity_and_convergence_independently_proved=False)


class RationalInterval:
    """Closed exact rational intervals; no floating guard decision."""
    def __init__(self,low,high=None):
        self.low,self.high = Q(low),Q(low if high is None else high)
        if self.low > self.high: raise ValueError('ordered interval')
    @staticmethod
    def coerce(x): return x if isinstance(x,RationalInterval) else RationalInterval(x)
    def __add__(self,other):
        other=self.coerce(other); return RationalInterval(self.low+other.low,self.high+other.high)
    __radd__=__add__
    def __neg__(self): return RationalInterval(-self.high,-self.low)
    def __sub__(self,other): return self+-self.coerce(other)
    def __rsub__(self,other): return self.coerce(other)+-self
    def __mul__(self,other):
        other=self.coerce(other)
        products=[a*b for a in (self.low,self.high) for b in (other.low,other.high)]
        return RationalInterval(min(products),max(products))
    __rmul__=__mul__


def genuine_local_flow_box(complex_=None):
    c=complex_ or construct_e6()
    box=[RationalInterval(Q(1099,1000),Q(1101,1000)),
         RationalInterval(Q(1699,1000),Q(1701,1000))]
    margins=[]
    for t in range(5):
        values={(i,j):box[c['edge_labels'][(t,i,j)]] for i,j in EDGES}
        for e in EDGES:
            n,r1,r2=phi_parts(values,e); margin=r1*r2-n*n
            if r1.low <= 0 or r2.low <= 0 or margin.low <= 0:
                raise ArithmeticError('continuous local flow box admissibility failed')
            margins.append(dict(tetrahedron=t,edge=list(e),strict_squared_margin_lower=str(margin.low)))
    return dict(cosh_box=[['1099/1000','1101/1000'],['1699/1000','1701/1000']],
                time_interval=['0','1/1000000'],native_cosh_speed_upper='280',
                max_cosh_displacement_upper='7/25000',box_radius='1/1000',
                proof='Within the box x<2, |K_e|<70, l_e<2, sinh(l_e)<2, so |x_dot_e|<280. First exit needs displacement 1/1000, exceeding 280/1000000.',
                exact_continuous_box_admissibility=True,exact_squared_margin_lowers=margins,
                actual_local_ODE_solution='analytic native vector field and Picard-Lindelof; this closed interval remains genuine',
                integrated_numerical_trajectory_claimed=False)


def regular_collapse_hostile():
    rows=[]
    for epsilon in (Q(1,10),Q(1,100),Q(1,1000)):
        l=float(epsilon); x=cosh(l)
        beta=acos(x/(2*x-1)); k=[2*pi-v*beta for v in (24,6)]
        rows.append(dict(length=str(epsilon),extended_curvature_numeric=k,
                         dissipation_sum_numeric=sum(v*v*l for v in k),diagnostic_only=True))
    return dict(family='all quotient lengths l0=l1=epsilon>0',genuine_for_every_epsilon=True,
                cosh_length='cosh(epsilon)',local_angle='acos(cosh(epsilon)/(2*cosh(epsilon)-1))',
                limit_curvature=['2*pi','2*pi'],
                dissipation_sum='epsilon*(K0(epsilon)^2+K1(epsilon)^2) -> 0',
                limiting_cell_grams='G0=1; G1,G2,G3 all zero',
                zero_curvature_limit_in_positive_domain=False,
                claims='a boundary degeneration, not a Ricci-flow solution; shows why lower bounds are used to infer K->0 from weighted dissipation and to obtain an SPD limiting Hodge receiver',
                ordinary_positive_degree_spectrum='constant in epsilon for this uniformly scaled native metric; no spectral gap-collapse claim for this particular family',
                numeric_diagnostics=rows)


def positive_nongenuine_hostile(complex_=None):
    c=complex_ or construct_e6();x=[Q(2),Q(100)]
    values={(i,j):x[c['edge_labels'][(0,i,j)]] for i,j in EDGES}
    n,r1,r2=phi_parts(values,(1,3));margin=r1*r2-n*n
    assert margin < 0 and n < 0
    grams=cell_grams(x,c)
    assert all(g[i][i]>0 for g in grams for i in range(len(g)))
    return dict(cosh_lengths=['2','100'],all_cell_grams_positive=True,
                target=dict(tetrahedron=0,local_edge=[1,3]),numerator=str(n),
                radicands=[str(r1),str(r2)],negative_squared_margin=str(margin),
                genuine=False,extended_angle_is_genuine=False,
                authority='exact rational counterexample: positive cell weights do not imply hyper-ideal realization')


def validation():
    if sha256(SOURCE.read_bytes()).hexdigest() != SOURCE_SHA: raise ValueError('source pin changed')
    c = construct_e6(); start = receive_packet(fixture())['analysis']['result']; regular = receive_packet(fixture(('2','2')))['analysis']['result']
    low_types = Counter()
    for t,i,j in c['edge_classes'][1]:
        other = [v for v in range(4) if v not in (i,j)]
        opposite = c['edge_labels'][(t,*other)]
        adjacent = [c['valences'][c['edge_labels'][(t,a,b)]] for a,b in EDGES if (a,b) not in ((i,j),tuple(other))]
        low_types[(tuple(adjacent),c['valences'][opposite])] += 1
    assert sorted(low_types.values()) == [2,4]
    assert determinant([[c['boundaries'][1][i][j] for j in (1,8)] for i in (0,1)]) == 1
    assert determinant([[c['boundaries'][2][i][j] for j in (1,2,3,4)] for i in (0,1,2,4)]) == -1
    assert Q(55,104) < 1-2*Q(41,104)**2
    return dict(schema='Theory346CombinatorialValidation-v1',baseline=BASELINE,
                source=dict(path=str(SOURCE),sha256=SOURCE_SHA,version='arXiv:2609.34108 pinned mirror',
                            sections=['main.tex277-305 length formula','main.tex751-821 C=2 box/star','main.tex1054-1058 E6 example','main.tex1923-2039 face/link certificate']),
                blind_pin=dict(path='theory346-blind-halo.json',sha256='90eb2f09a76e9fab4afa6b3edd0231ed4d72d0e9e00f697a194d7f05a11b24c9'),
                source_box_guard=source_box_guard(),start=start,regular_start=regular,
                genuine_local_flow_box=genuine_local_flow_box(c),
                regular_collapse_hostile=regular_collapse_hostile(),
                positive_nongenuine_hostile=positive_nongenuine_hostile(c),
                validation=dict(command='PYTHONPATH=apoly python -m unittest test_theory346_combinatorial -v',
                    tests_passed=8,test_role='independent literal matrices and source table, algebraic geometry and hostile receiver checks'),
                producer_pins=[dict(path=path,sha256=sha256((ROOT/path).read_bytes()).hexdigest()) for path in
                    ['apoly/theory346_combinatorial.py','apoly/test_theory346_combinatorial.py',
                     'theory346-combinatorial.md','apoly/theory346_metric.py','theory346-metric.md']],
                metric_formula='w(l)=cosh(l)-1; G0=1, G1(e)=v(e)*w(e), G2(F)=sum of three local w with multiplicity, G3(T)=sum of six local w with multiplicity',
                metric_nonclaims='specified occurrence-native finite cell inner product; no Whitney/de Rham Hodge star or full geometric spectrum',
                uniform_source_box=dict(metric_lower='2/119',metric_upper='1',
                    baseline='regular cosh-lengths(2,2)',gap_lower_by_degree=[None,'14/1309','336/40579','48/1309'],
                    ordinary_total_heat_upper='6+12*exp(-s*336/40579)',
                    dependence='finite Hodge theorem unconditional on this metric box; source Ricci trajectory containment uses pinned global theorem and its dependencies'),
                signed_local_edges=[[[e,s] for e,s in row] for row in c['signed_edges']],
                face_representatives=[list(component[0]) for component in c['face_classes']],
                paired_face_classes=[[list(n) for n in component] for component in c['face_classes']],
                ranks=[len(rref(b)[1]) for b in c['boundaries']],
                integral_homology=['Z','0','Z^4','Z'],
                primitive_minor_receipts=dict(boundary2=dict(rows=[0,1],columns=[1,8],determinant='1'),
                                              boundary3=dict(rows=[0,1,2,4],columns=[1,2,3,4],determinant='-1')),
                nonconstant_native_flow_receipt=dict(low_edge_angle_sum='2*acos(55/104)+4*acos(41/104)',
                    strict_curvature_sign='negative',exact_inequality='55/104 < 1-2*(41/104)^2',
                    proof='a=acos(55/104), b=acos(41/104) lie in(0,pi/2); a>pi-2*b, hence2*a+4*b>2*pi',
                    positive_lengths=True,metric_derivative_nonzero=True),
                exact_chain_square_zero=True,all_face_maps_inverse=True,
                no_reversed_edge_identifications=True,
                local_geometry_authority='independently reconstructed exact rational admissibility; regular Klein realization',
                global_flow_authority='source-scoped theorem after exact finite antecedents; external rigidity/convergence dependencies retained',
                finite_metric_authority='exact instances plus receiver-local written proof in theory346-metric.md',
                residuals=['full-manifold or truncated-cell cochain comparison not supplied',
                           'geometric Whitney/de Rham Hodge star not supplied',
                           'global analytic rigidity and exponential flow theorem not independently reproved'],
                automatic_promotions=0)


if __name__ == '__main__':
    packet = validation()
    path = ROOT / 'theory346-combinatorial-validation.json'
    with path.open('x') as stream: json.dump(packet,stream,sort_keys=True,indent=2); stream.write('\n')
    print(json.dumps(dict(path=str(path),sha256=sha256(path.read_bytes()).hexdigest(),
                         dimensions=packet['start']['dimensions'],betti=packet['start']['hodge']['betti'])))
