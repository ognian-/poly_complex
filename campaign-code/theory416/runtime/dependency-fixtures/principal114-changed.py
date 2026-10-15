"""Construct exact products of old sections and new cofactor functions.

No numerical polynomial coefficients are substituted for determinant DAGs.
The public admission of this bounded checker is a separate root action.
"""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[4]
LEGACY_ROOT = Path('/home/ogi-agent/github/poly_complex')
DATA = 'campaign-code/theory416/root/marking/principal114-compilation-v1.json'
DATA_SHA256 = '24125a420a1021181790c9582a55ccac3aec7a31ab126695be707b4b8c413f21'
SCHEMA = 'Theory416Principal114Request-v1'
RECEIVER = 'Theory416-actual-catalog192-rank114-retained-individual-places'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def unique(pairs):
    out = {}
    for key, value in pairs:
        need(key not in out, 'Duplicate JSON key')
        out[key] = value
    return out


def verify_pin(ref):
    path = Path(ref['path'])
    if path.is_absolute():
        need(path.is_relative_to(LEGACY_ROOT), 'External dependency path')
        path = path.relative_to(LEGACY_ROOT)
    path = ROOT / path
    need(path.resolve().is_relative_to(ROOT), 'Dependency escaped repository')
    raw = path.read_bytes()
    need(len(raw) == ref['bytes'] and sha256(raw).hexdigest() == ref['sha256'],
         'Changed dependency: ' + ref['path'])
    return raw


def embedded(value):
    if type(value) is dict:
        if {'path', 'bytes', 'sha256'} <= set(value):
            verify_pin(value)
        for child in value.values():
            embedded(child)
    elif type(value) is list:
        for child in value:
            embedded(child)


def rowmul(v, matrix):
    return [sum(v[i] * row[j] for i, row in enumerate(matrix))
            for j in range(len(matrix[0]))]


def construct(request):
    need(type(request) is dict and set(request) ==
         {'schema', 'receiver', 'divisor_coefficients'}, 'Exact request fields required')
    need(request['schema'] == SCHEMA and request['receiver'] == RECEIVER,
         'Wrong schema or receiver')
    r = request['divisor_coefficients']
    need(type(r) is list and len(r) == 192 and
         all(type(x) is int and abs(x) <= 100000 for x in r),
         'Exactly192 genuine bounded integers required')
    raw = (ROOT / DATA).read_bytes()
    # The exported constructor manifest pins this file and the exact data.
    manifest = json.loads(Path(__file__).with_name('principal114-dependencies-v1.json').read_bytes())
    need(sha256(raw).hexdigest() == DATA_SHA256 == manifest['data']['sha256']
         and manifest['data']['path'] == DATA and manifest['data']['bytes'] == len(raw),
         'Changed compilation data')
    data = json.loads(raw)
    for ref in data['pins']:
        verify_pin(ref)
    embedded(data['old_generator_functions'])
    cofactor = json.loads(verify_pin(data['cofactor_recipe_source']))
    for ref in cofactor['pins']:
        verify_pin(ref)
    H = data['relation_basis']
    inverse = [[Fraction(x) for x in row] for row in data['pivot_matrix_inverse']]
    coeff = rowmul([r[i] for i in data['pivot_columns']], inverse)
    residual = [a-b for a,b in zip(r, rowmul(coeff,H))]
    class_residual = rowmul(r,data['NS_class_matrix'])
    base = dict(schema='Theory416Principal114Response-v1', receiver=RECEIVER,
                automatic_promotions=0, native_composable=False,
                relation=not any(class_residual), data=manifest['data'])
    if any(residual):
        return dict(base, status='CHECKED-NONRELATION' if any(class_residual)
                    else 'UNCONSTRUCTED-RELATION', function=None,
                    residual=[str(x) for x in residual], class_residual=class_residual,
                    guard='The remaining60 full-catalog relations are unconstructed, not nonprincipal.')
    need(not any(class_residual), 'Compilation class identity failed')
    need(all(x.denominator == 1 for x in coeff), 'Integral coordinates required')
    coeff = list(map(int,coeff))
    old = rowmul(coeff[:90],data['old_relation_function_exponents'])
    new = coeff[90:]
    actual = [a+b for a,b in zip(rowmul(old,data['old_function_divisors']),
                                  rowmul(new,data['new_function_divisors']))]
    need(actual == r, 'Exact divisor reconstruction failed')
    weights = data['old_homogeneous_weights']
    dn = sum(max(0,e)*w for e,w in zip(old,weights)) + 4*sum(abs(e) for e in new)
    dd = sum(max(0,-e)*w for e,w in zip(old,weights)) + 4*sum(abs(e) for e in new)
    need(dn == dd, 'Homogeneous weight mismatch')
    factors = [dict(index=i, exponent=e, recipe=f)
               for i,(e,f) in enumerate(zip(old,data['old_generator_functions'])) if e]
    cofactors = [dict(index=i, exponent=e,
                     exact_recipe=dict(manifest=data['cofactor_recipe_source'],
                                       json_pointer='/certificates/'+str(i)),
                     numerator=cofactor['numerator_DAG'], denominator=cofactor['denominator_DAG'])
                for i,e in enumerate(new) if e]
    return dict(base,status='CONSTRUCTED',divisor_coefficients=r,
                relation_coordinates=coeff,
                function=dict(representation='Exact product with signed integer powers',
                              old_section_factors=factors, cofactor_function_factors=cofactors,
                              numerator_degree_before_cancellation=dn,
                              denominator_degree_before_cancellation=dd),
                limits=['Entire132-subcatalog relation lattice; saturated114 of174 on192.',
                        'Fixed original K3 and retained algebraic places; no original312 or arbitraryCH2 claim.',
                        'Written geometric divisor proof and independent review required for admission.',
                        'Separately callable exact recipe constructor; no native composition or formal proof.'])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        raw = Path(args.input).read_bytes()
        need(len(raw) <= 20000, 'Input byte limit')
        result = construct(json.loads(raw, object_pairs_hook=unique))
    except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError) as exc:
        print(json.dumps(dict(status='GUARD-REJECTED', reason=str(exc), automatic_promotions=0)))
        return 2
    print(json.dumps(result,sort_keys=True,indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())

# adversarial changed verified source
