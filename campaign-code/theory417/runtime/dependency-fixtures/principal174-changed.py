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
DATA = 'campaign-code/theory417/root/marking/principal174-compilation-v1.json'
DATA_SHA256 = '2661182a8ba21dda8d4efa671c48b30397f15cd664542794e2d1510bbbdac5ed'
SCHEMA = 'Theory417Principal174Request-v1'
RECEIVER = 'Theory417-actual-catalog192-fullrank174-retained-individual-places'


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
    need(sha256(raw).hexdigest() == DATA_SHA256, 'Changed compilation data')
    data = json.loads(raw)
    for ref in data['pins']: verify_pin(ref)
    old = json.loads(verify_pin(data['old114_compilation']))
    for ref in old['pins']: verify_pin(ref)
    embedded(old['old_generator_functions'])
    cof24 = json.loads(verify_pin(old['cofactor_recipe_source']))
    for ref in cof24['pins']: verify_pin(ref)
    cof60 = json.loads(verify_pin(data['new60_cofactor_source']))
    for ref in cof60['inputs']: verify_pin(ref)
    H = data['relation_basis']
    inverse = [[Fraction(x) for x in row] for row in data['pivot_matrix_inverse']]
    coeff = rowmul([r[i] for i in data['pivot_columns']], inverse)
    residual = [a-b for a,b in zip(r, rowmul(coeff,H))]
    class_residual = rowmul(r,data['NS_class_matrix'])
    base = dict(schema='Theory417Principal174Response-v1', receiver=RECEIVER,
                automatic_promotions=0, native_composable=False,
                relation=not any(class_residual),
                data=dict(path=DATA,bytes=len(raw),sha256=DATA_SHA256))
    if any(class_residual):
        return dict(base,status='CHECKED-NONRELATION',function=None,
                    residual=[str(x)for x in residual],class_residual=class_residual)
    need(not any(residual), 'Full relation coverage identity failed')
    need(all(x.denominator == 1 for x in coeff), 'Integral coordinates required')
    coeff = list(map(int,coeff))
    sec = rowmul(coeff[:90],old['old_relation_function_exponents'])
    e24 = coeff[90:114]; e60 = coeff[114:]
    actual = [a+b+c for a,b,c in zip(rowmul(sec,old['old_function_divisors']),
                 rowmul(e24,old['new_function_divisors']),rowmul(e60,data['new60_divisors']))]
    need(actual == r, 'Exact divisor reconstruction failed')
    extra = 4*sum(abs(e)for e in e24)+sum(abs(e)*d for e,d in zip(e60,data['new60_degrees']))
    dn = sum(max(0,e)*w for e,w in zip(sec,old['old_homogeneous_weights']))+extra
    dd = sum(max(0,-e)*w for e,w in zip(sec,old['old_homogeneous_weights']))+extra
    need(dn == dd, 'Homogeneous weight mismatch')
    factors = [dict(index=i,exponent=e,recipe=f)for i,(e,f)in enumerate(zip(sec,old['old_generator_functions']))if e]
    cofactors = []
    for family,exponents,manifest,cof in [('inherited24',e24,old['cofactor_recipe_source'],cof24),('new60',e60,data['new60_cofactor_source'],cof60)]:
        cofactors += [dict(family=family,index=i,exponent=e,
             exact_recipe=dict(manifest=manifest,json_pointer='/certificates/'+str(i)),
             numerator=cof['numerator_DAG'],denominator=cof['denominator_DAG'])for i,e in enumerate(exponents)if e]
    return dict(base,status='CONSTRUCTED',divisor_coefficients=r,relation_coordinates=coeff,
                function=dict(representation='Exact product with signed integer powers',
                     old_section_factors=factors,cofactor_function_factors=cofactors,
                     numerator_degree_before_cancellation=dn,denominator_degree_before_cancellation=dd),
                limits=['Entire fixed192-catalog integral relation kernel rank174.',
                        'Retained K3 and algebraic places only. Original312 fixed product witnesses are separately constructed in Theory417; general Chow composition and family descent remain open.',
                        'Written geometric divisor proof and independent review are separate admission requirements.',
                        'Separately callable exact recipe constructor; native composition and formal proof are not supplied by this checker.'])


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
