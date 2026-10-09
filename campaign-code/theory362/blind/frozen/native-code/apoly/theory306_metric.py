"""Correlated native witnesses for one/two-apex noisy triangle data.

Candidate search is bounded. Only an exact, shared geometry satisfying every
sample entry is an existence certificate. Failure is not real infeasibility.
"""
from itertools import product
import sympy as s
from theory305_metric import q, Box, extract, fixture


def literal(value):
    value = q(value)
    if max(abs(int(value.p)).bit_length(), int(value.q).bit_length()) > 512:
        raise ValueError('512-bit rational input cap')
    return value


def inputs(epsilon, codes, samples):
    epsilon = literal(epsilon)
    if type(codes) is not list or not 1 <= len(codes) <= 2:
        raise ValueError('one or two addressed apices required')
    codes = list(map(literal, codes))
    if epsilon <= 0 or any(c <= 0 for c in codes) or len(set(codes)) != len(codes):
        raise ValueError('positive probe and distinct positive codes required')
    if type(samples) is not list or len(samples) != 2*len(codes):
        raise ValueError('exactly two times arity sample records required')
    rows = []
    for row in samples:
        if type(row) is not dict or set(row) != {'z', 'response', 'entry_error'}:
            raise ValueError('exact sample fields required')
        z, error = literal(row['z']), literal(row['entry_error'])
        R = row['response']
        if (z >= 0 or error < 0 or type(R) is not list or len(R) != 2
                or any(type(r) is not list or len(r) != 2 for r in R)):
            raise ValueError('negative frequency, nonnegative error and 2x2 matrix required')
        rows.append((z, s.Matrix([[literal(v) for v in r] for r in R]), error))
    if len({z for z, _, _ in rows}) != len(rows):
        raise ValueError('distinct frequency nodes required')
    return epsilon, codes, rows


def response(epsilon, codes, geometry, z):
    """Internal exact native response; geometry order is the code order."""
    R = z*s.eye(2)
    L = s.Matrix([[1, -1], [-1, 1]])
    for c, (p, h) in zip(codes, geometry):
        a = 1/(2*h)
        pole = a/(1+epsilon*c)
        w = s.Matrix([1-p, p])
        R -= a*w*w.T + h*L/2 + a*pole*w*w.T/(z-pole)
    return R


def _check(epsilon, codes, rows, geometry):
    samples = []
    slack = None
    for z, center, error in rows:
        predicted = response(epsilon, codes, geometry, z)
        residual = predicted-center
        margins = [error-abs(v) for v in residual]
        if min(margins) < 0:
            return None
        slack = min(margins) if slack is None else min(slack, min(margins))
        samples.append({'z': str(z), 'response': [[str(v) for v in predicted.row(i)] for i in range(2)],
                        'signed_residual': [[str(v) for v in residual.row(i)] for i in range(2)]})
    return {'schema': 'Theory306CorrelatedNativeWitness-v1',
            'geometry': [{'address': i, 'code': str(c), 'position': str(p), 'height': str(h)}
                         for i, (c, (p, h)) in enumerate(zip(codes, geometry))],
            'samples': samples, 'minimum_entry_slack': str(slack),
            'native_existence_certified': True, 'unrestricted_black_box_authenticated': False,
            'claim': 'One shared rational native geometry satisfies every supplied sample interval',
            'automatic_promotions': 0}


def certify_witness(epsilon, codes, samples, geometry):
    epsilon, codes, rows = inputs(epsilon, codes, samples)
    if (type(geometry) is not list or len(geometry) != len(codes)
            or any(type(pair) is not list or len(pair) != 2 for pair in geometry)):
        raise ValueError('address-ordered position/height pairs required')
    geometry = [tuple(map(literal, pair)) for pair in geometry]
    if any(h <= 0 for _, h in geometry):
        raise ValueError('strictly positive native heights required')
    result = _check(epsilon, codes, rows, geometry)
    if result is None:
        raise ValueError('shared native witness fails at least one sample entry')
    return result


def rational_grid(interval, denominator_cap):
    """All rationals in a compact interval with reduced denominator <= cap."""
    lo, hi = interval
    values = set()
    for den in range(1, denominator_cap+1):
        low, high = int(s.ceiling(lo*den)), int(s.floor(hi*den))
        if high-low > 4096:
            raise ValueError('parameter interval grid exceeds per-denominator budget')
        values.update(s.Rational(num, den) for num in range(low, high+1))
        if len(values) > 4096:
            raise ValueError('parameter grid exceeds 4096 distinct values')
    midpoint = (lo+hi)/2
    return sorted(values, key=lambda v: (abs(v-midpoint), int(v.q), v))


