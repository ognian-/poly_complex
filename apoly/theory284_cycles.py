"""Exact total-sweep residue/graph companions; no general Bloch comparison.

Run with the available Python and pinned pure-Python SymPy modules:
  PYTHONPATH=/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/lib/python3.11/site-packages python apoly/theory284_cycles.py
The script prints a receipt and never writes evidence files.
"""
from hashlib import sha256
from pathlib import Path
import json
import sys
import sympy as sp


ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def pin(path):
    return {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}


def equal(left, right):
    return sp.cancel(left - right) == 0


def order_unit(expression, parameter):
    """Generic valuation and residual unit of an exact rational function."""
    numerator, denominator = sp.fraction(sp.cancel(expression))
    np = sp.Poly(numerator, parameter)
    dp = sp.Poly(denominator, parameter)
    ni = min(m[0] for m, c in np.terms() if c != 0)
    di = min(m[0] for m, c in dp.terms() if c != 0)
    return ni - di, sp.cancel(np.nth(ni) / dp.nth(di))


def tame(left, right, parameter):
    """Bolbachan wedge convention; signs of order two vanish over Q."""
    m, left_unit = order_unit(left, parameter)
    n, right_unit = order_unit(right, parameter)
    return m, n, sp.cancel(right_unit**m / left_unit**n)


