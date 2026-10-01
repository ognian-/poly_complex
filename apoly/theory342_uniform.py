"""Intrinsic finite R_B modules and exact image-section criterion.

The written proof is theory342-uniform.md.  Smith witnesses and induced
nilpotent actions are independently compared; neither is an infinite section.
"""
from copy import deepcopy
import theory341_uniform as parent

BASELINE = '1d3fb6acfc80014f4af381f503bdc185569cbb58'
FOUNDATION = '09c4989bb3c075622c1e3ad08bbbe2c1dbc76c7c'
BLIND = '0f69e729f8cc39e41fa2ac51e10713da41a38e42c9dfafcec72a81416f3bd2cb'
MODES = ('intrinsic-cokernel', 'module-section', 'same-rank-hostile')


def fixture(mode='intrinsic-cokernel'):
    if type(mode) is not str or mode not in MODES:
        raise ValueError('literal intrinsic module mode')
    old = parent.fixture()
    nodes, edges, comparison = old['nodes'], old['edges'], None
    if mode == 'module-section':
        nodes = ['v0', 'v1']
        edges = [dict(id='e01', source='v0', target='v1',
                      beta=[0, 1], alpha=[0, 1], h=[0, 1])]
    if mode == 'same-rank-hostile':
        nodes = ['v0', 'v1']
        edges = [dict(id='l0', source='v0', target='v0', alpha=[1, 0], beta=[1, 0], h=[0, 0]),
                 dict(id='l1', source='v1', target='v1', alpha=[1, 0], beta=[2, 0], h=[0, 0])]
        comparison = dict(nodes=nodes[:], edges=deepcopy(edges))
        for edge in comparison['edges']:
            edge['beta'] = [1, 1]
    return deepcopy(dict(schema='Theory342PrincipalPartInvariantInput-v1',
        input_sort='PrincipalPartInvariantInput', baseline=BASELINE,
        foundation=FOUNDATION, blind_sha256=BLIND, mode=mode,
        ell=3, B=2, nodes=nodes, edges=edges, comparison=comparison,
        category='ordinary-finite-R_B-modules-on-addressed-diagrams',
        coefficient='R_B=F_ell[[x]]/(x^B);actual-module-actions-only',
        realization='finite-named-D_B-restrictions;full-tail-not-inferred',
        occurrence_rule='loops-parallel-edges-and-nonunit-actions-retained',
        invariant_rule='induced-x-actions-and-Smith-cyclic-lengths;not-field-ranks-alone',
        choice_rule='chosen-module-image-section-iff-unit-nonzero-pivots;not-canonical',
        authority='written-R_B-proof-and-exact-finite-native-companion',
        automatic_promotions=0))


def _poly_zero(B):
    return [0]*B


def _monomial(B, exponent):
    return [int(i == exponent) for i in range(B)]


def valuation(a):
    return next((i for i, c in enumerate(a) if c), len(a))


def unit_inverse(a, ell):
    if not a or not a[0] % ell:
        raise ValueError('truncated polynomial unit required')
    out = [pow(a[0], -1, ell)]
    for n in range(1, len(a)):
        out.append(-out[0]*sum(a[j]*out[n-j] for j in range(1, n+1)) % ell)
    if parent.mul(a, out, ell) != _monomial(len(a), 0):
        raise ArithmeticError('unit inversion')
    return out


def ring_identity(size, B):
    return [[_monomial(B, 0) if i == j else _poly_zero(B)
             for j in range(size)] for i in range(size)]


def ring_product(a, b, ell, B, output_columns=None):
    columns = len(b[0]) if b else (0 if output_columns is None else output_columns)
    return [[_ring_sum((parent.mul(a[i][k], b[k][j], ell)
                       for k in range(len(b))), ell, B)
             for j in range(columns)] for i in range(len(a))]


def _ring_sum(values, ell, B):
    out = _poly_zero(B)
    for value in values:
        out = parent.add(out, value, ell)
    return out


