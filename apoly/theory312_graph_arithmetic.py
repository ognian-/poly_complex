"""Exact companions for the bounded Theory312 varying graph construction.

These checks do not infer algebraicity from a character/type enumeration.
The literal maps, line divisors and nonzero trace proof are in the companion
manuscript.  No atlas mutation or automatic promotion is performed here.
"""

from fractions import Fraction
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

import sympy as sp


BASELINE = "a8e34abb06b52b73d01df9eea2d00b88af38cc32"
RECEIVER = "native-varying-graph-Tate-surface-block"
UNITS = (1, 3, 5, 7)
PIN_PATHS = (
    "AGENTS.md", "theory311-hodge.md", "theory311-successor-seed.md",
    "theory310-hodge.md", "theory297-geometry.md", "theory298-geometry.md",
    "atlas-deltas/theory311/atlas/manifest.json",
    "atlas-deltas/theory311/grammar-manifest.json",
)


def exact_integer(value, name, positive=False):
    if type(value) is not int or (positive and value <= 0):
        raise ValueError(f"{name} must be an exact {'positive ' if positive else ''}integer")
    return value


def character(beta):
    if not isinstance(beta, (tuple, list)) or len(beta) != 4:
        raise ValueError("surface character needs four exact residues")
    row = tuple(exact_integer(v, "character residue") for v in beta)
    if any(v not in range(1, 8) for v in row) or sum(row) % 8:
        raise ValueError("not a primitive octic surface character")
    return row


def orbit(beta):
    beta = character(beta)
    return tuple(sorted({tuple(u*v % 8 for v in beta) for u in UNITS}))


def tate(beta):
    return all(sum(row) == 16 for row in orbit(beta))


def deck_compatible_characters():
    return tuple((a, b, c, d)
                 for a, b in product((2, 6), repeat=2)
                 for c, d in product(range(1, 8), repeat=2)
                 if (a+b+c+d) % 8 == 0)


def surviving_characters():
    """Actual line-supported characters, not merely a type-only filter."""
    opposite = {(a, 8-a, c, 8-c) for a in (2, 6) for c in range(1, 8)}
    return tuple(sorted(opposite | {(2, 2, 6, 6), (6, 6, 2, 2)}))


def line_family(beta):
    beta = character(beta)
    if beta not in surviving_characters():
        raise ValueError("no graph-times-line producer in the named block")
    if (beta[0]+beta[1]) % 8 == 0:
        return "AB|CD"
    return "AC|BD"


def graph_intersections(degree, other_degree=None, difference_degree=None):
    """n=deg(phi), m=deg(psi), k=deg(phi-psi), with deg(0)=0.

    The cross-degree data are arithmetic input, not checked existence of an
    elliptic isogeny. The geometric recipe additionally requires an actual map.
    """
    n = exact_integer(degree, "degree", positive=True)
    out = {
        "basis": ["V={O_s}xJ_t", "H=J_sx{O_t}", "D_phi=Gamma_phi-H-nV"],
        "gram": [[0, 1, 0], [1, 0, 0], [0, 0, -2*n]],
        "dual_D_coefficient": Fraction(-1, 2*n),
        "normalized_D_square": Fraction(-2, n),
        "normalized_D_dual_in_D_units": Fraction(-1, 2),
    }
    if (other_degree is None) != (difference_degree is None):
        raise ValueError("cross pairing requires both degrees")
    if other_degree is not None:
        m = exact_integer(other_degree, "other degree", positive=True)
        k = exact_integer(difference_degree, "difference degree")
        if k < 0:
            raise ValueError("difference degree cannot be negative")
        out["mixed_pairing"] = k-n-m
        out["degree_normalized_mixed_pairing"] = Fraction(k-n-m, n*m)
    return out


def graph_cup_matrix(pullback_matrix):
    """Columns are phi^*e_t, phi^*f_t in the symplectic (e_s,f_s) basis."""
    if len(pullback_matrix) != 2 or any(len(row) != 2 for row in pullback_matrix):
        raise ValueError("expected a 2 by 2 matrix")
    if any(type(x) not in (int, Fraction) for row in pullback_matrix for x in row):
        raise ValueError("cup input must be exact rational")
    a, c = pullback_matrix[0]
    b, d = pullback_matrix[1]
    return ((c, -a), (d, -b))