def run():
    a, b, u, t, y, x, s, w, z, L, mu = sp.symbols("a b u t y x s w z L mu")
    c = a - b
    A = (t - a) * (t - b)
    lam = u / A
    f = (t - a) / (t - b)
    valuations = [
        ("u=0", {u: y}, 1, 0, f),
        ("u=infinity", {u: 1/y}, -1, 0, 1/f),
        ("t=a", {t: a+y}, -1, 1, c**2/u),
        ("t=b", {t: b+y}, -1, -1, u/c**2),
        ("t=infinity", {t: 1/y}, 2, 0, sp.Integer(1)),
    ]
    table = []
    for name, substitution, m, n, expected in valuations:
        got_m, got_n, residue = tame(lam.subs(substitution), f.subs(substitution), y)
        assert (got_m, got_n) == (m, n) and equal(residue, expected)
        table.append({"divisor": name, "lambda_order": m, "f_order": n,
                      "residue": str(sp.factor(residue))})

    corners = []
    for u_label, u_sub, horizontal in [("0", y, f), ("infinity", 1/y, 1/f)]:
        for t_label, t_value, vertical in [("a", a, c**2/u), ("b", b, u/c**2)]:
            horizontal_order, _ = order_unit(horizontal.subs(t, t_value+y), y)
            vertical_order, _ = order_unit(vertical.subs(u, u_sub), y)
            assert horizontal_order + vertical_order == 0
            corners.append({"point": f"u={u_label},t={t_label}",
                            "horizontal_order": horizontal_order,
                            "vertical_order": vertical_order, "sum": 0})

    exceptional = []
    for u_label, u_local in [("0", x), ("infinity", 1/x)]:
        for t_label, t_local in [("a", a+y), ("b", b+y), ("infinity", 1/y)]:
            local_lam = lam.subs({u: u_local, t: t_local}, simultaneous=True)
            local_f = f.subs({u: u_local, t: t_local}, simultaneous=True)
            left1 = local_lam.subs({x: s*z, y: z}, simultaneous=True)
            right1 = local_f.subs({x: s*z, y: z}, simultaneous=True)
            left2 = local_lam.subs({x: z, y: w*z}, simultaneous=True)
            right2 = local_f.subs({x: z, y: w*z}, simultaneous=True)
            m, n, res1 = tame(left1, right1, z)
            _, _, res2 = tame(left2, right2, z)
            assert equal(res1, res2.subs(w, 1/s))
            if t_label == "infinity":
                assert equal(res1, 1)
            else:
                res_order, unit = order_unit(res1, s)
                assert abs(res_order) == 1 and not unit.has(s)
            exceptional.append({"center": f"u={u_label},t={t_label}",
                                "slope": "s=x/y", "lambda_order": m,
                                "f_order": n, "residue": str(sp.factor(res1)),
                                "two_chart_agreement": True,
                                "pushforward_zero_requires_Lambda_relation": t_label != "infinity"})

    # Exact resolution of the remaining graph indeterminacy at (u,t)=(infinity,infinity).
    F = (1-a*y)*(1-b*y)
    infinity_lam = y**2/(x*F)
    first = sp.cancel(infinity_lam.subs(x, s*y))
    assert equal(first, y/(s*F))
    second_y = sp.cancel(first.subs(y, z*s))
    second_s = sp.cancel(first.subs(s, z*y))
    assert equal(second_y, z/((1-a*z*s)*(1-b*z*s)))
    assert equal(second_s, 1/(z*F))
    assert equal(second_y.subs(s, 0), z)
    # In the other chart the numerator is 1, so a pole is a regular P1 value.
    assert sp.fraction(second_s)[0] == 1

    # Native finite-member primitive r_L wedge f has exactly the inherited two residues.
    r = u/(u-L*A)
    finite_checks = []
    for name, substitution, _, _, _ in valuations:
        _, _, res = tame(r.subs(substitution), f.subs(substitution), y)
        expected = f if name == "u=0" else sp.Integer(1)
        assert equal(res, expected)
        finite_checks.append({"divisor": name, "residue": str(sp.factor(res))})
    _, _, moving_residue = tame(r.subs(u, L*A+y), f, y)
    assert equal(moving_residue, 1/f)
    finite_checks.append({"divisor": "u=L(t-a)(t-b)", "residue": str(moving_residue)})

    r_mu = sp.cancel(r.subs(L, 1/mu))
    assert equal(r_mu, mu*lam/(mu*lam-1))
    m, n, parameter_residue = tame(r_mu, f, mu)
    assert (m, n) == (1, 0) and equal(parameter_residue, f)
    normalized = sp.cancel(r_mu/mu)
    normalized_order, normalized_unit = order_unit(normalized, mu)
    assert normalized_order == 0 and equal(normalized_unit, -lam)

    modulus = []
    for name, substitution in [("t=a", {t: a+y}), ("t=b", {t: b+y})]:
        orders = []
        for coordinate in [lam, f]:
            coordinate = coordinate.subs(substitution)
            v, _ = order_unit(coordinate, y)
            minus_one_v, _ = order_unit(coordinate-1, y)
            orders.append(minus_one_v-min(v, 0))
        assert orders == [0, 0]
        modulus.append({"divisor": name, "positive_modulus_order": 1,
                        "orders_at_coordinate_1": orders,
                        "inequality_holds": False})
    return {
        "campaign": "Theory284", "lane": "total-sweep-cycles", "status": "advisory",
        "automatic_promotions": 0,
        "baseline": "98e56028ecf097520d1746e9d0a3da106a7d81a4",
        "coefficient_domain": "C; a,b finite and distinct; Lambda over Q",
        "sympy_version": sp.__version__,
        "runtime": {"python": sys.version, "executable": sys.executable,
                    "sympy_path": sp.__file__},
        "authority": "Exact rational-function companions; written geometry remains separate",
        "pins": [pin(ROOT/name) for name in ["theory284-cycle-design.md",
                                               "theory284-cycles.md", "apoly/theory284_cycles.py"]],
        "source_pins": [pin(MIRROR/name) for name in [
            "2311.07567v2/source/main.tex", "1504.02669v2/source/MilnorChowModulus-v3.tex",
            "1907.01699v2/source/20190509.tex"]],
        "complete_divisor_table": table, "all_codimension_two_incidences": corners,
        "point_blowup_table": exceptional,
        "graph_resolution": {"blowups": 4, "first_infinity_chart": str(first),
                             "second_infinity_charts": [str(second_y), str(second_s)]},
        "finite_member_residues": finite_checks,
        "parameter_counterterm": {"parameter": "mu=1/L", "mu_residue": str(parameter_residue),
                                 "subtract_wedge": "mu wedge f", "unit_limit": str(-lam)},
        "modulus_hostiles": modulus,
        "cubical_face_hostiles": [{"curve": "t=a", "face": "lambda=infinity,f=0",
                                   "actual_dimension": 1, "required_maximum": 0},
                                  {"curve": "t=b", "face": "lambda=infinity,f=infinity",
                                   "actual_dimension": 1, "required_maximum": 0}],
        "graded_receivers": {"Lambda(S,2)_2": "surface plus wedge of two rational units",
                             "Lambda(S,2)_3": "curves plus one rational unit",
                             "Lambda(S,2)_4": "points with rational coefficients"},
        "no_claims": ["admissible original two-cube graph", "Bloch-Lambda inverse",
                      "nonzero regulator", "integral exceptional vanishing",
                      "top-degree Milnor-K comparison in motivic degree two or three"],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
