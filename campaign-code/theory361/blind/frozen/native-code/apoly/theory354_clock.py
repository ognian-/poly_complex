"""Native Gamma clocks on the retained signed cubical complex and M_81(C).

Every transcendental coefficient is an exact symbolic expression.  Actual
incidences, Q(zeta_3) Fourier blocks, and 81 sparse permutations are produced;
the analytic positivity proof is theory354-clock.md.  No atlas mutation.
"""
from argparse import ArgumentParser
from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from math import comb
from pathlib import Path

import theory345_overlap as original
import theory348_integral as integral
import theory353_levy as levy

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "9ef0e2609e53f266b7eb6433288313f7a7193581"
SCHEMA = "Theory354GammaClockFiniteCarrierInput-v1"
INPUT_SORT = "Theory354GammaClockFiniteCarrierInput"
OUTPUT_SORT = "Theory354GammaClockFiniteCarrierConstruction"
MODES = ("cochain-clock", "vertex-law", "quantum-channel", "radial-quotient", "completion-hostile")
DEPENDENCIES = {
    "apoly/theory344_overlap.py": "4b52d18f543b8bb8cda950ae3857830836330ec47b40958aaf216d00885ad196",
    "apoly/theory345_overlap.py": "657d2521c62caa62d38f0683dc31e6fc68e99caf6be0822ade190298971d98a8",
    "theory345-overlap.md": "278313082ec1e43336b402711c6474089d9b3940721b94efa73218be27cb3cef",
    "apoly/theory347_primary.py": "71ea0eb28fbbc4014c86fb7f6f0c8b6bffc2513561b149a0eba39bf926fc098e",
    "apoly/theory348_integral.py": "b8922edcdff541ba7d677510e670cbccc8353111848b5c90185adf5debb97af3",
    "theory348-integral.md": "1a6c6be4558dbded5b2aaed0d8f692436b02c7ff81efc1c296017edc12c730ff",
    "apoly/theory353_levy.py": "124d652ba495f4bd5cb3ce7bb226311aad7af595da2bc17e50601762a87c3e60",
    "theory353-levy.md": "ca1d63419735586b42241c9f161c0f6275d636cad3ae29a1f37c9973a99d61e7",
    "theory354-scope.md": "dd132558478bb12f17734442498955c3e5b72e78698855d7602d42a947a79f0f",
    "theory354-blind-halo.json": "536d997013d5d5f5adc0e76b754a6ecfc1761e6a06179fe0dcc96edb910f1148",
    "theory354-clock.md": "5e03815ca8ab8d9a70d2added6d91d259c204b7251eb6fad93b7f72c745e3ebe",
}
INGRESS = dict(canonical_rational_string_length=64, numerator_bound=10**6,
               denominator_bound=10**6, u_interval="[0,64]",
               derived_arithmetic_capped=False)
VERTICES = tuple(product(range(3), repeat=4))
INDEX = {v: i for i, v in enumerate(VERTICES)}
AXES = tuple(tuple(combinations(range(4), p)) for p in range(4))
COUNTS = tuple(81*len(a) for a in AXES)
CHARACTER_COUNTS = (1, 8, 24, 32, 16)


@dataclass(frozen=True)
class Q3:
    """Exact a+b*zeta, zeta^2+zeta+1=0; conjugate zeta=-1-zeta."""
    a: F = F(0)
    b: F = F(0)

    def __post_init__(self):
        if type(self.a) not in (int, F) or type(self.b) not in (int, F):
            raise ValueError("exact rational Q(zeta3) coefficients; no bool/float")
        object.__setattr__(self, "a", F(self.a))
        object.__setattr__(self, "b", F(self.b))

    def __add__(self, other):
        other = asq(other)
        return Q3(self.a+other.a, self.b+other.b)

    __radd__ = __add__

    def __neg__(self):
        return Q3(-self.a, -self.b)

    def __sub__(self, other):
        return self+-asq(other)

    def __rsub__(self, other):
        return asq(other)+-self

    def __mul__(self, other):
        other = asq(other)
        return Q3(self.a*other.a-self.b*other.b,
                  self.a*other.b+self.b*other.a-self.b*other.b)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = asq(other)
        norm = other.a*other.a-other.a*other.b+other.b*other.b
        if norm == 0:
            raise ZeroDivisionError("zero Q(zeta3) divisor")
        return self*Q3((other.a-other.b)/norm, -other.b/norm)

    def conjugate(self):
        return Q3(self.a-self.b, -self.b)

    def __bool__(self):
        return bool(self.a or self.b)


def asq(value):
    return value if type(value) is Q3 else Q3(value)


ZERO, ONE, ZETA = Q3(), Q3(1), Q3(0, 1)
ROOTS = (ONE, ZETA, -ONE-ZETA)


def encode(value):
    if type(value) is Q3:
        return [str(value.a), str(value.b)]
    if type(value) is F:
        return str(value)
    if type(value) is dict:
        return {str(key): encode(item) for key, item in value.items()}
    if type(value) in (tuple, list):
        return [encode(item) for item in value]
    return value