def mixed_cup(left, right):
    """Koszul sign in (H1 tensor H1) cup (H1 tensor H1)."""
    return -(left[0][0]*right[1][1] - left[0][1]*right[1][0]
             - left[1][0]*right[0][1] + left[1][1]*right[0][0])


def zeta_power_trace(exponents):
    """Exact sum of eighth roots, reduced modulo z^4+1."""
    coeffs = [0, 0, 0, 0]
    for exponent in exponents:
        e = exponent % 8
        coeffs[e % 4] += 1 if e < 4 else -1
    if coeffs[1:] != [0, 0, 0]:
        raise ValueError("expected rational Galois-invariant root trace")
    return coeffs[0]


def orbit_native_gram(beta, degree=1, normalized_graph=False):
    n = exact_integer(degree, "degree", positive=True)
    line_family(beta)
    O = orbit(beta)
    coordinate = next(j for j in range(4) if len({b[j] for b in O}) == len(O))
    factor = Fraction(1, 4*n) if normalized_graph else Fraction(n, 4)
    gram = [[factor*zeta_power_trace(b[coordinate]*(i-j) for b in O)
             for j in range(len(O))] for i in range(len(O))]
    return {"orbit": O, "coordinate": coordinate, "gram": gram,
            "native_transport_divisor": 64,
            "graph_degree_normalized": normalized_graph}


def native_recipe(beta, *, map_kind="diagonal", degree=None,
                  left_channel="plus", right_channel="plus",
                  coefficient="Q", receiver=RECEIVER):
    if coefficient != "Q" or receiver != RECEIVER:
        raise ValueError("literal Q/native receiver required")
    if left_channel not in ("plus", "minus") or right_channel not in ("plus", "minus"):
        raise ValueError("retain one of the two actual varying channels on each curve")
    expected = {"diagonal": 1, "anti-diagonal-two-isogeny": 2}
    if map_kind not in expected:
        raise ValueError("a named actual map, not a j match, is required")
    n = expected[map_kind]
    if degree is not None and (type(degree) is not int or degree != n):
        raise ValueError("degree differs from the literal chosen map")
    beta = character(beta)
    family = line_family(beta)
    return {
        "receiver": receiver, "coefficient": coefficient,
        "surface_character": beta, "rational_orbit": orbit(beta),
        "surface_line_family": family, "map_kind": map_kind,
        "isogeny_degree": n, "native_curve_map_degrees": [16, 16],
        "channels": [left_channel, right_channel],
        "curve_deck_exponents": [(-beta[0]) % 8, (-beta[1]) % 8],
        "cycle": "(1/64) Gamma_Psi,* K_average ((f_i x f_j)^* D_phi x p_O L)",
        "new_uniform_rank": 0,
        "scope": "explicit cycle inside inherited Tate-surface rank6300 receiver",
        "status": "unexpanded family recipe; no numerical s,t input or parameter validation performed",
        "family_hypotheses": (["t=s", "c_t=c_s", "c_s^4=s^2-4"] if map_kind == "diagonal"
                              else ["t=-s", "c_t=c_s", "c_s^4=s^2-4", "one fixed square root sqrt(-2)"]),
        "smoothness_guard": "(s^2-4)(t^2-4)!=0 over C",
        "literal_isogeny": ("(X,Y)->(X,Y)" if map_kind == "diagonal" else
                             "xi=X+8c+8(c^2+s)/X; eta=Y*(1-8(c^2+s)/X^2); (X_t,Y_t)=(-xi/2,eta/(2sqrt(-2)))"),
        "native_curve_maps": "v=z^2/(xy), W=x^4/y^4-y^4/x^4; q_plus=v+c/v, q_minus=i(v-c/v), Z=W/v^2; X=2(Z+q^2)-4c, Y=2qX",
        "deck_guard": "delta mixes plus/minus by [[0,1],[-1,0]]; K requires eigenvalues zeta8^(-a),zeta8^(-b), not a deck-stable individual channel",
        "degree64_guard": "both first surface residues nonzero; inherited resolved native graph and exceptional exclusion required",
        "descent_guard": "finite root cover and labelled map; no individual labelled-cycle descent asserted",
        "automatic_promotions": 0,
    }


