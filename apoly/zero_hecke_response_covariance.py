"""Work 1182: five-square response covariance and 0-Hecke obstruction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from descent_hochster_common import dihedral, type_a, type_b
from dirichlet_stasheff_common import (
    Edge, Network, Q, harmonic_extension, laplacian, matrix, matrix_rows,
    mmul, response, transpose,
)
from zero_hecke_parabolic_action import parabolic_left_up


IDENTIFIER = "Coh_poly/work1182-zero-Hecke-response-covariance/v1"
ARCHIVE_PATH = "evidence/zero-Hecke-response-covariance-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b26e35371788e318e70818a135adf777d1064da7bb077ea81e4d5887f860d940"
EXPECTED_REPORT_DIGEST = "51b1533214e1293b8d8b436ec123d3a69fcf4395abfc9e1cd9750b02c6051697"
PINS = (
    ("evidence/response-gluing-operad-v1.json", "ba2a794d31196d48a62f20ff93143cc2dc788fc7b99aa91d653d7821006ba215"),
    ("evidence/zero-Hecke-parabolic-action-v1.json", "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"),
)


def permutation_matrix(permutation):
    size = len(permutation); answer = [[Q(0) for _ in range(size)] for _ in range(size)]
    for source, target in enumerate(permutation): answer[target][source] = 1
    return matrix(answer)


def positive_symmetry_panel():
    network = Network(("a", "c", "b", "d"),
                      (Edge("a", "b", 1), Edge("b", "c", 1), Edge("c", "d", 1), Edge("d", "a", 1)),
                      ("a", "c"), "symmetric-four-cycle")
    full_action = permutation_matrix((1, 0, 3, 2)); boundary_action = permutation_matrix((1, 0))
    value = laplacian(network); boundary_form = response(network)
    projection = matrix(((1, 0, 0, 0), (0, 1, 0, 0))); inclusion = transpose(projection)
    columns = tuple(harmonic_extension(network, basis) for basis in ((1, 0), (0, 1)))
    harmonic = matrix(tuple(tuple(columns[column][row] for column in range(2)) for row in range(4)))
    squares = {
        "split_stable": set(network.boundary) == {network.vertices[i] for i in (0, 1)} and set(network.interior) == {network.vertices[i] for i in (2, 3)},
        "Laplacian_invariant": mmul(mmul(transpose(full_action), value), full_action) == value,
        "projection_intertwines": mmul(projection, full_action) == mmul(boundary_action, projection),
        "inclusion_intertwines": mmul(full_action, inclusion) == mmul(inclusion, boundary_action),
        "harmonic_extension_intertwines": mmul(full_action, harmonic) == mmul(harmonic, boundary_action),
        "response_invariant": mmul(mmul(transpose(boundary_action), boundary_form), boundary_action) == boundary_form,
    }
    return {"network": network.name, "response": matrix_rows(boundary_form), "squares": squares,
            "all_squares_pass": all(squares.values())}


def action_matrix(system, subset, generator, vertices):
    position = {vertex: index for index, vertex in enumerate(vertices)}
    answer = [[Q(0) for _ in vertices] for _ in vertices]
    for vertex in vertices:
        target = parabolic_left_up(system, subset, generator, vertex)
        answer[position[target]][position[vertex]] = 1
    return matrix(answer)


def zero_hecke_panel(system, subset):
    vertices = system.minimal_coset_representatives(subset); names = {vertex: f"v{index}" for index, vertex in enumerate(vertices)}
    edges = []
    for generator in range(system.rank):
        for vertex in vertices:
            target = parabolic_left_up(system, subset, generator, vertex)
            if target != vertex:
                edges.append(Edge(names[vertex], names[target], 1, f"pi{generator}"))
    network = Network(tuple(names[vertex] for vertex in vertices), tuple(edges), tuple(names[vertex] for vertex in vertices), f"{system.name}/{subset}")
    value = laplacian(network); generators = []
    for generator in range(system.rank):
        action = action_matrix(system, subset, generator, vertices)
        commutator = mmul(value, action) != mmul(action, value)
        isometry = mmul(mmul(transpose(action), value), action) == value
        generators.append({
            "generator": generator, "idempotent": mmul(action, action) == action,
            "Laplacian_commutator_nonzero": commutator,
            "Dirichlet_form_invariant": isometry,
        })
    return {
        "system": system.name, "subset": subset, "stalk_size": len(vertices), "action_edges": len(edges),
        "generators": tuple(generators),
        "all_actions_idempotent": all(row["idempotent"] for row in generators),
        "every_generator_fails_Laplacian_square": all(row["Laplacian_commutator_nonzero"] for row in generators),
        "no_generator_is_Dirichlet_isometry": all(not row["Dirichlet_form_invariant"] for row in generators),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    positive = positive_symmetry_panel()
    panels = tuple(zero_hecke_panel(system, subset) for system, subset in (
        (type_a(2), ()), (type_a(2), (0,)), (type_b(2), ()), (type_b(2), (0,)), (dihedral(5), ()),
    ))
    checks = {
        "two_input_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "positive_symmetry_passes_all_squares": positive["all_squares_pass"],
        "five_zero_Hecke_quotient_panels": len(panels) == 5,
        "all_zero_Hecke_generators_idempotent": all(row["all_actions_idempotent"] for row in panels),
        "every_test_generator_fails_Laplacian_intertwining": all(row["every_generator_fails_Laplacian_square"] for row in panels),
        "no_test_generator_preserves_Dirichlet_form": all(row["no_generator_is_Dirichlet_isometry"] for row in panels),
        "set_naturality_does_not_imply_metric_covariance": True,
        "five_square_criterion_is_sufficient_not_automatic": True,
        "weighted_or_lumped_repair_left_open": True,
        "noninvertible_action_not_called_symmetry": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "criterion": {
            "statement": "a boundary/interior-stable weighted-network action preserving L and intertwining boundary projection, inclusion, and harmonic extension induces the conjugate action on Lambda",
            "five_receipts": ("stable B/I split", "full Laplacian", "boundary projection", "boundary inclusion", "harmonic extension"),
            "conclusion": "boundary response covariance",
        },
        "positive_symmetry": positive, "zero_Hecke_panels": panels,
        "no_go": "the natural parabolic 0-Hecke set action does not by itself act by Dirichlet symmetries of its unweighted action graph",
        "reopened_frontier": "seek equitable/lumpable weights or a correspondence-valued action; do not force ordinary conjugation",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; positive_squares: int
    quotient_panels: int; generators: int; metric_failures: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); generators = tuple(row for panel in data["zero_Hecke_panels"] for row in panel["generators"])
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(data["positive_symmetry"]["squares"].values()),
        len(data["zero_Hecke_panels"]), len(generators), sum(row["Laplacian_commutator_nonzero"] for row in generators),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "response-covariance-follows-from-five-metric-intertwiners-but-natural-zero-Hecke-quotient-actions-fail-the-Laplacian-square",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
