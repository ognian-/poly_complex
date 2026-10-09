"""Literal degree-two maps and a native non-Tate isogeny-locus companion.

The polynomial identities certify the supplied maps, not their geometry by
themselves.  Extension, degree, channel trace and native transport are proved
in theory314-hodge.md.  The tensor model is not an integral period marking.
"""

from hashlib import sha256
from itertools import product
from pathlib import Path
import json

import sympy as sp

from theory313_hodge import SURFACE_ORBIT, strict_character


BASELINE = "1e1f4b9be4e50ef5af3a9d0f988155d41af599a4"
RECEIVER = "native-varying-varying-nonTate-N2222-degree2-locus"
MAP_KIND = "literal-nonzero-two-torsion-quotient-to-Ei"
PIN_PATHS = (
    "AGENTS.md", "theory314-plan.md", "theory314-blind-halo.json",
    "theory313-hodge.md", "apoly/theory313_hodge.py",
    "theory313-review-hodge-metric.md", "theory312-graph-arithmetic.md",
    "theory311-hodge.md", "theory297-geometry.md", "theory298-geometry.md",
    "atlas-deltas/theory313/atlas/manifest.json",
    "atlas-deltas/theory313/grammar-manifest.json",
)
SOURCE = "../poly-assist/sources/arxiv/2609.23124/source/SurfaceNew.tex"


def strict_branch(value):
    if type(value) is not int or value not in (-1, 1):
        raise ValueError("an exact labelled quadratic branch +1 or -1 is required")
    return value


def branch_data(branch=1):
    """Exact elements of Q(sqrt(2)); branch labels do not validate complex input."""
    branch = strict_branch(branch)
    r = sp.sqrt(2)
    e = (-40+32*branch*r)/21
    u = (-57-352*branch*r)/441
    s_square = (-71476+50787*branch*r)/32
    A = 3*e+8
    B = 2*e*(e+4)
    k = 2*A/3
    return {"branch": branch, "e": sp.expand(e), "u": sp.expand(u),
            "parameter_square": sp.expand(s_square), "A": sp.expand(A),
            "B": sp.expand(B), "k": sp.expand(k)}


def quadratic_coordinates(value):
    """Serialize exact a+b*sqrt(2) as rational strings, never float labels."""
    r = sp.sqrt(2)
    value = sp.expand(sp.radsimp(value))
    b = sp.expand(value).coeff(r)
    a = sp.simplify(value-b*r)
    if not (a.is_Rational and b.is_Rational):
        raise ValueError("an exact element of the declared quadratic field is required")
    return {"rational": str(a), "sqrt2_coefficient": str(b), "root_equation": "r^2=2"}


def universal_map_audit():
    """Small exact rational-function certificates, independently of j values."""
    X, y, A, B = sp.symbols("X y A B")
    curve = y*y-X*(X*X+A*X+B)
    z = X+A+B/X
    Y = y*(1-B/X**2)
    target = Y*Y-z*(z*z-2*A*z+A*A-4*B)
    assert sp.factor(target-(1-B/X**2)**2*curve) == 0
    # The nontrivial kernel translation fixes both output functions.
    involution = {X: B/X, y: -B*y/X**2}
    assert sp.cancel(z.subs(involution, simultaneous=True)-z) == 0
    assert sp.cancel(Y.subs(involution, simultaneous=True)-Y) == 0
    assert sp.cancel(sp.diff(z, X)/(1-B/X**2)) == 1
    # After 8 A^2 = 9(A^2-4B), k=2A/3 is the correct cubic scale.
    x0, k = sp.symbols("x0 k", nonzero=True)
    codomain = (k*(x0+1))**3-2*A*(k*(x0+1))**2+sp.Rational(8, 9)*A*A*k*(x0+1)
    assert sp.factor(codomain.subs(k, 2*A/3)/(2*A/3)**3-(x0**3-x0)) == 0
    # The quartic adapter is checked without assuming equality of j invariants.
    y0 = sp.symbols("y0")
    q = y0/(sp.sqrt(2)*x0)
    R = x0-q*q
    numerator = sp.fraction(sp.cancel(R*R-1-q**4))[0]
    assert sp.rem(numerator, y0*y0-x0**3+x0, y0) == 0
    dy0_dx0 = (3*x0*x0-1)/(2*y0)
    dq_dx0 = (dy0_dx0/x0-y0/x0**2)/sp.sqrt(2)
    differential_residual = sp.fraction(sp.cancel(dq_dx0/R-1/(sp.sqrt(2)*y0)))[0]
    assert sp.rem(differential_residual, y0*y0-x0**3+x0, y0) == 0
    return {
        "source_equation": "y^2=X(X^2+A X+B)",
        "map": {"z": "X+A+B/X", "Y": "y(1-B/X^2)"},
        "target_equation": "Y^2=z(z^2-2A z+A^2-4B)",
        "identity": "target_residual=(1-B/X^2)^2*source_residual",
        "kernel_translation": "(X,y)->(B/X,-B*y/X^2)",
        "differential": "dz/Y=dX/y",
        "target_normalization": "k=2A/3; x0=z/k-1; y0=Y/(k*sqrt(k))",
        "quartic_adapter": "q=y0/(sqrt(2)*x0); R=x0-q^2; R^2=1+q^4",
        "all_exact_residuals_zero": True, "modular_arithmetic_used": False,
    }


