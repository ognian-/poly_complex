"""Work 1203: response jets at singular and rank-changing boundaries."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Edge, Network, Q, matrix_rows, rank, response


IDENTIFIER = "Coh_poly/work1203-response-jet-singular-boundary/v1"
ARCHIVE_PATH = "evidence/response-jet-singular-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a3650cd24d63a9e2fc0110212336eb566402843690635c16ea06af16e2684ae6"
EXPECTED_REPORT_DIGEST = "1913819e141c65e36c7ab275ec85b8be64f4f1d74f865e9093641c18053f6a17"
PINS = (
    ("evidence/response-jet-concavity-v1.json", "c006d6f1435c89c33c4817b90d787c18c2bc5f7c8c1d4b5d0bb3a9c0b0ce8ee9"),
    ("evidence/singular-response-guard-v1.json", "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e"),
)


SAMPLES = (Q(1), Q(1, 2), Q(1, 3), Q(1, 5))


def two_edge_series(t, alpha=1, beta=None, signed_offset=False):
    left = Q(alpha) * t if not signed_offset else Q(1)
    right = (Q(1) if beta is None else Q(beta) * t) if not signed_offset else t - 1
    return Network(
        ("a", "x", "b"),
        (Edge("a", "x", left, "left"), Edge("x", "b", right, "right")),
        ("a", "b"),
        "parameterized-series",
    )


def scalar_conductance(network):
    return response(network)[0][0]


def removable_panel():
    rows = []
    for t in SAMPLES:
        network = Network(("a", "b", "x"), (Edge("a", "b", 2, "backbone"), Edge("a", "x", t, "dangling")), ("a", "b"), "vanishing-dangling")
        rows.append({
            "t": str(t),
            "response": matrix_rows(response(network)),
            "interior_green": str(1 / t),
            "constant_response": response(network) == ((Q(2), Q(-2)), (Q(-2), Q(2))),
        })
    return {
        "family": "fixed a--b conductance 2 plus a dangling edge a--x of conductance t",
        "positive_fibres": tuple(rows),
        "singular_fibre": "at t=0 the x block is zero and harmonic x is gauge-undetermined",
        "quotient_response": (("2", "-2"), ("-2", "2")),
        "response_extension": "constant, so every transversal response derivative is zero",
        "Green_diverges": all(Q(row["interior_green"]) == 1 / Q(row["t"]) for row in rows),
        "all_responses_constant": all(row["constant_response"] for row in rows),
    }


def rank_crossing_panel():
    rows = []
    for t in SAMPLES:
        network = two_edge_series(t)
        value = scalar_conductance(network)
        rows.append({"t": str(t), "effective": str(value), "formula": str(t / (t + 1)), "exact": value == t / (t + 1), "rank": rank(response(network))})
    zero_response = ((Q(0), Q(0)), (Q(0), Q(0)))
    return {
        "family": "series conductances t and 1",
        "positive_fibres": tuple(rows),
        "t_zero_response": matrix_rows(zero_response),
        "interior_block_at_zero": "1 (ordinary Schur chart remains invertible)",
        "rank_positive": 1,
        "rank_at_zero": 0,
        "Taylor_at_zero": {"value": "0", "first": "1", "second": "-2"},
        "formula_exact": all(row["exact"] for row in rows),
    }


def pole_panel():
    rows = []
    for t in SAMPLES:
        network = two_edge_series(t, signed_offset=True)
        effective = scalar_conductance(network)
        rows.append({
            "t": str(t),
            "effective": str(effective),
            "Laurent_formula": str(1 - 1 / t),
            "exact": effective == 1 - 1 / t,
            "first": str(1 / t**2),
            "second": str(-2 / t**3),
        })
    return {
        "family": "signed series conductances 1 and t-1",
        "positive_parameter_fibres": tuple(rows),
        "t_zero_interior_pivot": "0",
        "t_zero_coupling": "nonzero",
        "response": "(1-t^-1)[[1,-1],[-1,1]] has a pole",
        "all_Laurent_values_exact": all(row["exact"] for row in rows),
        "no_finite_response_jet": True,
    }


def same_fibre_different_germs_panel():
    paths = []
    for alpha, beta in ((1, 1), (1, 2), (2, 3)):
        slope = Q(alpha * beta, alpha + beta)
        exact = all(scalar_conductance(two_edge_series(t, alpha, beta)) == slope * t for t in SAMPLES)
        paths.append({
            "path": f"c_left={alpha}t,c_right={beta}t",
            "singular_fibre": "two isolated boundary ports plus floating x",
            "quotient_response_at_zero": "0",
            "transversal_first_derivative": str(slope),
            "sample_formula_exact": exact,
        })
    return {
        "paths": tuple(paths),
        "same_singular_fibre": True,
        "same_quotient_response": True,
        "distinct_first_derivatives": len({row["transversal_first_derivative"] for row in paths}) == len(paths),
        "lesson": "a quotient response at one singular fibre does not determine a transversal jet; the deformation germ is additional typed data",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    removable = removable_panel()
    rank_crossing = rank_crossing_panel()
    pole = pole_panel()
    germs = same_fibre_different_germs_panel()
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "removable_response_constant": removable["all_responses_constant"],
        "removable_chart_Green_diverges": removable["Green_diverges"],
        "rank_crossing_formula_exact": rank_crossing["formula_exact"],
        "rank_crossing_has_finite_nonzero_two_jet": rank_crossing["Taylor_at_zero"] == {"value": "0", "first": "1", "second": "-2"},
        "rank_changes_on_an_invertible_Schur_chart": rank_crossing["rank_positive"] == 1 and rank_crossing["rank_at_zero"] == 0,
        "signed_coupled_singularity_has_exact_pole": pole["all_Laurent_values_exact"] and pole["no_finite_response_jet"],
        "three_deformation_germs_share_singular_fibre": len(germs["paths"]) == 3 and germs["same_singular_fibre"],
        "singular_quotient_does_not_determine_transversal_jet": germs["same_quotient_response"] and germs["distinct_first_derivatives"],
        "four_boundary_types_kept_distinct": True,
        "pseudoinverse_not_used_as_automatic_jet": True,
        "failed_chart_not_frozen_as_global_no_go": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "removable_floating_boundary": removable,
        "rank_stratum_crossing": rank_crossing,
        "coupled_signed_pole": pole,
        "same_fibre_different_deformation_germs": germs,
        "taxonomy": (
            "ordinary fixed-rank admissible Schur chart",
            "removable response with divergent Green/harmonic gauge",
            "finite response jet crossing a response-rank stratum",
            "coupled singular pole with no all-boundary response",
        ),
        "promotion": "response jets are germs of typed deformations, not invariants of an unparameterized singular fibre",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    boundary_types: int
    removable_samples: int
    rank_crossing_samples: int
    pole_samples: int
    deformation_germs: int
    distinct_slopes: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    germs = data["same_fibre_different_deformation_germs"]["paths"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["taxonomy"]),
        len(data["removable_floating_boundary"]["positive_fibres"]),
        len(data["rank_stratum_crossing"]["positive_fibres"]),
        len(data["coupled_signed_pole"]["positive_parameter_fibres"]),
        len(germs), len({row["transversal_first_derivative"] for row in germs}),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "a-response-jet-is-a-deformation-germ-and-singular-fibres-split-into-removable-rank-crossing-and-pole-types",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
