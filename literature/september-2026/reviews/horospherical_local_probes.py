"""Exact, bounded local probes of 2609.24752v1; no global theorem checker."""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path


def mul(x, y):
    return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def u(r):
    return ((F(1), r), (F(0), F(1)))


def v(s):
    return ((F(1), F(0)), (s, F(1)))


def diag(a):
    return ((a, F(0)), (F(0), 1 / a))


def run():
    matrix_cases = []
    for a in (F(1, 2), F(1), F(3, 2)):
        for s in (F(0), F(1, 3), F(2)):
            for r in (F(-1, 8), F(0), F(2, 5), F(7)):
                t = a * a
                pivot = t + s * r
                if pivot <= 0:
                    matrix_cases.append({"a": str(a), "r": str(r), "s": str(s),
                                         "status": "reject-nonpositive-pivot"})
                    continue
                q, z, p = pivot / a, s * (1 + s * r / t), r / pivot
                left = mul(mul(u(r), diag(a)), v(s))
                right = mul(mul(diag(q), v(z)), u(p))
                assert left == right
                matrix_cases.append({"a": str(a), "r": str(r), "s": str(s),
                                     "status": "exact-equality"})
    exponent_cases = []
    for delta in (F(0), F(1, 10), F(1, 3), F(1, 2), F(9, 10), F(1)):
        p = 2 - delta
        gamma = (delta + 2 * delta * delta) / (10 * p)
        assert gamma == 1 / p - 1 + F(1, 2) - delta / 5
        assert -delta / p + 2 * gamma == -2 * delta / 5
        exponent_cases.append({"delta": str(delta), "window_exponent": str(gamma),
                               "remainder_exponent": str(-2 * delta / 5),
                               "growing_window": gamma > 0,
                               "endpoint_interpretation": "bounded strategy only"})
    mixing_cases = []
    for d in (3, 6, 12):
        for kappa in (F(1, 4), F(1), F(2)):
            difference = F(d - 3, 12 * (d + 3)) - kappa / 12 + F(1, 2 * (d + 3))
            assert difference == (1 - kappa) / 12
            mixing_cases.append({"sobolev_order": d, "kappa": str(kappa),
                                 "printed_exponent_equality": difference == 0,
                                 "exact_difference": str(difference)})
    source_files = []
    base = Path("../poly-assist/sources/arxiv/2609.24752v1/source/Sections")
    for name in ("section_2.tex", "section_3.tex", "section_4.tex"):
        path = base / name
        source_files.append({"path": str(path),
                             "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    return {
        "schema": "SeptemberExactLocalProbe-v1",
        "paper_id": "2609.24752v1",
        "source_pins": source_files,
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "arithmetic": "Python Fraction exact rational arithmetic",
        "matrix_cases": matrix_cases,
        "pole_control": {"t": "1", "s": "1", "r": "-1",
                         "denominator": "0", "status": "outside-real-logarithm-chart"},
        "printed_taylor_control": {
            "anchor": "section_4.tex:55-70", "t": "1", "s": "1/2", "r": "0",
            "phi": "0", "printed_polynomial": "2", "printed_linear_coefficient": "-1",
            "actual_linear_coefficient": "1", "status": "printed-local-claim-rejected",
            "asymptotic_guard": "At r=0 the source has c0=1/s; its own shrinking s regime makes this grow, rather than O(1/log R).",
            "correct_coefficients": "c0=0; c_l=(-1)^(l-1)s^(l-1)t^(-l), l>=1",
        },
        "printed_minkowski_control": {
            "anchor": "section_2.tex:61-99", "lattice": "Z^2", "lambda1": "1",
            "lambda2": "1", "covolume": "1", "printed_upper_bound": "sqrt(3)/2",
            "squared_comparison": "1 > 3/4", "status": "printed-upper-bound-rejected",
        },
        "window_exponent_cases": exponent_cases,
        "mixing_exponent_cases": mixing_cases,
        "scope": "Local matrix identities, exponent identities and hostile printed-formula controls only.",
        "mathematical_main_theorem_verified": False,
        "global_main_theorem_refuted": False,
        "analytic_repair_supplied": False,
        "automatic_promotions": 0,
        "composable": False,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