def verify_dependencies():
    for path, digest in DEPENDENCIES.items():
        if sha256((ROOT/path).read_bytes()).hexdigest() != digest:
            raise ValueError("changed native clock dependency: "+path)
    levy.verify_dependencies()


def rational(value):
    return levy.rational(value, "u", zero=True)


def vertex_guard(v):
    if (type(v) is not tuple or len(v) != 4 or
            any(type(a) is not int or not 0 <= a <= 2 for a in v)):
        raise ValueError("literal C3^4 vertex")
    return v


def degree_guard(p):
    if type(p) is not int or not 0 <= p <= 3:
        raise ValueError("literal retained degree0..3; C4=0")


def shift(v, w):
    vertex_guard(v); vertex_guard(w)
    return tuple((a+b) % 3 for a, b in zip(v, w))


def character(chi, v):
    vertex_guard(chi); vertex_guard(v)
    return ROOTS[sum(a*b for a, b in zip(chi, v)) % 3]


def weight(chi):
    vertex_guard(chi)
    return sum(a != 0 for a in chi)


def address(v, axes):
    vertex_guard(v)
    if (type(axes) is not tuple or len(axes) > 3 or
            any(type(a) is not int for a in axes) or axes not in AXES[len(axes)]):
        raise ValueError("literal increasing retained axes")
    return INDEX[v]*len(AXES[len(axes)])+AXES[len(axes)].index(axes)


def decode(p, a):
    degree_guard(p)
    if type(a) is not int or not 0 <= a < COUNTS[p]:
        raise ValueError("literal attached cellular address")
    v, slot = divmod(a, len(AXES[p]))
    return VERTICES[v], AXES[p][slot]


@lru_cache(None)
def boundary_columns(p):
    """Reconstruct all original incidences, then compare both inherited producers."""
    degree_guard(p)
    columns = []
    for a in range(COUNTS[p]):
        v, axes = decode(p, a)
        col = {}
        for k, axis in enumerate(axes):
            face = axes[:k]+axes[k+1:]
            w = tuple((b+int(j == axis)) % 3 for j, b in enumerate(v))
            col[address(w, face)] = (-1)**k
            col[address(v, face)] = -(-1)**k
        if col != original.boundary(p, {a: 1}) or col != integral.boundary(p, {a: 1}):
            raise ArithmeticError("reconstructed incidence differs from original signed cells")
        columns.append(col)
    return tuple(columns)


def zeros(rows, cols):
    return tuple(tuple(ZERO for _ in range(cols)) for _ in range(rows))


def identity(n):
    return tuple(tuple(ONE if i == j else ZERO for j in range(n)) for i in range(n))


def madd(a, b):
    return tuple(tuple(x+y for x, y in zip(r, s)) for r, s in zip(a, b))


def mscale(c, a):
    return tuple(tuple(c*x for x in row) for row in a)


def adjoint(a):
    return tuple(tuple(a[j][i].conjugate() for j in range(len(a)))
                 for i in range(len(a[0])))


def multiply(a, b):
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))), ZERO)
                       for j in range(len(b[0]))) for i in range(len(a)))


def matvec(a, x):
    return tuple(sum((c*y for c, y in zip(row, x)), ZERO) for row in a)


def trace(a):
    return sum((a[i][i] for i in range(len(a))), ZERO)


@lru_cache(None)
def fourier_d(chi, p):
    """Coboundary on f(v,I)=zeta^(chi.v)e_I, from upper-minus-lower faces."""
    vertex_guard(chi)
    if type(p) is not int or not 0 <= p <= 2:
        raise ValueError("actual retained coboundary degree0..2")
    result = [[ZERO for _ in AXES[p]] for _ in AXES[p+1]]
    for j, axes in enumerate(AXES[p+1]):
        for k, axis in enumerate(axes):
            face = axes[:k]+axes[k+1:]
            result[j][AXES[p].index(face)] = (-1)**k*(ROOTS[chi[axis]]-ONE)
    return tuple(tuple(row) for row in result)


@lru_cache(None)
def fourier_block(chi, p):
    vertex_guard(chi); degree_guard(p)
    n, s = len(AXES[p]), weight(chi)
    lap = zeros(n, n)
    if p:
        lower = fourier_d(chi, p-1)
        lap = madd(lap, multiply(lower, adjoint(lower)))
    if p < 3:
        upper = fourier_d(chi, p)
        lap = madd(lap, multiply(adjoint(upper), upper))
    proj = mscale(F(1, 3*s), lap) if s else zeros(n, n)
    harmonic = madd(identity(n), mscale(-1, proj))
    k = mscale(F(1, 3*s), adjoint(fourier_d(chi, p-1))) if p and s else (
        zeros(len(AXES[p-1]), n) if p else ())
    return dict(character=chi, character_weight=s, degree=p,
        actual_Laplacian=lap, positive_projector=proj, harmonic_projector=harmonic,
        S_constant=harmonic, S_decay_coefficient=proj, decay_symbol="e"+str(s) if s else None,
        K_constant=k, K_decay_coefficient=mscale(-1, k) if k else (),
        positive_eigenvalue=3*s if s else None,
        positive_rank=trace(proj).a, harmonic_rank=trace(harmonic).a)


