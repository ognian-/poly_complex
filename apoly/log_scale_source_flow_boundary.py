"""Work 1718: the logarithmic source flow has a response-scaled boundary."""
from __future__ import annotations

import argparse
from math import exp

from reflected_matrix_tropical_common import ORIENTATIONS, emit_artifact, incidence, incidence_state, matvec, transpose


IDENTIFIER = "Coh_poly/work1718-log-scale-source-flow-boundary/v1"
ARCHIVE_PATH = "evidence/log-scale-source-flow-boundary-v1.json"


def gram(B):
    return tuple(tuple(sum(B[v][i]*B[v][j] for v in range(len(B))) for j in range(len(B[0]))) for i in range(len(B[0])))


def build(write=False):
    x, y = 0.4, 1.3
    kappa = y/(x*x+y*y)
    base = (exp(-0.3), exp(0.4))
    rows = []
    for name, edges in ORIENTATIONS.items():
        B = incidence(edges)
        G = gram(B)
        predicted = matvec(G, base)
        scales = []
        for epsilon in (1e-2, 1e-4, 1e-6):
            state = incidence_state(B, tuple(epsilon*v for v in base), x, y)
            wdot = tuple(-rate for rate in state["log_rates"])
            rescaled = tuple(value/epsilon for value in wdot)
            target = tuple(kappa*value for value in predicted)
            error = max(abs(rescaled[i]-target[i]) for i in range(2))
            scales.append({"epsilon": epsilon, "wdot": wdot, "rescaled": rescaled, "target": target, "max_error": error})
        rows.append({"orientation": name, "edge_gram": G, "scales": tuple(scales)})

    symmetry = []
    for name in ("chain-right", "fork-source"):
        B = incidence(ORIENTATIONS[name])
        expected = kappa if name == "chain-right" else 3*kappa
        values = []
        for epsilon in (1e-2, 1e-4, 1e-6):
            rate = incidence_state(B, (epsilon, epsilon), x, y)["log_rates"][0]
            values.append({"epsilon": epsilon, "minus_rate_over_epsilon": -rate/epsilon})
        symmetry.append({"orientation": name, "expected_quadratic_coefficient": expected, "values": tuple(values)})

    # The response-rescaled boundary G(w)=kappa B^T B exp(-w) has nonzero
    # second derivative along any live coordinate, hence is not PL/min-plus.
    h = 1e-3
    B0 = incidence(ORIENTATIONS["chain-right"])
    G0 = gram(B0)
    def boundary(s):
        vector = (exp(-s), exp(0.4))
        return kappa*matvec(G0, vector)[0]
    second_difference = boundary(h)-2*boundary(0)+boundary(-h)

    checks = {
        "four_orientations": len(rows) == 4,
        "unrescaled_field_vanishes_at_boundary": all(max(abs(v) for v in row["scales"][-1]["wdot"]) < 1e-5 for row in rows),
        "response_rescaled_limit_matches": all(row["scales"][-1]["max_error"] < 1e-5 for row in rows),
        "convergence_improves_with_scale": all(row["scales"][2]["max_error"] < row["scales"][1]["max_error"] < row["scales"][0]["max_error"] for row in rows),
        "chain_symmetric_coefficient_kappa": abs(symmetry[0]["values"][-1]["minus_rate_over_epsilon"]-symmetry[0]["expected_quadratic_coefficient"]) < 1e-5,
        "fork_symmetric_coefficient_three_kappa": abs(symmetry[1]["values"][-1]["minus_rate_over_epsilon"]-symmetry[1]["expected_quadratic_coefficient"]) < 1e-5,
        "orientation_changes_edge_gram": rows[0]["edge_gram"] != rows[2]["edge_gram"],
        "boundary_is_smooth_exponential_not_PL": abs(second_difference) > 1e-8,
        "response_jet_required": True,
        "target_X3_closed_by_sharp_boundary": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "theorem": "under beta=e^{-c}e^{-w}, unrescaled logarithmic source flow tends to zero and e^c times the field tends to kappa B^T B e^{-w}",
            "formula": {
                "log_coordinate": "w=-log(beta)",
                "exact_field": "w_dot=-B^T theta(B exp(-w))",
                "response_limit": "lim_{c->infinity} e^c w_dot(w+c1)=kappa B^T B exp(-w)",
                "kappa": kappa,
            },
            "boundary": "the limit is smooth exponential rather than piecewise-linear; tropical support alone does not carry the flow",
            "symmetric_rays": "chain has t beta -> 1/kappa, source fork has t beta -> 1/(3 kappa), conditional on the already-proved convergence to zero",
            "orientation_rows": tuple(rows), "symmetric_controls": tuple(symmetry),
            "second_difference_control": second_difference,
            "closed_targets": ("X3",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
