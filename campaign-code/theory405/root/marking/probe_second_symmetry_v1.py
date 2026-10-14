"""Recover a geometrically known integral symmetry from certified period balls.

Existence/integrality follows from the actual automorphism, not from rounding.
The geometric proof and exact entry isolation are both required.
"""
from sage.all import ZZ, QQ, matrix, identity_matrix, ComplexBallField, RealBallField, binomial
from pathlib import Path
from hashlib import sha256
import json
import re

D = Path(__file__).parent
CB = ComplexBallField(512)
RB = RealBallField(512)
ii = CB.gen(0)


def parse(s):
    m = re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I', s)
    if m:
        return CB(RB(m[1])) + ii * CB(RB(m[2]))
    return CB(RB(s))


def pin(p):
    raw = Path(p).read_bytes()
    return dict(path=str(p), bytes=len(raw), sha256=sha256(raw).hexdigest())


def enc(M):
    return [[str(v) for v in row] for row in M.rows()]


period_path = Path('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json')
periods = json.loads(period_path.read_bytes())
lattice_path = D / 'original-symmetry-lattice-v1.json'
lattice = json.loads(lattice_path.read_bytes())
old = json.loads(Path('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json').read_bytes())
K = matrix(ZZ, old['actual_complement_basis_in_Pham_cycles'])
N = K * matrix(ZZ, old['intersection_Gram']) * K.transpose()
B = matrix(ZZ, lattice['invariant_basis_original16'])
T = matrix(ZZ, lattice['symplectic_involution_original16'])
Pplus = matrix(QQ, lattice['rational_invariant_projector'])
P = matrix(CB, [[parse(x) for x in row] for row in periods['literal_four_by_sixteen_periods']])
Q = P * B.transpose()
# g:(x,u,V)->(4-x, i*u, -i*V) fixes Omega_0 and sends
# Omega_j to (4-x)^j Omega_0, in the literal x^j marking.
R = matrix(ZZ, 4, lambda j, k: binomial(j, k) * 4**(j-k) * (-1)**k if k <= j else 0)
RQ = R * Q
M = matrix(RB, [list(map(lambda z: z.real(), row)) for row in Q.rows()] +
                    [list(map(lambda z: z.imag(), row)) for row in Q.rows()])
Y = matrix(RB, [list(map(lambda z: z.real(), row)) for row in RQ.rows()] +
                    [list(map(lambda z: z.imag(), row)) for row in RQ.rows()])
det = M.det()
assert not det.contains_zero(), 'Period rows do not separate the actual invariant lattice.'
ball_action = M.inverse() * Y
entries = []
for value in ball_action.list():
    n = ZZ(value.center().round())
    assert (value - n).contains_zero()
    # Strict containment in this unit interval isolates the only integer.
    assert value - n > RB(-1)/2 and value - n < RB(1)/2
    entries.append(n)
G = matrix(ZZ, 8, entries)
I8 = identity_matrix(ZZ, 8)
assert G**2 == I8
BG = B * N * B.transpose()
assert G.transpose() * BG * G == BG
assert (G-I8).rank() == (G+I8).rank() == 4
assert all(z.contains_zero() for z in (Q*G-RQ).list())
coord = B.transpose().solve_right(Pplus)
assert B.transpose()*coord == Pplus
Pi = B.transpose() * ((I8+G)/2) * coord
assert Pi**2 == Pi and Pi.rank() == 4
assert Pi.transpose()*N == N*Pi
Kernel = (Pi.denominator()*Pi).change_ring(ZZ).right_kernel().basis_matrix()
assert Kernel.nrows() == 12
assert Kernel.saturation().row_module() == Kernel.row_module()
KG = Kernel*N*Kernel.transpose()
assert (-KG).is_positive_definite()
Trans = (Pi.denominator()*(Pi-identity_matrix(QQ,16))).change_ring(ZZ).right_kernel().basis_matrix()
assert Trans.nrows() == 4
assert Trans.saturation().row_module() == Trans.row_module()
TG = Trans*N*Trans.transpose()
# The known nonzero original period must not be classified as algebraic.
assert Pi.column(0) != 0
# Omitting x->4-x changes the uniquely isolated action.
assert G != I8
out = dict(
    schema='Theory405OriginalPhamSecondSymmetry-v1', automatic_promotions=0,
    authority='Certified integral-entry isolation of an independently existing actual automorphism; accompanying geometric proof required.',
    period_input=pin(period_path), first_symmetry_input=pin(lattice_path), verifier=pin(__file__),
    coordinate_automorphism='g:(x,u,V)->(4-x,i*u,-i*V), g^2=tau',
    form_pullback=enc(R), real_period_determinant=str(det),
    integral_action_enclosures=enc(ball_action), integral_action_in_tau_invariant_basis=enc(G),
    integer_existence_premise='g preserves the primitive integral tau-invariant lattice and the actual surface; each entry enclosure isolates its unique integer.',
    g_plus_rank=4, g_minus_rank=4,
    original16_transcendental_projector=enc(Pi), projector_denominator=str(Pi.denominator()),
    original16_algebraic_kernel_basis=enc(Kernel), original20_algebraic_kernel_basis=enc(Kernel*K),
    kernel_rank=12, kernel_Gram=enc(KG), kernel_determinant=str(KG.det()),
    original16_transcendental_integral_basis=enc(Trans), transcendental_Gram=enc(TG),
    transcendental_determinant=str(TG.det()),
    original_nonzero_period_hostile_rejected=True,
    arbitrary_period_kernel_rounding=False,
    ordered_divisor_equation_comparison=False,
    rational_four_by_sixteen_correspondence=False,
    full_compact_two_three_gluing=False,
)
target = D/'original-second-symmetry-v1.json'
assert not target.exists()
target.write_text(json.dumps(out, sort_keys=True, indent=2)+'\n')
print(json.dumps(dict(status='PASS', kernel_rank=12, projector_denominator=str(Pi.denominator()),
                     transcendental_Gram=enc(TG), transcendental_determinant=str(TG.det()),
                     kernel_determinant=str(KG.det()), real_period_determinant=str(det))))