def _row_add(a, target, source, coefficient, ell):
    a[target] = [parent.add(v, parent.mul(coefficient, w, ell), ell)
                 for v, w in zip(a[target], a[source])]


def _column_add(a, target, source, coefficient, ell):
    for row in a:
        row[target] = parent.add(row[target], parent.mul(coefficient, row[source], ell), ell)


def _column_swap(a, left, right):
    for row in a:
        row[left], row[right] = row[right], row[left]


def smith(a, ell, B, ncols):
    """UDV=diag(x^a_j,0), with all four exact invertible transformations."""
    rows = len(a)
    work = deepcopy(a)
    U, Ui = ring_identity(rows, B), ring_identity(rows, B)
    V, Vi = ring_identity(ncols, B), ring_identity(ncols, B)
    values, operations = [], []
    for k in range(min(rows, ncols)):
        candidates = [(valuation(work[i][j]), i, j)
                      for i in range(k, rows) for j in range(k, ncols)
                      if valuation(work[i][j]) < B]
        if not candidates:
            break
        exponent, i, j = min(candidates)
        work[k], work[i] = work[i], work[k]
        U[k], U[i] = U[i], U[k]
        _column_swap(Ui, k, i)
        _column_swap(work, k, j)
        _column_swap(V, k, j)
        Vi[k], Vi[j] = Vi[j], Vi[k]
        unit = work[k][k][exponent:]+[0]*exponent
        inv = unit_inverse(unit, ell)
        work[k] = [parent.mul(inv, c, ell) for c in work[k]]
        U[k] = [parent.mul(inv, c, ell) for c in U[k]]
        for row in Ui:
            row[k] = parent.mul(unit, row[k], ell)
        operations.append(dict(pivot=k, row_swap=i, column_swap=j,
                               valuation=exponent, row_unit_inverse=inv))
        for i in range(k+1, rows):
            if any(work[i][k][:exponent]):
                raise ArithmeticError('minimal valuation does not divide column')
            quotient = work[i][k][exponent:]+[0]*exponent
            _row_add(work, i, k, parent.neg(quotient, ell), ell)
            _row_add(U, i, k, parent.neg(quotient, ell), ell)
            _column_add(Ui, k, i, quotient, ell)
            operations.append(dict(row_target=i, row_source=k, subtract=quotient))
        for j in range(k+1, ncols):
            if any(work[k][j][:exponent]):
                raise ArithmeticError('minimal valuation does not divide row')
            quotient = work[k][j][exponent:]+[0]*exponent
            _column_add(work, j, k, parent.neg(quotient, ell), ell)
            _column_add(V, j, k, parent.neg(quotient, ell), ell)
            _row_add(Vi, k, j, quotient, ell)
            operations.append(dict(column_target=j, column_source=k, subtract=quotient))
        values.append(exponent)
    expected = [[_monomial(B, values[i]) if i == j and i < len(values) else _poly_zero(B)
                 for j in range(ncols)] for i in range(rows)]
    if work != expected or values != sorted(values):
        raise ArithmeticError('normalized ordered Smith diagonal')
    if ring_product(ring_product(U, a, ell, B, ncols), V, ell, B, ncols) != work:
        raise ArithmeticError('UDV reconstruction')
    for transform, inverse, size in ((U, Ui, rows), (V, Vi, ncols)):
        identity = ring_identity(size, B)
        if (ring_product(transform, inverse, ell, B, size) != identity or
                ring_product(inverse, transform, ell, B, size) != identity):
            raise ArithmeticError('invertible Smith transformation')
    return dict(diagonal=work, nonzero_valuations=values,
                diagonal_valuations=values+[B]*(min(rows, ncols)-len(values)),
                U=U, U_inverse=Ui, V=V, V_inverse=Vi, operations=operations,
                UDV_verified=True, both_transformation_inverses_verified=True)


