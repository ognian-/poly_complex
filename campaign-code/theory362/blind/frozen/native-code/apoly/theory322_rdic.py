"""Exact companions to written singular/unequal-length spectral theorems.

Only finite algebra is checked here. Truncated secular polynomials are not
eigenvalue certificates, and coefficient trace is not spatial multiplicity.
This module deliberately uses the standard library only.
"""
from copy import deepcopy
from fractions import Fraction as F
from math import gcd, lcm
import hashlib
import json
from pathlib import Path

from theory318_rdic import (J, S, constant_complex, encode, identity, matrix,
                           multiply, rank, rational, subtract, transpose)

SCHEMA = "Theory322RDICInput-v1"
RECEIVER = "singular-pair-or-unequal-harmonic-spectral-receiver"
COEFFICIENT = "finite-Hilbert-fibre-pM_n(C)"
DISCRIMINANT = 233


def q(a=0, b=0):
    """The exact quadratic number a+b*sqrt(233)."""
    return (F(a), F(b))


def qa(x, y):
    return (x[0] + y[0], x[1] + y[1])


def qn(x):
    return (-x[0], -x[1])


def qm(x, y):
    return (x[0]*y[0] + DISCRIMINANT*x[1]*y[1],
            x[0]*y[1] + x[1]*y[0])


def qi(x):
    norm = x[0]**2 - DISCRIMINANT*x[1]**2
    if not norm:
        raise ValueError("nonzero quadratic number required")
    return (x[0]/norm, -x[1]/norm)


def qe(x):
    return {"rational": str(x[0]), "sqrt233_coefficient": str(x[1])}


def qmatrix(a):
    return [[q(x) for x in row] for row in a]


def qscale(a, c):
    return [[qm(x, c) for x in row] for row in a]


def qadd(a, b):
    return [[qa(x, y) for x, y in zip(row, other)] for row, other in zip(a, b)]


