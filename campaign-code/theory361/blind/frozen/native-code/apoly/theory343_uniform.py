"""Finite R_B transport and section-torsor receiver, not natural choice."""
from copy import deepcopy
import theory342_uniform as old
from theory316_services import literal

BASELINE = '384ff2f444a2b35aecf5aff5aaba4991aaaea181'
FOUNDATION = 'f15b1c50c'
SCHEMA = 'Theory343ModuleTransportInput-v1'
MODES = ('isomorphism-transport', 'section-torsor', 'truncation-separator', 'square-zero-lift')
INPUT_SORT = 'PrincipalPartTransportInput'
OUTPUT_SORT = 'NativePrincipalPartTransport'

def zero(rows, cols, B):
    return [[[0]*B for _ in range(cols)] for _ in range(rows)]

def add(A, C, ell):
    return [[old.parent.add(a, c, ell) for a, c in zip(row, other)]
            for row, other in zip(A, C)]

def neg(A, ell):
    return [[old.parent.neg(a, ell) for a in row] for row in A]

def mul(A, C, ell, B):
    return old.ring_product(A, C, ell, B)

def square_zero_product(a, b, ell, B):
    """Pointed R_B plus M product; first entry is the base-ring coefficient."""
    if len(a) != len(b) or len(a) < 2:
        raise ValueError('same pointed square-zero module shape required')
    product = old.parent.mul(a[0], b[0], ell)
    return [product]+[old.parent.add(old.parent.mul(a[0], n, ell),
        old.parent.mul(b[0], m, ell), ell) for m,n in zip(a[1:],b[1:])]

def square_zero_map(A, a, ell, B):
    if len(a) != len(A[0])+1:
        raise ValueError('pointed square-zero map source shape')
    return [deepcopy(a[0])]+[r[0] for r in mul(A, [[v] for v in a[1:]], ell, B)]

def fingerprint(D, ell, B):
    m, n = len(D), len(D[0])
    normal = old.smith(D, ell, B, n)
    vals = normal['nonzero_valuations']; r = len(vals)
    return {'kernel_lengths': sorted([a for a in vals if a]+[B]*(n-r)),
            'image_lengths': sorted(B-a for a in vals),
            'cokernel_lengths': sorted([a for a in vals if a]+[B]*(m-r)),
            'pivot_valuations': vals, 'normal': normal}

def section(D, ell, B):
    f = fingerprint(D, ell, B); vals = f['pivot_valuations']
    if any(vals):
        return None, f
    m, n, r = len(D), len(D[0]), len(vals)
    J = zero(n, m, B)
    for j in range(r):
        J[j][j][0] = 1
    S = mul(mul(f['normal']['V'], J, ell, B), f['normal']['U'], ell, B)
    if mul(mul(D, S, ell, B), D, ell, B) != D:
        raise ArithmeticError('constructed image section DSD=D')
    return S, f

def fixture(mode='isomorphism-transport'):
    if type(mode) is not str or mode not in MODES:
        raise ValueError('literal finite module transport mode required')
    B, ell = 2, 3
    D = [[[1,0], [0,0]]]
    T = [[[1,0],[0,0]], [[0,1],[1,0]]]
    Ti = [[[1,0],[0,0]], [[0,2],[1,0]]]
    P = Pi = [[[1,0]]]
    H = [[[0,0]], [[0,1]]]
    if mode == 'truncation-separator':
        D = [[[0,1]]]; T = Ti = P = Pi = [[[1,0]]]; H = [[[0,0]]]
    return deepcopy(dict(schema=SCHEMA, input_sort=INPUT_SORT, baseline=BASELINE,
        foundation=FOUNDATION, mode=mode, ell=ell, B=B, D=D,
        source_map=T, source_inverse=Ti, target_map=P, target_inverse=Pi,
        D_target=mul(mul(P,D,ell,B),Ti,ell,B), kernel_direction=H,
        truncation=B-1, coefficient='finite-R_B=F_ell[x]/x^B;actual-polynomial-actions',
        map_rule='D_target*T=P*D;explicit-isomorphisms-not-field-rank-identification',
        choice_rule='section-torsor-retained;no-canonical-or-global-natural-selector',
        realization='ordinary-finite-free-presentations;no-solid-or-infinite-cast',
        authority='written-transport-proof-and-exact-finite-polynomial-checks',
        automatic_promotions=0))

def checked_matrix(A, rows, cols, B, ell):
    if type(A) is not list or len(A) != rows or any(type(r) is not list or len(r) != cols for r in A):
        raise ValueError('literal rectangular polynomial matrix shape')
    for row in A:
        for p in row:
            if type(p) is not list or len(p) != B or any(type(c) is not int or not 0 <= c < ell for c in p):
                raise ValueError('exact truncated coefficient action required')
    return deepcopy(A)

