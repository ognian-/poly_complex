#!/usr/bin/env python3
"""Independent exact finite receiver; no imports from the old constructor.

All arithmetic is integral or in F_2. Full operators, Cayley table and all
49 matrix-unit twirl numerators are retained. This is an advisory local
construction, not a native adapter or an authoritative atlas mutation.
"""
from __future__ import annotations

import ast
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import time

ROOT = Path('/home/ogi-agent/github/poly_complex')
OUT = ROOT / 'campaign-code/theory369/review/integral/twirl'
INPUT = ROOT / 'campaign-code/theory369/integral-history/twisted-building-coefficient-receipt-v1.json'

def pin(path):
    b = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)), 'bytes': len(b), 'sha256': sha256(b).hexdigest()}

def mm(a, b, modulus=None):
    n = len(a)
    ans = tuple(tuple(sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)) for i in range(n))
    return tuple(tuple(x % modulus for x in row) for row in ans) if modulus else ans

def mv(a, v):
    return tuple(sum(a[i][j]*v[j] for j in range(len(v))) % 2 for i in range(len(v)))

def ident(n):
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))

def transpose(a):
    return tuple(zip(*a))

def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))

def inv2(a):
    n = len(a)
    rows = [list(a[i])+list(ident(n)[i]) for i in range(n)]
    for col in range(n):
        pivot = next(i for i in range(col, n) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for i in range(n):
            if i != col and rows[i][col]:
                rows[i] = [(x+y) % 2 for x, y in zip(rows[i], rows[col])]
    assert tuple(tuple(row[:n]) for row in rows) == ident(n)
    return tuple(tuple(row[n:]) for row in rows)

V = [v for v in product((0, 1), repeat=3) if any(v)]
V2 = [v for v in product((0, 1), repeat=2) if any(v)]
VINDEX = {v: i for i, v in enumerate(V)}
I3, I7 = ident(3), ident(7)

def chi(h):
    # Genuine stabilizer character: the lower 2x2 block permutes F_2^2\{0}.
    assert mv(h, (1, 0, 0)) == (1, 0, 0)
    lower = tuple(tuple(h[i][j] for j in (1, 2)) for i in (1, 2))
    perm = [V2.index(mv(lower, v)) for v in V2]
    assert sorted(perm) == list(range(3))
    inv = sum(perm[i] > perm[j] for i in range(3) for j in range(i+1, 3))
    return -1 if inv % 2 else 1

def dense(dest, signs):
    rows = [[0]*7 for _ in range(7)]
    for j in range(7):
        rows[dest[j]][j] = signs[j]
    return tuple(tuple(row) for row in rows)

def char(u):
    return sum(u[i][i] for i in range(7))

def histogram(chars):
    return {str(k): v for k, v in sorted(Counter(chars).items())}

def twirl_numerators(ops):
    all_twirl = []
    for i in range(7):
        for j in range(7):
            # Construct E_ij itself, then perform actual integer matrix products.
            e = tuple(tuple(int(r == i and c == j) for c in range(7)) for r in range(7))
            acc = [[0]*7 for _ in range(7)]
            for u in ops:
                term = mm(mm(u, e), transpose(u))
                for r in range(7):
                    for c in range(7):
                        acc[r][c] += term[r][c]
            all_twirl.append({'input_matrix_unit': [i, j], 'numerator': acc, 'denominator': 168})
    return all_twirl

def main():
    start = time.monotonic()
    # Freeze hashes before constructing; do not consult original operator outputs.
    inputs = [pin(OUT / f) for f in (
        'question-proposal-freeze-v1.json',
        'source-before-construction-receipt-v1.json',
        'source-guard-feedback-before-construction-v1.json')]
    old_pin = pin(INPUT)

    # Full 2^9 enumeration, not a generated subgroup assumed to be exhaustive.
    all_binary = [tuple(tuple(bits[3*i+j] for j in range(3)) for i in range(3))
                  for bits in product((0, 1), repeat=9)]
    group = [g for g in all_binary if det3(g) % 2 == 1]
    assert len(all_binary) == 512 and len(group) == 168
    gindex = {g: k for k, g in enumerate(group)}
    assert I3 in gindex
    inverses = [inv2(g) for g in group]
    assert all(mm(g, gi, 2) == I3 == mm(gi, g, 2) for g, gi in zip(group, inverses))

    # Independently choose the first pair of standard columns that complete v.
    standard = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    reps = []
    for v in V:
        chosen = None
        for a in standard:
            for b in standard:
                candidate = tuple(tuple(col[i] for col in (v, a, b)) for i in range(3))
                if det3(candidate) % 2:
                    chosen = candidate
                    break
            if chosen is not None:
                break
        assert chosen is not None and mv(chosen, (1, 0, 0)) == v
        reps.append(chosen)
    rinv = [inv2(r) for r in reps]
    original = json.loads(INPUT.read_text())['actual_coset_representatives']
    original_mod2 = {ast.literal_eval(k): tuple(tuple(x % 2 for x in row) for row in a)
                     for k, a in original.items()}
    assert all(original_mod2[v] == reps[i] for i, v in enumerate(V))

    ops, unsigned, destinations, signs, h_by_group = [], [], [], [], []
    for g in group:
        dest = [VINDEX[mv(g, v)] for v in V]
        assert sorted(dest) == list(range(7))
        hs = [mm(mm(rinv[dest[i]], g, 2), reps[i], 2) for i in range(7)]
        ss = [chi(h) for h in hs]
        op, uop = dense(dest, ss), dense(dest, [1]*7)
        assert mm(op, transpose(op)) == I7 == mm(transpose(op), op)
        assert mm(uop, transpose(uop)) == I7 == mm(transpose(uop), uop)
        ops.append(op); unsigned.append(uop); destinations.append(dest); signs.append(ss); h_by_group.append(hs)
    assert ops[gindex[I3]] == I7
    assert len(set(ops)) == 168
    # Kernel on the finite quotient is actually trivial; the integral kernel is not.
    finite_kernel = [i for i, u in enumerate(ops) if u == I7]
    assert finite_kernel == [gindex[I3]]

    cayley, composed = [], 0
    for a, g in enumerate(group):
        row = []
        for b, h in enumerate(group):
            gh = mm(g, h, 2)
            assert gh in gindex
            c = gindex[gh]
            row.append(c)
            # Full 7x7 products: do not rely on the monomial composition formula.
            assert mm(ops[a], ops[b]) == ops[c]
            assert mm(unsigned[a], unsigned[b]) == unsigned[c]
            for i in range(7):
                j = destinations[b][i]
                assert mm(h_by_group[a][j], h_by_group[b][i], 2) == h_by_group[c][i]
                assert signs[c][i] == signs[a][j]*signs[b][i]
            composed += 1
        cayley.append(row)
    assert composed == 168**2

    signed_chars = [char(u) for u in ops]
    unsigned_chars = [char(u) for u in unsigned]
    signed_norm = Fraction(sum(c*c for c in signed_chars), 168)
    unsigned_norm = Fraction(sum(c*c for c in unsigned_chars), 168)
    cross_norm = Fraction(sum(a*b for a, b in zip(signed_chars, unsigned_chars)), 168)
    assert signed_norm == 1 and unsigned_norm == 2 and cross_norm == 0

    st = twirl_numerators(ops)
    ut = twirl_numerators(unsigned)
    for row in st:
        i, j = row['input_matrix_unit']
        expected = [[24*int(i == j and r == c) for c in range(7)] for r in range(7)]
        assert row['numerator'] == expected
    for row in ut:
        i, j = row['input_matrix_unit']
        expected = [[24*int(r == c) if i == j else 4*int(r != c) for c in range(7)] for r in range(7)]
        assert row['numerator'] == expected

    # Exact projection/reference hostile: the unsigned carrier fixes J/7.
    J = tuple(tuple(1 for _ in range(7)) for _ in range(7))
    assert all(mm(mm(u, J), transpose(u)) == J for u in unsigned)
    signed_J_sum = [[sum(mm(mm(u, J), transpose(u))[r][c] for u in ops) for c in range(7)] for r in range(7)]
    assert signed_J_sum == [[168*int(r == c) for c in range(7)] for r in range(7)]
    assert mm(J, J) == tuple(tuple(7 for _ in range(7)) for _ in range(7))

    # Projection semigroup identities with rational clocks, every actual basis unit.
    # These do not approximate the transcendental Psi(1); they verify the formulas
    # for arbitrary a,b once coefficients satisfy the common projection identity.
    def E(x):
        tr = sum(x[i][i] for i in range(7))
        return tuple(tuple(tr/Fraction(7) if i == j else Fraction(0) for j in range(7)) for i in range(7))
    def Q(x, a):
        ex = E(x)
        return tuple(tuple(a*x[i][j]+(1-a)*ex[i][j] for j in range(7)) for i in range(7))
    clocks = (Fraction(0), Fraction(1, 7), Fraction(2, 3), Fraction(1))
    clock_checks = 0
    for i in range(7):
        for j in range(7):
            e = tuple(tuple(Fraction(int(r == i and c == j)) for c in range(7)) for r in range(7))
            assert E(E(e)) == E(e)
            for a in clocks:
                assert E(Q(e, a)) == E(e) == Q(E(e), a)
                for b in clocks:
                    assert Q(Q(e, b), a) == Q(e, a*b)
                    clock_checks += 1

    data = {
        'schema': 'Theory369ExactSignedSL3F2Twirl-v1',
        'authority': 'independently_reconstructed_exact_computational_advisory',
        'automatic_promotions': 0, 'native_checker_calls': 0,
        'vector_order': V, 'independently_chosen_coset_representatives_mod2': reps,
        'group_order': 168, 'identity_index': gindex[I3],
        'elements': [{'index': i, 'matrix_mod2': g, 'inverse_index': gindex[inverses[i]],
                      'destination_indices': destinations[i], 'coefficient_signs': signs[i],
                      'actual_schreier_stabilizer_matrices': h_by_group[i],
                      'signed_operator': ops[i], 'unsigned_operator': unsigned[i],
                      'signed_character': signed_chars[i], 'unsigned_character': unsigned_chars[i]}
                     for i, g in enumerate(group)],
        'cayley_table_indices': cayley,
        'signed_matrix_unit_twirls': st, 'unsigned_matrix_unit_twirls': ut,
        'rational_projection_clock_values_tested': [str(a) for a in clocks],
    }
    data_path = OUT / 'exact-operators-and-twirls-v1.json'
    data_path.write_text(json.dumps(data, indent=2, sort_keys=True)+'\n')
    receipt = {
        'schema': 'Theory369SignedRank7FiniteTwirlReceipt-v1', 'status': 'PASS',
        'authority': 'independently_reconstructed_exact_computational_advisory',
        'source_guard_freezes': inputs, 'actual_integral_coefficient_input': old_pin,
        'constructor': pin(Path(__file__)), 'full_exact_data': pin(data_path),
        'all_binary_matrices_examined': 512, 'invertible_matrices': 168,
        'actual_coset_representatives_mod2_matched': 7,
        'full_signed_operator_compositions': composed,
        'full_unsigned_operator_compositions': composed,
        'actual_schreier_cocycle_compositions': composed*7,
        'signed_unitarity_operators': 168, 'unsigned_unitarity_operators': 168,
        'distinct_signed_operators': len(set(ops)), 'finite_signed_kernel_order': len(finite_kernel),
        'signed_character_histogram': histogram(signed_chars),
        'unsigned_character_histogram': histogram(unsigned_chars),
        'signed_character_norm_squared': str(signed_norm),
        'unsigned_character_norm_squared': str(unsigned_norm),
        'signed_unsigned_character_inner_product': str(cross_norm),
        'actual_signed_matrix_unit_twirls': len(st),
        'actual_unsigned_matrix_unit_twirls': len(ut),
        'signed_twirl_formula': 'E(E_ij)=delta_ij*I_7/7, hence E(X)=Tr(X)*I_7/7',
        'unsigned_twirl_formula': 'E0(E_ii)=I_7/7; E0(E_ij)=(J-I_7)/42 for i!=j',
        'unsigned_reference_hostile': 'P=J/7 satisfies E0(P)=P != signed E(P)=I_7/7',
        'signed_complex_irreducibility_argument': 'A proper invariant subspace has a nontrivial orthogonal projector fixed by twirling; scalar twirl forces that projector to be 0 or I.',
        'projection_clock_compositions': clock_checks,
        'integral_group_kernel_guard': 'rho factors SL3(Z)->SL3(F2), so Gamma(2) acts trivially; no faithful integral action/native original81/building transfer.',
        'elapsed_seconds': round(time.monotonic()-start, 3),
        'automatic_promotions': 0, 'native_checker_calls': 0,
        'original_81_receiver_claimed': False, 'building_hard_certificate_supplied': False,
        'broad_parent_closed': False,
    }
    receipt_path = OUT / 'exact-receipt-v1.json'
    receipt_path.write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
    print(json.dumps({'status': 'PASS', 'receipt': pin(receipt_path),
                      'signed_character_histogram': receipt['signed_character_histogram'],
                      'unsigned_character_histogram': receipt['unsigned_character_histogram'],
                      'signed_character_norm_squared': str(signed_norm),
                      'all49_signed_matrix_unit_twirls': len(st),
                      'elapsed_seconds': receipt['elapsed_seconds']}, sort_keys=True))

if __name__ == '__main__':
    main()