def fourier_vector(p, vector, chi):
    """Unitary up to scalar81 Fourier coefficients; actual addressed cochains."""
    degree_guard(p); vertex_guard(chi)
    out = [ZERO for _ in AXES[p]]
    for a, c in vector.items():
        v, axes = decode(p, a)
        out[AXES[p].index(axes)] += asq(c)*character(chi, v).conjugate()/81
    return tuple(out)


def inverse_fourier(p, blocks):
    degree_guard(p)
    return {a: value for a in range(COUNTS[p])
            if (value := sum((character(chi, decode(p, a)[0])*blocks[chi][a % len(AXES[p])]
                              for chi in VERTICES), ZERO))}


@lru_cache(None)
def complex_validation():
    """Full actual incidence intertwining; exact small blocks decide the clock."""
    incidence_checks = 0
    square_checks = 0
    for p in range(1, 4):
        for a, col in enumerate(boundary_columns(p)):
            if p > 1:
                second = {}
                for b, c in col.items():
                    for out, v in boundary_columns(p-1)[b].items():
                        second[out] = second.get(out, 0)+c*v
                if any(second.values()):
                    raise ArithmeticError("actual incidence squared")
                square_checks += 1
            origin, axes = decode(p, a)
            for chi in VERTICES:
                transformed = [ZERO for _ in AXES[p-1]]
                for b, c in col.items():
                    v, face = decode(p-1, b)
                    transformed[AXES[p-1].index(face)] += c*character(chi, v)
                row = fourier_d(chi, p-1)[AXES[p].index(axes)]
                if tuple(transformed) != tuple(character(chi, origin)*v for v in row):
                    raise ArithmeticError("actual signed incidence/Fourier intertwining")
                incidence_checks += 1
    betti = [F(0)]*4
    positive = [F(0)]*4
    block_checks = 0
    for chi in VERTICES:
        s = weight(chi)
        for p in range(4):
            b = fourier_block(chi, p)
            lap, proj, harm = b["actual_Laplacian"], b["positive_projector"], b["harmonic_projector"]
            if (adjoint(lap) != lap or multiply(proj, proj) != proj
                    or adjoint(proj) != proj or multiply(proj, harm) != zeros(len(AXES[p]), len(AXES[p]))):
                raise ArithmeticError("actual selfadjoint/projector identity")
            if p < 3 and lap != mscale(3*s, identity(len(AXES[p]))):
                raise ArithmeticError("actual lower Koszul Laplacian")
            if s and p == 3 and trace(proj) != Q3(3):
                raise ArithmeticError("retained top positive rank must be3, NOT4")
            lhs = zeros(len(AXES[p]), len(AXES[p]))
            if p:
                lhs = madd(lhs, multiply(fourier_d(chi, p-1), b["K_constant"]))
            if p < 3:
                lhs = madd(lhs, multiply(fourier_block(chi, p+1)["K_constant"], fourier_d(chi, p)))
            if lhs != proj:
                raise ArithmeticError("actual constant and decay homotopy coefficients")
            if p < 3:
                d = fourier_d(chi, p)
                if multiply(d, harm) != multiply(fourier_block(chi, p+1)["harmonic_projector"], d):
                    raise ArithmeticError("actual cochain clock commutation")
            betti[p] += trace(harm).a
            positive[p] += trace(proj).a
            block_checks += 1
    if betti != [1, 4, 6, 84] or positive != [80, 320, 480, 240]:
        raise ArithmeticError("actual retained rank reconstruction")
    # Actual integral basis makes preservation of every retained top period
    # concrete.  All 84 cycles are fixed by the selfadjoint S_u.
    top_checks = 0
    for label, cycle in integral.top_basis().items():
        for chi in VERTICES:
            f = fourier_vector(3, cycle, chi)
            if any(matvec(adjoint(fourier_d(chi, 2)), f)) or any(
                    matvec(fourier_block(chi, 3)["positive_projector"], f)):
                raise ArithmeticError("clock destroyed actual retained integral top period: "+str(label))
            top_checks += 1
    root_cycle = integral.boundary(4, {integral.DEFAULT_ROOT: 1}, integral.COMPLETED)
    for chi in VERTICES:
        if any(matvec(fourier_block(chi, 3)["positive_projector"], fourier_vector(3, root_cycle, chi))):
            raise ArithmeticError("clock destroyed redundant entered root period")
    return dict(actual_cell_counts=COUNTS, attached_C4=0,
        actual_signed_boundary_terms=sum(len(c) for p in range(1, 4) for c in boundary_columns(p)),
        actual_incidence_square_columns_checked=square_checks,
        actual_incidence_Fourier_rows_checked=incidence_checks,
        exact_Hermitian_projector_homotopy_blocks_checked=block_checks,
        actual_integral_top_basis_count=len(integral.top_basis()),
        actual_integral_top_cycle_Fourier_blocks_checked=top_checks,
        primitive_top_period_coordinates_preserved=84, entered_original_period_rows_preserved=85,
        entered_period_relation="sum_(v in G) B_v=0; all4 torus rows retained",
        entered_top_cycle_Fourier_blocks_checked=top_checks+81,
        Betti=betti, harmonic_total=sum(betti), positive_by_degree=positive,
        positive_total=sum(positive), formal_kernel_checked=False)


