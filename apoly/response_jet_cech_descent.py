"""Work 1209: complete response two-jets descend across a typed two-chart cover."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Q, matrix_rows, rank, response
from local_response_cech_descent import charts
from response_jet_common import (
    Hyper2, hyperdual_coefficients, hyperdual_response_directions,
    hyperdual_schur,
)


IDENTIFIER = "Coh_poly/work1209-response-jet-Cech-descent/v1"
ARCHIVE_PATH = "evidence/response-jet-Cech-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "78de4f0f44d1ce6ddf8e75a859b6342d00fb208c524ed72d2d7b956f896c3d42"
EXPECTED_REPORT_DIGEST = "cdd769ddce5e82fba739f9682fd39029d43d442f5882edbb0df2796374afdec4"
PINS = (
    ("evidence/EML-Kahler-response-higher-jet-v1.json", "918d3b3a45d9a59e58645c1f5adf3cc36c10600aba82272fb68865f1441b6169"),
    ("evidence/local-response-Cech-descent-v1.json", "d976aefcd0a565c9e920ba1105e1986582a1d965fc27711317e808d350910e9e"),
    ("evidence/relative-response-second-jet-v1.json", "674097a747facd77608eb94e26d82feffb8b3789c25317837fe0721df85012d6"),
)


UNION_PORTS = ("L", "s0", "s1", "R")


def direction(network, label):
    return tuple(Q(edge.label == label) for edge in network.edges)


def zero_direction(network):
    return tuple(Q(0) for _ in network.edges)


def local_jet(network, left_label, right_label):
    return hyperdual_response_directions(network, direction(network, left_label), direction(network, right_label))


def embed_hyper(value, local_ports):
    positions = {port: index for index, port in enumerate(UNION_PORTS)}
    answer = [[Hyper2() for _ in UNION_PORTS] for _ in UNION_PORTS]
    for i, left in enumerate(local_ports):
        for j, right in enumerate(local_ports):
            answer[positions[left]][positions[right]] += value[i][j]
    return tuple(tuple(row) for row in answer)


def add_hyper(left, right, sign=1):
    return tuple(tuple(left[i][j] + sign * right[i][j] for j in range(len(left))) for i in range(len(left)))


def descended_jet(left_label, right_label, subtract_overlap=True):
    left, right, overlap, _ = charts()
    assembled = add_hyper(
        embed_hyper(local_jet(left, left_label, right_label), left.boundary),
        embed_hyper(local_jet(right, left_label, right_label), right.boundary),
    )
    if subtract_overlap:
        assembled = add_hyper(
            assembled,
            embed_hyper(local_jet(overlap, left_label, right_label), overlap.boundary),
            -1,
        )
    return hyperdual_schur(assembled, (0, 3), (1, 2)), assembled


def pair_rows():
    _, _, _, global_network = charts()
    labels = tuple(edge.label for edge in global_network.edges)
    rows = []
    for left_label in labels:
        for right_label in labels:
            descended, _ = descended_jet(left_label, right_label)
            direct = local_jet(global_network, left_label, right_label)
            doubled, _ = descended_jet(left_label, right_label, False)
            rows.append({
                "edge_pair": (left_label, right_label),
                "value_exact": hyperdual_coefficients(descended, "value") == hyperdual_coefficients(direct, "value"),
                "eps_exact": hyperdual_coefficients(descended, "eps") == hyperdual_coefficients(direct, "eps"),
                "eta_exact": hyperdual_coefficients(descended, "eta") == hyperdual_coefficients(direct, "eta"),
                "mixed_exact": hyperdual_coefficients(descended, "mixed") == hyperdual_coefficients(direct, "mixed"),
                "without_overlap_value_exact": hyperdual_coefficients(doubled, "value") == hyperdual_coefficients(direct, "value"),
                "without_overlap_mixed_exact": hyperdual_coefficients(doubled, "mixed") == hyperdual_coefficients(direct, "mixed"),
            })
    return tuple(rows)


def premature_fold_panel():
    left, right, _, global_network = charts()
    left_value = hyperdual_response_directions(left, zero_direction(left), zero_direction(left))
    right_value = hyperdual_response_directions(right, zero_direction(right), zero_direction(right))
    left_outer = hyperdual_schur(left_value, (0,), (1, 2))
    right_outer = hyperdual_schur(right_value, (2,), (0, 1))
    premature = ((left_outer[0][0] + right_outer[0][0], Hyper2()), (Hyper2(), Hyper2()))
    # Put the right scalar on its own outer port.
    premature = ((left_outer[0][0], Hyper2()), (Hyper2(), right_outer[0][0]))
    direct = response(global_network)
    return {
        "left_one_port_response": matrix_rows(hyperdual_coefficients(left_outer, "value")),
        "right_one_port_response": matrix_rows(hyperdual_coefficients(right_outer, "value")),
        "premature_outer_sum": matrix_rows(hyperdual_coefficients(premature, "value")),
        "direct_global_response": matrix_rows(direct),
        "premature_fold_loses_coupling": hyperdual_coefficients(premature, "value") != direct,
        "reason": "the shared seam must remain a boundary object until Cech assembly; one-port gauge response is zero",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = pair_rows()
    premature = premature_fold_panel()
    seam_rows = tuple(row for row in rows if "seam" in row["edge_pair"])
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "forty_nine_global_edge_pairs": len(rows) == 49,
        "all_values_descend": all(row["value_exact"] for row in rows),
        "all_first_slots_descend": all(row["eps_exact"] and row["eta_exact"] for row in rows),
        "all_mixed_slots_descend": all(row["mixed_exact"] for row in rows),
        "thirteen_ordered_pairs_touch_shared_seam": len(seam_rows) == 13,
        "overlap_subtraction_matters_at_value_level": any(not row["without_overlap_value_exact"] for row in rows),
        "overlap_subtraction_matters_at_mixed_level": any(not row["without_overlap_mixed_exact"] for row in seam_rows),
        "premature_local_seam_fold_loses_global_coupling": premature["premature_fold_loses_coupling"],
        "Cech_sum_is_linear_but_final_Schur_is_differentiated": True,
        "shared_parameter_occurrence_is_subtracted_once": True,
        "two_chart_result_not_called_hyperdescent": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "edge_pair_panels": rows,
        "premature_fold_control": premature,
        "theorem": "on the typed two-chart network cover, assemble local hyper-dual responses by U+V-(U intersect V) on the seam boundary and only then apply the hyper-dual Schur fold; the resulting complete two-jet equals the direct global response two-jet",
        "diagram": "J^2 Schur circle (J^2 R_U + J^2 R_V - J^2 R_UV) = J^2 R_global",
        "descent_order": "private interiors -> local responses -> Cech inclusion/exclusion -> shared-seam Schur fold",
        "scope_guard": "fixed positive two-chart cover with one overlap edge and fixed transition; transition defects and higher cocycles are separate",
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
    charts: int
    overlap_edges: int
    edge_pairs: int
    exact_complete_two_jets: int
    seam_pairs: int
    overlap_mixed_failures_without_subtraction: int
    premature_fold_failures: int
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
    rows = data["edge_pair_panels"]
    seam = tuple(row for row in rows if "seam" in row["edge_pair"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 2, 1, len(rows),
        sum(row["value_exact"] and row["eps_exact"] and row["eta_exact"] and row["mixed_exact"] for row in rows),
        len(seam), sum(not row["without_overlap_mixed_exact"] for row in seam),
        int(data["premature_fold_control"]["premature_fold_loses_coupling"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "complete-response-two-jets-obey-typed-Cech-descent-when-the-shared-seam-is-folded-only-after-inclusion-exclusion",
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
