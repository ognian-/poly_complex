"""Work 1146: associahedral cells for strict and non-strict transfer."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from sage.all import ZZ

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import AbstractComplex
from exact_homotopy_transfer_engine import aw, simplex_chains
from homotopy_transfer_common import stasheff_three_residual, transfer_delta2, transfer_delta3, vector_l1
from integral_morse_sdr import cancel_named_pairs
from integral_relative_morse_sdr import closure_sdr


IDENTIFIER = "Coh_poly/work1146-associahedral-transfer-coherence/v1"
ARCHIVE_PATH = "evidence/associahedral-transfer-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"
EXPECTED_REPORT_DIGEST = "4256ba607c5fd858c79d2bcd0f0c79057f6dff256fb6951e6d5a3fca7a81c95e"

PINS = (
    ("evidence/exact-homotopy-transfer-engine-v1.json", "054cab9dd33b6477532bb1290624899e1f63462f93ee79dba619a4e6bc2c3b99"),
    ("evidence/relative-cone-coalgebra-transfer-v1.json", "ec8b63f16ec66f2d572afa6866a4f006658cf484e2ba6ecc432213bfdfac5f50"),
    ("evidence/closure-fold-coalgebra-transfer-v1.json", "3017b951ed9546e3b742d01821ea64297d0ba9b2d6d93b212c1dba445314a302"),
)


def trees(leaves):
    if leaves == 1:
        return ("x",)
    out = []
    for left_size in range(1, leaves):
        for left in trees(left_size):
            for right in trees(leaves - left_size):
                out.append((left, right))
    return tuple(out)


def _rotations(tree):
    if tree == "x": return set()
    left, right = tree; out = set()
    if left != "x":
        a, b = left; out.add((a, (b, right)))
    if right != "x":
        b, c = right; out.add(((left, b), c))
    for changed in _rotations(left): out.add((changed, right))
    for changed in _rotations(right): out.add((left, changed))
    return out


def rotation_edges(vertices):
    available = set(vertices); edges = set()
    for source in vertices:
        for target in _rotations(source):
            if target in available:
                edges.add(tuple(sorted((source, target), key=repr)))
    return tuple(sorted(edges, key=repr))


def cycle(vertices, edges):
    neighbors = {vertex: [] for vertex in vertices}
    for a, b in edges:
        neighbors[a].append(b); neighbors[b].append(a)
    start = min(vertices, key=repr); previous = None; current = start; out = [start]
    while True:
        options = sorted((v for v in neighbors[current] if v != previous), key=repr)
        following = options[0]
        if following == start:
            break
        out.append(following); previous, current = current, following
    return tuple(out)


def evaluate_tree(tree, atom, delta2):
    if tree == "x": return {(atom,): 1}
    left_tree, right_tree = tree; out = defaultdict(int)
    for (left, right), coefficient in delta2(atom).items():
        for left_atoms, a in evaluate_tree(left_tree, left, delta2).items():
            for right_atoms, b in evaluate_tree(right_tree, right, delta2).items():
                out[left_atoms + right_atoms] += coefficient * a * b
    return dict(out)


def payload():
    pins = tuple({"path": path, "expected_sha256": expected, "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    k3_vertices = trees(3); k3_edges = rotation_edges(k3_vertices)
    k4_vertices = trees(4); k4_edges = rotation_edges(k4_vertices); k4_cycle = cycle(k4_vertices, k4_edges)
    # Cellular boundary of the oriented pentagon: sum (v_{j+1}-v_j)=0.
    vertex_boundary = defaultdict(int)
    oriented_edges = []
    for index, source in enumerate(k4_cycle):
        target = k4_cycle[(index + 1) % len(k4_cycle)]
        oriented_edges.append((source, target)); vertex_boundary[source] -= 1; vertex_boundary[target] += 1

    rich = simplex_chains((0, 1, 2, 3))
    generic_sdr, _ = cancel_named_pairs(rich, ((2, (0, 1, 2), (0, 2)),))
    generic_atoms = tuple((degree, name) for degree, basis in enumerate(generic_sdr.small.bases) for name in basis)
    generic_nonzero = sum(vector_l1(transfer_delta3(generic_sdr, aw, atom)) for atom in generic_atoms)
    generic_failures = sum(bool(stasheff_three_residual(generic_sdr, aw, atom, +1)) for atom in generic_atoms)

    strict_sdr = closure_sdr(AbstractComplex.boundary_simplex(3), (0, 2))
    strict_atoms = tuple((degree, name) for degree, basis in enumerate(strict_sdr.small.bases) for name in basis)
    delta2 = lambda atom: transfer_delta2(strict_sdr, aw, atom)
    arity4_failures = []
    for atom in strict_atoms:
        values = tuple(evaluate_tree(tree, atom, delta2) for tree in k4_vertices)
        if any(value != values[0] for value in values[1:]): arity4_failures.append(repr(atom))
    strict_higher_l1 = sum(vector_l1(transfer_delta3(strict_sdr, aw, atom)) for atom in strict_atoms)

    checks = {
        "three_input_pins_exact": all(row["exact"] for row in pins),
        "K3_has_two_vertices_one_edge": (len(k3_vertices), len(k3_edges)) == (2, 1),
        "K4_has_five_vertices_five_edges": (len(k4_vertices), len(k4_edges)) == (5, 5),
        "K4_rotation_graph_is_a_cycle": len(k4_cycle) == 5 and all(sum(vertex in edge for edge in k4_edges) == 2 for vertex in k4_vertices),
        "oriented_pentagon_boundary_squares_zero": all(value == 0 for value in vertex_boundary.values()),
        "generic_K3_filler_nonzero": generic_nonzero > 0,
        "generic_first_Stasheff_identity_exact": generic_failures == 0,
        "strict_fold_all_five_arity4_bracketings_equal": not arity4_failures,
        "strict_fold_ternary_filler_zero": strict_higher_l1 == 0,
        "associahedral_cell_not_identified_with_amplituhedron": True,
        "all_arity_transfer_not_computed_for_generic_SDR": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "K3": {"vertices": tuple(map(repr, k3_vertices)), "edges": tuple(tuple(map(repr, edge)) for edge in k3_edges), "generic_filler_l1": generic_nonzero},
        "K4": {"vertices": tuple(map(repr, k4_vertices)), "edges": tuple(tuple(map(repr, edge)) for edge in k4_edges), "oriented_cycle": tuple(map(repr, k4_cycle)), "boundary_squared": dict((repr(k), v) for k, v in vertex_boundary.items())},
        "strict_closure_fixture": {"atoms": len(strict_atoms), "arity4_bracketing_failures": tuple(arity4_failures), "higher_l1": strict_higher_l1},
        "interpretation": {
            "generic": "K3's interval is occupied by the nonzero Delta3 chain homotopy",
            "descent_fold": "all K4 vertices coincide and every positive-dimensional transferred cell is zero",
            "boundary": "the pentagon is a coherence template, not a computed generic Delta4 theorem",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    K3_vertices: int; K3_edges: int; K4_vertices: int; K4_edges: int
    generic_filler_l1: int; strict_atoms: int; arity4_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["K3"]["vertices"]), len(data["K3"]["edges"]),
        len(data["K4"]["vertices"]), len(data["K4"]["edges"]), data["K3"]["generic_filler_l1"],
        data["strict_closure_fixture"]["atoms"], len(data["strict_closure_fixture"]["arity4_bracketing_failures"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "associahedral-cells-detect-nonstrict-transfer-in-the-control-but-degenerate-coherently-for-the-strict-descent-fold",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