def qmul(a, b):
    return [[sumq(qm(a[i][k], b[k][j]) for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def sumq(xs):
    out = q()
    for x in xs:
        out = qa(out, x)
    return out


def qencode(a):
    return [[qe(x) for x in row] for row in a]


def trim(p):
    while len(p) > 1 and p[-1] == q():
        p.pop()
    return p


def padd(a, b):
    return trim([qa(a[i] if i < len(a) else q(), b[i] if i < len(b) else q())
                 for i in range(max(len(a), len(b)))])


def pscale(p, c):
    return trim([qm(x, c) for x in p])


def plambda(p):
    return trim([q()] + p[:])


def pencode(p):
    return [{"lambda_power": i, **qe(x)} for i, x in enumerate(p) if x != q()]


def series(kappa, terms, shift):
    """Exact polynomial recurrence: denominator 2*j*(2*j+shift)."""
    out = [[q(1)]]
    checks = []
    for j in range(1, terms):
        previous = out[j-2] if j >= 2 else [q()]
        denominator = 2*j*(2*j+shift)
        item = pscale(padd(pscale(previous, kappa), pscale(plambda(out[-1]), q(-1))),
                      q(F(1, denominator)))
        residual = padd(padd(pscale(item, q(denominator)), plambda(out[-1])),
                        pscale(previous, qn(kappa)))
        if residual != [q()]:
            raise ValueError("exact recurrence residual is nonzero")
        out.append(item)
        checks.append(True)
    return out, checks


def fixture(kind="singular", branch="+", length="1", rho="2"):
    request = ({"kind": "right-cut-power1-J-singular-pair", "branch": branch,
                "weight_kind": "power", "weight_exponent": "1",
                "weight_amplitude": "1", "length": length,
                "boundary": "maximal-cut-free-primal", "series_terms": "8"}
               if kind == "singular" else
               {"kind": "unequal-length-harmonic-transmission", "cochain_degree": "0",
                "left_length": length, "right_length": "2", "rho": rho,
                "boundary": "free-primal-outer", "orientation": "increasing-x-both"})
    if kind not in ("singular", "harmonic"):
        raise ValueError("fixture kind must be singular or harmonic")
    return {"schema": SCHEMA, "receiver": RECEIVER, "coefficient": COEFFICIENT,
            "handedness": "right", "metric": "fixed-standard",
            "spatial_measure": "Lebesgue", "totalization_sign": "(-1)^q",
            "projection": [["1", "0"], ["0", "0"]],
            "d0": encode(J), "d1": encode(S), "request": request}


def reducing_pair(branch):
    _, _, p0, _, _, _ = constant_complex()
    q0 = subtract(identity(3), p0)
    m = multiply(transpose(J), J)
    qm0, qq0 = qmatrix(m), qmatrix(q0)
    s, t = q(F(29, 2), F(1 if branch == "+" else -1, 2)), q(F(29, 2), F(-1 if branch == "+" else 1, 2))
    if qa(qa(qm(s, s), qm(q(-29), s)), q(152)) != q():
        raise ValueError("quadratic root identity failed")
    e = qscale(qadd(qm0, qscale(qq0, qn(t))), qi(qa(s, qn(t))))
    j = qmatrix(J)
    g = qscale(qmul(qmul(j, e), transpose(j)), qi(s))
    zero43 = qmatrix([[0]*3 for _ in range(4)])
    checks = {
        "E_selfadjoint": transpose(e) == e,
        "E_idempotent": qmul(e, e) == e,
        "E_rank_one_by_trace": sumq(e[i][i] for i in range(3)) == q(1),
        "E_in_Q0": qmul(qq0, e) == e,
        "M_E_equals_s_E": qmul(qm0, e) == qscale(e, s),
        "G_selfadjoint": transpose(g) == g,
        "G_idempotent": qmul(g, g) == g,
        "G_rank_one_by_trace": sumq(g[i][i] for i in range(4)) == q(1),
        "J_E_equals_G_J": qmul(j, e) == qmul(g, j),
        "S_G_zero": qmul(qmatrix(S), g) == qmatrix([[0]*4]),
        "J_P0_zero": qmul(j, qmatrix(p0)) == zero43,
    }
    if not all(checks.values()):
        raise ValueError("literal reducing projection identity failed")
    return s, e, g, checks


def singular(request, fibre_dimension):
    keys = {"kind", "branch", "weight_kind", "weight_exponent", "weight_amplitude",
            "length", "boundary", "series_terms"}
    if set(request) != keys:
        raise ValueError("exact singular spectral fields required")
    if (type(request["branch"]) is not str or request["branch"] not in ("+", "-")
            or request["weight_kind"] != "power" or type(request["weight_kind"]) is not str
            or request["weight_exponent"] != "1" or type(request["weight_exponent"]) is not str
            or request["boundary"] != "maximal-cut-free-primal"
            or type(request["boundary"]) is not str):
        raise ValueError("literal power-one branch and maximal right-cut boundary required")
    c, ell, terms = (rational(request[k]) for k in ("weight_amplitude", "length", "series_terms"))
    if c <= 0 or ell <= 0 or terms.denominator != 1 or not 2 <= terms <= 16:
        raise ValueError("positive amplitude/length and integer companion terms 2..16 required")
    s, e, g, projection_checks = reducing_pair(request["branch"])
    kappa = qm(q(c*c), s)
    a, ac = series(kappa, int(terms), 3)
    b, bc = series(kappa, int(terms), 1)
    ds, do = [q()], [q()]
    for j in range(int(terms)):
        ds = padd(ds, pscale(a[j], q((2*j+3)*ell**(2*j))))
        do = padd(do, pscale(b[j], q(ell**(2*j))))
    return {
        "kind": request["kind"], "branch": request["branch"],
        "singular_value_squared": qe(s), "kappa_beta_squared": qe(kappa),
        "beta": "positive square root of kappa_beta_squared", "length": str(ell),
        "E_degree_zero": qencode(e), "G_degree_one": qencode(g),
        "exact_reducing_projection_checks": projection_checks,
        "D0": "u -> (beta*x*u, u'+u/x)", "D1": "(a,b) -> -a'+beta*x*b",
        "D0_domain": "H1; u(0)=0",
        "D1_domain": "a in H1; b arbitrary L2",
        "D0_adjoint_domain": "a arbitrary L2; b in H1_0(0,ell)",
        "D1_adjoint_domain": "H1_0(0,ell)",
        "Dirac_domain": "u in H1 with u(0)=0; a in H1; b,z in H1_0",
        "singular_square": "L*L+kappa*x^2; Dom={u in Dom L: L u in H1_0}",
        "regular_square": "-d^2/dx^2+kappa*x^2; Dom=H2 intersect H1_0",
        "singular_square_regular_endpoint": "u'(ell)+u(ell)/ell=0",
        "middle_cohomology_coordinate": "a(0)",
        "cohomology_complex_dimensions": [0, fibre_dimension, 0],
        "Dirac_zero_complex_multiplicity": fibre_dimension,
        "complete_pair_spectrum": "{0} union +/-sqrt(zeros Delta_s) union +/-sqrt(zeros Delta_o)",
        "each_scalar_square_zero_is_simple": True,
        "overlap_multiplicity_rule": "sum contributions if the two scalar square spectra overlap",
        "strict_nth_square_eigenvalue_bounds": "(n*pi/ell)^2 < lambda_n < (n*pi/ell)^2+kappa*ell^2",
        "isolated_connection_calibration_only": "+/-n*pi/ell; n>=1; no zero",
        "calibration_is_full_vertically_coupled_spectrum": False,
        "series_terms": int(terms), "series_ring": "Q(sqrt(233))[lambda]",
        "A_coefficients": [pencode(x) for x in a],
        "B_coefficients": [pencode(x) for x in b],
        "exact_recurrence_checks": {"singular": ac, "regular": bc},
        "truncated_Delta_s": pencode(ds), "truncated_Delta_o": pencode(do),
        "truncated_polynomial_roots_are_eigenvalue_certificates": False,
        "all_series_and_spectrum_authority": "written receiver-local proof",
        "selfadjoint_and_compact_resolvent": "written actual-domain proof",
        "selected_reducing_pair_total_spectrum_characterized": True,
        "full_two_sided_original_spectrum_claimed": False,
    }


def laurent_add_term(p, exponent, coefficient):
    p[exponent] = p.get(exponent, F(0)) + coefficient
    if not p[exponent]:
        del p[exponent]


def harmonic(request, fibre_dimension):
    keys = {"kind", "cochain_degree", "left_length", "right_length", "rho", "boundary", "orientation"}
    if set(request) != keys:
        raise ValueError("exact unequal-length harmonic fields required")
    if (type(request["cochain_degree"]) is not str or request["cochain_degree"] not in ("0", "1")
            or request["boundary"] != "free-primal-outer" or type(request["boundary"]) is not str
            or request["orientation"] != "increasing-x-both" or type(request["orientation"]) is not str):
        raise ValueError("literal harmonic degree, orientation, and free outer boundary required")
    left, right, rho = (rational(request[k]) for k in ("left_length", "right_length", "rho"))
    if min(left, right, rho) <= 0:
        raise ValueError("positive lengths and transmission scale required")
    denominator = lcm(left.denominator, right.denominator)
    li, ri = int(left*denominator), int(right*denominator)
    common = gcd(li, ri)
    delta, m, n = F(common, denominator), li//common, ri//common
    if m+n > 64:
        raise ValueError("commensurate companion bound m+n<=64 required")
    square = rho*rho
    expanded = {}
    # The products (z^m-z^-m)(z^n+z^-n) + rho^2*(z^m+z^-m)(z^n-z^-n).
    for am, cm in ((m, F(1)), (-m, F(-1))):
        for an in (n, -n):
            laurent_add_term(expanded, am+an+m+n, cm)
    for am in (m, -m):
        for an, cn in ((n, F(1)), (-n, F(-1))):
            laurent_add_term(expanded, am+an+m+n, square*cn)
    expected = {}
    for exponent, coefficient in ((2*(m+n), 1+square), (2*m, 1-square),
                                  (2*n, square-1), (0, -(1+square))):
        laurent_add_term(expected, exponent, coefficient)
    if expanded != expected:
        raise ValueError("secular Laurent identity failed")
    family = None
    if n == 2*m:
        # Since m,n are coprime, this is m=1,n=2. Verify the factorization.
        factored = {}
        for e1, c1 in ((2, F(1)), (0, F(-1))):
            for e2, c2 in ((4, 1+square), (2, 2*square), (0, 1+square)):
                laurent_add_term(factored, e1+e2, c1*c2)
        if factored != expanded:
            raise ValueError("one-to-two exact factorization failed")
        family = {
            "theta": "(1/2)*arccos(-rho^2/(1+rho^2))",
            "cos_2theta": str(-square/(1+square)),
            "theta_range": "pi/4 < theta < pi/2",
            "positive_frequencies": "n*pi/left (n>=1); (n*pi+theta)/left (n>=0); (n*pi-theta)/left (n>=1)",
            "sharp_Dirac_gap": "theta/left_length",
            "theta_derivative": "rho/((1+rho^2)*sqrt(1+2*rho^2))",
            "theta_derivative_squared": str(square/((1+square)**2*(1+2*square))),
            "theta_derivative_strictly_positive": True,
            "rho_equals_one_theta": "pi/3" if rho == 1 else None,
            "exact_factorization_checked": True,
        }
    return {
        "kind": request["kind"], "cochain_degree": int(request["cochain_degree"]),
        "left_length": str(left), "right_length": str(right), "rho": str(rho),
        "primitive_length": str(delta), "integer_lengths": [m, n],
        "primal_domain": "piecewise H1; u_plus(0)=rho*u_minus(0); free outer values",
        "adjoint_domain": "piecewise H1; outer values zero; v_minus(0)=rho*v_plus(0)",
        "secular_function": "sin(k*left)*cos(k*right)+rho^2*cos(k*left)*sin(k*right)",
        "secular_polynomial": [{"z_power": i, "coefficient": str(expanded[i])} for i in sorted(expanded)],
        "polynomial_identity": "P(z)=4*i*z^(m+n)*F(k), z=exp(i*k*primitive_length)",
        "real_frequency_and_unit_circle_guard": True,
        "exact_polynomial_identity_checked": True,
        "positive_secular_roots_simple": "written Green-identity proof",
        "Dirac_zero_complex_multiplicity": fibre_dimension,
        "each_nonzero_signed_complex_multiplicity": fibre_dimension,
        "equal_length_gap": "pi/(2*left_length)" if left == right else None,
        "one_to_two_family": family,
        "selfadjoint_and_compact_resolvent": "written actual-domain proof",
        "full_two_sided_original_spectrum_claimed": False,
    }


def receive_packet(packet):
    keys = {"schema", "receiver", "coefficient", "handedness", "metric", "spatial_measure",
            "totalization_sign", "projection", "d0", "d1", "request"}
    if type(packet) is not dict or set(packet) != keys:
        raise ValueError("exact literal spectral receiver fields required")
    for key, value in (("schema", SCHEMA), ("receiver", RECEIVER), ("coefficient", COEFFICIENT),
                       ("handedness", "right"), ("metric", "fixed-standard"),
                       ("spatial_measure", "Lebesgue"), ("totalization_sign", "(-1)^q")):
        if type(packet[key]) is not str or packet[key] != value:
            raise ValueError("literal coefficient, metric, measure and sign required")
    raw = packet["projection"]
    if type(raw) is not list or not 1 <= len(raw) <= 4:
        raise ValueError("actual coefficient projection with 1<=n<=4 required")
    n = len(raw)
    p = matrix(raw, n, n)
    if transpose(p) != p or multiply(p, p) != p or rank(p) == 0:
        raise ValueError("actual nonzero orthogonal coefficient projection required")
    if matrix(packet["d0"], 4, 3) != J or matrix(packet["d1"], 1, 4) != S:
        raise ValueError("literal inherited vertical arrows required")
    request = packet["request"]
    if type(request) is not dict or type(request.get("kind")) is not str:
        raise ValueError("literal typed spectral request required")
    m = rank(p)*n
    if request["kind"] == "right-cut-power1-J-singular-pair":
        result = singular(request, m)
    elif request["kind"] == "unequal-length-harmonic-transmission":
        result = harmonic(request, m)
    else:
        raise ValueError("only the two named native spectral receivers are implemented")
    return {"schema": "NativeSingularOrUnequalSpectralRDIC-v1", "input": deepcopy(packet),
            "coefficient_fibre_complex_dimension": m,
            "coefficient_projection_normalized_trace": str(F(rank(p), n)),
            "spatial_Hilbert_dimension_is_coefficient_trace": False,
            "spectral_certificate": result,
            "native_lattice_action_supplied": False,
            "solid_or_perfectoid_adapter_supplied": False,
            "authority": "exact finite algebra plus written analytic/domain/spectral proof; not kernel-checked analysis",
            "automatic_promotions": 0}


def certificate():
    root = Path(__file__).resolve().parents[1]
    packets = [fixture(branch="+"), fixture(branch="-", length="3/2"),
               fixture("harmonic", rho="1"), fixture("harmonic", rho="2"),
               fixture("harmonic", length="2")]
    packets[1]["request"]["weight_amplitude"] = "2/3"
    packets[4]["request"]["cochain_degree"] = "1"
    paths = ["theory322-blind-analysis.md", "theory321-successor-seed.md",
             "theory321-rdic.md", "apoly/theory318_rdic.py", "theory322-rdic.md",
             "apoly/theory322_rdic.py", "tests/test_theory322_rdic.py"]
    return {"schema": "Theory322RDICCertificate-v1",
            "baseline": "389daa08aa5c30bf68e25a483e85b8fb6d722684",
            "cases": [receive_packet(p) for p in packets],
            "source_pins": [{"path": p, "sha256": hashlib.sha256((root/p).read_bytes()).hexdigest()} for p in paths],
            "all_series_and_spectral_claims_have_written_not_finite_sample_authority": True,
            "corpus_read": False, "external_theorems_transferred": False,
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
