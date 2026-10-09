"""Supplied actual graph-loop cycles and retained cohomology complements.

The frozen geometry driver supplies exact signed intersections, not formal
saturated vectors. Compactification marking and geometric premises remain
explicit written authority. This module never constructs a primitive cycle
from an obstruction coordinate.
"""
import importlib.util
import json
from itertools import product
from sage.all import ZZ, QQ, matrix, vector, prod, identity_matrix, diagonal_matrix
from theory257_adjudication import ROOT
import theory348_integral as native
import theory359_periods as prior

GRAPH_INPUT = 'ActualRootCurveGraphCycleInput361'
GRAPH_OUTPUT = 'ActualRootCurveGraphCycleConstruction361'
CHOICE_INPUT = 'ActualFullRetainedComplementInput361'
CHOICE_OUTPUT = 'ActualFullRetainedComplementConstruction361'
DIRECTORY = ROOT / 'campaign-code/theory361/period-frontier'


def graph_fixture():
    return dict(input_sort=GRAPH_INPUT, automatic_promotions=0,
                carrier='1+z1^3+z2^3+z3^3+z4^3=0 in (C*)^4',
                root_curve='a^3+b^3=1 in (C*)^2',
                loop_indices=[0, 4, 9], leg_orientations=[1, 1, 1],
                projective_permutation=[0, 1, 2, 3, 4],
                eta='exp(pi*i/3)', transverse_root='positive-sector (2-exp(2pi*i*t))^(1/3)',
                native_marking='root79 omitted; increasing-axis integral faces',
                coefficients='Z', source_card_cast=False)


def _authority(packet, expected):
    if type(packet) is not dict or set(packet) != set(expected):
        raise ValueError('exact literal actual fields required')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0 or packet['source_card_cast'] is not False:
        raise ValueError('strict receiver authority boundary')


def _graph_driver():
    spec = importlib.util.spec_from_file_location('theory361_frozen_geometry', DIRECTORY / 'graph_product_probe.py')
    driver = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(driver)
    return driver


def graph(packet):
    fixed = graph_fixture()
    _authority(packet, fixed)
    for key in ('input_sort', 'carrier', 'root_curve', 'eta', 'transverse_root', 'native_marking', 'coefficients'):
        if packet[key] != fixed[key]:
            raise ValueError('actual graph geometry/branch/marking required: '+key)
    ii, signs, permutation = packet['loop_indices'], packet['leg_orientations'], packet['projective_permutation']
    if type(ii) is not list or len(ii) != 3 or any(type(x) is not int or not 0 <= x < 10 for x in ii):
        raise ValueError('three literal closed graph-loop basis indices')
    if type(signs) is not list or len(signs) != 3 or any(type(x) is not int or x not in (-1, 1) for x in signs):
        raise ValueError('three retained integral domain orientations')
    if type(permutation) is not list or len(permutation) != 5 or any(type(x) is not int for x in permutation) or sorted(permutation) != list(range(5)):
        raise ValueError('literal full projective coordinate permutation')
    driver = _graph_driver()
    loops = [driver.LOOPS[i] for i in ii]
    permutation_tuple = tuple(permutation)
    T = matrix(ZZ, prior.phase_matrix(permutation_tuple))
    tangent = T*driver.L
    base = {p: driver.base_cube(p, permutation_tuple) for p in product(range(2), repeat=3)}
    terms = []
    for edges in product(*(list(loop) for loop in loops)):
        shift = tangent*vector(ZZ, [s for edge in edges for s in edge[0]])
        chain = driver.translate(base[tuple(edge[1] for edge in edges)], shift)
        coefficient = prod(signs)*prod(loop[edge] for loop, edge in zip(loops, edges))
        terms.append((chain, coefficient))
    chain = native.add(*terms)
    assert native.boundary(3, chain) == {}
    coordinates = native.top_coordinates(chain)
    row = vector(ZZ, [coordinates.get(label, 0) for label in native.top_labels()])
    data = json.loads((DIRECTORY / 'graph-family-defect-comparison.json').read_text())
    quotient = row*matrix(ZZ, data['producer_quotient_native_matrix'])
    residue = [int(x % mod) for x, mod in zip(quotient, data['producer_quotient_moduli'])]
    assert residue == [0]*5
    compact = json.loads((DIRECTORY / 'integral-compactification-maps.json').read_text())
    image = matrix(ZZ, compact['marked_jpush_homology_matrix'])*row
    return dict(accepted=True, input_sort=GRAPH_INPUT, output_sort=GRAPH_OUTPUT,
                automatic_promotions=0, actual_map='nested cubic-root mapY^3→X, then retained projective permutation',
                loop_indices=ii, leg_orientations=signs, projective_permutation=permutation,
                actual_graph_loop_chains=[[dict(start=list(edge[0]), axis=edge[1], coefficient=int(sign*c))
                    for edge, c in loop.items()] for loop, sign in zip(loops, signs)],
                signed_native_chain=[dict(address=int(a), coefficient=int(c)) for a, c in sorted(chain.items())],
                all_native_boundary_coefficients_zero=True,
                native84_coordinates=list(map(int, row)),
                marked_compact10_image=list(map(int, image)),
                compact_target_marking=compact['retained_target_marking'],
                geometric_compact_basis_supplied=False,
                producer_quotient_moduli=data['producer_quotient_moduli'], producer_quotient_residual=residue,
                complete_nested_root_family_index=729,
                full_loop_word_obstruction='H3(Y^3)=H1(Y)^tensor3; all120mapimages are generated by the120000checked products',
                primitive_cycle_from_saturation_claimed=False,
                authority='exact actual graph-edge/native pushforward arithmetic; written marked phase and integral compactification premises separate',
                guards=['actual closed edge loops, root sheets and oriented seams',
                        'source-premised marked phase homotopy, not actualXisotopy',
                        'compacttargetbasis transported through provenjstar, not physical cycle basis'],
                residuals=['actual primitive compact cycles in five mod3 directions',
                           'actual primitive boundary direction and nonsplitZ9gluing',
                           'complete integral MHS comparison'], native_benchmark_output=False)


