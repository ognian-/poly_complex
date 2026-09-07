"""Work 1808: the endpoint-BGP scalar shift is an exact parameter cocycle."""
from __future__ import annotations

import argparse
from fractions import Fraction

from endpoint_bgp_dynamic_boundary import panel as response_panel
from higher_rank_response_common import add, outer_row, qjson
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1808-BGP-central-parameter-connection/v1"
ARCHIVE_PATH = "evidence/BGP-central-parameter-connection-v1.json"


def eye(scale): return [[scale, 0], [0, scale]]


def exact_panel(a, b, z):
    P = outer_row(a); Q = outer_row(b); p = sum(x * x for x in a)
    K = add(eye(p), P, -1)
    C = add(P, Q); C = [[-x for x in row] for row in C]
    C_reflected = add(K, Q, -1)
    omega = add(C, eye(z)); z_reflected = z - p
    omega_reflected = add(C_reflected, eye(z_reflected))
    C_back = add(C_reflected, eye(-p))
    z_back = z_reflected + p
    return {"a": a, "b": b, "p": p, "z": z,
            "P": qjson(P), "K": qjson(K),
            "curvature": qjson(C), "reflected_curvature": qjson(C_reflected),
            "reflected_z": z_reflected,
            "moment_operator": qjson(omega),
            "reflected_moment_operator": qjson(omega_reflected),
            "back_curvature": qjson(C_back), "back_z": z_back}


def build(write=False):
    rows = (
        exact_panel((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)), Fraction(2)),
        exact_panel((Fraction(1), Fraction(1)), (Fraction(2), Fraction(-1)), Fraction(3, 2)),
    )
    live_flow = response_panel((1.0, 0.0), (1.0, 1.0), 0.4, 1.0)
    checks = {
        "two_exact_nontrivial_panels": len(rows) == 2,
        "Hermitian_complement_identity": all(add([list(x) for x in row["P"]], [list(x) for x in row["K"]]) == eye(row["p"]) for row in rows),
        "curvature_shift_is_pI": all(add([list(x) for x in row["curvature"]], eye(row["p"])) == [list(x) for x in row["reflected_curvature"]] for row in rows),
        "state_dependent_z_shift_preserves_moment_operator": all(row["moment_operator"] == row["reflected_moment_operator"] for row in rows),
        "inverse_cocycle_restores_curvature": all(row["back_curvature"] == row["curvature"] for row in rows),
        "inverse_cocycle_restores_parameter": all(row["back_z"] == row["z"] for row in rows),
        "live_arm_norm_changes": live_flow["pdot_original"] < 0,
        "transported_parameter_is_nonconstant": -live_flow["pdot_original"] > 0,
        "fixed_parameter_covariance_not_inferred": abs(live_flow["response_mismatch"]) > 1e-10,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE_PATH, {
        "theorem": "endpoint BGP reflection lifts to an involutive affine parameter cocycle preserving the middle moment operator: (C,z)->(C+pI,z-p)",
        "exact_panels": rows,
        "connection_law": "z_reflected=z-p; along a source trajectory dot z_reflected=-dot p",
        "cocycle_law": "the reverse orientation uses shift -pI and parameter +p, so the two transports compose to identity on the fixed-rank chart",
        "dynamic_control": live_flow,
        "consequence": "a fixed-z autonomous trajectory lifts to a nonautonomous trajectory in the reflected parameter bundle whenever p changes",
        "boundary": "moment-operator preservation at the middle block is not full BGP flow conjugacy; endpoint phase, arrow complement, and moving parameter remain separate response cells",
    }, checks, write=write)


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv); build(args.write)


if __name__ == "__main__":
    main()