def polynomial_operator(nodes, edges, B, ell):
    out = []
    for edge in edges:
        row = [_poly_zero(B) for _ in nodes]
        source, target = nodes.index(edge['source']), nodes.index(edge['target'])
        row[source] = parent.add(row[source], edge['beta'], ell)
        row[target] = parent.add(row[target], parent.neg(edge['alpha'], ell), ell)
        out.append(row)
    return out


def _field_identity(size):
    return [[int(i == j) for j in range(size)] for i in range(size)]


def _rank(a, ell, columns):
    return parent.solve(a, [0]*len(a), ell, columns)['rank']


def nilpotent_signature(X, ell, B):
    dimension = len(X)
    power, ranks = _field_identity(dimension), [dimension]
    for _ in range(B):
        power = parent.product(power, X, ell)
        ranks.append(_rank(power, ell, dimension))
    if any(any(row) for row in power):
        raise ArithmeticError('induced x action not annihilated by x^B')
    multiplicities = [ranks[j-1]-2*ranks[j]+(ranks[j+1] if j < B else 0)
                      for j in range(1, B+1)]
    if any(v < 0 for v in multiplicities):
        raise ArithmeticError('invalid nilpotent rank increments')
    lengths = [j for j, count in enumerate(multiplicities, 1) for _ in range(count)]
    if sum(lengths) != dimension:
        raise ArithmeticError('cyclic lengths do not recover dimension')
    return dict(dimension=dimension, x_action=deepcopy(X), x_power_ranks=ranks,
                cyclic_lengths=lengths, multiplicity_by_length=multiplicities,
                x_B_zero=True, intrinsic_lengths_not_coordinate_basis=True)


def induced_modules(result, B, ell):
    a, T, rank = result['operator'], result['row_transform'], result['rank']
    rows, columns = len(a), len(result['nodes'])*B
    pivots = [next(j for j, value in enumerate(row) if value)
              for row in result['row_reduced_operator'][:rank]]
    free = [j for j in range(columns) if j not in pivots]
    X0, X1 = parent.nilpotent_blocks(len(result['nodes']), B), parent.nilpotent_blocks(len(result['edge_ids']), B)
    Gk = [[v[i] for v in result['kernel_basis']] for i in range(columns)]
    XGk = parent.product(X0, Gk, ell)
    Xk = [[XGk[i][j] for j in range(len(free))] for i in free]
    if parent.product(Gk, Xk, ell) != XGk:
        raise ArithmeticError('kernel x action does not reconstruct ambient action')
    Gi = [[a[i][j] for j in pivots] for i in range(rows)]
    Xi = parent.product(parent.product(T[:rank], X1, ell), Gi, ell)
    if parent.product(Gi, Xi, ell) != parent.product(X1, Gi, ell):
        raise ArithmeticError('image x action does not reconstruct ambient action')
    Ti = parent.solve(T, [0]*rows, ell, rows)['row_transform']
    if parent.product(T, Ti, ell) != _field_identity(rows):
        raise ArithmeticError('cokernel coordinate lift')
    quotient, lifts = T[rank:], [[Ti[i][rank+j] for j in range(rows-rank)] for i in range(rows)]
    Xc = parent.product(parent.product(quotient, X1, ell), lifts, ell)
    if (parent.product(quotient, a, ell) != [[0]*columns for _ in quotient] or
            parent.product(quotient, lifts, ell) != _field_identity(rows-rank) or
            parent.product(quotient, X1, ell) != parent.product(Xc, quotient, ell)):
        raise ArithmeticError('x action does not descend through exact invariant image')
    field_selector = [[0]*rows for _ in range(columns)]
    for i, pivot in enumerate(pivots):
        field_selector[pivot] = T[i][:]
    commutator = [[(v-w) % ell for v, w in zip(left, right)] for left, right in zip(
        parent.product(parent.product(field_selector, X1, ell), Gi, ell),
        parent.product(parent.product(X0, field_selector, ell), Gi, ell))]
    if parent.product(a, parent.product(field_selector, Gi, ell), ell) != Gi:
        raise ArithmeticError('field image selector')
    return dict(kernel=nilpotent_signature(Xk, ell, B), image=nilpotent_signature(Xi, ell, B),
                cokernel=nilpotent_signature(Xc, ell, B), kernel_ambient_basis=Gk,
                image_ambient_basis=Gi, cokernel_projection=quotient, cokernel_lifts=lifts,
                kernel_coordinate_rows=free, exact_invariant_image_verified=True,
                RREF_field_selector=field_selector, RREF_x_commutator_on_image=commutator,
                RREF_selector_module_linear_on_image=not any(any(row) for row in commutator))


