"""Exact original98 Hodge test and anti8-product equation constructor.

The separately reviewed geometric comparison supplies the operands. This
service never turns a surviving algebraic residual into an equation claim.
"""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import argparse
import importlib.util
import json
import re

D = Path(__file__).resolve().parent
ROOT = D.parents[3]
SCHEMA = 'Theory407OriginalProductRequest-v1'
SOURCE = 'Theory396-ordered-integral-complement-K-positive-Pham'
ELLIPTIC = 'Theory405-Legendre-Eplus-negative-Eomega-beta-minus-alpha-v1'
EMBEDDING = 'explicit-complex-conic-catalog'
PINS_DIGEST = '016cd5d3273a4fcfd70285c362c8a230f4f7b7bdb0dae253f9e85355694b3546'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pairs(items):
    out = {}
    for k, v in items:
        need(k not in out, 'Duplicate JSON key')
        out[k] = v
    return out


def rational(v):
    need(type(v) in (str, int), 'Exact integer or rational string required')
    s = str(v)
    need(len(s) <= 48 and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?', s),
         'Bounded canonical rational required')
    q = Q(s)
    need(abs(q.numerator) <= 10**12 and q.denominator <= 10**12,
         'Rational bound exceeded')
    return q


def matrix(v, n, m):
    need(type(v) is list and len(v) == n and
         all(type(r) is list and len(r) == m for r in v),
         'Wrong tensor dimensions')
    return [[rational(x) for x in row] for row in v]


def mm(A, B):
    return [[sum((Q(a) * b for a, b in zip(row, col)), Q(0))
             for col in zip(*B)] for row in A]


def encoded(M):
    return [[str(v) for v in row] for row in M]


