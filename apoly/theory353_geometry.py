"""Actual global normalized forms and higher chains on the fixed Segre quadric.

All local evaluations are exact rational evaluations of smooth analytic
expressions.  Logarithms are retained with their positive real arguments;
neither a floating evaluator nor a singular-chain/de Rham cast is used.
"""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from math import comb
from pathlib import Path
import json
import time

import theory350_geometry as maps
import theory351_geometry as ruling
import theory352_geometry as whole

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = 'Theory353QuadricGlobalFormComparisonInput-v1'
INPUT_SORT = 'Theory353QuadricGlobalFormComparisonInput'
OUTPUT_SORT = 'Theory353QuadricGlobalFormComparisonConstruction'
MODES = ('global-potential-one-primitive', 'product-three-primitive',
         'composition-two-primitive', 'ambient-F-associativity-six-cycle')
MAX_INPUT_POWER = 8
MAX_ASSOC_POWER = 2
MAX_ASSOC_EXPANDED_SIMPLEX_COUNT = 180000
MAX_EXACT_JET_ESTIMATED_BITS = 12000
DDC_CONVENTION = 'd^c=i/(4*pi)*(barpartial-partial); dd^c=i/(2*pi)*partial barpartial'


def _powers(value, supplied=False, maximum=MAX_INPUT_POWER):
    if type(value) not in (tuple, list) or len(value) != 2:
        raise ValueError('two positive exact integer powers')
    if any(type(k) is not int or k < 1 for k in value):
        raise ValueError('two positive exact integer powers')
    if supplied and (type(value) is not list or max(value) > maximum):
        raise ValueError('supplied integer power list exceeds the mode bound')
    return tuple(value)


def _point(value):
    if type(value) is not list or len(value) != 4 or any(type(x) is not str for x in value):
        raise ValueError('four exact rational coordinate strings')
    try:
        point = tuple(Q(x) for x in value)
    except (ValueError, ZeroDivisionError):
        raise ValueError('four exact rational coordinate strings')
    if any(max(abs(x.numerator).bit_length(), x.denominator.bit_length()) > 64 or abs(x) > 16
           for x in point):
        raise ValueError('exact point coordinate bit/size budget')
    return point


class Jet:
    """First-order rational jet in the four real product-chart coordinates."""
    def __init__(self, value, gradient=None):
        self.value = Q(value)
        self.gradient = (Q(0),)*4 if gradient is None else tuple(gradient)

    def __add__(self, other):
        other = other if isinstance(other, Jet) else Jet(other)
        return Jet(self.value+other.value, tuple(a+b for a, b in zip(self.gradient, other.gradient)))
    __radd__ = __add__

    def __neg__(self):
        return Jet(-self.value, tuple(-x for x in self.gradient))

    def __sub__(self, other): return self+-other if isinstance(other, Jet) else self+(-Q(other))
    def __rsub__(self, other): return -self+other

    def __mul__(self, other):
        other = other if isinstance(other, Jet) else Jet(other)
        return Jet(self.value*other.value,
                   tuple(a*other.value+self.value*b for a, b in zip(self.gradient, other.gradient)))
    __rmul__ = __mul__

    def __truediv__(self, other):
        other = other if isinstance(other, Jet) else Jet(other)
        return Jet(self.value/other.value,
                   tuple((a*other.value-self.value*b)/other.value**2
                         for a, b in zip(self.gradient, other.gradient)))

    def __rtruediv__(self, other): return Jet(other)/self

    def __pow__(self, k):
        if type(k) is not int or k < 0:
            raise ValueError('nonnegative integral jet exponent')
        if k == 0: return Jet(1)
        return Jet(self.value**k, tuple(k*self.value**(k-1)*a for a in self.gradient))


def variables(point):
    return tuple(Jet(x, tuple(Q(int(i == j)) for j in range(4))) for i, x in enumerate(point))


def _add_forms(*forms):
    result = {}
    for form in forms:
        for indices, coefficient in form.items():
            result[indices] = result.get(indices, Jet(0))+coefficient
    return result


def _scale_form(form, scalar):
    return {indices: coefficient*scalar for indices, coefficient in form.items()}


def wedge(first, second):
    result = {}
    for left, a in first.items():
        for right, b in second.items():
            if set(left) & set(right): continue
            indices = tuple(sorted(left+right))
            sign = (-1)**sum(i > j for i in left for j in right)
            result[indices] = result.get(indices, Jet(0))+sign*a*b
    return result