def branch_audit(branch=1):
    b = branch_data(branch)
    e, u, s2, A, B, k = (b[key] for key in ("e", "u", "parameter_square", "A", "B", "k"))
    x, X = sp.symbols("x X")
    assert sp.simplify(e*e+8*e+8*(1+u)) == 0
    source = x**3+8*x*x+8*(1+u)*x
    assert sp.simplify(sp.expand(source.subs(x, X+e)-X*(X*X+A*X+B))) == 0
    assert sp.simplify(A*A-4*B-(e+8)**2) == 0
    assert sp.simplify(8*A*A-9*(e+8)**2) == 0
    assert sp.simplify(4*u*u-s2*(u*u-1)) == 0
    assert sp.simplify(512*s2*s2+2287232*s2-24910081) == 0
    for nonzero in (u, u-1, u+1, e, B, A, k, e+8, s2, s2-4, s2+sp.Rational(49, 8)):
        assert sp.simplify(nonzero) != 0
    j = sp.cancel(64*(5-3*u)**3/((1-u)*(1+u)**2))
    assert sp.simplify(j-287496) == 0
    return {
        "branch": branch, "field": "Q(r), r^2=2, labelled embedding",
        "values": {key: quadratic_coordinates(value) for key, value in b.items() if key != "branch"},
        "root_relations": ["c^2=s/u", "c^4=s^2-4", "r_c^2=c", "l^2=k", "h^2=2"],
        "smooth_and_nondegenerate": True, "new_parameter_square_not_minus49over8": True,
        "source_j": 287496, "target_j": 1728,
        "map_degree": 2, "map_ramification_degree": 0,
        "composite_curve_degree": 32, "composite_curve_ramification_degree": 40,
        "authority_note": "geometry proves degrees; exact identities independently certify formulas",
    }


def degree_two_locus_audit():
    """Complete degree-two isogeny locus, not all degrees or all Hodge loci."""
    e, u = sp.symbols("e u")
    root_equation = e*e+8*e+8*(1+u)
    target_c6_factor = (3*e+8)*(63*e*e+240*e-64)
    result = sp.factor(sp.resultant(root_equation, target_c6_factor, e))
    expected = 512*(9*u-7)*(3969*u*u+1026*u-4991)
    assert sp.expand(result-expected) == 0
    assert sp.expand(64*(5-3*u)**3-287496*(1-u)*(1+u)**2
                     -8*(9*u+7)*(3969*u*u+1026*u-4991)) == 0
    assert root_equation.subs({e: -sp.Rational(8, 3), u: sp.Rational(7, 9)}) == 0
    full_locus = (9*u-7)*(9*u+7)*(3969*u*u+1026*u-4991)
    assert sp.gcd(full_locus, u*u-1) == 1
    assert sp.gcd(full_locus, sp.diff(full_locus, u)) == 1
    return {
        "scope": "smooth normalized complex J_u and degree-two isogenies to E_i only",
        "zero_kernel_root_branch": "u=-7/9; s^2=-49/8 (old base locus, new labelled adapter)",
        "nonzero_kernel_resultant": str(result),
        "self_isogeny_branch": "u=7/9; s^2=-49/8 (old literal isomorphism locus)",
        "new_u_polynomial": "3969*u^2+1026*u-4991",
        "new_parameter_square_polynomial": "512*v^2+2287232*v-24910081",
        "all_degree_two_u_polynomial": "(9*u-7)*(9*u+7)*(3969*u^2+1026*u-4991)",
        "all_four_u_branches_smooth": True,
        "unimplemented_old_locus_degree_two_adapters": ["u=7/9", "u=-7/9"],
        "not_a_classification_of_all_isogenies_or_rational_Hodge_loci": True,
    }


