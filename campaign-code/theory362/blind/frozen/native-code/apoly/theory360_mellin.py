"""Exact contour/strip guards for the original clock and actual SNC operator.

The mathematical integral realization is proved separately. This receiver
checks supplied parameters and exact tail coefficients; it neither evaluates a
Fox-H function nor substitutes a probability clock or a Hilbert carrier.
"""
from fractions import Fraction
import theory359_metric as metric

INPUT = 'ActualOriginalClockMellinInput360'
OUTPUT = 'ActualOriginalClockMellinConstruction360'
CLOCK = 'Psi(a)=1/2 integral_0^infinity exp(-x) log(1+3a/(4x^2)) dx'


def rational(value):
    if type(value) is not str or len(value) > 64:
        raise ValueError('bounded literal canonical rational string required')
    try:
        result = Fraction(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('invalid rational')
    if str(result) != value or abs(result.numerator) > 10**6 or result.denominator > 10**6:
        raise ValueError('bounded canonical rational required')
    return result


def fixture(mode='positive-scalar'):
    return dict(input_sort=INPUT, automatic_promotions=0, clock=CLOCK,
                mode=mode, time='4', contour='1', cutoff='64',
                argument='9/4' if mode == 'positive-scalar' else ('0' if mode == 'zero-scalar' else None),
                moment_exponent=['1/3', '2'],
                metric=None if mode != 'snc-operator' else dict(
                    input_sort=metric.INPUT, automatic_promotions=0,
                    carrier='1+z1^3+z2^3+z3^3+z4^3=0 in (C*)^4',
                    normal_indices=[1, 2, 3], epsilon='1/6', root_index=2,
                    branch='principal cube root of h with Re(h)>0', phase_grid12=[1, 3, 8],
                    metric='full pullback of sum |dlog zi|^2'))


def construct(packet):
    fields = {'input_sort', 'automatic_promotions', 'clock', 'mode', 'time',
              'contour', 'cutoff', 'argument', 'moment_exponent', 'metric'}
    if type(packet) is not dict or set(packet) != fields or packet['input_sort'] != INPUT:
        raise ValueError('literal original-clock Mellin fields required')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0:
        raise ValueError('strict zero automatic promotions')
    if packet['clock'] != CLOCK:
        raise ValueError('actual original continuous clock required')
    mode = packet['mode']
    if mode not in ('positive-scalar', 'zero-scalar', 'snc-operator'):
        raise ValueError('actual declared scalar or SNC operator mode required')
    u, c, cutoff = [rational(packet[k]) for k in ('time', 'contour', 'cutoff')]
    if not 0 < u <= 16 or not 0 < c < u/2 or cutoff <= 0:
        raise ValueError('time0<u<=16, open Mellin contour0<c<u/2 and positive cutoff required')
    exponent = packet['moment_exponent']
    if type(exponent) is not list or len(exponent) != 2:
        raise ValueError('literal real/imaginary moment exponent required')
    real, imaginary = map(rational, exponent)
    ceiling_half = -((-u.numerator)//(2*u.denominator))
    upper = 1/c + Fraction(4, 3)**ceiling_half/(u/2-c)
    curvature = max(c, u/2-c)**2 + u/8
    prefactor = curvature*upper/cutoff
    out = dict(accepted=True, input_sort=INPUT, output_sort=OUTPUT, automatic_promotions=0,
               mode=mode, time=str(u), contour=str(c), cutoff=str(cutoff),
               moment_exponent=[str(real), str(imaginary)],
               complex_moment_strip=[str(-u/2), '1/2'],
               absolute_moment_finite=-u/2 < real < Fraction(1, 2),
               positive_real_moment_threshold='1/2', original_clock_first_moment_infinite=True,
               logarithmic_second_derivative_bound=str(curvature),
               contour_L1_upper=str(upper), tail_prefactor_over_pi=str(prefactor),
               contour_transform='C_u(s)=integral_0^infinity a^(s-1)*exp(-u*Psi(a))*da',
               integral_realization='written original-clock Fourier/Mellin inversion, not a finite Gamma quotient',
               contour_values_numerically_evaluated=False, foxh_identification=False,
               authority='exact rational strip/tail guards; written analytic contour and Bochner proof separate',
               guards=['positive original-clock time', 'open contour and positive-real branches',
                       'zero mode separate from inverse powers', 'actual positive gap and fixed normalized-volume Hilbert receiver'],
               residuals=['actual Gamma quotient or Fox-H evaluation', 'different diffuse algebra/state/domain map',
                          'optimal complete entropy and L-infinity analytic response'],
               native_benchmark_output=False)
    if mode == 'snc-operator':
        if packet['argument'] is not None or type(packet['metric']) is not dict:
            raise ValueError('actual SNC metric operand and no scalar argument required')
        geometry = metric.construct(packet['metric'])
        gap = Fraction(geometry['spectral_gap_lower'])
        assert gap > 0
        out.update(metric_construction=geometry, spectral_gap_lower=str(gap),
                   exact_power_factor={'base': str(gap), 'exponent': str(-c)},
                   operator_tail_bound='tail_prefactor_over_pi*gap^(-contour)/pi',
                   operator='P0+(1/(2*pi*i))*integral C_u(s)*L_Q^(-s) ds',
                   zero_sector_retained=True, constants_eigenvalue='1',
                   hilbert_trace_class=u > 3, normalized_volume_state_preserved=True,
                   unital_algebra_map_to_other_receiver_supplied=False)
    else:
        if packet['metric'] is not None:
            raise ValueError('scalar mode cannot carry an unused changed metric')
        argument = rational(packet['argument'])
        if mode == 'zero-scalar':
            if argument != 0:
                raise ValueError('zero mode requires argument0')
            out.update(argument='0', exact_scalar_value='1', tail_prefactor_over_pi='0',
                       exact_power_factor=None, scalar_tail_bound='0', inverse_power_at_zero_used=False)
        else:
            if argument <= 0:
                raise ValueError('positive scalar argument required')
            out.update(argument=str(argument), exact_power_factor={'base': str(argument), 'exponent': str(-c)},
                       scalar_tail_bound='tail_prefactor_over_pi*argument^(-contour)/pi')
    return out


receive_packet = construct