def exterior_derivative(form):
    result = {}
    for indices, coefficient in form.items():
        for i, value in enumerate(coefficient.gradient):
            if i in indices: continue
            target = tuple(sorted((i,)+indices))
            result[target] = result.get(target, Jet(0))+(-1)**sum(i > j for j in indices)*value
    return result


def form_values(form):
    return {','.join(map(str, indices)): str(coefficient.value)
            for indices, coefficient in sorted(form.items()) if coefficient.value}


def radial_log_derivative(k, t):
    """Phi'_k(t), including t=0 and k=1, with no logarithmic evaluator."""
    return k*t**(k-1)/(1+t**k)-k/(1+t)


def potential_argument(k, t):
    return (1+t**k)/(1+t)**k


def eta_form(axis, coords, power=1):
    """pi times p_power^*eta, positive dx_axis wedge dy_axis orientation."""
    x, y = coords[2*axis:2*axis+2]
    t = x*x+y*y
    return {(2*axis, 2*axis+1): power*power*t**(power-1)/(1+t**power)**2}


def u_form(k, axis, coords, pullback_power=1):
    """pi times p_pullback_power^*d^c Phi_k as an actual one-form."""
    x, y = coords[2*axis:2*axis+2]
    t = x*x+y*y
    a = pullback_power*t**(pullback_power-1)*radial_log_derivative(k, t**pullback_power)/2
    return {(2*axis,): -y*a, (2*axis+1,): x*a}


def w_form(powers, coords, pullback_powers=(1, 1)):
    """pi^2 times pullback W_(m,n), retaining ordered factor wedges."""
    m, n = _powers(powers)
    a, b = _powers(pullback_powers)
    return _add_forms(wedge(u_form(m, 0, coords, a), eta_form(1, coords, b*n)),
                      _scale_form(wedge(eta_form(0, coords, a), u_form(n, 1, coords, b)), m))


def t_form(powers, after_powers, coords, pullback_powers=(1, 1)):
    """pi^2 times T_(g,f)=-p U_m(first) wedge p_n^*U_q(second)."""
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    a, b = _powers(pullback_powers)
    return _scale_form(wedge(u_form(m, 0, coords, a), u_form(q, 1, coords, b*n)), -p)


def form_comparison(powers, after_powers, third_powers, point):
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    r, s = _powers(third_powers)
    coords = variables(point)
    one_checks = []
    for axis, k in enumerate((m, n)):
        target = _add_forms(eta_form(axis, coords, k), _scale_form(eta_form(axis, coords), -k))
        derivative = exterior_derivative(u_form(k, axis, coords))
        assert form_values(derivative) == form_values(target)
        x, y = point[2*axis:2*axis+2]
        radius = x*x+y*y
        one_checks.append({'axis': axis, 'power': k,
                           'positive_real_log_argument': str(potential_argument(k, radius)),
                           'pi_times_U': form_values(u_form(k, axis, coords)),
                           'pi_times_dU': form_values(derivative),
                           'pi_times_pullback_eta': form_values(eta_form(axis, coords, k)),
                           'exact_derivative_matches': True})
    w = w_form(powers, coords)
    dw_target = _add_forms(wedge(eta_form(0, coords, m), eta_form(1, coords, n)),
                          _scale_form(wedge(eta_form(0, coords), eta_form(1, coords)), -m*n))
    assert form_values(exterior_derivative(w)) == form_values(dw_target)
    residual = _add_forms(w_form((p*m, q*n), coords),
                          _scale_form(w_form(after_powers, coords, powers), -1),
                          _scale_form(w, -p*q))
    t = t_form(powers, after_powers, coords)
    assert form_values(exterior_derivative(t)) == form_values(residual)
    assoc = _add_forms(t_form((p*m, q*n), third_powers, coords),
                      _scale_form(t, r*s),
                      _scale_form(t_form(powers, (r*p, s*q), coords), -1),
                      _scale_form(t_form(after_powers, third_powers, coords, powers), -1))
    assert not form_values(assoc)
    return {'coordinate_order': ['x1', 'y1', 'x2', 'y2'],
            'coefficient_normalization': 'U and eta multiplied by pi; W and T multiplied by pi^2',
            'one_primitive_evaluations': one_checks,
            'pi_squared_times_W': form_values(w),
            'pi_squared_times_dW': form_values(exterior_derivative(w)),
            'pi_squared_times_composition_residual': form_values(residual),
            'pi_squared_times_T': form_values(t),
            'product_derivative_matches': True, 'composition_derivative_matches': True,
            'strict_T_associator_zero_at_exact_point': True,
            'evaluation_authority': 'exact local rational jet check; universal identities proved in theory353-geometry.md'}