def literal_map_audit():
    x, y, c, s, v, W, q, Z = sp.symbols("x y c s v W q Z")
    B = 8*(c**2+s)
    source = y**2-x*(x**2+8*c*x+B)
    xi = x+8*c+B/x
    eta = y*(1-B/x**2)
    quotient = eta**2-xi*(xi**2-16*c*xi+32*(c**2-s))
    assert sp.cancel(quotient-source*(1-B/x**2)**2) == 0
    Xt, Yt = -xi/2, eta/(2*sp.sqrt(-2))
    target = Yt**2-Xt*(Xt**2+8*c*Xt+8*(c**2-s))
    assert sp.cancel(target+source*(1-B/x**2)**2/8) == 0
    assert sp.simplify(sp.diff(Xt, x)*y/Yt + sp.sqrt(-2)) == 0
    Bminus = 8*(c**2-s)
    Xtwice = -(Xt+8*c+Bminus/Xt)/2
    Ytwice = Yt*(1-Bminus/Xt**2)/(2*sp.sqrt(-2))
    slope = (3*x**2+16*c*x+B)/(2*y)
    Xdouble = slope**2-8*c-2*x
    Ydouble = -y+slope*(x-Xdouble)
    for difference in (Xtwice-Xdouble, Ytwice+Ydouble):
        numerator = sp.fraction(sp.cancel(difference))[0]
        assert sp.expand(sp.rem(numerator, source, y)) == 0

    # Literal quartic-to-cubic adapter, valid before imposing c^4=s^2-4.
    cubic_x = 2*(Z+q*q)-4*c
    cubic_y = 2*q*cubic_x
    quartic = Z**2-q**4+4*c*q**2-2*c**2+2*s
    residue = sp.rem(cubic_y**2-cubic_x*(cubic_x**2+8*c*cubic_x+B), quartic, Z)
    assert sp.expand(residue) == 0

    # Both degree-two maps, their independent images, and deck exchange.
    qplus, qminus = v+c/v, sp.I*(v-c/v)
    poly = v**8-2*s*v**4+s**2-4
    for qm in (qplus, qminus):
        numerator = sp.cancel((poly/v**4-qm**4+4*c*qm**2-2*c**2+2*s)*v**4)
        assert sp.rem(sp.expand(numerator), c**4-s**2+4, c) == 0
    assert sp.simplify(qplus.subs(v, sp.I*v)-qminus) == 0
    assert sp.simplify(qminus.subs(v, sp.I*v)+qplus) == 0
    involution = c/v
    assert sp.simplify(qplus.subs(v, involution)-qplus) == 0
    assert sp.simplify(qminus.subs(v, involution)+qminus) == 0

    M = sp.Matrix([[0, 1], [-1, 0]])
    assert M**2 == -sp.eye(2)
    for a in (2, 6):
        ev = sp.I if a == 2 else -sp.I
        P = (sp.eye(2)+M/ev)/2
        assert P*P == P and M*P == ev*P
        assert all(P[:, j] != sp.zeros(2, 1) for j in (0, 1))
    return {"literal_identities": True, "native_curve_degrees": [16, 16],
            "quotient_C_to_H_degree": 8, "H_to_J_degrees": [2, 2],
            "ramification_degrees": {"C_to_H": 8, "H_to_J": 4, "C_to_J": 40},
            "channel_trace_gram": [[16, 0], [0, 16]],
            "deck_matrix": [[0, 1], [-1, 0]],
            "isogeny_degree": 2, "isogeny_kernel": ["O", "(0,0)"],
            "isogeny_ramification_degree": 0,
            "two_isogeny_target": "J_{-s}^c; same c^4=s^2-4",
            "two_isogeny_differential": "-sqrt(-2)",
            "composition": "psi_{-s} psi_s = [-2]", "dual": "-psi_{-s}"}


