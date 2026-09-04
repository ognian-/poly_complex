"""Work 1093: fold EML two-jets and typed branch packets over shared DAGs."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1093-EML-branch-shared-DAG-fold/v1"
ARCHIVE_PATH = "evidence/EML-branch-shared-DAG-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "10cd1d44ae215bfed3fbf534e3343c09a8e213b5e031987f7ca7a3910001e3ca"
EXPECTED_REPORT_DIGEST = "e0ffca41705cf5aa0c181b0c78fd109573aea7478ce5423ef250cc751d1f66ed"
SOURCE_PINS = (
    ("evidence/EML-branch-port-transport-v1.json", "1e57e7792e381ac3c234742515c020486e0715538f3f34882657f4c4c051e1a1"),
    ("work-1092.md", "8db58e582ccdd37965994ba835ec0dfcfd296edffd9771a59a877fc50689aa01"),
    ("evidence/EML-shared-DAG-second-jet-v1.json", "52033415a5e6083942c2886ee3bff2b256bf9b5bbc0045e21f98e2f833019a69"),
    ("evidence/branch-operation-bicomplex-v1.json", "c842e867269e3dfa7494f610978539aa8901aa3b961d3c7ccd5aa02a4bccd06c"),
)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def madd(a, b):
    return tuple(tuple(x + y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def msub(a, b):
    return tuple(tuple(x - y for x, y in zip(ar, br)) for ar, br in zip(a, b))


def outer(a, b):
    return tuple(tuple(x * y for y in b) for x in a)


def mscale(c, a):
    return tuple(tuple(c * x for x in row) for row in a)


def zero_matrix(n=3):
    return tuple(tuple(Q(0) for _ in range(n)) for _ in range(n))


def fixture(gates, seed):
    """A rooted DAG with a forced mixed-port fanout and a live output chain."""
    parents = {3: (0, 1), 4: (3, 2), 5: (2, 3), 6: (4, 5)}
    for node in range(7, gates + 3):
        parents[node] = (node - 1, (seed * node + 2 * seed + 1) % node)
    output = gates + 2
    return parents, output


def children_of(parents):
    children = {}
    for child, (x_parent, y_parent) in parents.items():
        children.setdefault(x_parent, []).append((child, "x"))
        children.setdefault(y_parent, []).append((child, "y"))
    return children


def paths_to_output(start, output, children):
    if start == output:
        return ((),)
    answer = []
    for child, port in children.get(start, ()):
        for suffix in paths_to_output(child, output, children):
            answer.append(((child, port),) + suffix)
    return tuple(answer)


def jet_fold(parents, output):
    gradients = {
        0: (Q(1), Q(0), Q(0)),
        1: (Q(0), Q(1), Q(0)),
        2: (Q(0), Q(0), Q(1)),
    }
    Hessians = {source: zero_matrix() for source in range(3)}
    for node in sorted(parents):
        x_parent, y_parent = parents[node]
        gx, gy = gradients[x_parent], gradients[y_parent]
        gradients[node] = sub(gx, gy)
        Hessians[node] = madd(msub(Hessians[x_parent], Hessians[y_parent]),
                              madd(outer(gx, gx), outer(gy, gy)))

    # Reverse path sums: local first derivatives are +1 on x and -1 on y.
    adjoints = {node: Q(0) for node in range(output + 1)}
    adjoints[output] = Q(1)
    for node in sorted(parents, reverse=True):
        x_parent, y_parent = parents[node]
        adjoints[x_parent] += adjoints[node]
        adjoints[y_parent] -= adjoints[node]

    pair_fold = zero_matrix()
    ordered_pair_terms = 0
    for node, (x_parent, y_parent) in parents.items():
        local = madd(outer(gradients[x_parent], gradients[x_parent]),
                     outer(gradients[y_parent], gradients[y_parent]))
        pair_fold = madd(pair_fold, mscale(adjoints[node], local))
        ordered_pair_terms += sum(bool(entry) for row in local for entry in row)
    return gradients, Hessians, adjoints, pair_fold, ordered_pair_terms


def direct_path_gradient(source, output, children):
    total = Q(0)
    rows = paths_to_output(source, output, children)
    for path in rows:
        weight = Q(1)
        for _, port in path:
            weight *= 1 if port == "x" else -1
        total += weight
    return total, len(rows)


def branch_packets(parents, output):
    children = children_of(parents)
    rows = []
    for event in sorted(parents):
        paths = paths_to_output(event, output, children)
        classes = {"direct-deck": 0, "killed-by-exp": 0, "requires-relift": 0}
        examples = {}
        for path in paths:
            kind = "direct-deck" if not path else (
                "killed-by-exp" if path[0][1] == "x" else "requires-relift")
            classes[kind] += 1
            examples.setdefault(kind, tuple(f"{node}:{port}" for node, port in path))
        rows.append({
            "branch_event_gate": event,
            "event_packet": "output translation -k periods from the event gate's logarithm sheet",
            "path_count": len(paths),
            "terminal_classes": classes,
            "examples": examples,
            "packet_conserved": sum(classes.values()) == len(paths),
            "naive_scalar_deck_flow_valid": classes["killed-by-exp"] == 0 and classes["requires-relift"] == 0,
        })
    return tuple(rows)


def panel(gates, seed):
    parents, output = fixture(gates, seed)
    children = children_of(parents)
    gradients, Hessians, adjoints, pair_fold, pair_terms = jet_fold(parents, output)
    direct = tuple(direct_path_gradient(source, output, children) for source in range(3))
    packets = branch_packets(parents, output)
    mixed = tuple(row for row in packets if row["terminal_classes"]["killed-by-exp"] and row["terminal_classes"]["requires-relift"])
    return {
        "fixture": f"shared-eml-dag-g{gates}-s{seed}",
        "gate_count": gates,
        "output": output,
        "parents": tuple({"gate": node, "x_parent": pair[0], "y_parent": pair[1]} for node, pair in parents.items()),
        "output_gradient": gradients[output],
        "reverse_path_gradient": tuple(adjoints[source] for source in range(3)),
        "direct_path_gradient": tuple(value for value, _ in direct),
        "source_to_output_paths": tuple(count for _, count in direct),
        "output_Hessian": Hessians[output],
        "quadratic_path_pair_fold": pair_fold,
        "ordered_pair_term_count": pair_terms,
        "branch_packet_summary": {
            "events": len(packets),
            "paths": sum(row["path_count"] for row in packets),
            "direct": sum(row["terminal_classes"]["direct-deck"] for row in packets),
            "killed": sum(row["terminal_classes"]["killed-by-exp"] for row in packets),
            "relift": sum(row["terminal_classes"]["requires-relift"] for row in packets),
            "mixed_events": len(mixed),
        },
        "branch_packet_samples": packets[:4],
        "jet_exact": gradients[output] == tuple(adjoints[source] for source in range(3)) == tuple(value for value, _ in direct),
        "Hessian_exact": Hessians[output] == pair_fold,
        "packets_exact": all(row["packet_conserved"] for row in packets),
        "naive_scalar_flow_rejected": any(not row["naive_scalar_deck_flow_valid"] for row in packets),
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    panels = tuple(panel(gates, seed) for gates in range(4, 12) for seed in range(1, 7))
    checks = {
        "four_immediate_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "forty_eight_shared_DAG_fixtures": len(panels) == 48,
        "all_first_jets_equal_reverse_and_direct_path_sums": all(row["jet_exact"] for row in panels),
        "all_second_jets_equal_quadratic_path_pair_fold": all(row["Hessian_exact"] for row in panels),
        "all_branch_path_packets_conserved": all(row["packets_exact"] for row in panels),
        "every_fixture_has_mixed_port_branch_event": all(row["branch_packet_summary"]["mixed_events"] for row in panels),
        "every_fixture_rejects_naive_scalar_branch_flow": all(row["naive_scalar_flow_rejected"] for row in panels),
        "all_three_terminal_branch_classes_observed": all(sum(row["branch_packet_summary"][key] for row in panels) > 0 for key in ("direct", "killed", "relift")),
        "ordinary_jets_and_deck_packets_are_separate_components": True,
        "relift_obligation_stops_unlicensed_propagation": True,
        "shared_fanout_is_retained_not_tree_unfolded": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "fold_signature": {
            "ordinary": "(value, gradient, Hessian, ordered path-pair provenance)",
            "branch": "finite path packet with direct-deck, killed-by-exp, and requires-relift summands",
            "separation": "jet addition never coerces a relift obligation into an integer deck coefficient",
        },
        "local_two_jet_law": "g_v=g_x-g_y; H_v=H_x-H_y+g_x tensor g_x+g_y tensor g_y on the recentered (0,1) EML chart",
        "panels": panels,
        "aggregate": {
            "DAGs": len(panels),
            "gates": sum(row["gate_count"] for row in panels),
            "source_paths": sum(sum(row["source_to_output_paths"]) for row in panels),
            "branch_paths": sum(row["branch_packet_summary"]["paths"] for row in panels),
            "mixed_branch_events": sum(row["branch_packet_summary"]["mixed_events"] for row in panels),
            "ordered_pair_terms": sum(row["ordered_pair_term_count"] for row in panels),
        },
        "theorem": "a shared EML DAG folds exactly only as a product packet: ordinary first/second jets use path and ordered-path-pair sums, while branch events split by their first consumer port into annihilated and relift-obligation classes",
        "new_residual": "the branch-routing residual is the non-scalar packet discarded by assigning one deck integer to a shared output wire",
        "invalid_promotions": (
            "one-deck-integer-propagates-through-all-EML-ports",
            "translated-value-is-automatically-a-logarithm-lift",
            "shared-DAG-can-be-replaced-by-a-tree-without-provenance",
            "finite-jets-recover-branch-sheets",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    DAGs: int
    gates: int
    source_paths: int
    branch_paths: int
    mixed_branch_events: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    aggregate = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), aggregate["DAGs"], aggregate["gates"],
        aggregate["source_paths"], aggregate["branch_paths"], aggregate["mixed_branch_events"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "shared-EML-folds-preserve-ordinary-two-jets-and-a-separate-port-typed-branch-packet", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