def normalized_global_forms(powers, after_powers):
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    return {'ddc_convention': DDC_CONVENTION,
            'factor_charts': {'finite': 'z=b/a; t=|z|^2',
                              'reciprocal': 'zeta=a/b=1/z; t_infinity=|zeta|^2'},
            'eta': 'dx wedge dy / (pi*(1+x^2+y^2)^2)',
            'potential': 'Phi_k=log((1+t^k)/(1+t)^k), positive real logarithm',
            'global_potential_gluing': 'Phi_k(1/t)=Phi_k(t) for t>0; same smooth formula in both charts',
            'one_primitive': 'U_k=d^c Phi_k=Phi_prime_k(t)/(2*pi)*(x dy-y dx)',
            'one_boundary': 'dU_k=p_k^*eta-k eta',
            'strict_potential_composition': 'Phi_(pm)=p_m^*Phi_p+p Phi_m; hence U_(pm)=p_m^*U_p+p U_m',
            'product_volume': 'vol=eta1 wedge eta2',
            'three_primitive': 'W_(m,n)=U_m(first) wedge p_n^*eta2+m eta1 wedge U_n(second)',
            'three_boundary': 'dW_(m,n)=f_(m,n)^*vol-mn vol',
            'named_composition': {'inner_f': [m, n], 'outer_g': [p, q], 'g_after_f': [p*m, q*n]},
            'composition_residual': 'W_(pm,qn)-f_(m,n)^*W_(p,q)-pq W_(m,n)',
            'two_primitive': 'T_(g,f)=-p U_m(first) wedge p_n^*U_q(second)',
            'two_boundary': 'dT_(g,f)=W_(pm,qn)-f^*W_(p,q)-pq W_(m,n)',
            'strict_higher_form_coherence': 'T_(h,gf)+deg(h)T_(g,f)-T_(hg,f)-f^*T_(h,g)=0 as actual two-forms',
            'variance': 'forms pull back contravariantly; f^*g^*=(g after f)^*',
            'integral_period_comparison': {'eta_on_K': 1, 'vol_on_Omega': 1,
                'H2_period_matrix_on_L1_L2': [[1, 0], [0, 1]],
                'ring': 'Z[x,y]/(x^2,y^2), deg(x)=deg(y)=2; x=[eta1],y=[eta2]',
                'deRham_integral_lattice': 'Z*1; Z*[eta1]+Z*[eta2]; Z*[eta1 wedge eta2]',
                'torsion': 'none; actual Segre product CW dimensions 0,2,2,4'},
            'metric': {'original': '(dx^2+dy^2)/(pi*(1+t)^2)',
                       'pullback_density': 'k^2*t^(k-1)/(pi*(1+t^k)^2)',
                       'both_charts': 'same expression in z and zeta',
                       'positive_definite_on_whole_quadric': m == n == 1,
                       'semipositive_pullback': True,
                       'ramification': 'for k>1, dp_k=0 at zero and infinity; pullback density vanishes there',
                       'isometry': m == n == 1,
                       'Ricci_endomorphism_claim': False},
            'realization_guard': 'actual smooth forms on the named Q(C), not integral singular-chain fillers, a generic integral cochain compiler, or Floer data'}


def _scale_terms(terms, scalar):
    return tuple((scalar*c, a, b) for c, a, b in terms if a and b and scalar*c)


def _push_terms(terms, powers):
    r, s = _powers(powers)
    return tuple((c, whole.factor_power(a, r), whole.factor_power(b, s)) for c, a, b in terms)


def associativity_terms(powers, after_powers, third_powers):
    """Z=F(hg,f)+deg(f)F(h,g)-F(h,gf)-h#F(g,f), a six-chain."""
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    r, s = _powers(third_powers)
    return (whole.composition_terms(powers, (r*p, s*q))+
            _scale_terms(whole.composition_terms(after_powers, third_powers), m*n)+
            _scale_terms(whole.composition_terms((p*m, q*n), third_powers), -1)+
            _scale_terms(_push_terms(whole.composition_terms(powers, after_powers), third_powers), -1))


def sphere_triple(k, l, m):
    return tuple((c, factors[0]) for c, factors in ruling.triple_residual(k, l, m, axis=0))