def cup_and_deck_audit():
    """New trace32 channel metrics, with a freshly built full K projector."""
    J = sp.Matrix([[0, 1], [-1, 0]])
    I2, I4 = sp.eye(2), sp.eye(4)
    W = sp.Matrix([[1, 0], [0, 1], [0, 1], [-1, 0]])
    L = 32*W
    assert L.T*(-sp.kronecker_product(J, J))*L == 2048*I2
    curve_metric = 32*sp.kronecker_product(J, I2)
    total = -sp.kronecker_product(curve_metric, curve_metric, I2)
    D = sp.kronecker_product(I2, J)
    Ks = sp.kronecker_product(D, I4, J)
    Kt = sp.kronecker_product(I4, D, J)
    Ps = sum((Ks**i for i in range(4)), sp.zeros(32))/4
    Pt = sum((Kt**i for i in range(4)), sp.zeros(32))/4
    P = Ps*Pt
    assert Ks*Kt == Kt*Ks and P*P == P and P.rank() == 8
    assert P.T*total == total*P
    g = sp.kronecker_product(I4, I4, J)
    vectors = {}
    for left, right in product(range(2), repeat=2):
        seed = sp.zeros(32, 1)
        for a, b, n in product(range(2), repeat=3):
            seed[((2*a+left)*4+(2*b+right))*2+n] = L[2*a+b, n]
        vectors[left, right] = P*seed
    Z = vectors[0, 0]
    basis = sp.Matrix.hstack(Z, g*Z)
    gram = basis.T*total*basis
    assert gram == 1048576*I2
    assert vectors[1, 0] == g*Z and vectors[0, 1] == g*Z
    assert vectors[1, 1] == -Z
    columns = sp.Matrix.hstack(*(v for p in vectors.values() for v in (p, g*p)))
    assert columns.rank() == 2
    assert gram/64 == 16384*I2
    return {
        "channel_trace_matrix": [[32, 0], [0, 32]],
        "curve_deck_multiplicity_matrix": J.tolist(),
        "K_projector_rank": 8, "K_idempotent_self_adjoint": True,
        "surface_adjoint_square": 2048, "Theta_square": 4096,
        "each_selected_channel_pairing": 16,
        "source_cycle_gram": gram.tolist(), "native_cycle_gram": (gram/64).tolist(),
        "native_degree": 64, "native_cup_dual_multiplier": "1/16384",
        "orthonormal_rational_scaling": "C/128,g*C/128",
        "channel_relations": ["Z_-+=g*Z_++", "Z_+-=g*Z_++", "Z_--=-Z_++"],
        "eight_channel_translates_rank": columns.rank(),
        "not_an_integral_or_absolute_period_marking": True,
    }


