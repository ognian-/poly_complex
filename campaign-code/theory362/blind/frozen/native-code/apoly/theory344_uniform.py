"""Actual noninvertible R_B squares and finite simultaneous section choices.

The receiver retains induced nilpotent actions and a full affine obstruction
certificate. Ordinary finite diagrams are not infinite/solid realization.
"""
from copy import deepcopy

import theory343_uniform as prior
from theory316_services import literal

ring = prior.old
field = ring.parent
BASELINE = '0f1ce7377c7e119d811b1a3617b83ff320656bc0'
FOUNDATION = '14f680b01682bc7cae1e88d740a04c0c9626b7be'
SCHEMA = 'Theory344NoninvertibleModuleInput-v1'
INPUT_SORT = 'NoninvertibleModuleDiagramInput'
OUTPUT_SORT = 'NativeNoninvertibleModuleDiagram'
MODES = ('noninvertible-square', 'parallel-choice', 'finite-tower', 'pointed-lift')


def zero(r, c, B):
    return prior.zero(r, c, B)


def subtract(A, B, ell):
    return prior.add(A, prior.neg(B, ell), ell)


def multiply(A, B, ell, length):
    return ring.ring_product(A, B, ell, length)


def polynomial_field_matrix(A, B):
    return [[A[i//B][j//B][i%B-j%B] if i%B >= j%B else 0
             for j in range(len(A[0])*B)] for i in range(len(A)*B)]


def fproduct(A, B, ell, columns=None):
    """Keep the width of a zero-row right factor explicitly when necessary."""
    if not A:
        return []
    width = len(B[0]) if B else (0 if columns is None else columns)
    inner = len(A[0])
    if len(B) != inner or any(len(r) != inner for r in A) or any(len(r) != width for r in B):
        raise ValueError('field product dimensions')
    return [[sum(A[i][k]*B[k][j] for k in range(inner)) % ell
             for j in range(width)] for i in range(len(A))]


def intrinsic(D, ell, B):
    """Kernel/image/cokernel with actual ambient lifts and quotient actions."""
    m, n = len(D), len(D[0])
    A = polynomial_field_matrix(D, B)
    result = field.solve(A, [0]*(m*B), ell, n*B)
    rank, R, U = result['rank'], result['row_reduced_operator'], result['row_transform']
    pivots = [next(j for j, x in enumerate(row) if x) for row in R[:rank]]
    free = [j for j in range(n*B) if j not in pivots]
    K = [[v[i] for v in result['kernel_basis']] for i in range(n*B)]
    image = [[A[i][j] for j in pivots] for i in range(m*B)]
    Ui = field.solve(U, [0]*(m*B), ell, m*B)['row_transform']
    if fproduct(U, Ui, ell) != ring._field_identity(m*B):
        raise ArithmeticError('cokernel ambient reconstruction')
    quotient = U[rank:]
    lifts = [[Ui[i][j] for j in range(rank, m*B)] for i in range(m*B)]
    Xn, Xm = field.nilpotent_blocks(n, B), field.nilpotent_blocks(m, B)
    Xk = [fproduct(Xn, K, ell)[j] for j in free]
    Xi = fproduct(fproduct(U[:rank], Xm, ell), image, ell)
    Xc = fproduct(fproduct(quotient, Xm, ell), lifts, ell)
    for ambient, action, X in ((K, Xk, Xn), (image, Xi, Xm)):
        if fproduct(ambient, action, ell) != fproduct(X, ambient, ell):
            raise ArithmeticError('intrinsic nilpotent action')
    if fproduct(quotient, Xm, ell) != fproduct(Xc, quotient, ell, m*B):
        raise ArithmeticError('quotient nilpotent action')
    profiles = {k: ring.nilpotent_signature(X, ell, B)
                for k, X in (('kernel', Xk), ('image', Xi), ('cokernel', Xc))}
    S, smith = prior.section(D, ell, B)
    for name in profiles:
        if profiles[name]['cyclic_lengths'] != smith[name+'_lengths']:
            raise ArithmeticError('independent x-action / Smith profile agreement')
    return dict(D=D, field_matrix=A, profiles=profiles, kernel_lifts=K,
                kernel_coordinate_rows=free, image_lifts=image,
                image_coordinates=U[:rank], cokernel_projection=quotient,
                cokernel_lifts=lifts, section=S, smith_profiles={
                    k: smith[k] for k in ('kernel_lengths','image_lengths','cokernel_lengths')})


def induced(source, target, T, P, ell, B):
    D, Dp = source['D'], target['D']
    if multiply(Dp, T, ell, B) != multiply(P, D, ell, B):
        raise ValueError('actual R_B commuting square D_target*T=P*D_source')
    Tf, Pf = polynomial_field_matrix(T, B), polynomial_field_matrix(P, B)
    ambient_kernel = fproduct(Tf, source['kernel_lifts'], ell)
    kernel_map = [ambient_kernel[i] for i in target['kernel_coordinate_rows']]
    image_map = fproduct(fproduct(target['image_coordinates'], Pf, ell), source['image_lifts'], ell)
    cokernel_map = fproduct(fproduct(target['cokernel_projection'], Pf, ell), source['cokernel_lifts'], ell)
    ks = sum(source['profiles']['kernel']['cyclic_lengths'])
    ims = sum(source['profiles']['image']['cyclic_lengths'])
    if fproduct(target['kernel_lifts'], kernel_map, ell, ks) != ambient_kernel:
        raise ArithmeticError('induced kernel map')
    if fproduct(target['image_lifts'], image_map, ell, ims) != fproduct(Pf, source['image_lifts'], ell):
        raise ArithmeticError('induced image map')
    if fproduct(cokernel_map, source['cokernel_projection'], ell, len(Pf[0])) != fproduct(target['cokernel_projection'], Pf, ell):
        raise ArithmeticError('induced quotient map independent of lift')
    maps = dict(kernel=kernel_map, image=image_map, cokernel=cokernel_map)
    for name, A in maps.items():
        if fproduct(target['profiles'][name]['x_action'], A, ell) != fproduct(A, source['profiles'][name]['x_action'], ell):
            raise ArithmeticError('map commutes with actual induced x action')
    S, Sp = source['section'], target['section']
    defect = None
    if S is not None and Sp is not None:
        defect = multiply(subtract(multiply(T,S,ell,B), multiply(Sp,P,ell,B),ell), D, ell,B)
        if multiply(Dp, defect, ell, B) != zero(len(Dp),len(D[0]),B):
            raise ArithmeticError('section defect lands in target kernel')
    return dict(induced_maps=maps, canonical_section_defect=defect,
                canonical_sections_compatible=None if defect is None else not any(c for row in defect for p in row for c in p),
                field_source_map=Tf, field_target_map=Pf,
                source_map_rank=field.solve(Tf,[0]*len(Tf),ell,len(Tf[0]))['rank'],
                target_map_rank=field.solve(Pf,[0]*len(Pf),ell,len(Pf[0]))['rank'],
                ordinary_coefficient_actions_verified=True)


def flatten(A):
    return [c for row in A for p in row for c in p]


def section_choices(objects, edges, ell, B):
    """One affine system, modulo no phantom off-image extensions."""
    ids = list(objects)
    if any(objects[v]['section'] is None for v in ids):
        return dict(status='unsplit-image-obstruction', simultaneous_sections_exist=False,
                    unsplit_objects=[v for v in ids if objects[v]['section'] is None],
                    no_infinite_receiver_inferred=True)
    slots = [(v,i,j,k) for v in ids for i in range(len(objects[v]['D'][0]))
             for j in range(len(objects[v]['D'])) for k in range(B)]
    zeros = {v: zero(len(objects[v]['D'][0]),len(objects[v]['D']),B) for v in ids}
    def constraints(H, constants):
        values, addresses = [], []
        def append(label, A):
            vals = flatten(A); values.extend(vals)
            addresses.extend(f'{label}:{i}' for i in range(len(vals)))
        for v in ids:
            D, S = objects[v]['D'], objects[v]['section']
            E = multiply(D,S,ell,B)
            append(v+':image-to-kernel', multiply(D,H[v],ell,B))
            append(v+':no-off-image', subtract(multiply(H[v],E,ell,B),H[v],ell))
        for e in edges:
            u,v = e['source'],e['target']
            Su = prior.add(objects[u]['section'],H[u],ell) if constants else H[u]
            Sv = prior.add(objects[v]['section'],H[v],ell) if constants else H[v]
            A = multiply(subtract(multiply(e['source_map'],Su,ell,B),
                                  multiply(Sv,e['target_map'],ell,B),ell),objects[u]['D'],ell,B)
            append(e['id']+':section-square-on-image',A)
        return values,addresses
    h, labels = constraints(zeros, True)
    columns = []
    for v,i,j,k in slots:
        H = deepcopy(zeros); H[v][i][j][k]=1
        columns.append(constraints(H,False)[0])
    A = [[col[i] for col in columns] for i in range(len(h))]
    solved = field.solve(A,h,ell,len(slots))
    sections = None
    if solved['chosen_vector'] is not None:
        H = deepcopy(zeros)
        for (v,i,j,k),c in zip(slots,solved['chosen_vector']):H[v][i][j][k]=c
        if any(constraints(H,True)[0]):raise ArithmeticError('affine section solution')
        sections = {v: prior.add(objects[v]['section'],H[v],ell) for v in ids}
        for v,S in sections.items():
            D=objects[v]['D']
            if multiply(multiply(D,S,ell,B),D,ell,B)!=D:raise ArithmeticError('actual image section')
    return dict(status='solved' if sections is not None else 'proved-finite-choice-obstruction',
                simultaneous_sections_exist=sections is not None, sections=sections,
                solution_count=solved['solution_count'], affine_dimension=solved['kernel_dimension'] if sections is not None else None,
                coefficient_operator=A, constant_defect=h, row_addresses=labels,
                chosen_vector=solved['chosen_vector'], homogeneous_basis=solved['kernel_basis'],
                obstruction_witness=solved['obstruction_witness'], rank=solved['rank'],
                off_image_extensions_excluded=True, finite_diagram_not_infinite_limit=True)


def fixture(mode='noninvertible-square'):
    if type(mode) is not str or mode not in MODES:raise ValueError('literal noninvertible diagram mode')
    D=[[[1,0],[0,0]]]; P=[[[1,0]]]
    def retract(h):return [[[1,0],[0,0]],[h,[0,0]]]
    nodes=[dict(id='v0',D=deepcopy(D)),dict(id='v1',D=deepcopy(D))]
    edges=[dict(id='e01',source='v0',target='v1',source_map=retract([0,1]),target_map=deepcopy(P))]
    if mode=='parallel-choice':
        nodes=nodes[:1]
        edges=[dict(id='loop0',source='v0',target='v0',source_map=retract([0,0]),target_map=deepcopy(P)),
               dict(id='loopx',source='v0',target='v0',source_map=retract([0,1]),target_map=deepcopy(P))]
    if mode=='finite-tower':
        nodes.append(dict(id='v2',D=deepcopy(D)))
        edges.append(dict(id='e12',source='v1',target='v2',source_map=retract([0,0]),target_map=deepcopy(P)))
    return dict(schema=SCHEMA,input_sort=INPUT_SORT,baseline=BASELINE,foundation=FOUNDATION,
        mode=mode,ell=3,B=2,objects=nodes,arrows=edges,
        coefficient='one-fixed-R_B=F_ell[x]/x^B;polynomial-module-maps',
        square_rule='D_target*T=P*D_source;rectangular-noninvertible-arrows-allowed',
        section_rule='(T*S_source-S_target*P)*D_source;actual-image-not-ambient',
        choice_rule='one-full-affine-diagram-system;parallel-occurrences-retained;no-canonical-selector',
        pointed_rule='R_B-plus-module;over-and-under-base;augmentation-and-image-retained',
        realization='ordinary-finite-presentations-and-diagrams;no-solid-or-infinite-cast',
        authority='written-functorial-map-and-finite-affine-obstruction-proof;exact-companion',automatic_promotions=0)


def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict:raise ValueError('literal finite diagram packet')
    expected=fixture(packet.get('mode'));variable={'ell','B','objects','arrows'}
    if set(packet)!=set(expected) or any(type(packet[k]) is not type(v) or packet[k]!=v for k,v in expected.items() if k not in variable):
        raise ValueError('changed coefficient/realization/choice/authority guard')
    ell=field.field_prime(packet['ell']); B=packet['B']
    if type(B) is not int or not 1<=B<=3:raise ValueError('finite truncation1..3')
    rows=packet['objects']; arrows=packet['arrows']
    if type(rows) is not list or not 1<=len(rows)<=3 or type(arrows) is not list or len(arrows)>6:
        raise ValueError('bounded three objects/six addressed arrows')
    objects={}
    for row in rows:
        if type(row) is not dict or set(row)!={'id','D'} or type(row['id']) is not str or not row['id'] or len(row['id'])>32 or row['id'] in objects:
            raise ValueError('distinct literal object address')
        D=row['D']
        if type(D) is not list or not 1<=len(D)<=3 or type(D[0]) is not list or not 1<=len(D[0])<=3:
            raise ValueError('bounded nonempty rectangular presentation')
        D=prior.checked_matrix(D,len(D),len(D[0]),B,ell)
        objects[row['id']]=intrinsic(D,ell,B)
    ids=set(); results=[]; checked=[]
    for e in arrows:
        if type(e) is not dict or set(e)!={'id','source','target','source_map','target_map'} or type(e['id']) is not str or not e['id'] or len(e['id'])>32 or e['id'] in ids:
            raise ValueError('distinct literal arrow occurrences')
        if any(type(e[k]) is not str or e[k] not in objects for k in ('source','target')):raise ValueError('declared endpoints')
        ids.add(e['id']); s,t=objects[e['source']],objects[e['target']]
        T=prior.checked_matrix(e['source_map'],len(t['D'][0]),len(s['D'][0]),B,ell)
        P=prior.checked_matrix(e['target_map'],len(t['D']),len(s['D']),B,ell)
        checked.append({**deepcopy(e),'source_map':T,'target_map':P})
        results.append(dict(id=e['id'],source=e['source'],target=e['target'],**induced(s,t,T,P,ell,B)))
    choices=section_choices(objects,checked,ell,B)
    result=dict(output_sort=OUTPUT_SORT,mode=packet['mode'],objects=objects,arrows=results,
        finite_section_choices=choices,coefficient_change_inferred=False,
        native_inverse_assumed=False,canonical_or_infinite_choice=False,automatic_promotions=0)
    if packet['mode']=='pointed-lift':
        result['pointed_square_zero']=dict(base='R_B',augmentation_retained=True,
            source_and_target_module_maps=deepcopy(checked),
            induced_kernel_image_cokernel_maps=results,
            sections_target='R_B plus im(D);not ambient target',
            product='(r,v)(s,w)=(rs,r*w+s*v)',
            historical_id_to_port_binding=False,solid_or_completed_realization=False)
    return dict(accepted=True,analysis=dict(input=deepcopy(packet),result=result),automatic_promotions=0)


analyze=execute=receive_packet


def certificate():
    return dict(schema='Theory344NoninvertibleModuleEvidence-v1',
        modes={m:receive_packet(fixture(m))['analysis']['result'] for m in MODES},automatic_promotions=0)
