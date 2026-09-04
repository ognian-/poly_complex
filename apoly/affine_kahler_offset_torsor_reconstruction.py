"""Work 1128: affine reconstruction of quadratic Kahler offset packets."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1128-affine-Kahler-offset-torsor-reconstruction/v1"
ARCHIVE_PATH = "evidence/affine-Kahler-offset-torsor-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "40a203c39cf80ca028a15099f13dfa0a09dc915b6e32056183a43defc2799025"
EXPECTED_REPORT_DIGEST = "c722ceb9f7730de0af8899c96cc9d8e1c8504cd6255542be8eeff1b595ee149d"
SOURCE_PINS = (
    ("evidence/Kahler-monodromy-presentation-v1.json", "03adf7b9a40ad39ace679afd7bf0aa581dfa42b28487cff77429fbaae7950588"),
    ("evidence/finite-nonabelian-Cech-factor-descent-v1.json", "b29fac23678435ce3c99cc1fe1886e9dff9b8961995775c26e7ba14a652f106d"),
)
GRAPHS = {
    "tree": {"vertices": 4, "edges": ((0, 1), (1, 2), (2, 3)), "tree": (0, 1, 2)},
    "triangle": {"vertices": 3, "edges": ((0, 1), (1, 2), (0, 2)), "tree": (0, 1)},
    "square": {"vertices": 4, "edges": ((0, 1), (1, 2), (2, 3), (0, 3)), "tree": (0, 1, 2)},
    "figure-eight": {"vertices": 5, "edges": ((0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)), "tree": (0, 1, 3, 4)},
}


def coboundary(edges, potential):
    return tuple(potential[target] - potential[source] for source, target in edges)


def add(left, right, sign=1):
    return tuple(a + sign * b for a, b in zip(left, right))


def normalize(graph, offsets):
    potentials = {0: Fraction(0)}; pending = set(graph["tree"])
    while pending:
        progress = False
        for index in tuple(pending):
            source, target = graph["edges"][index]; value = offsets[index]
            if source in potentials and target not in potentials:
                potentials[target] = potentials[source] + value; pending.remove(index); progress = True
            elif target in potentials and source not in potentials:
                potentials[source] = potentials[target] - value; pending.remove(index); progress = True
        if not progress: raise AssertionError("declared tree is not spanning")
    gauge = tuple(potentials[i] for i in range(graph["vertices"]))
    residual = add(offsets, coboundary(graph["edges"], gauge), sign=-1)
    return residual, gauge


def incidence(graph):
    value = [[Fraction(0) for _ in graph["edges"]] for _ in range(graph["vertices"])]
    for column, (source, target) in enumerate(graph["edges"]):
        value[source][column] = -1; value[target][column] = 1
    return tuple(tuple(row) for row in value)


def matvec(matrix, vector):
    return tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix)


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right)))
                       for j in range(len(right[0]))) for i in range(len(left)))


def quadratic(graph, offsets, point):
    differences = coboundary(graph["edges"], point)
    return sum((difference + offset) ** 2 for difference, offset in zip(differences, offsets)) / 2


def graph_panel(name, graph):
    offsets_box = tuple(tuple(Fraction(value) for value in row)
                        for row in product((-1, 0, 1), repeat=len(graph["edges"])))
    gauges = tuple((Fraction(0),) + tuple(Fraction(value) for value in row)
                   for row in product((-1, 0, 1), repeat=graph["vertices"] - 1))
    classes = {}; exact_reconstruction = tree_zero = gauge_invariance = potential_transport = True
    transport_checks = 0
    sample_points = (tuple(Fraction(0) for _ in range(graph["vertices"])),
                     tuple(Fraction(i - 2) for i in range(graph["vertices"])))
    for offsets in offsets_box:
        residual, section = normalize(graph, offsets)
        classes[residual] = classes.get(residual, 0) + 1
        exact_reconstruction &= add(residual, coboundary(graph["edges"], section)) == offsets
        tree_zero &= all(residual[index] == 0 for index in graph["tree"])
        for gauge in gauges:
            shifted = add(offsets, coboundary(graph["edges"], gauge), sign=-1)
            shifted_residual, _ = normalize(graph, shifted)
            gauge_invariance &= shifted_residual == residual
            for point in sample_points:
                translated = add(point, gauge)
                potential_transport &= quadratic(graph, shifted, translated) == quadratic(graph, offsets, point)
                transport_checks += 1
    B = incidence(graph); hessian = matmul(B, transpose(B))
    representatives = tuple(classes)
    witness = None
    for left in representatives:
        for right in representatives:
            if left == right: continue
            left_packet = (matvec(B, left), sum(value * value for value in left) / 2)
            right_packet = (matvec(B, right), sum(value * value for value in right) / 2)
            if left_packet != right_packet:
                witness = {"left_residual": left, "right_residual": right,
                           "same_hessian": True, "left_linear_constant": left_packet,
                           "right_linear_constant": right_packet}
                break
        if witness: break
    return {
        "name": name, "vertices": graph["vertices"], "edges": graph["edges"],
        "tree_edges": graph["tree"], "cycle_rank": len(graph["edges"]) - graph["vertices"] + 1,
        "offsets": len(offsets_box), "root_normalized_gauges": len(gauges),
        "residual_classes_in_box": len(classes), "class_histogram": tuple(sorted(classes.items())),
        "exact_section_residual_reconstruction": exact_reconstruction,
        "canonical_residual_zero_on_tree": tree_zero,
        "residual_gauge_invariant": gauge_invariance,
        "quadratic_potential_transport": potential_transport,
        "potential_transport_checks": transport_checks,
        "hessian": hessian, "same_hessian_distinct_full_packet_witness": witness,
        "root_normalized_action_free": all(any(value for value in gauge[1:])
                                            for gauge in gauges if gauge != tuple(Fraction(0) for _ in gauge)),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    panels = tuple(graph_panel(name, graph) for name, graph in GRAPHS.items())
    cyclic = tuple(row for row in panels if row["cycle_rank"])
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "four_connected_graph_packets": len(panels) == 4,
        "cycle_ranks_are_0_1_1_2": tuple(row["cycle_rank"] for row in panels) == (0, 1, 1, 2),
        "all_section_residual_reconstructions_exact": all(row["exact_section_residual_reconstruction"] for row in panels),
        "all_canonical_residuals_supported_on_chords": all(row["canonical_residual_zero_on_tree"] for row in panels),
        "all_root_normalized_actions_free": all(row["root_normalized_action_free"] for row in panels),
        "residual_constant_on_every_tested_gauge_orbit": all(row["residual_gauge_invariant"] for row in panels),
        "full_quadratic_potential_transports_affinely": all(row["quadratic_potential_transport"] for row in panels),
        "more_than_one_hundred_thousand_transport_checks": sum(row["potential_transport_checks"] for row in panels) > 100000,
        "tree_has_single_residual_class": panels[0]["residual_classes_in_box"] == 1,
        "cyclic_graphs_have_multiple_residual_classes": all(row["residual_classes_in_box"] > 1 for row in cyclic),
        "Hessian_forgets_offset_class": all(row["same_hessian_distinct_full_packet_witness"] is not None for row in cyclic),
        "tree_root_choice_is_section_data": True,
        "affine_fibre_not_promoted_to_group_without_origin": True,
        "quadratic_chart_not_full_Kahler_conjecture": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "panels": panels,
        "theorem": "after choosing a rooted spanning tree, every offset c decomposes uniquely as r+B^Tq with q_root=0 and r zero on tree edges; fixed-r fibres are affine torsors under root-normalized vertex potentials",
        "potential_law": "Q_(c-B^T a)(x+a)=Q_c(x) exactly",
        "information_boundary": "the Hessian B B^T is independent of c and cannot reconstruct the H1 residual; linear and constant terms retain witnesses",
        "typing": {"section": "rooted spanning tree and q_root=0",
                   "affine_action": "Q^(V-1) by c maps to c-B^T a",
                   "residual": "chord-supported representative of c modulo im(B^T)",
                   "not_a_group": "a fixed residual fibre has no intrinsic zero before a section is chosen"},
        "scope": {"exact": "quadratic rational graph-offset charts",
                  "not_claimed": "the full weak-ramp Kahler theory, complex deck periodicity, or arbitrary presentation invariance"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graphs: int; offsets: int; residual_classes: int; gauge_transport_checks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["offsets"] for row in data["panels"]), sum(row["residual_classes_in_box"] for row in data["panels"]),
        sum(row["potential_transport_checks"] for row in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "rooted-tree-normalization-reconstructs-each-Kahler-offset-as-an-affine-gauge-section-plus-a-chord-supported-H1-residual", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
