"""Exact original Pham symmetry lattice; geometry is justified separately."""
from sage.all import ZZ, QQ, matrix, identity_matrix, zero_matrix
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).parent
old_path = Path('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json')
old = json.loads(old_path.read_bytes())
G = matrix(ZZ, old['intersection_Gram'])
K = matrix(ZZ, old['actual_complement_basis_in_Pham_cycles'])
N = K * G * K.transpose()
U = matrix(ZZ, 5, lambda i, j: int(i == j) - int(j == i + 1))
C6 = (-U.inverse() * U.transpose()).change_ring(ZZ)
C = identity_matrix(ZZ, 4).tensor_product(C6)
sigma = matrix(ZZ, old['sigma_matrix'])
assert sigma == C**2 and C**6 == identity_matrix(ZZ, 20)
assert C.transpose() * G * C == G
tau = -(C**3)
assert tau**2 == identity_matrix(ZZ, 20)
assert tau.transpose() * G * tau == G
T = K.transpose().solve_right(tau * K.transpose()).change_ring(ZZ)
assert T.transpose() * N * T == N
I = identity_matrix(ZZ, 16)
A = (T + I).right_kernel().basis_matrix()
B = (T - I).right_kernel().basis_matrix()
assert A.nrows() == B.nrows() == 8
assert A.saturation().row_module() == A.row_module()
assert B.saturation().row_module() == B.row_module()
AG = A * N * A.transpose()
BG = B * N * B.transpose()
assert A * N * B.transpose() == zero_matrix(ZZ, 8)
assert AG.det() == 256
assert (-AG).is_positive_definite()
assert AG.elementary_divisors() == [2] * 8
assert all(v % 2 == 0 for v in AG.list())
E = (AG / 2).change_ring(ZZ)
assert E.det() == 1 and all(E[i, i] % 2 == 0 for i in range(8))
joined = A.stack(B)
glue_index = abs(joined.det())
assert AG.det() * BG.det() == glue_index**2 * N.det()
Pminus = (I - T) / 2
Pplus = (I + T) / 2
assert Pminus**2 == Pminus and Pplus**2 == Pplus
assert Pminus + Pplus == I and Pminus * Pplus == 0
assert Pminus.denominator() == 2
full_anti = (tau + identity_matrix(ZZ, 20)).right_kernel().basis_matrix()
assert full_anti.row_module() == (A * K).row_module()
wrong = C**3
assert wrong != tau
assert wrong * (A * K).transpose() == (A * K).transpose()


def enc(M):
    return [[str(x) for x in row] for row in M.rows()]


def pin(path):
    raw = Path(path).read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=sha256(raw).hexdigest())


out = dict(
    schema='Theory405OriginalPhamSymmetryLattice-v1', automatic_promotions=0,
    authority='Exact integral matrix reconstruction; actual symmetry and Hodge interpretation require the accompanying geometric proof.',
    old_basis=pin(old_path), verifier=pin(Path(__file__)),
    u_rotation_20=enc(C), symplectic_involution_20=enc(tau),
    symplectic_involution_original16=enc(T),
    anti_basis_original16=enc(A), anti_basis_original20=enc(A * K),
    anti_Gram=enc(AG), anti_rank=A.nrows(), anti_determinant=str(AG.det()),
    anti_half_Gram=enc(E), anti_primitive_in_original16=True,
    anti_equals_full_affine_tau_anti=True,
    invariant_basis_original16=enc(B), invariant_Gram=enc(BG),
    invariant_rank=B.nrows(), invariant_determinant=str(BG.det()),
    eigensublattice_sum_index=str(glue_index), eigensublattice_sum_Smith=list(map(str, joined.elementary_divisors())),
    rational_anti_projector=enc(Pminus), rational_invariant_projector=enc(Pplus),
    projector_denominator=2, projected_lattice_is_not_integral_direct_sum=True,
    missing_sheet_sign_hostile_rejected=True,
    actual_ordered_conic_identification=False, remaining_four_algebraic_directions_identified=False,
    rational_four_by_sixteen_correspondence=False,
)
target = D / 'original-symmetry-lattice-v1.json'
assert not target.exists()
target.write_text(json.dumps(out, sort_keys=True, indent=2) + '\n')
print(json.dumps(dict(status='PASS', anti_rank=8, anti_det=str(AG.det()), invariant_det=str(BG.det()), glue_index=str(glue_index), original_basis='literal20Pham/16complement', old_ordered_conic_marking=False)))
