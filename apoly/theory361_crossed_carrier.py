"""Literal actual three-branch torus crossed product and seam receiver.

Exact finite address arithmetic checks written geometric/algebraic maps;
it never turns a measurable selector into a smooth geometric producer.
"""
from fractions import Fraction as Q
from itertools import product
from theory359_metric import rational
from theory360_mellin import CLOCK
from theory360_complex_support import construct as finite_support, fixture as finite_fixture

INPUT = 'ActualThreeBranchDeckCrossedInput361'
OUTPUT = 'ActualThreeBranchDeckCrossedConstruction361'
GROUP = tuple(product(range(3), repeat=4))


def add(a, b):
    return tuple((x+y) % 3 for x, y in zip(a, b))


def subtract(a, b):
    return tuple((x-y) % 3 for x, y in zip(a, b))


def fixture(probe='trace-and-domain'):
    return dict(input_sort=INPUT, automatic_promotions=0,
                carrier='1+z1^3+z2^3+z3^3+z4^3=0 in (C*)^4',
                epsilon='1/4', normal_indices=[1, 2, 3],
                branches=[0, 1, 2], branch='principal cube root of h with Re(h)>0',
                group='C3^4', selector='[0,1/3)^3 x {0}',
                state='mu(theta)dtheta/(3Z), mu=sqrt(det H), Z=integral_T3 mu',
                metric='full pullback of sum |dlog zi|^2',
                geometric_domain='branchwise H1 with cyclic cube-face trace matching',
                clock=CLOCK, probe=probe, n=2,
                displacement=[1, 0, 0, 0], amplitudes=['1', '1', '1'],
                clock_time='1/2', source_card_cast=False)


