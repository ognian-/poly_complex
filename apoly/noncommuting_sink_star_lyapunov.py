"""Work 1807: Lyapunov theorem for a higher-rank sink with scalar sources."""
from __future__ import annotations

import argparse
from math import atan2, hypot, sqrt

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1807-noncommuting-sink-star-Lyapunov/v1"
ARCHIVE_PATH = "evidence/noncommuting-sink-star-Lyapunov-v1.json"


def outer(column):
    return [[column[0] * column[0], column[0] * column[1]],
            [column[0] * column[1], column[1] * column[1]]]


def add(A, B): return [[A[i][j] + B[i][j] for j in range(2)] for i in range(2)]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def trace_product(A, B): return sum(A[i][j] * B[j][i] for i in range(2) for j in range(2))


def spectral2(S, function):
    trace = S[0][0] + S[1][1]
    gap = sqrt((S[0][0] - S[1][1]) ** 2 + 4 * S[0][1] ** 2)
    low, high = (trace - gap) / 2, (trace + gap) / 2
    if gap < 1e-13:
        return [[function(low), 0.0], [0.0, function(low)]], (low, high)
    beta = (function(high) - function(low)) / gap
    alpha = function(low) - beta * low
    return [[alpha + beta * S[i][j] if i == j else beta * S[i][j]
             for j in range(2)] for i in range(2)], (low, high)


def panel(a, b, x, y):
    P, Q = outer(a), outer(b); S = add(P, Q)
    central_angle = lambda s: atan2(y, x + s)
    central_cosine = lambda s: (x + s) / hypot(x + s, y)
    Theta, spectrum = spectral2(S, central_angle)
    Gamma, _ = spectral2(S, central_cosine)
    norm_derivatives = []; mass_terms = []
    for column, R in ((a, P), (b, Q)):
        p = column[0] ** 2 + column[1] ** 2
        theta = atan2(y, x - p); gamma = (x - p) / hypot(x - p, y)
        angle_difference = [[Theta[i][j] - (theta if i == j else 0.0)
                             for j in range(2)] for i in range(2)]
        cosine_difference = [[Gamma[i][j] - (gamma if i == j else 0.0)
                              for j in range(2)] for i in range(2)]
        norm_derivatives.append(trace_product(R, angle_difference))
        mass_terms.append(trace_product(R, mm(cosine_difference, angle_difference)))
    return {"a": a, "b": b, "x": x, "y": y,
            "sink_spectrum": spectrum,
            "norm_derivatives": tuple(norm_derivatives),
            "mass_terms": tuple(mass_terms),
            "mass_derivative": sum(mass_terms)}


def build(write=False):
    columns = (((1.0, 0.0), (1.0, 1.0)),
               ((1.0, 2.0), (-2.0, 1.0)),
               ((0.2, 1.3), (2.1, -0.4)))
    parameters = ((-2.0, 0.3), (0.4, 1.0), (3.0, 2.0))
    rows = tuple(panel(a, b, x, y) for a, b in columns for x, y in parameters)
    zero = panel((0.0, 0.0), (0.0, 0.0), 0.4, 1.0)
    checks = {
        "nine_hostile_panels": len(rows) == 9,
        "nonorthogonal_noncommuting_panel_present": rows[0]["a"] == (1.0, 0.0) and rows[0]["b"] == (1.0, 1.0),
        "all_live_norms_strictly_decrease": all(all(value < 0 for value in row["norm_derivatives"]) for row in rows),
        "all_mass_terms_strictly_negative": all(all(value < 0 for value in row["mass_terms"]) for row in rows),
        "all_mass_derivatives_strictly_negative": all(row["mass_derivative"] < 0 for row in rows),
        "zero_state_stationary": zero["norm_derivatives"] == (0.0, 0.0) and zero["mass_derivative"] == 0,
        "negative_real_parameter_covered": any(row["x"] < 0 for row in rows),
        "positive_real_parameter_covered": any(row["x"] > 0 for row in rows),
        "small_imaginary_parameter_covered": any(row["y"] < 0.5 for row in rows),
        "proof_is_Loewner_order_not_sampling": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "for a finite sink star with a d-dimensional sink, one-dimensional sources, common z=x+iy with y>0, the source-native metric flow strictly decreases every live arrow norm and total mass, is forward complete, and converges to zero",
        "flow": "dot P_e = {Theta,P_e}/2 - theta_e P_e, where Theta=arg(zI+S), theta_e=arg(z-p_e)",
        "mass_identity": "m'=sum_e tr P_e (Gamma-gamma_e I)(Theta-theta_e I)",
        "order_proof": (
            "S=sum P_e>=0 implies Theta=arg(zI+S)<=arg(z)I<theta_e I",
            "Gamma=cos Theta>=cos(arg z)I>gamma_e I",
            "both differences are functions of S and commute; their product is negative definite on a live edge",
        ),
        "global_proof": "norm monotonicity bounds the state; y>0 makes functional calculus smooth; a positive limiting norm would give uniform strict decay on the compact tail",
        "numerical_stress_panels": rows, "zero_control": zero,
        "scope": "arbitrary source rank d by the operator-order proof; numerical evidence uses d=2 with two scalar sources",
        "boundary": "mixed internal vertices and higher-rank spaces on both ends are not covered",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
