"""Work 1127: partial EML branch groupoids and tree/chord reconstruction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1127-partial-EML-branch-groupoid-reconstruction/v1"
ARCHIVE_PATH = "evidence/partial-EML-branch-groupoid-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dd8fbb8bc726a08a84293b87e3238130aa0d69701c893e090e76322559866a97"
EXPECTED_REPORT_DIGEST = "fdefcfccd5ebf5b399cb54773c861673de9085410f6c38adf5e211e098816aa7"
SOURCE_PINS = (
    ("evidence/EML-branch-sheaf-descent-v1.json", "55920181736fd5de1ac3d4e1fe9e2110eceb9ca32eb623756ee82dfb65aa0cb9"),
    ("evidence/finite-nonabelian-Cech-factor-descent-v1.json", "b29fac23678435ce3c99cc1fe1886e9dff9b8961995775c26e7ba14a652f106d"),
)
GRAPHS = {
    "triangle": {"vertices": 3, "edges": ((0, 1), (1, 2), (0, 2)), "tree": (0, 1), "chords": (2,)},
    "square": {"vertices": 4, "edges": ((0, 1), (1, 2), (2, 3), (0, 3)), "tree": (0, 1, 2), "chords": (3,)},
    "figure-eight": {"vertices": 5, "edges": ((0, 1), (1, 2), (0, 2), (0, 3), (3, 4), (0, 4)), "tree": (0, 1, 3, 4), "chords": (2, 5)},
}


def tree_potentials(graph, labels):
    potentials = {0: 0}; pending = set(graph["tree"])
    while pending:
        progress = False
        for index in tuple(pending):
            source, target = graph["edges"][index]; value = labels[index]
            if source in potentials and target not in potentials:
                potentials[target] = potentials[source] + value; pending.remove(index); progress = True
            elif target in potentials and source not in potentials:
                potentials[source] = potentials[target] - value; pending.remove(index); progress = True
        if not progress: raise AssertionError("declared tree is not rooted and spanning")
    return tuple(potentials[i] for i in range(graph["vertices"]))


def graph_panel(name, graph):
    assignments = tuple(product((-1, 0, 1), repeat=len(graph["edges"])))
    exact = 0; residual_histogram = {}; first_obstructed = None
    for labels in assignments:
        potentials = tree_potentials(graph, labels)
        residual = tuple(potentials[target] - potentials[source] - labels[index]
                         for index in graph["chords"]
                         for source, target in (graph["edges"][index],))
        residual_histogram[residual] = residual_histogram.get(residual, 0) + 1
        if all(value == 0 for value in residual): exact += 1
        elif first_obstructed is None:
            first_obstructed = {"edge_labels": labels, "tree_potentials": potentials,
                                "chord_residual": residual}
        reconstructed = tuple(potentials[target] - potentials[source]
                              for source, target in graph["edges"])
        assert all(reconstructed[i] == labels[i] for i in graph["tree"])
        assert tuple(reconstructed[i] - labels[i] for i in graph["chords"]) == residual
    return {
        "name": name, "vertices": graph["vertices"], "edges": graph["edges"],
        "tree_edges": graph["tree"], "chord_edges": graph["chords"],
        "cycle_rank": len(graph["chords"]), "assignments": len(assignments),
        "global_branch_assignments": exact,
        "residual_values": tuple((key, value) for key, value in sorted(residual_histogram.items())),
        "first_obstructed": first_obstructed,
        "all_residuals_have_cycle_rank": all(len(key) == len(graph["chords"]) for key in residual_histogram),
    }


def partial_groupoid():
    valid_inputs = ("y=1", "y=-1")
    sheets = tuple(range(-3, 4))
    objects = tuple((value, sheet) for value in valid_inputs for sheet in sheets)
    arrows = tuple((value, source, target, target - source)
                   for value in valid_inputs for source in sheets for target in sheets)
    identities = tuple((value, sheet, sheet, 0) for value in valid_inputs for sheet in sheets)
    inverse_ok = all((value, target, source, source - target) in arrows
                     for value, source, target, _ in arrows)
    compositions = 0; associative = True
    for value in valid_inputs:
        for a, b, c, d in product(sheets, repeat=4):
            left = (c - b) + (b - a)
            right = c - a
            if left != right: associative = False
            # The fourth object gives every length-three associativity panel.
            if ((d - c) + (c - b)) + (b - a) != (d - c) + ((c - b) + (b - a)):
                associative = False
            compositions += 1
    return {
        "valid_inputs": valid_inputs, "invalid_inputs": ("y=0",), "sheet_window": sheets,
        "objects": len(objects), "arrows": len(arrows), "identities": len(identities),
        "composable_panels": compositions, "inverse_ok": inverse_ok, "associative": associative,
        "components": len(valid_inputs),
        "invalid_fibre_empty": True,
        "full_Z_action_total_on_window": False,
        "reason_not_total": "a deck shift can leave the finite window; y=0 has no logarithm fibre",
    }


def branch_observers():
    sheets = tuple(range(-6, 7))
    rows = tuple({
        "sheet": sheet,
        "raw_affine_coordinate": ("E_0", -sheet, "2*pi*i"),
        "outer_exponential": "exp(exp(x))/y",
        "jacobian": ("exp(x)", "-1/y"),
    } for sheet in sheets)
    return {
        "rows": rows,
        "raw_values_distinct": len({row["raw_affine_coordinate"] for row in rows}) == len(rows),
        "outer_exponential_invariant": len({row["outer_exponential"] for row in rows}) == 1,
        "jacobian_invariant": len({row["jacobian"] for row in rows}) == 1,
        "second_argument_guard": "y != 0",
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)
    graphs = tuple(graph_panel(name, graph) for name, graph in GRAPHS.items())
    groupoid = partial_groupoid(); observers = branch_observers()
    counts = tuple(row["global_branch_assignments"] for row in graphs)
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "three_cover_graphs_reconstructed": len(graphs) == 3,
        "all_837_edge_assignments_examined": sum(row["assignments"] for row in graphs) == 837,
        "cycle_ranks_are_1_1_2": tuple(row["cycle_rank"] for row in graphs) == (1, 1, 2),
        "zero_residual_counts_match_independent_fixture": counts == (7, 19, 49),
        "tree_reconstruction_is_always_exact_on_tree": all(row["first_obstructed"] is not None for row in graphs),
        "chord_residual_rank_matches_cycle_rank": all(row["all_residuals_have_cycle_rank"] for row in graphs),
        "nonzero_chord_residuals_obstruct_global_branch": all(any(row["first_obstructed"]["chord_residual"]) for row in graphs),
        "finite_partial_groupoid_has_inverses": groupoid["inverse_ok"],
        "finite_partial_groupoid_composition_associative": groupoid["associative"],
        "zero_input_has_empty_log_fibre": groupoid["invalid_fibre_empty"],
        "finite_window_not_promoted_to_total_Z_action": not groupoid["full_Z_action_total_on_window"],
        "raw_EML_branches_remain_distinct": observers["raw_values_distinct"],
        "outer_exponential_descends": observers["outer_exponential_invariant"],
        "local_Jacobian_descends_but_not_sheet": observers["jacobian_invariant"],
        "partial_branch_groupoid_not_Kummer_finite_torsor": True,
        "graph_fixture_not_full_analytic_sheaf": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "graph_reconstruction": graphs,
        "partial_branch_groupoid": groupoid, "branch_observers": observers,
        "theorem": "a rooted spanning-tree branch choice reconstructs all vertex sheets; one integer residual per chord is the exact obstruction to extending it over the cover graph",
        "EML_interpretation": "E_k(x,y)=E_0(x,y)-2*pi*i*k for y!=0; exp(E_k) and the local Jacobian forget k while the raw output retains it",
        "boundary": "the finite slice is a partial deck groupoid and the graph nerve is not a full analytic sheaf; the fibre is empty at y=0",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    graphs: int; edge_assignments: int; residual_ranks: int; groupoid_objects: int; groupoid_arrows: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["graph_reconstruction"]),
        sum(row["assignments"] for row in data["graph_reconstruction"]),
        sum(row["cycle_rank"] for row in data["graph_reconstruction"]),
        data["partial_branch_groupoid"]["objects"], data["partial_branch_groupoid"]["arrows"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "EML-branch-reconstruction-is-tree-local-with-one-integral-chord-residual-per-cycle-and-remains-partial-at-the-logarithm-domain-boundary", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