def load_module(path, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def verify():
    raw = (D / 'product-dependencies-v1.json').read_bytes()
    need(sha256(raw).hexdigest() == PINS_DIGEST, 'Changed dependency manifest')
    pins = json.loads(raw)
    for row in pins['dependencies']:
        b = (ROOT / row['path']).read_bytes()
        need(len(b) == row['bytes'] and sha256(b).hexdigest() == row['sha256'],
             'Changed product dependency: ' + row['path'])
    return pins


def run(req):
    fields = {'schema', 'source_marking', 'elliptic_marking', 'embedding',
              'end_classes', 'divisor_tensors', 'transverse_tensor'}
    need(type(req) is dict and set(req) == fields, 'Exact request fields required')
    need(req['schema'] == SCHEMA, 'Wrong schema')
    need(req['source_marking'] == SOURCE and req['elliptic_marking'] == ELLIPTIC,
         'Wrong original or elliptic marking')
    need(req['embedding'] == EMBEDDING, 'Exact complex coefficient embedding required')
    need(type(req['end_classes']) is list and len(req['end_classes']) == 2,
         'Exactly two end classes required')
    ends = list(map(rational, req['end_classes']))
    A = matrix(req['divisor_tensors'], 16, 2)
    B = matrix(req['transverse_tensor'], 16, 4)
    pins = verify()
    data = json.loads((ROOT / 'campaign-code/theory405/root/marking/decomposition-data-v2.json').read_bytes())
    nonhodge = mm(data['transcendental_projector'], A)
    if any(x for row in nonhodge for x in row):
        return dict(status='rejected', reason='Divisor block has nonzero transcendental component.',
                    non_hodge_divisor_residual=encoded(nonhodge), automatic_promotions=0)
    tensor = load_module('campaign-code/theory405/root/marking/original_tensor_ideal_service_v2.py',
                         't407_frozen_tensor')
    trans = tensor.run(dict(schema='Theory405OriginalTensorIdealRequest-v1',
                            source_marking=SOURCE, target_marking=ELLIPTIC,
                            tensor=encoded(B)))
    if trans['status'] != 'checked':
        return dict(status='rejected', reason='Transverse block fails its exact rational Hodge test.',
                    transverse_response=trans, automatic_promotions=0)
    anti = load_module('campaign-code/theory406/root/marking/original_anti_divisor_service_v1.py',
                       't407_frozen_anti')
    port = json.loads((ROOT / 'campaign-code/theory403/geometry/equation-portfolio-v1.json').read_bytes())
    rows = []
    built = [[Q(0), Q(0)] for _ in range(16)]
    residual = [[Q(0), Q(0)] for _ in range(16)]
    for j in range(2):
        out = anti.check(dict(schema='Theory406OriginalAntiDivisorRequest-v1',
                              original16=[str(row[j]) for row in A], embedding=EMBEDDING))
        for i in range(16):
            built[i][j] = Q(out['constructed_original16'][i])
            residual[i][j] = Q(out['remaining_original16'][i])
        for k, cycle in enumerate(out['cycles']):
            rows.append(dict(cycle_id='anti-F%d-term%d' % (j + 1, k),
                             coefficient=cycle['coefficient'],
                             coefficient_field=cycle['field'],
                             ambient=port['ambient'], variables=port['variables'],
                             ideal_generators=port['ambient_ideal'] + cycle['ideal_generators'] + port['F%d_ideal' % (j + 1)],
                             dimension=2, multiplicity=1,
                             saturation='Irrelevant-saturated product of the reviewed reduced divisor with the smooth elliptic factor and reduced origin; hyperplane retains both components.',
                             source_divisor=cycle,
                             elliptic_factor_divisor='F%d' % (j + 1)))
    for j, q in enumerate(ends):
        if q:
            name = ['pointS_times_A', 'S_times_pointA'][j]
            key = ['pointS_ideal', 'pointA_ideal'][j]
            rows.append(dict(cycle_id=name, coefficient=str(q), coefficient_field='Q',
                             ambient=port['ambient'], variables=port['variables'],
                             ideal_generators=port['ambient_ideal'] + port[key],
                             dimension=2, multiplicity=1,
                             saturation='Reduced point times smooth projective factor, saturated in each factor.'))
    rows += trans['signed_ideal_cycles']
    complete = not any(x for row in residual for x in row)
    need(all(A[i][j] == built[i][j] + residual[i][j] for i in range(16) for j in range(2)),
         'Divisor class reconstruction failed')
    need(trans['full_original_tensor_residual_zero'], 'Transverse class reconstruction failed')
    return dict(schema='Theory407OriginalProductResponse-v1',
                status='checked' if complete else 'partial', automatic_promotions=0,
                source_marking=SOURCE, elliptic_marking=ELLIPTIC,
                input_coordinate_count=98, rational_hodge_domain_dimension=28,
                equation_domain_dimension=20, complete_requested_class=complete,
                rational_hodge_input=True, full_original134=False,
                constructed_class=dict(end_classes=list(map(str, ends)),
                                       divisor_tensors=encoded(built), transverse_tensor=encoded(B)),
                remaining_class=dict(end_classes=['0', '0'], divisor_tensors=encoded(residual),
                                     transverse_tensor=encoded([[Q(0)] * 4 for _ in range(16)])),
                exact_constructed_class_identity=True,
                signed_ideal_cycles=rows, coefficient_symbols_local_to_each_cycle=True,
                old_joint_Hensel_embedding=False, native_composable=False,
                all_signed_coefficients_integral=all(Q(r['coefficient']).denominator == 1 for r in rows),
                integral_full_Hodge_generation=False,
                missing_producer=None if complete else 'Actual divisors for tau-plus,g-minus algebraic4 inside originalK16, tensored with F1,F2.',
                separate_full134_debt='Sigma-invariant compactNS6 outsideK16 needs its own comparison, integral gluing and family transport.',
                dependency_manifest_sha256=sha256((D / 'product-dependencies-v1.json').read_bytes()).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        raw = Path(args.input).read_bytes()
        need(len(raw) <= 65536, 'Input byte bound exceeded')
        req = json.loads(raw, object_pairs_hook=pairs,
                         parse_constant=lambda _: (_ for _ in ()).throw(ValueError('Nonfinite JSON')))
        out = run(req)
        print(json.dumps(out, sort_keys=True))
        raise SystemExit(0 if out['status'] in ('checked', 'partial') else 2)
    except (ValueError, TypeError, KeyError, OverflowError, ZeroDivisionError) as exc:
        print(json.dumps(dict(status='rejected', reason=str(exc), automatic_promotions=0)))
        raise SystemExit(2)
