"""Frozen, bounded exact coefficient-Galois attack on actual plane classes."""
from pathlib import Path
import hashlib
import json
from sage.all import matrix, vector, identity_matrix, ZZ, QQ, prod

D = Path(__file__).resolve().parent
C = D.parent / 'corpus'
x = json.loads((C / 'hermitian-fourfold.json').read_text())
y = json.loads((C / 'hermitian-all-plane-coordinates.json').read_text())
freeze = json.loads((D / 'question-freeze.json').read_text())
for pin in freeze['pins']:
    p = D.parents[2] / pin['path']
    assert hashlib.sha256(p.read_bytes()).hexdigest() == pin['sha256']

planes = x['literal_planes']
def key(A):
    return tuple(tuple(r) for r in A)
bar = [0, 1, 3, 2]
lookup = {key(A): i for i, A in enumerate(planes)}
permutation = [lookup[key([[bar[a] for a in r] for r in P])] for P in planes]
assert all(permutation[permutation[i]] == i for i in range(891))
chosen = x['chosen_gram_indices']
coords = matrix(ZZ, [[ZZ(a) // ZZ(b) for a, b in c] for c in y['coordinates']]).transpose()
assert all(b == 1 for c in y['coordinates'] for a, b in c)
G = matrix(ZZ, x['integral_intersection_gram'])
A = matrix(ZZ, [coords.column(permutation[i]) for i in chosen]).transpose()
I = identity_matrix(ZZ, 23)
assert A*A == I
assert A.transpose()*G*A == G
assert all(A*coords.column(i) == coords.column(permutation[i]) for i in range(891))
assert all(sum(A.column(j)) == 1 for j in range(23))
N = I+A
T = I-A
P = (A-I).right_kernel().basis_matrix().transpose()
Q = (A+I).right_kernel().basis_matrix().transpose()
assert (A-I)*P == 0 and (A+I)*Q == 0
assert all(abs(z) == 1 for z in P.elementary_divisors()[:P.ncols()])
assert all(abs(z) == 1 for z in Q.elementary_divisors()[:Q.ncols()])
PN = P.change_ring(QQ).solve_right(N)
QT = Q.change_ring(QQ).solve_right(T)
assert all(z.denominator() == 1 for z in PN.list()+QT.list())
PN = PN.change_ring(ZZ)
QT = QT.change_ring(ZZ)
norm_smith = [abs(int(z)) for z in PN.elementary_divisors()]
difference_smith = [abs(int(z)) for z in QT.elementary_divisors()]
assert 0 not in norm_smith+difference_smith
fixed_planes = [i for i in range(891) if permutation[i] == i]
orbit_reps = [i for i in range(891) if i < permutation[i]]
fixed_cycle_cols = coords.matrix_from_columns(fixed_planes)
fixed_cycle_coords = P.change_ring(QQ).solve_right(fixed_cycle_cols).change_ring(ZZ)
fixed_plane_smith = [abs(int(z)) for z in fixed_cycle_coords.elementary_divisors()]
descent_cols = fixed_cycle_cols.augment(matrix(ZZ, [coords.column(i)+coords.column(permutation[i]) for i in orbit_reps]).transpose())
descent_coords = P.change_ring(QQ).solve_right(descent_cols).change_ring(ZZ)
descent_smith = [abs(int(z)) for z in descent_coords.elementary_divisors()]
direct = P.augment(Q)
assert P.transpose()*G*Q == 0
bad = next(j for j in range(23) if any(z % 2 for z in N.column(j)))
v = vector(ZZ, [int(i == bad) for i in range(23)])
half_plus = N*v/2
half_minus = T*v/2
assert half_plus+half_minus == v
assert any(z.denominator() == 2 for z in half_plus)
half_pairings = G*half_plus
bad_pair = next(j for j,z in enumerate(half_pairings) if z.denominator() != 1)
fixed_odd = coords.column(fixed_planes[0])
assert sum(fixed_odd) % 2 == 1
small_descent = matrix(ZZ, 23, 1, fixed_odd).augment(N)
small_coords = P.change_ring(QQ).solve_right(small_descent).change_ring(ZZ)
SD, SU, SV = small_coords.smith_form()
assert SU*small_coords*SV == SD
assert [abs(int(SD[i,i])) for i in range(P.ncols())] == [1]*P.ncols()
right_inverse = SV.matrix_from_columns(range(P.ncols()))*SU
assert small_descent*right_inverse == P

def rows(M):
    return [[int(z) for z in r] for r in M.rows()]
def rational_vec(v):
    return [[int(z.numerator()), int(z.denominator())] for z in v]

out = {
    'schema': 'Theory359ActualHermitianGaloisDescentReceipt-v1',
    'automatic_promotions': 0,
    'question_freeze_sha256': hashlib.sha256((D/'question-freeze.json').read_bytes()).hexdigest(),
    'receiver': 'sum Z_i^3=0 in P5 over F4, descended from F2',
    'coefficient_galois': 'a -> a^2, not absolute Frobenius cycle multiplicity',
    'retained_chosen_plane_indices': chosen,
    'chosen_plane_conjugate_indices': [permutation[i] for i in chosen],
    'all_891_plane_conjugate_indices': permutation,
    'integral_operator_columns_are_conjugate_chosen_classes': rows(A),
    'gram': rows(G),
    'checks': {'involution': True, 'integral_isometry': True, 'all_891_coordinates_equivariant': True, 'primitive_fixed_kernel': True, 'primitive_anti_kernel': True, 'fixed_anti_orthogonal': True},
    'fixed_rank': int(P.ncols()),
    'anti_rank': int(Q.ncols()),
    'operator_trace': int(A.trace()),
    'fixed_basis_columns': rows(P),
    'anti_basis_columns': rows(Q),
    'fixed_gram': rows(P.transpose()*G*P),
    'anti_gram': rows(Q.transpose()*G*Q),
    'fixed_discriminant': int((P.transpose()*G*P).det()),
    'anti_discriminant': int((Q.transpose()*G*Q).det()),
    'norm_matrix': rows(N),
    'difference_matrix': rows(T),
    'norm_in_fixed_coordinates': rows(PN),
    'difference_in_anti_coordinates': rows(QT),
    'fixed_mod_norm_smith': norm_smith,
    'fixed_mod_norm_order': int(prod(norm_smith)),
    'anti_mod_difference_smith': difference_smith,
    'anti_mod_difference_order': int(prod(difference_smith)),
    'direct_sum_index_in_plane_lattice': abs(int(direct.det())),
    'direct_sum_quotient_smith': [abs(int(z)) for z in direct.elementary_divisors()],
    'galois_fixed_plane_count': len(fixed_planes),
    'galois_fixed_plane_indices': fixed_planes,
    'galois_nontrivial_orbit_count': len(orbit_reps),
    'fixed_plane_class_rank': int(fixed_cycle_cols.rank()),
    'fixed_plane_span_in_fixed_smith': fixed_plane_smith,
    'fixed_plane_span_index': int(prod(fixed_plane_smith)) if all(fixed_plane_smith) else None,
    'actual_F2_plane_and_orbit_cycle_span_rank': int(descent_cols.rank()),
    'actual_F2_plane_and_orbit_cycle_span_in_fixed_smith': descent_smith,
    'actual_F2_plane_and_orbit_cycle_span_index': int(prod(descent_smith)),
    'degree_functional_in_retained_basis': [1]*23,
    'degree_preserved_by_operator': True,
    'norm_image_exactly_even_degree_in_fixed_lattice': int(prod(norm_smith)) == 2 and sum(fixed_odd)%2 == 1,
    'one_fixed_plane_and_23_basis_traces_generate_fixed': {'fixed_plane_index': fixed_planes[0], 'generator_columns': rows(small_descent), 'explicit_coefficients_for_fixed_basis_columns': rows(right_inverse), 'integer_reconstruction_identity_checked': True},
    'hostile_half_split': {'chosen_basis_position': bad, 'actual_plane_index': chosen[bad], 'conjugate_plane_index': permutation[chosen[bad]], 'basis_vector': list(map(int,v)), 'half_norm_coordinates': rational_vec(half_plus), 'half_difference_coordinates': rational_vec(half_minus), 'both_nonintegral': any(z.denominator()!=1 for z in half_plus) and any(z.denominator()!=1 for z in half_minus), 'sum_integral': True, 'pairing_basis_position': bad_pair, 'pairing_actual_plane_index': chosen[bad_pair], 'nonintegral_pairing': rational_vec([half_pairings[bad_pair]])[0], 'outside_plane_lattice_dual': True, 'excluded_from_every_integral_overlattice_containing_plane_lattice': True},
    'authority': 'exact literal plane-lattice computation; geometric descent is a written finite-etale cycle argument; root adjudication required',
    'guards': freeze['non_claims'],
}
(D/'exact-receipt.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k: out[k] for k in ['fixed_rank','anti_rank','fixed_discriminant','anti_discriminant','fixed_mod_norm_smith','anti_mod_difference_smith','direct_sum_index_in_plane_lattice','galois_fixed_plane_count','fixed_plane_class_rank','fixed_plane_span_index','actual_F2_plane_and_orbit_cycle_span_index']}, sort_keys=True))