def complement_fixture(mode='ordinary'):
    return dict(input_sort=CHOICE_INPUT, automatic_promotions=0,
                native_rank=84, weight_steps=[10, 40, 60, 84],
                coefficient_ring='Z' if mode == 'ordinary' else 'Z[1/3]',
                mode=mode, theta_entries=[[10, 0, 1], [40, 10, -2], [60, 40, 3]] if mode == 'ordinary' else [],
                weight_interpretation='retained rational SNC/Griffiths premise',
                quotient_bases='fixed transported10/30/20/24 bases',
                physical_geometric_section=False, source_card_cast=False)


def complement(packet):
    _authority(packet, complement_fixture())
    if packet['input_sort'] != CHOICE_INPUT or type(packet['native_rank']) is not int or packet['native_rank'] != 84:
        raise ValueError('literal native84 receiver required')
    if packet['weight_steps'] != [10, 40, 60, 84] or any(type(x) is not int for x in packet['weight_steps']):
        raise ValueError('actual saturated weightstep ranks required')
    if packet['weight_interpretation'] != 'retained rational SNC/Griffiths premise' or packet['quotient_bases'] != 'fixed transported10/30/20/24 bases' or packet['physical_geometric_section'] is not False:
        raise ValueError('weight premise and retained quotient/realization guard')
    data = json.loads((DIRECTORY / 'retained-complement-maps.json').read_text())
    frame = matrix(ZZ, data['adapted_unimodular_cohomology_frame'])
    assert abs(frame.det()) == 1
    bounds = [0, 10, 40, 60, 84]
    block = lambda i: next(b for b in range(4) if i < bounds[b+1])
    entries = packet['theta_entries']
    if type(entries) is not list or len(entries) > 64:
        raise ValueError('bounded sparse retained-choice entries')
    if packet['mode'] == 'ordinary':
        if packet['coefficient_ring'] != 'Z':
            raise ValueError('ordinary integral receiver requiresZ')
        theta = identity_matrix(ZZ, 84)
        seen = set()
        for triple in entries:
            if type(triple) is not list or len(triple) != 3 or any(type(x) is not int for x in triple):
                raise ValueError('integer sparseTheta triples')
            i, j, value = triple
            if not 0 <= i < 84 or not 0 <= j < 84 or block(i) <= block(j) or abs(value) > 100 or (i, j) in seen:
                raise ValueError('blocklower normalized unique boundedTheta entries')
            seen.add((i, j)); theta[i, j] = value
    elif packet['mode'] == 'deck-equivariant':
        if packet['coefficient_ring'] != 'Z[1/3]' or entries:
            raise ValueError('unique equivariant repair needsZ[1/3], no arbitraryTheta')
        theta = matrix(QQ, data['rational_equivariant_unique_normalized_change'])
        assert all(x.denominator().prime_divisors() in ([], [3]) for x in theta.list())
    else:
        raise ValueError('only reviewed ordinary/equivariant modes')
    changed = theta*frame
    inverse = changed.inverse()
    projections = []
    for b in range(4):
        select = diagonal_matrix(QQ, [int(bounds[b] <= i < bounds[b+1]) for i in range(84)])
        projections.append(inverse*select*changed)
    assert sum(projections) == identity_matrix(QQ, 84)
    assert all(p*q == (p if i == j else matrix(QQ, 84, 84))
               for i, p in enumerate(projections) for j, q in enumerate(projections))
    return dict(accepted=True, input_sort=CHOICE_INPUT, output_sort=CHOICE_OUTPUT,
                automatic_promotions=0, coefficient_ring=packet['coefficient_ring'], mode=packet['mode'],
                retained_theta_entries=entries, theta=[[str(x) for x in row] for row in theta],
                actual_cohomology_projections=[[[str(x) for x in row] for row in p] for p in projections],
                full_normalized_integer_fibre_parameters=2540,
                unique_equivariant_change_denominator=27,
                rational_deck_projector_denominators=[27, 9, 9, 27],
                cumulative_pure_sector_indices=[1, 3**9, 3**34, 3**73],
                ordinary_integral_complements_exist=True, integral_deck_equivariant_split=False,
                equivariant_after_inverting3=packet['mode']=='deck-equivariant',
                integral_MHS_split_claimed=False, geometric_sections_supplied=False,
                authority='exact supplied native cohomology choice/projection maps; written fullfibre and weight interpretation separate',
                guards=['actual unimodular native84 frame and fixed quotientbases',
                        'ordinary complements differ from deck/MHS sections',
                        'sparse64-entry resource is a callable slice of the full2540parameter fibre'],
                residuals=['physical geometric sections and primitive cycle maps',
                           'full integral MHS extension classification'], native_benchmark_output=False)