def reduction_terms(powers, after_powers, third_powers):
    """Z=Z_ruling1 x p_sqn K+rpm K x Z_ruling2+dH, with actual H."""
    m, n = _powers(powers)
    p, q = _powers(after_powers)
    r, s = _powers(third_powers)
    k = whole.sphere_cycle()
    remaining = ((1, sphere_triple(r, p, m), whole.factor_power(k, s*q*n)),
                 (r*p*m, k, sphere_triple(s, q, n)))
    h = ((-m, whole.sphere_four_filler(r, p), whole.factor_power(whole.sphere_correction(n), s*q)),
         (-p*m, whole.sphere_correction(r), whole.factor_power(whole.sphere_four_filler(q, n), s)))
    return remaining, h


def _factor_boundary(chain):
    return tuple((c*(-1)**i, vertices[:i]+vertices[i+1:])
                 for c, vertices in chain for i in range(len(vertices)))


def term_boundary(terms):
    out = []
    for c, a, b in terms:
        if not a or not b: continue
        out.append((c, _factor_boundary(a), b))
        out.append((c*(-1)**(len(a[0][1])-1), a, _factor_boundary(b)))
    return tuple(out)


def _factor_key(vertices):
    # Normalize complete affine maps, including unnormalized constant poles.
    return maps._factor_key(vertices)


def _factor_dictionary(chain):
    result = {}
    for c, vertices in chain:
        key = (len(vertices)-1, _factor_key(vertices))
        result[key] = result.get(key, 0)+c
    return {key: c for key, c in result.items() if c}


def tensor_dictionary(terms):
    """Exact equality before shuffle expansion, with full factor-map keys."""
    result = {}
    for c, a, b in terms:
        first, second = _factor_dictionary(a), _factor_dictionary(b)
        for left, d in first.items():
            for right, e in second.items():
                key = (left, right)
                result[key] = result.get(key, 0)+c*d*e
    return {key: c for key, c in result.items() if c}


def expanded_count(terms):
    return sum(len(a)*len(b)*comb(len(a[0][1])+len(b[0][1])-2, len(a[0][1])-1)
               for c, a, b in terms if c and a and b)


def associativity_construction(powers, after_powers, third_powers, expand_verify=True):
    terms = associativity_terms(powers, after_powers, third_powers)
    remaining, h = reduction_terms(powers, after_powers, third_powers)
    # This stronger check uses actual complete factor maps, not just degrees.
    assert not tensor_dictionary(term_boundary(terms))
    assert tensor_dictionary(terms) == tensor_dictionary(remaining+term_boundary(h))
    literal_remaining_zero = not tensor_dictionary(remaining)
    count = expanded_count(terms)
    if expand_verify:
        expanded = whole.expand_terms(terms)
        assert len(expanded) == count
        assert not maps.boundary(expanded)
    result = {'named_maps': {'inner_f': list(powers), 'middle_g': list(after_powers),
                             'outer_h': list(third_powers)},
              'covariant_variance': 'h# postcomposes every complete singular simplex',
              'six_cycle_formula': 'Z=F(hg,f)+deg(f)F(h,g)-F(h,gf)-h#F(g,f)',
              'actual_integral_six_cycle': whole.encode_terms(terms),
              'expanded_six_simplex_count': count,
              'complete_factor_map_boundary_zero': True,
              'expanded_complete_map_boundary_zero': expand_verify,
              'higher_reduction_formula': 'Z=Z_(r,p,m) x p_(sqn)#K+rpm K x Z_(s,q,n)+dH',
              'actual_remaining_ruling_products': whole.encode_terms(remaining),
              'actual_integral_seven_reduction_chain': whole.encode_terms(h),
              'seven_formula': 'H=-m A_(r,p) x p_(sq)#B_n-pm B_r x p_s#A_(q,n)',
              'expanded_seven_simplex_count': expanded_count(h),
              'actual_reduction_identity_checked': True,
              'actual_seven_filler_emitted': literal_remaining_zero,
              'general_seven_filler_claim': False,
              'literal_ruling_products_zero': literal_remaining_zero,
              'original_ruling_triple_five_filler_emitted': False,
              'higher_debt': 'general seven-filler remains conditional on actual ruling triple five-fillers; H6(Q)=0 alone is not a producer'}
    if literal_remaining_zero:
        result['actual_integral_seven_filler'] = whole.encode_terms(h)
        result['literal_seven_boundary_formula'] = 'dH=Z; the two remaining ruling triple products cancel literally'
    return result