def _flatten(polynomials):
    return [coefficient for polynomial in polynomials for coefficient in polynomial]


def _cyclic_generators(modules, normal, a, B, ell, node_count, edge_count):
    values, V, Ui = normal['nonzero_valuations'], normal['V'], normal['U_inverse']
    rank = len(values)
    candidates = {'kernel': [], 'image': [], 'cokernel': []}
    for j, exponent in enumerate(values):
        if exponent:
            candidates['kernel'].append((exponent, _flatten([
                parent.mul(V[i][j], _monomial(B, B-exponent), ell) for i in range(node_count)])))
            candidates['cokernel'].append((exponent, _flatten([Ui[i][j] for i in range(edge_count)])))
        candidates['image'].append((B-exponent, _flatten([
            parent.mul(Ui[i][j], _monomial(B, exponent), ell) for i in range(edge_count)])))
    for j in range(rank, node_count):
        candidates['kernel'].append((B, _flatten([V[i][j] for i in range(node_count)])))
    for j in range(rank, edge_count):
        candidates['cokernel'].append((B, _flatten([Ui[i][j] for i in range(edge_count)])))
    for name, generators in candidates.items():
        coordinates, chains, receipts = modules[name], [], []
        for length, ambient in generators:
            if name == 'kernel':
                if any(parent.mv(a, ambient, ell)):
                    raise ArithmeticError('Smith kernel generator')
                coordinate = [ambient[i] for i in modules['kernel_coordinate_rows']]
            elif name == 'cokernel':
                coordinate = parent.mv(modules['cokernel_projection'], ambient, ell)
            else:
                # T[:rank] is the inverse coordinate map on the chosen image basis.
                coordinate = parent.solve(modules['image_ambient_basis'], parent.neg(ambient, ell),
                                          ell, coordinates['dimension'])['chosen_vector']
                if coordinate is None:
                    raise ArithmeticError('Smith image generator')
            current = coordinate[:]
            for _ in range(length):
                chains.append(current)
                current = parent.mv(coordinates['x_action'], current, ell)
            if any(current):
                raise ArithmeticError('cyclic generator has incorrect annihilator')
            receipts.append(dict(length=length, ambient_lift=ambient, module_coordinates=coordinate))
        matrix = [[chain[i] for chain in chains] for i in range(coordinates['dimension'])]
        if (_rank(matrix, ell, len(chains)) != coordinates['dimension'] or
                sorted(length for length, _ in generators) != coordinates['cyclic_lengths']):
            raise ArithmeticError('Smith cyclic chains do not reconstruct induced module')
        coordinates['cyclic_generators'] = receipts
        coordinates['cyclic_chain_basis_verified'] = True


