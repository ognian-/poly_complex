"""Seven literal component probes; not a full fluid/Turing compiler.

Generic two-letter prefix boxes use base5. They are not silently identified
with the tagged alphabet of the source's fixed universal machine. Exact
affine/chain checks accompany separately written smooth-core arguments.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
import json

INPUT_SORT = 'Theory356ComputationComponentInput'
OUTPUT_SORT = 'Theory356ComputationComponentConstruction'
SCHEMA = 'Theory356ComputationComponentInput-v1'
MODES = ('eml-affine-jet', 'rdic-normalized-core', 'poly-oriented-box',
         'object-retained-transition', 'fold-full-tail-history',
         'compiler-volume-transport', 'work2-prism-chain')
CONTEXT = 'generic-prefix-port-not-compiled-universal-machine'


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError('canonical exact rational string')
    try:
        result = Q(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('canonical exact rational string') from None
    if str(result) != value or max(abs(result.numerator).bit_length(), result.denominator.bit_length()) > 32:
        raise ValueError('canonical exact rational within32bits')
    return result


def serial(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, dict):
        return {k: serial(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [serial(v) for v in value]
    return value


def fixture(mode='fold-full-tail-history'):
    return dict(schema=SCHEMA, mode=mode, tail=['1/2']*3, coefficient='Z chains; Q vertices',
                context=CONTEXT, precision='exact-rational-finite-port', automatic_promotions=0)


def validate(packet):
    example = fixture()
    if type(packet) is not dict or set(packet) != set(example):
        raise ValueError('literal component input fields; stronger claims require another receiver')
    for key in ('schema', 'coefficient', 'context', 'precision'):
        if packet[key] != example[key]:
            raise ValueError('changed ' + key + ' needs another guarded receiver')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0:
        raise ValueError('automatic_promotions=0 exactly')
    if packet['mode'] not in MODES:
        raise ValueError('one of seven separate component modes')
    if type(packet['tail']) is not list or len(packet['tail']) != 3:
        raise ValueError('three independent full-box tails')
    tail = tuple(rational(v) for v in packet['tail'])
    if any(not 0 <= v <= 1 for v in tail):
        raise ValueError('each full-box tail lies in[0,1]')
    return tail


def source(digit, tail):
    return ((Q(digit)+tail[0])/5, tail[1], tail[2])


def affine(digit, point):
    x,y,z = point
    return (5*x-digit, y, (z+digit)/5)


def inverse(digit, point):
    x,y,z = point
    return ((x+digit)/5, y, 5*z-digit)


def recover_digit(point):
    z = point[2]
    found = [a for a in (1,3) if Q(a,5) <= z <= Q(a+1,5)]
    if len(found) != 1:
        raise ValueError('point not in a unique full history target box')
    return found[0]


def parity(order):
    return -1 if sum(order[i]>order[j] for i in range(len(order)) for j in range(i+1,len(order)))%2 else 1


def simplex(vertices):
    vertices = tuple(tuple(Q(x) for x in v) for v in vertices)
    if len(set(vertices)) != len(vertices):
        return None, 0
    order = sorted(range(len(vertices)), key=vertices.__getitem__)
    return tuple(vertices[i] for i in order), parity(order)


def add_term(chain, vertices, coefficient):
    key, sign = simplex(vertices)
    if key is not None:
        chain[key] += coefficient*sign


def clean(chain):
    return {k:v for k,v in chain.items() if v}


def boundary(chain):
    out = defaultdict(int)
    for vertices, coefficient in chain.items():
        for i in range(len(vertices)):
            add_term(out, vertices[:i]+vertices[i+1:], coefficient*(-1)**i)
    return clean(out)


def combine(*terms):
    out = defaultdict(int)
    for scale, chain in terms:
        for key, coefficient in chain.items():
            out[key] += scale*coefficient
    return clean(out)


def image(chain, digit=1):
    out = defaultdict(int)
    for vertices, coefficient in chain.items():
        add_term(out, [affine(digit,v) for v in vertices], coefficient)
    return clean(out)


def cube(digit=1):
    out = defaultdict(int)
    for axes in permutations(range(3)):
        p=[0,0,0]; vertices=[source(digit,p)]
        for axis in axes:
            p[axis]=1; vertices.append(source(digit,p))
        add_term(out, vertices, parity(axes))
    return clean(out)


def prism(chain, digit=1):
    """Endpoint affine prism; not the source exponential incompressible path."""
    out = defaultdict(int)
    for vertices, coefficient in chain.items():
        top = [affine(digit,v) for v in vertices]
        for i in range(len(vertices)):
            add_term(out, list(vertices[:i+1])+top[i:], coefficient*(-1)**i)
    return clean(out)


def encoded_chain(chain):
    return [{'coefficient':v, 'vertices':serial(k)} for k,v in sorted(chain.items())]


def integrate_top_form(chain, x_weight=False):
    total=Q(0)
    for vertices, coefficient in chain.items():
        if len(vertices)!=4: raise ValueError('top form requires degree3 affine simplex')
        a,b,c=[[vertices[j][i]-vertices[0][i] for i in range(3)] for j in (1,2,3)]
        det=a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
        weight=sum(v[0] for v in vertices)/4 if x_weight else Q(1)
        total+=coefficient*det*weight/6
    return total


@lru_cache(None)
def eml_receipt():
    import sys
    from pathlib import Path
    # Existing EML macros form a package with relative imports.
    root = str(Path(__file__).resolve().parents[1])
    if root not in sys.path: sys.path.insert(0, root)
    from apoly import eml_safe_compiler as old
    from hashlib import sha256
    one=old.eml_one(); two=old.A(one,one); four=old.A(two,two); five=old.A(four,one)
    roots=[old.A(old.M_opt(five,old.eml_variable('X')),old.N(one)),
           old.eml_variable('Y'),old.M_opt(old.A(old.eml_variable('t'),one),old.R(five))]
    nodes=[]; addresses={}; identities={}
    def visit(term):
        if id(term) in identities: return identities[id(term)]
        if type(term) is old.EmlOne: key=('one',)
        elif type(term) is old.EmlVariable: key=('variable',term.name)
        elif type(term) is old.EmlNode: key=('E',visit(term.left),visit(term.right))
        else: raise ValueError('literal pure EML node required')
        if key not in addresses: addresses[key]=len(nodes);nodes.append(list(key))
        identities[id(term)]=addresses[key]
        return addresses[key]
    outputs=[visit(term) for term in roots]
    dag=dict(nodes=nodes,outputs=outputs,domain='all real X,Y,t; strict internal logarithm guards')
    raw=json.dumps(dag,sort_keys=True,separators=(',',':')).encode()
    return dict(dag=dag,dag_sha256=sha256(raw).hexdigest(),
                fixed_affine_probe_point=['3/10','1/2','1/2'],exact_values=['1/2','1/2','3/10'],node_count=len(nodes),
                evaluation_scope='macro-certified global affine identity; raw E-node Hessian expansion interrupted, not counted as a pass',
                proof='env-lean/EnvLean/Theory356.lean: global strict domains and affine macro evaluations',
                raw_gate_by_gate_jet_execution_completed=False,
                jacobian=[['5','0','0'],['0','1','0'],['0','0','1/5']],
                hessians=[[[0]*3 for _ in range(3)] for _ in range(3)],
                numeric_stability_claimed=False,flat_cutoff_port=False)


def construct(packet):
    tail=validate(packet)
    mode=packet['mode']
    points=[source(a,tail) for a in (1,3)]
    targets=[affine(a,p) for a,p in zip((1,3),points)]
    for a,p,t in zip((1,3),points,targets):
        assert inverse(a,t)==p and recover_digit(t)==a
    C=cube(); dC=boundary(C)
    assert not boundary(dC)
    out=dict(schema='Theory356ComputationComponentConstruction-v1',mode=mode,
             authority='literal exact component plus separately written receiver-local proof',
             automatic_promotions=0,context=CONTEXT,base=5,alphabet_digits=[1,3],
             source=serial(points),target=serial(targets),diagonal=['5','1','1/5'],determinant='1',
             arbitrary_full_tail_identity='inverse_a(F_a(x,y,z))=(x,y,z)',
             native_original_poly_realization=False,full_fluid_turing_compiler=False,
             uniform_unbounded_tape_noise_margin=False,algebraic_hodge_correspondence=False)
    if mode=='eml-affine-jet':
        out['eml']=deepcopy(eml_receipt())
        out['branch_target_coordinates']=serial(targets[0])
    elif mode=='rdic-normalized-core':
        out['rdic']=dict(carrier='M2(Linf(T3_side6,dx/216))',trace='integral Tr2(B)/2 dx/216',
            vector_potential='A=(0,-log(5)*(x0-1/4)*(x2-1/4),0)',
            localization='curl(chi*A), chi=1 on[-1,2]^3, compact support inside(-3,3)^3',
            common_core='smooth periodic matrix-valued functions',
            viscosity_guard='nu>=0, strict positive viscosity when applying the source fluid result',
            transport='tau(f* Dg)=-tau((Df)* g)',heat='tau(f* nu Delta f)=-nu sum_j tau((partial_j f)*partial_j f)',
            closure='measure-preserving smooth-flow unitary group generator; written proof separate',
            periodic_weight='w=exp(sin(pi*x0/3))/Z',
            weighted_defect_at_origin='div(w U)/w = -pi*log(5)/12',
            original_diffuse_gamma_domain_bridge=False,entropy_or_RDIC_theorem=False)
    elif mode=='poly-oriented-box':
        Fc=image(C)
        assert boundary(Fc)==image(dC)
        out['poly']=dict(carrier='new oriented affine simplex chain complex on rational R3 points',
            source_chain=encoded_chain(C),target_chain=encoded_chain(Fc),
            boundary=encoded_chain(dC),boundary_commutation=True,
            source_tetrahedra=len(C),boundary_triangles=len(dC),integral_chain_coefficients=True,
            original_C4_added=False,original_rank84_claim=False)
    elif mode=='object-retained-transition':
        records=[dict(geometric_dimension=3,coordinate_arity=3,chain_degree=3,
                 source_prefixes=[[a],[],[]],target_prefixes=[[],[],[a]],
                 rule_occurrence='r'+str(i),history_letter=a,coefficient='Q coordinates/Z chains',
                 diagonal=['5','1','1/5'],offsets=[str(-a),'0',str(Q(a,5))]) for i,a in enumerate((1,3))]
        assert records[0]['geometric_dimension']==records[1]['geometric_dimension'] and records[0]!=records[1]
        out['objects']=records
        out['dimension_only_identification_rejected']=True
    elif mode=='fold-full-tail-history':
        assert targets[0][:2]==targets[1][:2] and targets[0]!=targets[1]
        out['fold']=dict(work_only_projection_collision=serial(targets[0][:2]),
                        distinct_retained_history_coordinates=serial([t[2] for t in targets]),
                        full_domain_inverse=True,source_boxes_disjoint=True,target_boxes_disjoint=True,
                        exact_history_gap='1/5',history_scale_after_n_steps='5^(-n)',
                        independent_tails=True,initialized_orbit_only=False,parallel_choice_resolved=False)
    elif mode=='compiler-volume-transport':
        out['source']=serial([points[0]])
        out['target']=serial([targets[0]])
        out['compiler']=dict(scope='one whole source box; not a simultaneous two-box routing program',
            compiler_branch_digit=1,center=['1/4','0','1/4'],
            path='(1/4+5^theta*(x0-1/4), x1, 1/4+5^(-theta)*(x2-1/4))',
            smooth_time='theta=integral beta, beta>=0 flat supported in(0,1), integral beta=1',
            velocity='beta curl(chi*A), A=(0,-log(5)*(x0-1/4)*(x2-1/4),0)',
            whole_box_neighborhood=True,localized_flow_compact_support=True,
            source_and_target_each_disjoint=True,cross_family_overlap_allowed=True,
            all_path_points_within_localization_plateau=True,path_jacobian_determinant='1',
            straight_interpolation_midpoint_determinant='9/5',
            literal_force_or_universal_machine_constructed=False,algebraic_correspondence=False)
    else:
        PC=prism(C); PdC=prism(dC); endpoint=combine((1,image(C)),(-1,C))
        residual=combine((1,boundary(PC)),(1,PdC),(-1,endpoint))
        assert not residual
        missing_sides=combine((1,boundary(PC)),(-1,endpoint))
        assert missing_sides
        assert all(type(v) is int for chain in (C,PC,PdC) for v in chain.values())
        assert integrate_top_form(C)==integrate_top_form(image(C))==Q(1,5)
        period_defect=integrate_top_form(image(C),True)-integrate_top_form(C,True)
        assert period_defect==integrate_top_form(PdC,True)==Q(1,25)
        out['work2']=dict(carrier='new endpoint affine simplex chain complex; not original C4=0 receiver',
            C=encoded_chain(C),prism_C=encoded_chain(PC),prism_boundary_C=encoded_chain(PdC),
            identity='boundary P(C)+P(boundary C)=F#C-C',identity_residual=[],
            side_omission_residual=encoded_chain(missing_sides),integral_coefficients=True,
            chain_l1_norms=dict(C=sum(map(abs,C.values())),P_C=sum(map(abs,PC.values())),P_dC=sum(map(abs,PdC.values()))),
            endpoint_volume='1/5',volume_period_preserved=True,closed_cycle_required_for_general_closed_form_period=True,
            closed_form_hostile=dict(form='x0 dx0 wedge dx1 wedge dx2',
                source_integral='3/50',target_integral='1/10',side_prism_integral='1/25',period_defect='1/25'),
            affine_prism_is_source_incompressible_path=False,original_C4_added=False,
            original_nonuniform_radius=False,general_higher_filler=False)
    return out


def receive_packet(packet):
    result=construct(packet)
    result['output_sort']=OUTPUT_SORT
    return {'accepted':True,'analysis':{'input':deepcopy(packet),'result':result},'automatic_promotions':0}


if __name__=='__main__':
    print(json.dumps(construct(fixture()),sort_keys=True,indent=2))