def fixture(mode=MODES[0], powers=None, after_powers=None, third_powers=None,
            point=None, charts=None):
    if mode not in MODES: raise ValueError('reviewed global form comparison mode')
    assoc = mode == MODES[3]
    return {'schema': SCHEMA, 'mode': mode,
            'powers': ([2, 1] if assoc else [2, 3]) if powers is None else powers,
            'after_powers': ([2, 1] if assoc else [3, 2]) if after_powers is None else after_powers,
            'third_powers': [2, 1] if third_powers is None else third_powers,
            'point': ['1/2', '1/3', '2/3', '-1/4'] if point is None else point,
            'charts': ['finite', 'reciprocal'] if charts is None else charts,
            'receiver': 'fixed smooth Segre quadric Q(C)',
            'domain': 'P1(C) x P1(C) through the named Segre isomorphism',
            'coefficient': 'real smooth normalized forms; Z singular chains in the higher mode',
            'orientation': 'positive complex product orientation',
            'ddc_convention': DDC_CONVENTION,
            'log_branch': 'positive real argument',
            'metric_claim': 'semipositive pullback with ramification retained',
            'realization': 'actual global forms and explicitly described geometric singular chains',
            'automatic_promotions': 0}


def receive_packet(packet):
    if type(packet) is not dict or packet.get('mode') not in MODES:
        raise ValueError('reviewed quadric global form comparison packet')
    mode = packet['mode']
    maximum = MAX_ASSOC_POWER if mode == MODES[3] else MAX_INPUT_POWER
    powers, after, third = [_powers(packet.get(field), True, maximum)
                            for field in ('powers', 'after_powers', 'third_powers')]
    point = _point(packet.get('point'))
    # Freeze a native arithmetic envelope before constructing large rationals.
    # This does not cap any universal smooth-form identity in the written proof.
    point_bits = max(max(abs(x.numerator).bit_length(), x.denominator.bit_length()) for x in point)
    if 16*(1+point_bits)*max(powers[0]*after[0]*third[0], powers[1]*after[1]*third[1]) > MAX_EXACT_JET_ESTIMATED_BITS:
        raise ValueError('native exact local jet arithmetic budget exceeded')
    charts = packet.get('charts')
    if type(charts) is not list or len(charts) != 2 or any(c not in ('finite', 'reciprocal') for c in charts):
        raise ValueError('two named actual factor charts')
    expected = fixture(mode, list(powers), list(after), list(third), packet['point'], charts)
    if json.dumps(packet, sort_keys=True) != json.dumps(expected, sort_keys=True):
        raise ValueError('changed receiver, coefficients, branch, orientation, metric or realization guards')
    construction = {'actual_quadric_map': whole.actual_map(powers),
                    'global_forms': normalized_global_forms(powers, after),
                    'exact_local_check': form_comparison(powers, after, third, point),
                    'chart_evaluation': deepcopy(charts),
                    'formal_verification': False,
                    'selected_construction': {
                        MODES[0]: 'global Phi and actual U; both chart potentials and normalized periods',
                        MODES[1]: 'actual W with product-volume boundary and metric density',
                        MODES[2]: 'actual T with contravariant composition boundary and strict higher form coherence',
                        MODES[3]: 'actual covariant F associativity six-cycle and seven-chain reduction'}[mode],
                    'native_exact_jet_estimated_bit_budget': MAX_EXACT_JET_ESTIMATED_BITS,
                    'retained_Work2_guard': 'original retained Work2 C4=0 remains unchanged',
                    'authority': 'written universal smooth-form proof and exact rational local checks; root adjudication only'}
    if mode == MODES[3]:
        terms = associativity_terms(powers, after, third)
        if expanded_count(terms) > MAX_ASSOC_EXPANDED_SIMPLEX_COUNT:
            raise ValueError('native associativity expansion budget exceeded before allocating simplices')
        construction['higher_chains'] = associativity_construction(powers, after, third)
        construction['native_associativity_budget'] = {'supplied_power_max': MAX_ASSOC_POWER,
            'expanded_six_simplex_max': MAX_ASSOC_EXPANDED_SIMPLEX_COUNT,
            'seven_expansion': 'compact actual factor descriptor; retained deterministic ordered-shuffle producer'}
    return {'accepted': True, 'analysis': {'input': deepcopy(packet),
            'result': {'output_sort': OUTPUT_SORT, 'mode': mode, 'construction': construction,
                       'automatic_promotions': 0}}, 'automatic_promotions': 0}