def support_audit():
    compatible = deck_compatible_characters()
    selected = surviving_characters()
    assert len(compatible) == 26 and len(selected) == 16
    assert set(selected) == {b for b in compatible if tate(b)}
    orbits = sorted({orbit(b) for b in selected})
    assert sorted(map(len, orbits)) == [2, 2, 2, 2, 4, 4]
    grams = [orbit_native_gram(O[0]) for O in orbits]
    assert all(row["gram"][i][j] == 0 for row in grams
               for i in range(len(row["orbit"])) for j in range(len(row["orbit"])) if i != j)
    return {"deck_compatible_count": 26, "surviving_count": 16,
            "surviving_characters": selected, "rational_orbits": orbits,
            "rejected_nonTate_characters": sorted(set(compatible)-set(selected)),
            "source_receiver_rank": 64,
            "rational_Hodge_rank": {"nonisogenous": 0, "isogenous_nonCM": 16, "isogenous_CM": 32},
            "unchanged_uniform_projector_rank": 10635,
            "unchanged_uniform_complement_rank": 4072,
            "diagonal_native_orbit_grams": grams,
            "parent_receiver": "inherited Tate-surface rank6300"}


def principal_witness_audit():
    return {
        "map": "actual nonzero group isogeny phi:E->F over C",
        "function": "(x_F(Q)-x_F(phi(P))) * product_{R in ker(phi),R!=O}(x_E(P)-x_E(R))",
        "divisor": "Gamma_phi+Gamma_{-phi}-2H-2deg(phi)V",
        "conclusion": "D_phi+D_{-phi}=0 in CH^1(E x F), by an actual principal divisor",
        "kernel_divisor_witness": "div product_{R!=O}(x_E-x_E(R))=2(sum_{R in ker(phi)}[R]-deg(phi)[O])",
        "restriction": "smooth Weierstrass models, origins at infinity; no effectivity claim",
    }


def evidence(root=None):
    root = Path(root) if root is not None else Path(__file__).resolve().parents[1]
    pins = [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()} for p in PIN_PATHS]
    return {
        "schema": "Theory312GraphArithmetic-v1", "baseline": BASELINE,
        "authority": "exact computational companion plus receiver-local written proof; advisory pending main adjudication",
        "automatic_promotions": 0, "pins": pins,
        "artifact_pins": [{"path": p, "sha256": sha256((root/p).read_bytes()).hexdigest()}
                          for p in ("theory312-graph-arithmetic.md", "apoly/theory312_graph_arithmetic.py",
                                    "tests/test_theory312_graph_arithmetic.py")],
        "runtime_sympy_version": sp.__version__,
        "literal_maps": literal_map_audit(), "native_support": support_audit(),
        "degree_one_graph": graph_intersections(1),
        "degree_two_graph": graph_intersections(2),
        "multiplication_cross_example": graph_intersections(4, 9, 1),
        "principal_witness": principal_witness_audit(),
        "hostiles": [
            "a single varying channel is not deck stable",
            "graph times divisor has zero non-Tate surface component",
            "j equality without a literal map is not a recipe",
            "degree16 curve maps are ramified; total ramification40",
            "native normalization64 differs from curve-product degree256",
            "rank64 is a receiver rank, not64 rational Hodge directions",
            "diagonal and anti-diagonal loci do not imply an all-fibre gain",
            "cup dual of D is -D/(2n), not D/(2n)",
        ],
        "residuals": [
            "non-Tate varying-varying cycles outside product-of-divisors mechanism",
            "full variable curve decomposition and monodromy",
            "integral image, effectivity, arbitrary native period inversion",
            "actual adapter to the Prym j2048 curve (not constructed here)",
        ],
    }


def json_default(value):
    if isinstance(value, Fraction):
        return str(value)
    raise TypeError(type(value).__name__)


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2, sort_keys=True, default=json_default))