def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:
        raise ValueError('literal module transport packet')
    expected = fixture(packet.get('mode'))
    variable = {'ell','B','D','D_target','source_map','source_inverse','target_map','target_inverse','kernel_direction','truncation'}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
            for k,v in expected.items() if k not in variable):
        raise ValueError('changed finite transport/choice/authority guard')
    ell, B = packet['ell'], packet['B']
    if type(ell) is not int or ell not in (2,3,5,7,11,13,17,19,23,29,31) or type(B) is not int or not 1 <= B <= 4:
        raise ValueError('bounded prime and finite truncation required')
    rawD = packet['D']
    if type(rawD) is not list or not 1 <= len(rawD) <= 4 or type(rawD[0]) is not list or not 1 <= len(rawD[0]) <= 4:
        raise ValueError('bounded nonempty presentation shape')
    m,n = len(rawD),len(rawD[0]); D = checked_matrix(rawD,m,n,B,ell)
    Dp = checked_matrix(packet['D_target'],m,n,B,ell)
    T = checked_matrix(packet['source_map'],n,n,B,ell)
    Ti = checked_matrix(packet['source_inverse'],n,n,B,ell)
    P = checked_matrix(packet['target_map'],m,m,B,ell)
    Pi = checked_matrix(packet['target_inverse'],m,m,B,ell)
    H = checked_matrix(packet['kernel_direction'],n,m,B,ell)
    for A,Ai,size in ((T,Ti,n),(P,Pi,m)):
        I = old.ring_identity(size,B)
        if mul(A,Ai,ell,B) != I or mul(Ai,A,ell,B) != I:
            raise ValueError('two-sided module isomorphism inverse required')
    if mul(Dp,T,ell,B) != mul(P,D,ell,B):
        raise ValueError('actual commuting module square required')
    S,f = section(D,ell,B); Sp,fp = section(Dp,ell,B)
    profiles = ('kernel_lengths','image_lengths','cokernel_lengths','pivot_valuations')
    if any(f[k] != fp[k] for k in profiles):
        raise ArithmeticError('intrinsic module profile transport')
    result = {'output_sort':OUTPUT_SORT,'mode':packet['mode'],
              'intrinsic_profiles':{k:f[k] for k in profiles},
              'commuting_square_verified':True,'chosen_section_exists':S is not None,
              'canonical_or_functorial_choice':False,'automatic_promotions':0}
    if S is not None:
        transported = mul(mul(T,S,ell,B),Pi,ell,B)
        if mul(mul(Dp,transported,ell,B),Dp,ell,B) != Dp:
            raise ArithmeticError('transported module section')
        E = mul(D,S,ell,B)
        result.update(section=S,transported_section=transported,
                      section_on_image_count=ell**(len(f['pivot_valuations'])*sum(f['kernel_lengths'])),
                      section_difference='Hom_R_B(im D,ker D);off-image extensions excluded')
        if packet['mode'] == 'section-torsor':
            if mul(D,H,ell,B) != zero(m,m,B) or mul(H,E,ell,B) != H:
                raise ValueError('actual image-to-kernel direction required')
            HD = mul(H,D,ell,B); I = old.ring_identity(n,B)
            if T != add(I,HD,ell) or Ti != add(I,neg(HD,ell),ell) or P != old.ring_identity(m,B):
                raise ValueError('declared kernel-translation automorphism required')
            shifted = add(S,H,ell)
            if transported != shifted or mul(mul(D,shifted,ell,B),D,ell,B) != D:
                raise ArithmeticError('section torsor native translation')
            result.update(kernel_direction=H,shifted_section=shifted,
                          nonzero_direction=H != zero(n,m,B),
                          all_sections_fixed_by_this_translation=H == zero(n,m,B),
                          all_sections_obstruction='for every s, Ts-s=H on im D;nonzero H has no fixed section')
    elif packet['mode'] == 'section-torsor':
        raise ValueError('section torsor requires an actual split image')
    b = packet['truncation']
    if type(b) is not int or not 1 <= b <= B:
        raise ValueError('positive lower finite truncation')
    reduced = [[p[:b] for p in row] for row in D]
    Sb,fb = section(reduced,ell,b)
    result['reduction'] = {'B':b,'matrix':reduced,
        'intrinsic_profiles':{k:fb[k] for k in profiles},'section_exists':Sb is not None,
        'section_exists_upstairs':S is not None,'truncation_is_not_an_isomorphism':b != B}
    if packet['mode'] == 'truncation-separator' and not (S is None and Sb is not None):
        raise ValueError('actual low-truncation section/high-truncation obstruction required')
    result['section_upstairs_not_inferred_from_reduction'] = True
    if packet['mode'] == 'square-zero-lift':
        result['pointed_square_zero'] = {
            'source':'R_B plus R_B^n','target':'R_B plus R_B^m',
            'product':'(r,v)(s,w)=(rs,r*w+s*v)',
            'base_inclusion_and_augmentation_retained':True,
            'source_algebra_map':T,'target_algebra_map':P,'presentation_algebra_map':D,
            'commuting_algebra_square_from_actual_module_square':True,
            'section_target':'R_B plus im(D);not all R_B plus R_B^m',
            'section_torsor':'Hom_R_B(im(D),ker(D)) when split',
            'same_native_kernel_translation_obstruction':True,
            'historical_contacts':['P1865','P1866'],
            'historical_record_to_port_binding':False,
            'ordinary_pointed_R_B_algebras_not_solid_or_completed':True}
    return {'accepted':True,'analysis':{'input':deepcopy(packet),'result':result},'automatic_promotions':0}

analyze = execute = receive_packet

def certificate():
    return {'schema':'Theory343ModuleTransportEvidence-v1',
            'modes':{m:receive_packet(fixture(m))['analysis']['result'] for m in MODES},
            'automatic_promotions':0}
