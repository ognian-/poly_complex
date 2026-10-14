"""Strict original-Pham decomposition on the fixed rho18 K3 receiver."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import argparse
import json

D = Path(__file__).parent
DATA = D/'decomposition-data-v1.json'
EXPECTED = 'd21dae81192cb8355da46259a008a9b781e45a485d3ecd2e80ca4c9b040c2bf0'


def need(condition, message):
    if not condition:
        raise ValueError(message)


def strict_pairs(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, 'duplicate JSON key')
        result[key] = value
    return result


def parse(path):
    raw = Path(path).read_bytes()
    need(len(raw) <= 16384, 'input too large')
    return json.loads(raw, object_pairs_hook=strict_pairs,
                      parse_constant=lambda _: (_ for _ in ()).throw(ValueError('nonfinite JSON number')))


def multiply(M, v):
    return [sum((F(a)*b for a,b in zip(row,v)), F(0)) for row in M]


def solve(q):
    need(type(q) is dict and set(q) == {'schema','receiver','coefficients'}, 'exact request keys required')
    need(q['schema'] == 'Theory405OriginalPhamDecompositionRequest-v1', 'wrong schema')
    need(q['receiver'] == 'Theory396-ordered-integral-complement-K-positive-Pham', 'wrong original marking')
    v = q['coefficients']
    need(type(v) is list and len(v) == 16, 'sixteen integer coefficients required')
    need(all(type(n) is int and abs(n) <= 1000000 for n in v), 'bounded integers required')
    raw = DATA.read_bytes()
    need(sha256(raw).hexdigest() == EXPECTED, 'proved decomposition data changed')
    data = json.loads(raw)
    transcendental = multiply(data['transcendental_projector'], v)
    algebraic = [F(a)-b for a,b in zip(v,transcendental)]
    coordinates = multiply(data['decomposition_coordinates'], v)
    pham = [sum(v[i]*int(data['original_Pham_basis'][i][j]) for i in range(16)) for j in range(20)]
    algebraic_input = not any(transcendental)
    return dict(schema='Theory405OriginalPhamDecompositionResponse-v1',
                status='ZERO-INPUT' if not any(v) else ('ALGEBRAIC-KERNEL' if algebraic_input else 'NONZERO-TRANSCENDENTAL-PART'),
                automatic_promotions=0, original_marking_retained=True,
                original_twenty_integer_pham_coefficients=pham,
                algebraic_part_original16=list(map(str,algebraic)),
                transcendental_part_original16=list(map(str,transcendental)),
                algebraic_basis_coordinates=list(map(str,coordinates[:12])),
                transcendental_basis_coordinates=list(map(str,coordinates[12:])),
                divisor_hodge_class=algebraic_input,
                same_correspondence_kernel_member=algebraic_input,
                original_kernel_rank=12, original_transcendental_rank=4,
                polynomial_ideals_returned=False, ordered_divisor_equations_compared=False,
                rational_four_by_sixteen_correspondence=False,
                full_compact_gluing_compared=False,
                provenance=data['provenance'],
                authority='Exact rational arithmetic on the reviewed actual-symmetry projector; fixed original integralK. No native composition or general Hodge decision procedure.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(solve(parse(args.input)), sort_keys=True))
    except (ValueError, TypeError, KeyError, OverflowError) as error:
        print(json.dumps(dict(status='rejected',reason=str(error),automatic_promotions=0)))
        raise SystemExit(2)