def krawtchouk(s, r):
    if type(s) is not int or type(r) is not int or not 0 <= s <= 4 or not 0 <= r <= 4:
        raise ValueError("literal Hamming spectral/radius0..4")
    return sum((-1)**j*2**(s-j)*comb(r, j)*comb(4-r, s-j)
               for j in range(max(0, s-(4-r)), min(s, r)+1))


def projector_kernel(s, v):
    vertex_guard(v)
    return F(krawtchouk(s, weight(v)), 81)


def convolution(a, b):
    return tuple(sum((a[INDEX[v]]*b[INDEX[tuple((x-y) % 3 for x, y in zip(w, v))]]
                      for v in VERTICES), F(0)) for w in VERTICES)


@lru_cache(None)
def vertex_validation():
    kernels = tuple(tuple(projector_kernel(s, v) for v in VERTICES) for s in range(5))
    for s in range(5):
        for v in VERTICES:
            charsum = sum((character(chi, v) for chi in VERTICES if weight(chi) == s), ZERO)/81
            if charsum != Q3(kernels[s][INDEX[v]]):
                raise ArithmeticError("actual Hamming character projector kernel")
        if sum(kernels[s], F(0)) != int(s == 0):
            raise ArithmeticError("actual projector mass")
        for t in range(5):
            expected = kernels[s] if s == t else (F(0),)*81
            if convolution(kernels[s], kernels[t]) != expected:
                raise ArithmeticError("actual convolution projector identity")
    if tuple(sum(k[INDEX[v]] for k in kernels) for v in VERTICES) != (F(1),)+(F(0),)*80:
        raise ArithmeticError("actual u0 identity law")
    return dict(actual_vertices=81, Hamming_character_counts=CHARACTER_COUNTS,
        character_projector_entries_checked=405, rational_convolution_projector_pairs_checked=25,
        mass_coefficient_vector=[F(1), F(0), F(0), F(0), F(0)],
        zero_time_law_coefficients=[F(1)]+[F(0)]*80,
        ordinary_heat_exit_rate=8, rate_integrability_upper_bound=F(6),
        scalar_diagonal_fixed_dimension=1, positive_gap="Psi(3)")


@lru_cache(None)
def radial_counts():
    """Every81 origin has exactly its shell's target/distance counts."""
    representatives = tuple((1,)*i+(0,)*(4-i) for i in range(5))
    counts = []
    for v in representatives:
        table = [[0]*5 for _ in range(5)]
        for w in VERTICES:
            h = weight(tuple((b-a) % 3 for a, b in zip(v, w)))
            table[weight(w)][h] += 1
        counts.append(tuple(tuple(row) for row in table))
    for v in VERTICES:
        table = [[0]*5 for _ in range(5)]
        for w in VERTICES:
            h = weight(tuple((b-a) % 3 for a, b in zip(v, w)))
            table[weight(w)][h] += 1
        if tuple(tuple(row) for row in table) != counts[weight(v)]:
            raise ArithmeticError("actual81vertex shell partition not strongly lumpable")
    return tuple(counts)


@lru_cache(None)
def radial_projector(s):
    return tuple(tuple(Q3(sum((radial_counts()[i][j][h]*F(krawtchouk(s, h), 81)
                                for h in range(5)), F(0))) for j in range(5)) for i in range(5))


@lru_cache(None)
def radial_validation():
    counts = radial_counts()
    pi = tuple(F(n, 81) for n in CHARACTER_COUNTS)
    lap = tuple(tuple(Q3(8-i if i == j else -2*(4-i) if j == i+1
                         else -i if j == i-1 else 0) for j in range(5)) for i in range(5))
    # Reconstruct Delta0 from the actual edge incidence, then test J Lbar=L J.
    native_lap = [[0]*81 for _ in range(81)]
    for col in boundary_columns(1):
        for i, a in col.items():
            for j, b in col.items():
                native_lap[i][j] += a*b
    for i, v in enumerate(VERTICES):
        for r in range(5):
            native = sum(native_lap[i][j] for j, w in enumerate(VERTICES) if weight(w) == r)
            if Q3(native) != lap[weight(v)][r]:
                raise ArithmeticError("actual unit-incidence radial intertwiner")
    reconstructed = zeros(5, 5)
    for s in range(5):
        e = radial_projector(s)
        if trace(e) != ONE:
            raise ArithmeticError("radial projector rank1")
        if tuple(sum(row, ZERO) for row in e) != (ONE if s == 0 else ZERO,)*5:
            raise ArithmeticError("radial semigroup mass")
        for t in range(5):
            if multiply(e, radial_projector(t)) != (e if s == t else zeros(5, 5)):
                raise ArithmeticError("radial exact projector algebra")
        for i in range(5):
            for j in range(5):
                if pi[i]*e[i][j] != pi[j]*e[j][i]:
                    raise ArithmeticError("radial stationary weights/detailed balance")
        reconstructed = madd(reconstructed, mscale(3*s, e))
    if reconstructed != lap:
        raise ArithmeticError("actual radial spectral reconstruction")
    if radial_projector(0) != tuple(tuple(Q3(p) for p in pi) for _ in range(5)):
        raise ArithmeticError("actual radial equilibrium not shell mass")
    return dict(actual_shell_sizes=CHARACTER_COUNTS, actual_stationary_weights=pi,
        actual_Laplacian=lap, actual_intertwiner_shell_by_vertex=[weight(v) for v in VERTICES],
        actual_target_distance_counts=counts, actual_quotient_projectors=[radial_projector(s) for s in range(5)],
        all_origin_target_counting_pairs_checked=6561, actual_incidence_intertwiner_entries_checked=405,
        exact_weighted_projector_pairs_checked=25, weighted_selfadjoint=True,
        uniformly_weighted_selfadjoint=False, isotropic_axis_rates_required=True,
        normalized_trace="sum_r N_r*f(r)/81", native_five_state_quotient=True)


