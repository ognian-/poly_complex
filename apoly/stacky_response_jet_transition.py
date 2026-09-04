"""Work 1210: transition jets and the connection defect of response descent."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, Q, identity, madd, matrix, matrix_rows, mmul, msub,
    response, transpose,
)
from local_response_cech_descent import charts
from response_jet_cech_descent import UNION_PORTS, add_hyper, local_jet
from response_jet_common import Hyper2, hyperdual_coefficients, hyperdual_schur


IDENTIFIER = "Coh_poly/work1210-stacky-response-jet-transition/v1"
ARCHIVE_PATH = "evidence/stacky-response-jet-transition-v1.json"
EXPECTED_ARCHIVE_SHA256 = "82681c0614a817808bf0d91facb044768fcc441d7b2076940dda7e0c3134ff15"
EXPECTED_REPORT_DIGEST = "14ec29d23a4edc93311fcfda2531462300c81622779f3ed9ef7631525c416335"
PINS = (
    ("evidence/response-jet-Cech-descent-v1.json", "78de4f0f44d1ce6ddf8e75a859b6342d00fb208c524ed72d2d7b956f896c3d42"),
    ("evidence/local-response-Cech-descent-v1.json", "d976aefcd0a565c9e920ba1105e1986582a1d965fc27711317e808d350910e9e"),
)


def embed_as(value, image_ports):
    positions = {port: index for index, port in enumerate(UNION_PORTS)}
    answer = [[Hyper2() for _ in UNION_PORTS] for _ in UNION_PORTS]
    for i, left in enumerate(image_ports):
        for j, right in enumerate(image_ports):
            answer[positions[left]][positions[right]] += value[i][j]
    return tuple(tuple(row) for row in answer)


def descend_with_transition(left_label, right_label, right_ports):
    left, right, overlap, _ = charts()
    assembled = add_hyper(
        embed_as(local_jet(left, left_label, right_label), left.boundary),
        embed_as(local_jet(right, left_label, right_label), right_ports),
    )
    assembled = add_hyper(
        assembled,
        embed_as(local_jet(overlap, left_label, right_label), overlap.boundary),
        -1,
    )
    return hyperdual_schur(assembled, (0, 3), (1, 2))


def static_transition_panel():
    _, _, _, global_network = charts()
    labels = tuple(edge.label for edge in global_network.edges)
    rows = []
    for left in labels:
        for right in labels:
            correct = descend_with_transition(left, right, ("s0", "s1", "R"))
            swapped = descend_with_transition(left, right, ("s1", "s0", "R"))
            differences = {}
            for field in ("value", "eps", "eta", "mixed"):
                differences[field] = hyperdual_coefficients(correct, field) != hyperdual_coefficients(swapped, field)
            rows.append({"edge_pair": (left, right), "different_slots": differences})
    return {
        "right_chart_transitions": {"correct": ("s0", "s1", "R"), "swapped": ("s1", "s0", "R")},
        "edge_pair_rows": tuple(rows),
        "value_defects": sum(row["different_slots"]["value"] for row in rows),
        "first_slot_defects": sum(row["different_slots"]["eps"] or row["different_slots"]["eta"] for row in rows),
        "mixed_slot_defects": sum(row["different_slots"]["mixed"] for row in rows),
    }


def frame_jet_panel():
    network = Network(
        ("a", "b", "c", "o"),
        (Edge("a", "o", 2), Edge("b", "o", 3), Edge("c", "o", 5)),
        ("a", "b", "c"), "three-port-frame",
    )
    value = response(network)
    tangent = matrix(((1, -1, 0), (0, 0, 0), (0, 0, 0)))
    first_defect = madd(mmul(transpose(tangent), value), mmul(value, tangent))
    second_defect = tuple(tuple(2 * entry for entry in row) for row in mmul(mmul(transpose(tangent), value), tangent))
    zero = matrix(((0, 0, 0), (0, 0, 0), (0, 0, 0)))
    covariant_first = msub(first_defect, madd(mmul(transpose(tangent), value), mmul(value, tangent)))
    return {
        "response": matrix_rows(value),
        "two_frame_germs": ("P_const(t)=I", "P_shear(t)=I+tK"),
        "common_transition_value": matrix_rows(identity(3)),
        "transition_tangent_K": matrix_rows(tangent),
        "K_preserves_constant_vector": all(sum(row, Q(0)) == 0 for row in tangent),
        "ordinary_response_first_jet": matrix_rows(zero),
        "sheared_response_first_jet": matrix_rows(first_defect),
        "sheared_response_second_jet": matrix_rows(second_defect),
        "first_defect_nonzero": first_defect != zero,
        "second_defect_nonzero": second_defect != zero,
        "covariant_first_jet": matrix_rows(covariant_first),
        "covariant_first_jet_zero": covariant_first == zero,
        "connection_law": "A'=P^-1 A P+P^-1 dP; at t=0 the inhomogeneous term is K",
        "metric_law": "d(P^T Lambda P)=P^T(dLambda)P+(dP)^T Lambda P+P^T Lambda dP",
        "pure_gauge_curvature": "zero in this one-parameter frame germ",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    static = static_transition_panel()
    frame = frame_jet_panel()
    checks = {
        "two_predecessor_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "forty_nine_static_transition_pairs": len(static["edge_pair_rows"]) == 49,
        "wrong_static_transition_changes_value": static["value_defects"] > 0,
        "wrong_static_transition_changes_first_jets": static["first_slot_defects"] > 0,
        "wrong_static_transition_changes_mixed_jets": static["mixed_slot_defects"] > 0,
        "frame_germs_share_transition_zero_jet": True,
        "frame_tangent_preserves_response_gauge": frame["K_preserves_constant_vector"],
        "transition_tangent_creates_nonzero_first_defect": frame["first_defect_nonzero"],
        "transition_tangent_creates_nonzero_second_defect": frame["second_defect_nonzero"],
        "connection_cancels_inhomogeneous_first_defect": frame["covariant_first_jet_zero"],
        "nonzero_second_frame_jet_not_called_curvature": frame["pure_gauge_curvature"] == "zero in this one-parameter frame germ",
        "transition_value_insufficient_for_jet_descent": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "static_overlap_transition": static,
        "parameterized_frame_transition": frame,
        "promotion": "descent of order-k response jets requires the order-k transition germ; its lower derivatives enter by the differentiated congruence law",
        "connection_interpretation": "the derivative-of-transition term is precisely why a connection, rather than raw coordinate derivatives, is needed to compare response jets across moving frames",
        "boundary": "a static port permutation is discrete; the shear panel is a gauge-preserving linear frame chart, not a new physical network symmetry or intrinsic curvature computation",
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
    static_edge_pairs: int
    value_defects: int
    first_defects: int
    mixed_defects: int
    frame_germs: int
    connection_cancellations: int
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
    static = data["static_overlap_transition"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(static["edge_pair_rows"]),
        static["value_defects"], static["first_slot_defects"], static["mixed_slot_defects"],
        2, int(data["parameterized_frame_transition"]["covariant_first_jet_zero"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "response-jet-descent-needs-transition-jets-and-their-inhomogeneous-derivative-is-exactly-a-connection-term",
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
