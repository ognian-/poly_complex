"""Actual original-clock probability cells from certified Laplace moments.

Thorin quadrature encloses Psi; its nodes are never law atoms. Quadratic
minorants and a high positive moment bound the actual transformed law.
"""
from fractions import Fraction as Q
from math import isqrt
from theory358_thorin import exp_negative, logarithm, down, up
from theory360_mellin import CLOCK

INPUT = 'ActualOriginalClockLawCellInput361'
OUTPUT = 'ActualOriginalClockLawCellConstruction361'


def fixture():
    return dict(input_sort=INPUT, automatic_promotions=0, clock=CLOCK,
                time=1, laplace_rate='1', transformed_cell=['1/20', '19/20'],
                high_moment=64, quadrature_cells=512, near_zero='1/512',
                tail='12', atomic_law_substitution=False)


def rational(raw):
    if type(raw) is not str or len(raw) > 40:
        raise ValueError('literal canonical rational required')
    value = Q(raw)
    if str(value) != raw or max(abs(value.numerator), value.denominator) > 10**6:
        raise ValueError('canonical bounded rational required')
    return value


def clock_enclosure(a, resource, eta, radius):
    """NEW dyadic-stratified monotone rectangles on the original integral.

    Small cells near zero avoid the uniform-rectangle singularity cost.
    Elementary outward exp/log kernels are inherited necessary inputs.
    """
    if type(resource) is not int or not 64 <= resource <= 512 or not 0 < eta < radius <= 12 or 1+a/eta**2 > 10**8:
        raise ValueError('stratified clock quadrature resource guards')
    scale = 10**8
    sqrt_lo = Q(isqrt(3*scale**2), scale)
    sqrt_hi = sqrt_lo+Q(1, scale)
    b_lo, b_hi = sqrt_lo/2, sqrt_hi/2
    c_lo, c_hi = sqrt_lo/8, sqrt_hi/8
    blocks = []
    left = eta
    while left < radius:
        right = min(2*left, radius)
        blocks.append((left, right))
        left = right
    if len(blocks) > 64:
        raise ValueError('finite dyadic strata resource')
    per_block = resource//len(blocks)
    if per_block < 4:
        raise ValueError('at least four rectangles per stratum')
    lo = hi = Q(0)
    for left, right in blocks:
        width = (right-left)/per_block
        for j in range(per_block):
            a_left, a_right = left+j*width, left+(j+1)*width
            e_lo, _ = exp_negative(b_hi*a_right)
            _, e_hi = exp_negative(b_lo*a_left)
            l_lo, _ = logarithm(1+a/a_right**2)
            _, l_hi = logarithm(1+a/a_left**2)
            lo += 2*c_lo*width*e_lo*l_lo
            hi += 2*c_hi*width*e_hi*l_hi
    _, near_log = logarithm(1+a/eta**2)
    near_error = 2*c_hi*eta*(near_log+2)
    _, tail_exp = exp_negative(b_lo*radius)
    tail_error = 2*c_hi*a*tail_exp/(b_lo*radius**2)
    hi += near_error+tail_error
    return dict(Psi_interval=[str(down(lo)), str(up(hi))],
                near_zero_error=str(up(near_error)), tail_error=str(up(tail_error)),
                dyadic_strata=[[str(l), str(r)] for l, r in blocks],
                rectangles_used=len(blocks)*per_block,
                quadrature_law_atoms=False)


def construct(packet):
    if type(packet) is not dict or set(packet) != set(fixture()):
        raise ValueError('literal law-cell fields required')
    if packet['input_sort'] != INPUT or packet['clock'] != CLOCK:
        raise ValueError('actual original-clock receiver required')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0 or packet['atomic_law_substitution'] is not False:
        raise ValueError('strict authority and non-atomic-substitution guard')
    time = packet['time']
    count = packet['high_moment']
    if type(time) is not int or not 1 <= time <= 4 or type(count) is not int or not 3 <= count <= 100:
        raise ValueError('positive integer time and bounded high moment')
    rate = rational(packet['laplace_rate'])
    if rate <= 0 or count*rate > 100:
        raise ValueError('positive bounded Laplace moment rates')
    cell = packet['transformed_cell']
    if type(cell) is not list or len(cell) != 2:
        raise ValueError('two actual transformed-cell endpoints')
    left, right = map(rational, cell)
    if not 0 < left < right < 1:
        raise ValueError('finite original-law cell with0<left<right<1')
    moments = {}
    eta, tail = rational(packet['near_zero']), rational(packet['tail'])
    for power in (1, 2, count):
        result = clock_enclosure(power*rate, packet['quadrature_cells'], eta, tail)
        psi_lo, psi_hi = map(Q, result['Psi_interval'])
        if time*psi_hi > 20:
            raise ValueError('certified exponential enclosure resource exceeded')
        lo, _ = exp_negative(time*psi_hi)
        _, hi = exp_negative(time*psi_lo)
        assert 0 <= lo <= hi <= 1
        moments[power] = dict(power=power, rate=str(power*rate),
                              laplace_probability_moment_interval=[str(lo), str(hi)],
                              original_Psi_interval=result['Psi_interval'],
                              near_zero_error=result['near_zero_error'],
                              infinite_tail_error=result['tail_error'],
                              dyadic_strata=result['dyadic_strata'],
                              rectangles_used=result['rectangles_used'])
    first_lo, first_hi = map(Q, moments[1]['laplace_probability_moment_interval'])
    second_lo, second_hi = map(Q, moments[2]['laplace_probability_moment_interval'])
    high_lo, high_hi = map(Q, moments[count]['laplace_probability_moment_interval'])
    centre, radius = (left+right)/2, (right-left)/2
    square_upper = second_hi-2*centre*first_lo+centre**2
    lower = max(Q(0), 1-square_upper/radius**2)
    outside_lower = max(Q(0), (high_lo-right**count)/(1-right**count))
    upper = 1-outside_lower
    assert 0 <= lower <= upper <= 1
    return dict(accepted=True, input_sort=INPUT, output_sort=OUTPUT,
                automatic_promotions=0, original_clock=CLOCK,
                time=time, transformed_variable='Y=exp(-laplace_rate*S_time)',
                transformed_cell=cell,
                actual_S_cell=['-log('+str(right)+')/'+str(rate),
                               '-log('+str(left)+')/'+str(rate)],
                probability_interval=[str(down(lower)), str(up(upper))],
                moments=[moments[k] for k in (1, 2, count)],
                quadratic_minorant={'centre': str(centre), 'radius': str(radius),
                                     'formula': '1-(Y-centre)^2/radius^2',
                                     'expected_square_upper': str(square_upper)},
                outside_right_probability_lower=str(down(outside_lower)),
                upper_certificate='E[Y^N]<=right^N+(1-right^N)*P(Y>right)',
                actual_probability_cell=True, law_atoms_supplied=False,
                quadrature_atoms_relabelled_as_law=False,
                infinite_first_moment_retained=True,
                authority='exact outward rational arithmetic; written actual-law moment/envelope argument',
                guards=['actual original Laplace law and normalized time',
                        'Thorin nodes enclosePsi and do not discretize the law',
                        'finite actual cell with retained logarithmic endpoints',
                        'coarse enclosure may be[0,1] on other resources'],
                residuals=['arbitrary prescribed cell resolution', 'coercive full Stein-chart inverse',
                           'Fox-H special-function representation', 'global law identifiability'],
                native_benchmark_output=False)


receive_packet = construct