def radial_construction(u):
    validation = radial_validation()
    return dict(validation=validation,
        actual_shell_embedding="Jf(v)=f(weight(v)); J is isometric ell2(pi)->ell2(G,uniform)",
        actual_radial_clock_coefficients=[radial_projector(s) for s in range(5)],
        clock="Pbar_u=sum_(s=0..4)e_s*Ebar_s; P_u J=J Pbar_u, e_0=1",
        actual_rate_Psi_coefficients=[mscale(-1, radial_projector(s)) for s in range(1, 5)],
        off_diagonal_rates="qbar(i,j)=sum_(h=1..4)B(i,j,h)q_h>0 for i!=j",
        diagonal_rate="qbar(i,i)=-sum_(j!=i)qbar(i,j)",
        ordinary_radial_Laplacian="diag(8-r), upper=-2*(4-r), lower=-r",
        positive=True, mass_preserving=True, detailed_balance=True,
        stationary_weights=validation["actual_stationary_weights"],
        stationary_fixed_dimension=1, u_zero_is_identity=u == 0,
        functional_calculus_intertwining=True,
        changed_uniform_five_state_trace_allowed=False, anisotropic_cast_allowed=False)


def sparse_matrix_guard(x):
    if type(x) is not dict:
        raise ValueError("literal exact sparse81matrix")
    for ij, c in x.items():
        if (type(ij) is not tuple or len(ij) != 2 or
                any(type(i) is not int or not 0 <= i < 81 for i in ij) or
                type(c) not in (int, F, Q3) or not c):
            raise ValueError("nonzero exact Q(zeta3) sparse81matrix entries; no bool/float")
    return x


@lru_cache(None)
def permutation(v):
    """Actual U_v e_x=e_(x+v); column -> sole nonzero row, coefficient1."""
    vertex_guard(v)
    return tuple(INDEX[shift(x, v)] for x in VERTICES)


def conjugate(v, x):
    sparse_matrix_guard(x)
    perm = permutation(v)
    return {(perm[i], perm[j]): asq(c) for (i, j), c in x.items()}


def xadd(a, b, scale=ONE):
    result = {ij: asq(c) for ij, c in a.items()}
    for ij, c in b.items():
        result[ij] = result.get(ij, ZERO)+scale*asq(c)
    return {ij: c for ij, c in result.items() if c}


def xscale(c, a):
    return {ij: asq(c)*asq(v) for ij, v in a.items() if asq(c)*asq(v)}


def quantum_projector(s, x):
    sparse_matrix_guard(x)
    result = {}
    for v in VERTICES:
        result = xadd(result, conjugate(v, x), Q3(projector_kernel(s, v)))
    return result


def hs_inner(a, b):
    sparse_matrix_guard(a); sparse_matrix_guard(b)
    return sum((asq(c).conjugate()*asq(b.get(ij, ZERO)) for ij, c in a.items()), ZERO)/81


def normalized_trace(x):
    sparse_matrix_guard(x)
    return sum((asq(x.get((i, i), ZERO)) for i in range(81)), ZERO)/81