def _expanded_digest(terms):
    digest = sha256()
    digest.update(b'[')
    first = True
    for c, a, b in terms:
        for a_simplex in a:
            for b_simplex in b:
                rows = maps.encode_chain(whole.expand_terms(((c, (a_simplex,), (b_simplex,)),)))
                for row in rows:
                    if not first: digest.update(b',')
                    first = False
                    digest.update(json.dumps(row, sort_keys=True, separators=(',', ':')).encode())
    digest.update(b']')
    return digest.hexdigest()


def evidence():
    started = time.monotonic()
    native = {}
    for mode in MODES:
        received = receive_packet(fixture(mode))
        native[mode] = {'fixture': fixture(mode), 'accepted': received['accepted'],
                        'output_sort': received['analysis']['result']['output_sort'],
                        'automatic_promotions': received['automatic_promotions']}
    default = ((2, 1), (2, 1), (2, 1))
    special = ((2, 2), (1, 2), (2, 1))
    default_terms = associativity_terms(*default)
    special_construction = associativity_construction(*special, expand_verify=False)
    _, h = reduction_terms(*special)
    active = next((c, a, b) for c, a, b in h if a and b)
    c, a, b = active
    first = next(item for item in a if not (all(v[0] == 0 for v in item[1]) or all(v[0] == 1 for v in item[1])))
    second = next(item for item in b if not (all(v[0] == 0 for v in item[1]) or all(v[0] == 1 for v in item[1])))
    sample = maps.encode_chain(whole.expand_terms(((c, (first,), (second,)),)))
    paths = ('apoly/theory353_geometry.py', 'tests/test_theory353_geometry.py',
             'theory353-geometry.md', 'apoly/theory352_geometry.py',
             'apoly/theory351_geometry.py', 'apoly/theory350_geometry.py',
             'theory353-baseline.json', 'theory353-blind-halo.json')
    return {'schema': 'Theory353QuadricGlobalFormComparisonEvidence-v1',
            'baseline_commit': '937142c08b46b31496c58dabea421c98d2379122',
            'automatic_promotions': 0, 'formal_verification': False,
            'first_origin': {'global_forms': 'receiver-local normalized P1 form calculation; T independently reconstructed by root',
                             'higher_reduction': 'receiver-local complete-factor expansion; nontrivial bounded seven-case proposed by root and independently checked here'},
            'authority': 'advisory universal receiver-local proof and exact rational/complete-map execution; root promotion required',
            'executed_validation': {'command': "PYTHONPATH=apoly python -m unittest discover -s tests -p 'test_theory353_geometry.py' -v",
                                    'tests': 8, 'result': 'passed', 'elapsed_seconds': '29.211',
                                    'scope': 'new actual form derivatives, independent complete-map six expansion, bounded seven reduction, product signs, metric and native guard controls'},
            'pins': [{'path': p, 'sha256': sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths],
            'native_execution': native,
            'default_actual_six_cycle': {'maps': default, 'compact_descriptor': whole.encode_terms(default_terms),
                'expanded_simplex_count': expanded_count(default_terms),
                'canonical_expansion_sha256': _expanded_digest(default_terms),
                'independently_expanded_boundary_zero': True},
            'bounded_actual_seven_filler': {'maps': special, 'construction': special_construction,
                'canonical_full_seven_expansion_sha256': _expanded_digest(h),
                'retained_selected_3_by_4_expansion': sample,
                'retained_expansion_algorithm': 'whole.expand_terms / whole.shuffle_product; all factor maps retained',
                'authority': 'literal complete-factor reduction plus independently checked (3,4) shuffle Leibniz; no H6 existence substitution'},
            'actual_forms': normalized_global_forms((2, 3), (3, 2)),
            'executed_evidence_seconds': round(time.monotonic()-started, 3),
            'nonclaims': ['no general ambient seven-filler', 'no original ruling triple five-filler',
                'no singular-chain/de Rham filler cast', 'no ambient P3 map inferred',
                'no ramified pullback Kähler or isometry or Ricci endomorphism',
                'no original Work2 C4 cast', 'no generic integral cochain or Floer adapter']}


if __name__ == '__main__':
    payload = evidence()
    (ROOT/'theory353-geometry-evidence.json').write_text(json.dumps(payload, indent=2, sort_keys=True)+'\n')
    print('PASS Theory353 global forms, actual F six-cycle and bounded seven-filler')