def construct(packet):
    baseline = fixture()
    if type(packet) is not dict or set(packet) != set(baseline) or packet['input_sort'] != INPUT:
        raise ValueError('literal actual crossed-product fields required')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0 or packet['source_card_cast'] is not False:
        raise ValueError('strict actual receiver authority guard')
    for key in ('carrier', 'normal_indices', 'branches', 'branch', 'group', 'selector',
                'state', 'metric', 'geometric_domain', 'clock'):
        if type(packet[key]) is not type(baseline[key]) or packet[key] != baseline[key]:
            raise ValueError('actual geometry/state/domain guard: '+key)
    # bool is not a literal geometric branch or coordinate.
    if any(type(x) is not int for x in packet['normal_indices']+packet['branches']):
        raise ValueError('integer coordinates and all three branch indices')
    radius = rational(packet['epsilon'])
    if radius <= 0 or 3*radius**3 >= 1:
        raise ValueError('positive actual radius with3epsilon^3<1')
    if packet['probe'] not in ('trace-and-domain', 'complex-density-transfer'):
        raise ValueError('only reviewed actual carrier profiles')
    finite = finite_fixture(packet['n'])
    finite.update(displacement=packet['displacement'], amplitudes=packet['amplitudes'],
                  time=packet['clock_time'])
    # Necessary finite matrix input to the NEW actual diffuse *-map, not a
    # new proof of the preceding finite support result.
    density = finite_support(finite)
    index = {g: i for i, g in enumerate(GROUP)}
    seam_rows = []
    for g in GROUP:
        for axis in range(3):
            shift = tuple(int(j == axis) for j in range(4))
            neighbour = add(g, shift)
            assert neighbour[3] == g[3]
            seam_rows.append(dict(label=list(g), axis=axis,
                                  upper_face='1/3', matched_label=list(neighbour),
                                  matched_lower_face='0'))
    unit_checks = product_checks = 0
    for g in GROUP:
        for h in GROUP:
            s = subtract(g, h)
            assert add(s, h) == g
            assert subtract(h, g) == tuple((-v) % 3 for v in s)
            unit_checks += 1
            for k in GROUP:
                assert add(subtract(g, h), subtract(h, k)) == subtract(g, k)
                product_checks += 1
    assert unit_checks == 6561 and product_checks == 531441
    char_multiplicities = [0]*5
    for left in GROUP:
        for right in GROUP:
            char_multiplicities[sum(a != b for a, b in zip(left, right))] += 1
    assert char_multiplicities == [81*x for x in (1, 8, 24, 32, 16)]
    # Equal determinant does not decide form-domain membership. Explicit
    # diagonal address vector has a jump on a retained cyclic cube face.
    jump = [1 if g == (0, 0, 0, 0) else 0 for g in GROUP]
    disagreements = [row for row in seam_rows
                     if jump[index[tuple(row['label'])]] != jump[index[tuple(row['matched_label'])]]]
    assert len(disagreements) == 6
    c = 3*radius**6/(1-3*radius**3)**2
    # Independent rational positive-point hostile for nonlinear clocks.
    clock_c = Q(3, 4)
    joint_argument = 1+clock_c*(1+1)
    product_argument = (1+clock_c)**2
    assert joint_argument < product_argument
    result = dict(accepted=True, input_sort=INPUT, output_sort=OUTPUT,
                  automatic_promotions=0, epsilon=str(radius),
                  actual_geometry={'branches': [0, 1, 2],
                    'map': ['epsilon*exp(2pi*i*theta1)', 'epsilon*exp(2pi*i*theta2)',
                            'epsilon*exp(2pi*i*theta3)', 'omega^k*eta*(1+sum zi^3)^(1/3)'],
                    'eta_cube': '-1', 'fourth_deck_acts_on_actual_branches': True,
                    'free_group_order': 81, 'metric_uniform_bound_c': str(c)},
                  actual_algebra='Linf(K,tauK) crossed C3^4 = M81(Linf(F,nu))',
                  actual_trace='integral_F Tr(A(y))/81 dnu(y), nu=27mu/Z dy',
                  matrix_units='e_g,h=1_(gF)*lambda_(g-h)*1_(hF)',
                  trace_of_each_diagonal_unit='1/81', matrix_unit_checks=unit_checks,
                  composable_product_checks=product_checks,
                  finite_matrix_embedding_unital=True, finite_matrix_embedding_trace_preserving=True,
                  centre_diffuse=True, factor_claimed=False,
                  finite_deck_fixed_algebra='Linf(F) tensor C[C3^4]',
                  fixed_algebra_fibre_dimension=81, scalar_primitivity=False,
                  deck_generator='sum_j(2I-Ad(lambda_ej)-Ad(lambda_ej)^*)',
                  gamma_lambdas=[0, 3, 6, 9, 12], gamma_pair_counts=char_multiplicities,
                  seam_matching=seam_rows, discontinuous_projector_hostile_seams=disagreements,
                  geometric_scalar_kernel_dimension=3, geometric_crossed_L2_kernel_dimension=243,
                  joint_positive_deck_geometric_kernel_dimension=81,
                  embedded_constant_matrix_form_domain_dimension=243,
                  embedded_diagonal_form_domain_dimension=3,
                  all_matrix_units_in_geometric_H1=False,
                  selected_density_in_geometric_H1=False,
                  finite_positive_deck_time_repairs_geometric_H1=False,
                  smooth_global_section=False, section_obstruction='3*s_*=Id on Z^3 impossible',
                  joint_clock_additive=False,
                  positive_integrand_counterexample={'joint_log_argument': str(joint_argument),
                                                    'product_log_argument': str(product_argument)},
                  n=packet['n'], density_transfer=packet['probe']=='complex-density-transfer',
                  normalized_ancillary_trace='tauM tensor Tr/n',
                  authority='exact literal finite address/branch/seam arithmetic; written geometric/normal-CP/state-domain proof separate',
                  guards=['all three actual branches and full metric probability measure',
                          'measurable matrix map retains selector and H1 seam obstruction',
                          'finite Gamma fixed algebra is not scalar',
                          'geometric and bounded deck generators have distinct domains',
                          'finite-fibre support/rank is not diffuse Hilbert dimension'],
                  residuals=['relative-to-E optimal complete entropy', 'global affine geometric receiver',
                             'smooth retained descent with actual gluing data', 'same-carrier Floer realization'],
                  native_benchmark_output=False)
    if packet['probe'] == 'complex-density-transfer':
        result['consumed_finite_density'] = density
        result['actual_diffuse_transfer'] = dict(normalized_trace='1',
                        fibre_rank=1, expectation_fibre_rank=81,
                        ambient_fibre_kernel_dimension=81*packet['n']-81,
                        positive_deck_time_support='the actual diffuse image of the finite expectation support',
                        relative_entropy='same finite trace expression integrated against actualnu',
                        geometric_entropy_production_finite_claimed=False)
    return result


receive_packet = construct