@lru_cache(None)
def quantum_validation():
    # Every product, unitarity and trace statement uses actual permutations.
    checks = 0
    for v in VERTICES:
        pv = permutation(v)
        if sorted(pv) != list(range(81)):
            raise ArithmeticError("actual translation permutation not unitary")
        for w in VERTICES:
            if tuple(pv[permutation(w)[i]] for i in range(81)) != permutation(shift(v, w)):
                raise ArithmeticError("actual Uv Uw group law")
            checks += 1
    # One genuinely noncommutative sparse witness and exact all-parameter
    # coefficientwise Dirichlet identity; never materialize a6561square array.
    witness = {(0, 0): Q3(2), (0, 1): ZETA, (1, 0): ZETA.conjugate(), (3, 8): Q3(F(1, 2))}
    projectors = [quantum_projector(s, witness) for s in range(5)]
    if xadd({}, quantum_projector(0, projectors[0])) != projectors[0]:
        raise ArithmeticError("actual fixed algebra conditional expectation")
    decomposition = {}
    for part in projectors:
        decomposition = xadd(decomposition, part)
    if decomposition != witness:
        raise ArithmeticError("actual quantum spectral decomposition")
    dirichlet = []
    for s in range(1, 5):
        spectral = hs_inner(witness, projectors[s])
        quadratic = ZERO
        for v in VERTICES[1:]:
            diff = xadd(conjugate(v, witness), witness, -ONE)
            quadratic += -projector_kernel(s, v)*hs_inner(diff, diff)/2
        if spectral != quadratic or spectral.b or spectral.a < 0:
            raise ArithmeticError("actual quadratic quantum Dirichlet coefficient")
        dirichlet.append(spectral.a)
    for v in VERTICES:
        if normalized_trace(conjugate(v, witness)) != normalized_trace(witness):
            raise ArithmeticError("actual normalized quantum trace")
    # U_w are81 independent sparse fixed basis matrices: each displacement
    # occupies a different simultaneous-translation orbit.
    fixed_basis = [{(permutation(w)[i], i): ONE for i in range(81)} for w in VERTICES]
    supports = [set(b) for b in fixed_basis]
    if sum(len(b) for b in supports) != 6561 or len(set.union(*supports)) != 6561:
        raise ArithmeticError("actual translation commutant basis")
    return dict(actual_M="M81(C)", normalized_trace="Tr81/81", representation="ell2(C3^4)",
        actual_permutation_group_products_checked=checks, actual_permutation_count=81,
        whole_fixed_algebra="span_C{U_v:v in C3^4}=translation commutant",
        whole_fixed_dimension=81, scalar_diagonal_fixed_dimension=1,
        single_channel_u_zero_fixed_dimension=6561,
        semigroup_fixed_dimension_including_u_zero=81,
        positive_time_fixed_dimension=81, orthogonal_complement_dimension=6480,
        spectral_multiplicities=[81*n for n in CHARACTER_COUNTS],
        noncommutative_witness=[[i, j, c] for (i, j), c in sorted(witness.items())],
        actual_quadratic_Dirichlet_Psi_coefficients=dirichlet,
        tau_witness=normalized_trace(witness),
        positive_gap="Psi(3)", exact_HS_dissipation=True,
        normalized_diffuse_RDIC_entropy_closure=False)


def psi_expression(a):
    if type(a) is not int or a <= 0:
        raise ValueError("positive literal spectral integer")
    c = "sqrt("+str(F(3*a, 4))+")"
    return "log("+c+")+EulerGamma+Re(exp(i*("+c+"))*Gamma(0,i*("+c+")))"


def functions(u):
    if type(u) is not F or u < 0:
        raise ValueError("nonnegative exact Fraction u")
    return dict(Psi0="0", Psi={"Psi"+str(3*s): psi_expression(3*s) for s in range(1, 5)},
        decay_symbols={"e"+str(s): "1" if u == 0 else "exp(-("+str(u)+")*("+psi_expression(3*s)+"))"
                       for s in range(1, 5)},
        positive_density="sqrt(3)/(8*t^(3/2))*exp(3/(16*t))*Gamma(1/2,3/(16*t))",
        normalization="Psi(a)=F_actual353(a)-F_actual353(0), not F_actual353(a)",
        actual_mu="Theory353 positive independent-jump-annuli law; Laplace exp(-u*Psi(a))",
        matched_branch="principal Log and upper Gamma paired at +/-i*sqrt(3*a/4)")


def law_records(u):
    return [dict(vertex=v, address=INDEX[v], Hamming_distance=weight(v),
                 p_decay_coefficients=[projector_kernel(s, v) for s in range(5)],
                 supplied_p="delta0" if u == 0 else "sum_s E_s(0,v)*e_s, e_0=1",
                 jump_rate_Psi_coefficients=[-projector_kernel(s, v) for s in range(1, 5)] if v != VERTICES[0] else None)
            for v in VERTICES]


def cochain_construction(u):
    return dict(validation=complex_validation(),
        actual_boundary_columns={str(p): [[[a, c] for a, c in sorted(col.items())]
                                         for col in boundary_columns(p)] for p in range(1, 4)},
        Fourier_transform="fhat(chi,I)=(1/81)*sum_v zeta^(-chi.v)f(v,I); inverse=sum_chi zeta^(chi.v)fhat",
        Fourier_unitary_normalization="1/9 for forward and inverse; stored1/81 forward is equivalent",
        Qzeta_coefficient_encoding="[a,b] means a+b*zeta3; zeta3^2+zeta3+1=0",
        actual_Fourier_coboundaries=[dict(character=chi, d=[fourier_d(chi, p) for p in range(3)]) for chi in VERTICES],
        actual_clock_and_homotopy_blocks=[fourier_block(chi, p) for chi in VERTICES for p in range(4)],
        reconstruction="S_u: S_constant+e_s*S_decay_coefficient; K_u: K_constant+e_s*K_decay_coefficient",
        complex_homotopy="d K_u+K_u d=I-S_u; g_u(0)=0, g_u(lambda)=(1-exp(-u*Psi(lambda)))/lambda",
        primitive_top_period_coordinates_preserved=84, entered_original_period_rows_preserved=85,
        all_original_integral_differentials_preserved=True,
        original_integral_period_quotient_preserved=True, unit_cell_metrics_preserved=True,
        g_at_zero="finite-spectrum value0; not a continuous extension from lambda>0",
        g_continuous_at_zero_for_positive_u=False,
        integral_cell_map_claimed=False, original_inf_norm_improvement_claimed=False,
        heat_graded_trace=dict(q_coefficients=[8, 24, 32, 16],
            degree_constant=[1, 4, 6, 84], degree_q_coefficient=[1, 4, 6, 3],
            expression="(1+q,4+4q,6+6q,84+3q), q=sum_(s=1..4)N_s*e_s"),
        u_zero_is_identity=u == 0)