def search(epsilon, codes, samples, parameter_boxes, denominator_cap=32, checker_budget=4096):
    epsilon, codes, rows = inputs(epsilon, codes, samples)
    if type(denominator_cap) is not int or not 1 <= denominator_cap <= 128:
        raise ValueError('denominator cap must be an integer in 1..128')
    if type(checker_budget) is not int or not 1 <= checker_budget <= 65536:
        raise ValueError('checker budget must be an integer in 1..65536')
    if type(parameter_boxes) is not list or len(parameter_boxes) != len(codes):
        raise ValueError('one parameter-box record per address required')
    boxes, grids = [], []
    for item in parameter_boxes:
        if type(item) is not dict or set(item) != {'position', 'height'}:
            raise ValueError('position/height parameter boxes required')
        parsed = {}
        for key in ('position', 'height'):
            pair = item[key]
            if type(pair) is not list or len(pair) != 2:
                raise ValueError('two endpoint box required')
            lo, hi = map(literal, pair)
            if lo > hi or (key == 'height' and lo <= 0):
                raise ValueError('ordered boxes with strictly positive height lower bound required')
            parsed[key] = (lo, hi)
            grids.append(rational_grid((lo, hi), denominator_cap))
        boxes.append({key: list(map(str, bounds)) for key, bounds in parsed.items()})
    total = 1
    for grid in grids:
        total *= len(grid)
    base = {'schema': 'Theory306BoundedNativeSearch-v1', 'parameter_boxes': boxes,
            'denominator_cap': denominator_cap, 'checker_budget': checker_budget,
            'finite_grid_size': total, 'automatic_promotions': 0,
            'global_real_nonexistence_claimed': False,
            'reopening': 'increase denominator/checker budget or enlarge the supplied parameter boxes; exact algebraic witnesses need a different producer'}
    checked = 0
    for values in product(*grids):
        if checked >= checker_budget:
            break
        checked += 1
        geometry = [(values[2*i], values[2*i+1]) for i in range(len(codes))]
        witness = _check(epsilon, codes, rows, geometry)
        if witness is not None:
            return {**base, 'status': 'native-witness', 'checked': checked,
                    'finite_grid_exhausted': checked == total, 'witness': witness,
                    'native_existence_certified': True}
    return {**base, 'status': 'no-witness-in-finite-grid' if checked == total else 'checker-budget-exhausted',
            'checked': checked, 'finite_grid_exhausted': checked == total,
            'native_existence_certified': False}


def from_enclosure(epsilon, codes, samples, denominator_cap=32, checker_budget=4096):
    # The producer is recomputed: an untrusted or stale enclosure is not accepted.
    # Large internal exact bounds bypass only the *external literal* bit cap.
    enclosure = extract(epsilon, codes, samples)
    boxes = [{key: [s.Rational(v) for v in row[key]] for key in ('position', 'height')}
             for row in enclosure['apices']]
    # Use coarse outward rational bounds only when the certified endpoint
    # representation exceeds the service cap; inclusion is preserved.
    for item in boxes:
        for key, pair in item.items():
            den = 10**18
            item[key] = [s.floor(pair[0]*den)/den, s.ceiling(pair[1]*den)/den]
    result = search(epsilon, codes, samples, boxes, denominator_cap, checker_budget)
    return {'enclosure': enclosure, 'existence_search': result, 'automatic_promotions': 0}


def receipt():
    cases = []
    for epsilon in (2, 3, 4):
        request, geometry = fixture(epsilon=epsilon, perturb=True)
        result = from_enclosure(**request)
        assert result['existence_search']['native_existence_certified']
        cases.append({'inputs': request, 'existence_search': result['existence_search'],
                      'inherited_enclosure_schema': result['enclosure']['schema'],
                      'inherited_enclosure_existence_flag': result['enclosure']['native_existence_certified']})
    request, geometry = fixture(epsilon=1, perturb=True)
    witness = certify_witness(**request, geometry=[list(pair) for pair in geometry])
    return {'schema': 'Theory306CorrelatedMetricChecks-v1',
            'baseline': '7167b0488ef73250facf822c724368dd04055ffe', 'cases': cases,
            'collision_witness': witness, 'authority': 'exact shared-parameter witnesses plus written scoped search theorem',
            'automatic_promotions': 0}
