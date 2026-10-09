"""Freshness-checked v2 native nonlinear sharp-section service.

The original v1 file and receipt remain frozen. Every call authenticates the
reviewed packet and its producer/source bytes; no receiver cache survives calls.

This executes the pinned Theory309 finite certificate's section rule.  It
does not prove or promote atlas claims and does not select minimum vectors
equivariantly: the *full coset classes* are equivariant.
"""
import json
from hashlib import sha256

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import unpack_matrix


def literal_tail(tail):
    if (type(tail) not in (list, tuple) or len(tail) != 48 or
            any(type(value) is not int or value not in (0, 1) for value in tail)):
        raise ValueError('tail must be a literal binary 48-word')
    return sum(value << j for j, value in enumerate(tail))


def xor_sum(values):
    result = 0
    for value in values:
        result ^= value
    return result


def column_words(rows, ncols):
    return [sum((row[j] & 1) << i for i, row in enumerate(rows)) for j in range(ncols)]


def solve_binary_columns(columns, target):
    """Exact elimination returning one coefficient word, not a rank flag."""
    pivots = {}
    for j, column in enumerate(columns):
        value, coefficient = column, 1 << j
        while value:
            pivot = value.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = value, coefficient
                break
            row, row_coefficient = pivots[pivot]
            value ^= row
            coefficient ^= row_coefficient
    value, coefficient = target, 0
    while value:
        pivot = value.bit_length() - 1
        if pivot not in pivots:
            raise ValueError('target is outside the exact binary column span')
        row, row_coefficient = pivots[pivot]
        value ^= row
        coefficient ^= row_coefficient
    return coefficient


def load_native_receiver():
    path = ROOT / 'theory309-integral.json'
    raw = path.read_bytes()
    expected = 'ac4736e922d97f362f34868bc8f5bc4ccf7dd3eb04434b829d60e199a3b397f9'
    if sha256(raw).hexdigest() != expected:
        raise ValueError('reviewed native receiver digest mismatch')
    packet = json.loads(raw)
    if (packet['schema'] != 'Theory309NativeNonlinearSharpSection-v1' or
            packet['automatic_promotions'] != 0 or
            not packet['finite_fixed_fiber_certificate']['all_passed']):
        raise ValueError('a checked Theory309 native receiver packet is required')
    for source in packet['sources'] + [packet['producer']]:
        if file_sha(ROOT / source['path']) != source['sha256']:
            raise ValueError('native source digest mismatch: ' + source['path'])
    native = packet['pure_selection_receiver']
    H = unpack_matrix(native['parity_check_matrix'])
    twice_R = unpack_matrix(native['twice_rational_frame'])
    L = unpack_matrix(native['full_123_to_175_parity_embedding'])
    group = []
    for receipt in packet['group_elements']:
        V = unpack_matrix(receipt['syndrome_action'])
        group.append(dict(signed=receipt['signed_permutation'],
                          V=column_words(V, 4)))
    return dict(H=column_words(H, 48), twice_R=twice_R,
                L=column_words(L, 123), group=group,
                receiver_sha256=expected)


def affine_action(data, group_index, tail_word, carry_word):
    g = data['group'][group_index]
    pnew = sum(1 << dest for j, (dest, sign) in enumerate(g['signed']) if tail_word >> j & 1)
    delta = xor_sum(data['H'][dest] for j, (dest, sign) in enumerate(g['signed'])
                    if sign < 0 and tail_word >> j & 1)
    knew = xor_sum(g['V'][a] for a in range(4) if carry_word >> a & 1) ^ delta
    return pnew, knew


def select_address(tail, data=None):
    data = load_native_receiver() if data is None else data
    p = literal_tail(tail)
    if xor_sum(data['H'][j] for j in range(48) if p >> j & 1):
        raise ValueError('tail is outside the frame integrality code')
    q = min(affine_action(data, j, p, 0)[0] for j in range(24))
    stabilizer = [j for j in range(24) if affine_action(data, j, q, 0)[0] == q]
    sharp = {0}
    for j in range(48):
        if q >> j & 1:
            sharp |= {k ^ data['H'][j] for k in sharp}
    fixed = [k for k in sorted(sharp)
             if all(affine_action(data, j, q, k) == (q, k) for j in stabilizer)]
    if not fixed:
        raise ValueError('native stabilizer has no fixed sharp carry')
    transport = next(j for j in range(24) if affine_action(data, j, q, fixed[0])[0] == p)
    knew = affine_action(data, transport, q, fixed[0])[1]
    return dict(tail=list(tail), carry=[(knew >> a) & 1 for a in range(4)],
                canonical_tail_hex=hex(q), canonical_carry_word=fixed[0],
                transport_group_index=transport, canonical_stabilizer_indices=stabilizer)


def select_native_sharp(tail):
    """Return exact sharp coset data and an actual full-coordinate vector."""
    data = load_native_receiver()
    result = select_address(tail, data)
    support = [j for j, value in enumerate(result['tail']) if value]
    carry = sum(value << a for a, value in enumerate(result['carry']))
    sign_choices = solve_binary_columns([data['H'][j] for j in support], carry)
    w = list(result['tail'])
    for a, j in enumerate(support):
        w[j] -= 2 * ((sign_choices >> a) & 1)
    twice_v = [sum(a * b for a, b in zip(row, w)) for row in data['twice_R']]
    if any(value % 2 for value in twice_v):
        raise ValueError('native integrality check failed')
    v = [value // 2 for value in twice_v]
    parity = sum((value & 1) << j for j, value in enumerate(v))
    full123 = solve_binary_columns(data['L'], parity)
    if full123 & ((1 << 12) - 1):
        raise ValueError('selected class is outside the full radical')
    result.update(signed_frame_word=w, twice_half_vector=v,
                  full_175_parity_hex=hex(parity), full_123_address_hex=hex(full123),
                  exact_minimum=4 * len(support), receiver_sha256=data['receiver_sha256'],
                  authority='execution of pinned receiver-local exact sharp-section certificate',
                  automatic_promotions=0)
    return result


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tail', help='exactly 48 binary digits, coordinate 0 first')
    options = parser.parse_args()
    if len(options.tail) != 48 or any(value not in '01' for value in options.tail):
        parser.error('tail must contain exactly 48 binary digits')
    print(json.dumps(select_native_sharp([int(value) for value in options.tail]), sort_keys=True, indent=2))