def vertex_construction(u):
    return dict(validation=vertex_validation(), actual_vertex_law=law_records(u),
        projector_generating_polynomial="sum_s K_s(r)z^s=(1+2z)^(4-r)*(1-z)^r",
        heat_at_vertex="h_t(v)=((1+2*exp(-3*t))/3)^(4-r)*((1-exp(-3*t))/3)^r",
        positive_law="p_u(v)=integral h_t(v) mu_u(dt)",
        u_zero_law="delta_0", positive_time_all_vertices_strictly_positive=True,
        mass="sum_v p_u(v)=1", convolution="p_u*p_w=p_(u+w)",
        off_identity_rates="q(v)=integral_0^infinity h_t(v)k(t)dt=-sum_(s=1..4)Psi(3s)E_s(0,v)>0",
        identity_generator_coefficient="-sum_(v!=0)q(v)",
        total_exit_rate_expression="sum_(s=1..4)N_s*Psi(3s)/81",
        total_exit_rate_positive_and_finite=True, identity_rate_is_not_positive_jump=True,
        strict_positive_time_guard="u>0; at u=0 p is supported at identity",
        numerical_evaluation=False, sampler_supplied=False)


def quantum_construction(u):
    return dict(validation=quantum_validation(), actual_vertex_law=law_records(u),
        actual_sparse_permutation_matrices=[dict(vertex=v, column_to_row=permutation(v), sole_nonzero_coefficient=1)
                                             for v in VERTICES],
        actual_channel="T_u(X)=sum_v p_u(v) U_v X U_v* on M81(C)",
        Kraus="sqrt(p_u(v))*U_v", completely_positive=True, unital=True, trace_preserving=True,
        quantum_projection="Phi_s(X)=sum_v E_s(0,v)U_v X U_v*; T_u=sum_s e_s Phi_s",
        generator="L(X)=sum_(v!=0)q(v)(X-U_v X U_v*)=sum_(s=1..4)Psi(3s)Phi_s(X)",
        actual_Dirichlet="tau(X^* L(X))=(1/2)*sum_(v!=0)q(v)*tau(D_v(X)^* D_v(X))",
        exact_Dirichlet_formula="(1/2)*sum_(v!=0)q(v)*tau(D_v(X)^* D_v(X)), D_v(X)=U_v X U_v*-X",
        HS_dissipation="d/du ||T_u(X)-Phi0(X)||_(2,tau)^2=-2*tau(T_u(X)^* L(T_u(X)))",
        gap_estimate="||T_u(X)-Phi0(X)||_(2,tau)<=exp(-u*Psi(3))*||X-Phi0(X)||_(2,tau)",
        fixed_at_supplied_u=6561 if u == 0 else 81,
        diagonal_restriction_is_vertex_Markov_clock=True,
        normalized_diffuse_RDIC_entropy_closure=False)


def completion_hostile():
    witness = integral.boundary(4, {0: 1}, integral.COMPLETED)
    if not witness or integral.boundary(3, witness):
        raise ArithmeticError("hostile ambient4boundary must be nonzero retained cycle")
    coefficients = integral.top_coordinates(witness)
    if coefficients != {("boundary", 0): 1}:
        raise ArithmeticError("hostile witness lost actual primitive retained class")
    for chi in VERTICES:
        f = fourier_vector(3, witness, chi)
        b = fourier_block(chi, 3)
        if any(matvec(b["positive_projector"], f)):
            raise ArithmeticError("retained hostile top cycle moved")
        # Full4torus adds d3; on every nonconstant character it fills the
        # missing line, so the SAME cycle has positive eigenvalue3s there.
        if weight(chi):
            full = mscale(3*weight(chi), identity(4))
            missing = madd(full, mscale(-1, b["actual_Laplacian"]))
            if matvec(missing, f) != tuple(3*weight(chi)*x for x in f):
                raise ArithmeticError("completed observer comparison failed")
    return dict(actual_nonzero_retained_top_cycle=[[a, c] for a, c in sorted(witness.items())],
        actual_retained_top_coordinate=["boundary", 0, 1],
        retained_boundary_zero=True, retained_source_C4=0,
        ambient_filler_comparison_only=[[0, 1]], ambient_filler_adjoined_to_source=False,
        retained_Su_fixes_witness=True,
        completed_Su_damps_witness_for_positive_u=True,
        retained_Betti=[1, 4, 6, 84], completed_Betti=[1, 4, 6, 4, 1],
        original_H3_classes_lost_by_completion=80,
        completed_degree3_harmonic_space_is_not_retained_degree3=True,
        observer_before_vs_after_completion_do_not_agree=True)


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal Gamma clock finite-carrier mode")
    return dict(schema=SCHEMA, input_sort=INPUT_SORT, mode=mode, baseline=BASELINE,
        carrier="original-periodic-cubical-3-skeleton-C4=0;81-vertex-C3^4;M81(C)",
        realization="actual-signed-incidences;Qzeta3-Fourier;all81-translation-permutations",
        coefficient="complex-Hilbert-observer;original-integral-d-unchanged",
        metric="ordinary-unit-cell-metrics-degree0..3", orientation="increasing-axis-wedge-upper-minus-lower",
        grading="cochain0..3;vertex0;quantum-HS", domain="finite-dimensional-all-vectors-and-matrices",
        trace="Tr81/81", branch="matched-principal-upper-Gamma-and-Log;positive-real-Gamma-half",
        clock="actual353-normalized-determinant-increment-Psi0=0", sign="negative-Laplace",
        subordinator="actual353-positive-independent-jump-annuli-mass1-drift0-killing0",
        radial_lumping="actual-Hamming-shells-strong-lumpability-isotropic-unit-axis-rates",
        radial_weights="(1,8,24,32,16)/81;not-uniform-five-state-trace",
        authority="receiver-local-written-proof-and-exact-native-maps;root-alone-adjudicates",
        u="1", automatic_promotions=0)