def native_recipe(beta=(2, 2, 2, 2), *, left_branch=1, right_branch=1,
                  left_channel="plus", right_channel="plus", coefficient="Q",
                  receiver=RECEIVER, map_kind=MAP_KIND, isogeny_degree=2, native_degree=64):
    beta = strict_character(beta)
    if beta not in SURFACE_ORBIT:
        raise ValueError("the actual surface correspondence is only supplied on N2222")
    strict_branch(left_branch)
    strict_branch(right_branch)
    if left_channel not in ("plus", "minus") or right_channel not in ("plus", "minus"):
        raise ValueError("actual varying curve channels are required")
    if coefficient != "Q" or receiver != RECEIVER or map_kind != MAP_KIND:
        raise ValueError("the literal rational degree-two nonTate receiver is required")
    if type(isogeny_degree) is not int or isogeny_degree != 2:
        raise ValueError("the supplied quotient has degree two")
    if type(native_degree) is not int or native_degree != 64:
        raise ValueError("resolved native transport has degree64, not curve degree32")
    labels = [branch_data(left_branch), branch_data(right_branch)]
    return {
        "output_kind": "NativeDegreeTwoIsogenyNonTateCycleRecipe",
        "receiver": receiver, "coefficient": coefficient, "surface_orbit": SURFACE_ORBIT,
        "map_kind": map_kind, "isogeny_degree": 2, "native_degree": 64,
        "branches": [left_branch, right_branch], "channels": [left_channel, right_channel],
        "labelled_parameters": [{key: quadratic_coordinates(b[key]) for key in
                                 ("e", "u", "parameter_square", "A", "B", "k")} for b in labels],
        "root_choices": "r^2=2; c_s^2=s/u_s,c_t^2=t/u_t; sqrt(c_s),sqrt(c_t),sqrt(k_s),sqrt(k_t),sqrt(2),a^8=4",
        "curve_map": "X=x-e; z=X+A+B/X; Y=y(1-B/X^2); x0=z/k-1; y0=Y/(k*sqrt(k)); q=y0/(sqrt(2)*x0); R=x0-q^2",
        "cycle": "C=(1/64)Gamma_Psi,* K_average(e_s x e_t x id_T)^*Theta_N",
        "curve_composite_degrees": [32, 32], "native_cycle_gram": [[16384, 0], [0, 16384]],
        "curve_deck_exponents": [(-beta[0]) % 8, (-beta[1]) % 8],
        "receiver_rank": 8, "hodge_numbers_h40_through_h04": [1, 2, 2, 2, 1],
        "actual_special_cycle_rank": 2, "special_rational_Hodge_rank": 2,
        "new_uniform_rank": 0, "unchanged_uniform_algebraicity_rank": 10635,
        "unchanged_uniform_complement_rank": 4072,
        "status": "literal symbolic family recipe on a labelled algebraic root cover",
        "supplied_complex_parameter_validation": False,
        "guards": ["Q signed cycles over C", "both varying channels retained",
                   "actual degree-two maps, not equal j", "inherited resolved correspondences",
                   "no integral saturation or individual generator descent",
                   "no absolute native period calibration", "special loci, not uniform coverage"],
        "automatic_promotions": 0,
    }


def receive_packet(packet):
    fields = {"coefficient", "receiver", "beta", "left_branch", "right_branch",
              "left_channel", "right_channel", "map_kind", "isogeny_degree", "native_degree"}
    if type(packet) is not dict or set(packet) != fields:
        raise ValueError("exact literal degree-two packet fields are required")
    return native_recipe(**packet)


def evidence(root=None):
    root = Path(root) if root is not None else Path(__file__).resolve().parents[1]
    pins = [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()} for p in PIN_PATHS]
    source = root/SOURCE
    artifacts = ("theory314-hodge.md", "apoly/theory314_hodge.py", "tests/test_theory314_hodge.py")
    return {
        "schema": "Theory314NonTateDegreeTwo-v1", "baseline": BASELINE,
        "automatic_promotions": 0,
        "authority": "receiver-local written proof and exact companion; parent adjudication required",
        "dependency_pins": pins,
        "artifact_pins": [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()} for p in artifacts],
        "source": {"path": SOURCE, "sha256": sha256(source.read_bytes()).hexdigest(),
                   "read_lines": [[468, 544], [583, 605], [635, 684], [744, 754]],
                   "use": "separate recognition from exact map certification; source geometry not transferred",
                   "modular_runs": 0},
        "identities": universal_map_audit(),
        "branches": [branch_audit(e) for e in (1, -1)],
        "bounded_locus": degree_two_locus_audit(),
        "normalization": cup_and_deck_audit(), "recipe": native_recipe(),
        "nonclaims": ["no uniform rank gain", "no general Hodge theorem", "no all-degree isogeny compiler",
                      "no integral saturation", "no Chow-idempotence", "no absolute period comparison"],
    }


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2,
                     default=lambda x: int(x) if isinstance(x, sp.Integer) else str(x)))
