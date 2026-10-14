"""Reviewed bounded exact instance service for the original L81 jump receiver.

The mathematical theorem is valid for every finite real kappa >= 61/5.
This executable accepts canonical rational strings with numerator/denominator
at most 10**12 and a request of at most 64 KiB. It certifies the 162-coordinate
two-subcell restriction, not an implementation of arbitrary measurable input.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib, json, re, sys

ROOT = Path(__file__).resolve().parents[3]
DEPENDENCY = ROOT / 'campaign-code/theory398/root/marked-flux-metric-v1.json'
DEPENDENCY_SHA256 = '92136ce4e31f030704db7bbb17f7b41a460f2216629a6ade56b7243b672d6277'
BOUND = 10**12

def exact(v):
    if type(v) is not str or len(v) > 27 or not re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?', v):
        raise ValueError('bounded canonical rational strings required')
    x = Q(v)
    if str(x) != v or abs(x.numerator) > BOUND or x.denominator > BOUND:
        raise ValueError('bounded canonical rational strings required')
    return x

def unique_object(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError('duplicate JSON key')
        out[k] = v
    return out

def parse(raw):
    if len(raw) > 65536:
        raise ValueError('request exceeds 64 KiB')
    def reject_constant(v):
        raise ValueError('nonfinite JSON constant')
    return json.loads(raw, object_pairs_hook=unique_object, parse_constant=reject_constant)

def check(req):
    try:
        if type(req) is not dict or set(req) != {'schema', 'receiver', 'kappa', 'values'}:
            raise ValueError('exact schema and fields required')
        if req['schema'] != 'Theory407GeometricJumpRequest-v1' or req['receiver'] != 'original-L81-Rosenblatt-sharp-partition':
            raise ValueError('exact original receiver required')
        k = exact(req['kappa'])
        v = req['values']
        if type(v) is not list or len(v) != 81 or any(type(x) is not list or len(x) != 2 for x in v):
            raise ValueError('81 pairs required')
        f = [[exact(x) for x in row] for row in v]
        raw = DEPENDENCY.read_bytes()
        if hashlib.sha256(raw).hexdigest() != DEPENDENCY_SHA256:
            raise ValueError('frozen original L81 dependency digest mismatch')
        L = [[Q(x) for x in row] for row in json.loads(raw)['boundary_capacitance']]
        if len(L) != 81 or any(len(row) != 81 for row in L):
            raise ValueError('original L81 shape mismatch')
        if any(sum(row) != 0 for row in L) or any(L[i][j] != L[j][i] or (i != j and L[i][j] > 0) for i in range(81) for j in range(81)):
            raise ValueError('original symmetric conservative Markov matrix required')
        maximum = max(L[i][i] for i in range(81))
        if maximum != Q(61, 5):
            raise ValueError('frozen maximum exit rate mismatch')
        if k < maximum:
            raise ValueError('kappa must be at least original maximum exit rate 61/5')
        means = [sum(row) / 2 for row in f]
        coarse = [sum(L[i][j] * means[j] for j in range(81)) for i in range(81)]
        image = [[coarse[i] + k * (f[i][j] - means[i]) for j in range(2)] for i in range(81)]
        if sum(sum(row) for row in image):
            raise ValueError('exact mass conservation check failed')
        return {
            'schema': 'Theory407GeometricJumpResponse-v1', 'status': 'checked-instance',
            'automatic_promotions': 0, 'native_composable': False,
            'positive_generator_image': [[str(x) for x in row] for row in image],
            'coarse_positive_generator_image': list(map(str, coarse)),
            'kappa': str(k), 'original_maximum_exit_rate': str(maximum),
            'reference': 'actual geometric mu through T_geo first coordinate; equal81 cells, equal conditional halves',
            'literal_original_L81_retained': True, 'whole_L2_domain': True,
            'whole_L2_domain_authority': 'bounded operator theorem; executable acts on the 162-coordinate subspace',
            'smooth_diffusion': False,
            'input_pin': {'path': str(DEPENDENCY.relative_to(ROOT)), 'sha256': DEPENDENCY_SHA256},
            'runtime_guard': 'canonical rationals, numerator and denominator <= 10**12; input <= 64 KiB',
        }
    except (ValueError, TypeError, KeyError, ZeroDivisionError, OSError) as e:
        return {'schema': 'Theory407GeometricJumpResponse-v1', 'status': 'rejected', 'guard': str(e), 'automatic_promotions': 0}

if __name__ == '__main__':
    try:
        if len(sys.argv) != 3 or sys.argv[1] != '--input':
            raise ValueError('usage: jump_encoding_reviewed_v1.py --input request.json')
        with Path(sys.argv[2]).open('rb') as f:
            req = parse(f.read(65537))
        result = check(req)
    except (ValueError, OSError) as e:
        result = {'schema': 'Theory407GeometricJumpResponse-v1', 'status': 'rejected', 'guard': str(e), 'automatic_promotions': 0}
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['status'] == 'checked-instance' else 2)