def checked(packet):
    if type(packet) is not dict:
        raise ValueError("literal finite Gamma clock packet")
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected):
        raise ValueError("exact Gamma clock packet fields")
    for key in set(expected)-{"u"}:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError("changed actual carrier/coefficient/metric/trace/domain/branch/sign/authority: "+key)
    return rational(packet["u"])


def receive_packet(packet):
    u = checked(packet)
    verify_dependencies()
    builders = {"cochain-clock": cochain_construction, "vertex-law": vertex_construction,
                "quantum-channel": quantum_construction, "radial-quotient": radial_construction}
    construction = completion_hostile() if packet["mode"] == "completion-hostile" else builders[packet["mode"]](u)
    result = dict(output_sort=OUTPUT_SORT, mode=packet["mode"], actual_time=u,
        clock_functions=functions(u), construction=construction,
        ingress_budget=deepcopy(INGRESS), proof_dependencies=deepcopy(DEPENDENCIES),
        written_proof="theory354-clock.md", authority="advisory receiver-local written proof plus exact native construction",
        companion_family_count=1, numerical_Gamma_evaluation=False, sampler_supplied=False,
        normalized_diffuse_RDIC_entropy_closure=False, formal_verification=False,
        standing_hard_gate_discharged=False, automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=encode(result)), automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    verify_dependencies()
    endpoints = []
    for u in ("0", "1/1000000", "2/3", "64"):
        packet = fixture("quantum-channel"); packet["u"] = u
        received = receive_packet(packet)
        endpoints.append(dict(u=u, fixed_at_u=received["analysis"]["result"]["construction"]["fixed_at_supplied_u"],
                              decay_symbols=received["analysis"]["result"]["clock_functions"]["decay_symbols"]))
    return dict(schema="Theory354GammaClockNativeEvidence-v1", baseline=BASELINE,
        blind_halo=dict(path="theory354-blind-halo.json", sha256=DEPENDENCIES.get("theory354-blind-halo.json")),
        proof_dependencies=deepcopy(DEPENDENCIES), code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        tests_sha256=sha256((ROOT/"tests/test_theory354_clock.py").read_bytes()).hexdigest(),
        modes={mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},
        endpoint_examples=endpoints, continuum_scope="all finite real u>=0 on these fixed finite carriers",
        exact_test_command="PYTHONPATH=apoly:tests python -m unittest test_theory354_clock -v",
        companion_family_count=1, independent_reconstruction="root skeptical review required; advisory packet",
        new_discoveries=["actual retained cochain Gamma-clock and explicit complex chain homotopy",
            "all84 original top periods retained", "positive81vertex subordinated law and finite jump rates",
            "actualM81 CP semigroup; fixed algebra81 and exact quadratic HS dissipation",
            "actual strongly-lumpable five-state Hamming quotient with shell-weighted trace"],
        obstructions=["completion before the clock destroys80 original top classes",
            "unit complex observer does not provide integral cell map or original infinity-norm bound",
            "quantum fixed algebra81 differs from scalar diagonal fixed space1",
            "singleu0channel fixes6561 dimensions while semigroup fixes81"],
        residuals=["certified Gamma evaluation and sampling", "normalized diffuse RDIC entropy closure",
            "unbounded diffuse Psi(A) domain", "native nonabelian or infinite carrier",
            "metric or period-radius improvement for original norm", "all standing hard benchmark gates"],
        automatic_promotions=0)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--mode", choices=MODES)
    parser.add_argument("--certificate", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()
    result = certificate() if args.certificate else receive_packet(fixture(args.mode or MODES[0]))
    serialized = json.dumps(encode(result), indent=2, sort_keys=True)+"\n"
    if args.output:
        target = Path(args.output)
        if target.exists():
            raise SystemExit("refuse to overwrite frozen clock evidence")
        target.write_text(serialized)
    else:
        print(serialized)