def image_section(normal, a, modules, B, ell, node_count, edge_count):
    values = normal['nonzero_valuations']
    positive = next((j for j, exponent in enumerate(values) if exponent), None)
    if positive is not None:
        exponent = values[positive]
        generator = [parent.mul(normal['U_inverse'][i][positive], _monomial(B, exponent), ell)
                     for i in range(edge_count)]
        annihilator = _monomial(B, B-exponent)
        if any(any(parent.mul(annihilator, polynomial, ell)) for polynomial in generator):
            raise ArithmeticError('image-generator annihilation')
        return dict(exists=False, criterion='some nonzero Smith pivot has positive valuation',
                    operator=None, all_sections_on_image_count=0,
                    obstruction=dict(pivot=positive, valuation=exponent,
                        target_generator=generator, annihilator=annihilator,
                        normalized_source_coordinate=normal['V_inverse'][positive],
                        every_preimage_coordinate_one_mod_x_power=B-exponent,
                        forced_annihilator_leading_exponent=B-exponent,
                        forced_annihilator_leading_coefficient=1,
                        annihilator_product_higher_terms_may_vary=True,
                        annihilator_kills_image_but_not_any_preimage=True))
    J = [[_monomial(B, 0) if i == j and i < len(values) else _poly_zero(B)
          for j in range(edge_count)] for i in range(node_count)]
    S = ring_product(ring_product(normal['V'], J, ell, B, edge_count), normal['U'], ell, B, edge_count)
    SD = ring_product(S, a, ell, B, node_count)
    DS = ring_product(a, S, ell, B, edge_count)
    if ring_product(DS, a, ell, B, node_count) != a:
        raise ArithmeticError('module-linear image section equation DSD=D')
    K = [[parent.add(entry, parent.neg(SD[i][j], ell), ell) for j, entry in enumerate(row)]
         for i, row in enumerate(ring_identity(node_count, B))]
    if (ring_product(a, K, ell, B, node_count) != [[_poly_zero(B) for _ in range(node_count)] for _ in a] or
            ring_product(K, K, ell, B, node_count) != K or ring_product(DS, DS, ell, B, edge_count) != DS):
        raise ArithmeticError('relative kernel/image projections')
    return dict(exists=True, criterion='all nonzero Smith pivot valuations are zero',
                operator=S, DSD_equals_D=True, kernel_projection=K, image_projection=DS,
                free_image_rank=len(values), noncanonical_choice=True,
                all_sections_on_image_count=ell**(len(values)*modules['kernel']['dimension']),
                section_family='chosen section + Hom_R_B(image,kernel)',
                naturality_across_changed_diagrams_claim=False, obstruction=None)


def _parent_packet(ell, B, nodes, edges):
    packet = parent.fixture()
    packet.update(ell=ell, B=B, nodes=deepcopy(nodes), edges=deepcopy(edges))
    return packet


def _diagram(ell, B, nodes, edges):
    result = parent.receive_packet(_parent_packet(ell, B, nodes, edges))['analysis']['result']
    a = polynomial_operator(nodes, edges, B, ell)
    normal = smith(a, ell, B, len(nodes))
    modules = induced_modules(result, B, ell)
    _cyclic_generators(modules, normal, result['operator'], B, ell, len(nodes), len(edges))
    section = image_section(normal, a, modules, B, ell, len(nodes), len(edges))
    module_gauge = None
    if section['exists'] and result['simultaneous_gauge_exists']:
        h = [edge['h'] for edge in edges]
        module_gauge = [parent.neg(_ring_sum((parent.mul(c, v, ell) for c, v in zip(row, h)), ell, B), ell)
                        for row in section['operator']]
        if any(parent.add(parent.mv(result['operator'], _flatten(module_gauge), ell), result['defect'], ell)):
            raise ArithmeticError('module-coherent chosen gauge')
    if not section['exists'] and modules['RREF_selector_module_linear_on_image']:
        raise ArithmeticError('field selector contradicts exact nonsection obstruction')
    defect_class = parent.mv(modules['cokernel_projection'], result['defect'], ell)
    probe, annihilator_power = defect_class[:], 0
    while any(probe):
        probe = parent.mv(modules['cokernel']['x_action'], probe, ell)
        annihilator_power += 1
        if annihilator_power > B:
            raise ArithmeticError('defect class has an impossible annihilator')
    result.update(output_sort='NativePrincipalPartInvariant', polynomial_operator=a,
        smith=normal, intrinsic_modules=modules, module_image_section=section,
        intrinsic_defect_class=dict(coordinates=defect_class, annihilator_x_power=annihilator_power,
            zero=not any(defect_class), coordinate_choice_not_intrinsic=True,
            vanishing_and_annihilator_power_intrinsic=True),
        chosen_module_gauge=module_gauge,
        relative_gauge_torsor=dict(cyclic_lengths=modules['kernel']['cyclic_lengths'],
            gauge_count=result['solution_count'], affine_origin=result['chosen_vector'],
            module_coherent_selector_available=section['exists']),
        module_linear_selector_claim=section['exists'],
        continuous_solid_canonical_or_infinite_section_claim=False,
        classification_scope='finite modules arising from this R_B-linear addressed operator',
        formally_verified=False, automatic_promotions=0)
    return result


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError('literal intrinsic module packet')
    expected = fixture(packet.get('mode'))
    variable = {'ell', 'B', 'nodes', 'edges', 'comparison'}
    if set(packet) != set(expected) or any(type(packet[k]) is not type(v) or packet[k] != v
                                          for k, v in expected.items() if k not in variable):
        raise ValueError('changed finite/module/choice/provenance/authority guard')
    ell, B = parent.field_prime(packet['ell']), parent.integer(packet['B'], 1, 4)
    result = _diagram(ell, B, packet['nodes'], packet['edges'])
    comparison = packet['comparison']
    if packet['mode'] == 'same-rank-hostile':
        if type(comparison) is not dict or set(comparison) != {'nodes', 'edges'}:
            raise ValueError('actual comparison diagram required')
        other = _diagram(ell, B, comparison['nodes'], comparison['edges'])
        incidence = lambda edges: [(e['id'], e['source'], e['target']) for e in edges]
        if packet['nodes'] != comparison['nodes'] or incidence(packet['edges']) != incidence(comparison['edges']):
            raise ValueError('equal-rank hostile requires the same addressed occurrence graph')
        fingerprint = lambda value: [value[k] for k in ('rank', 'kernel_dimension', 'cokernel_dimension')]
        left, right = result['intrinsic_modules']['cokernel'], other['intrinsic_modules']['cokernel']
        if fingerprint(result) != fingerprint(other) or left['cyclic_lengths'] == right['cyclic_lengths']:
            raise ValueError('supplied pair is not an equal-rank different-module separator')
        result['same_rank_separator'] = dict(comparison=other,
            common_field_fingerprint=fingerprint(result),
            cokernel_lengths=[left['cyclic_lengths'], right['cyclic_lengths']],
            cokernel_x_power_ranks=[left['x_power_ranks'], right['x_power_ranks']],
            module_nonisomorphism_verified=True,
            image_section_exists=[result['module_image_section']['exists'], other['module_image_section']['exists']])
    elif comparison is not None:
        raise ValueError('comparison belongs only to same-rank-hostile mode')
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=result), automatic_promotions=0)


execute = analyze = receive_packet


def certificate():
    higher = fixture('same-rank-hostile')
    higher['B'] = 3
    for edges in (higher['edges'], higher['comparison']['edges']):
        for edge in edges:
            for key in ('alpha', 'beta', 'h'):
                edge[key].append(0)
    higher['comparison']['edges'][1]['beta'] = [1, 0, 1]
    split = fixture('module-section')
    split['edges'] = [dict(id='edge', source='v0', target='v1', beta=[0, 1], alpha=[2, 0], h=[0, 0]),
                      dict(id='loop', source='v1', target='v1', beta=[1, 1], alpha=[1, 0], h=[0, 0])]
    return dict(schema='Theory342PrincipalPartInvariantEvidence-v1', baseline=BASELINE,
        foundation=FOUNDATION, blind_sha256=BLIND,
        cases={mode: receive_packet(fixture(mode)) for mode in MODES},
        B3_equal_rank=receive_packet(higher),
        module_split_with_nonmodule_RREF=receive_packet(split),
        literal_bounds=dict(prime_ell_at_most=31, B=[1, 4], nodes=[1, 5], edges=[0, 8]),
        authority='written fixed-R_B classification/section proof + bounded exact induced-action and Smith checks',
        global_Baer_section_or_retraction_executed=False, automatic_promotions=0)
