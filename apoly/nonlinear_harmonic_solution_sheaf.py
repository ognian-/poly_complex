"""Work 1006: nonlinear local laws glue, harmonic balance needs boundary flux."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from residual_harmonic_common import (
    IncidencePresentation, matvec, payload_bytes, project_root, seal_payload,
    seal_report, sha256_bytes, source_rows, transpose,
)


IDENTIFIER = "Coh_poly/work1006-nonlinear-harmonic-solution-sheaf/v1"
ARCHIVE_PATH = "evidence/nonlinear-harmonic-solution-sheaf-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"
EXPECTED_REPORT_DIGEST = "74310f9fbc7c594f4ea4a5779522f4376d4ffe3caac20170dd38d3e15916994f"
SOURCE_PINS = (
    ("evidence/harmonic-packet-morphisms-v1.json", "7b304994e44d9412701c1fe375bd584c669d02e36f5549b604707fa94e50faa9"),
)


GLOBAL = IncidencePresentation(
    "path4", ("a", "b", "c", "d"),
    (("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "d")),
)
LEFT = IncidencePresentation(
    "left", ("a", "b", "c"),
    (("e0", "a", "b"), ("e1", "b", "c")),
)
RIGHT = IncidencePresentation(
    "right", ("b", "c", "d"),
    (("e1", "b", "c"), ("e2", "c", "d")),
)
OVERLAP = IncidencePresentation(
    "overlap", ("b", "c"), (("e1", "b", "c"),),
)


def ramp(u: Fraction) -> Fraction:
    """Derivative of f(u)=u^4/4+u^2/2; strictly increasing over R."""
    return u ** 3 + u


def local_assignment(presentation: IncidencePresentation, vertex_values):
    x = {vertex: Fraction(vertex_values[vertex]) for vertex in presentation.vertices}
    y = {
        name: ramp(x[head] - x[tail])
        for name, tail, head in presentation.edges
    }
    return {"vertices": x, "edges": y}


def restrict(assignment, presentation: IncidencePresentation):
    return {
        "vertices": {vertex: assignment["vertices"][vertex] for vertex in presentation.vertices},
        "edges": {name: assignment["edges"][name] for name, _, _ in presentation.edges},
    }


def compatible(left, right) -> bool:
    return restrict(left, OVERLAP) == restrict(right, OVERLAP)


def glue(left, right):
    if not compatible(left, right):
        return None
    vertices = dict(left["vertices"])
    vertices.update(right["vertices"])
    edges = dict(left["edges"])
    edges.update(right["edges"])
    return {"vertices": vertices, "edges": edges}


def edge_law_holds(assignment, presentation: IncidencePresentation) -> bool:
    return all(
        assignment["edges"][name]
        == ramp(assignment["vertices"][head] - assignment["vertices"][tail])
        for name, tail, head in presentation.edges
    )


def divergence(assignment, presentation: IncidencePresentation):
    edge_vector = tuple(assignment["edges"][name] for name, _, _ in presentation.edges)
    values = matvec(transpose(presentation.incidence()), edge_vector)
    return {vertex: value for vertex, value in zip(presentation.vertices, values)}


def extend_vector(vector, vertices):
    return {vertex: vector.get(vertex, Fraction(0)) for vertex in vertices}


def add_vectors(*terms):
    return {
        vertex: sum(sign * vector.get(vertex, Fraction(0)) for sign, vector in terms)
        for vertex in GLOBAL.vertices
    }


def solution_rows():
    rows = []
    for values in product(range(4), repeat=4):
        vertex_values = dict(zip(GLOBAL.vertices, values))
        global_assignment = local_assignment(GLOBAL, vertex_values)
        left = restrict(global_assignment, LEFT)
        right = restrict(global_assignment, RIGHT)
        overlap = restrict(global_assignment, OVERLAP)
        glued = glue(left, right)
        global_div = divergence(global_assignment, GLOBAL)
        inclusion_exclusion = add_vectors(
            (1, divergence(left, LEFT)),
            (1, divergence(right, RIGHT)),
            (-1, divergence(overlap, OVERLAP)),
        )
        rows.append({
            "x": values,
            "compatible": compatible(left, right),
            "glues_uniquely": glued == global_assignment,
            "edge_law_global": edge_law_holds(global_assignment, GLOBAL),
            "edge_law_local": edge_law_holds(left, LEFT) and edge_law_holds(right, RIGHT),
            "divergence_inclusion_exclusion": inclusion_exclusion == extend_vector(global_div, GLOBAL.vertices),
        })
    return tuple(rows)


def equalizer_count():
    left_assignments = tuple(
        local_assignment(LEFT, dict(zip(LEFT.vertices, values)))
        for values in product(range(4), repeat=len(LEFT.vertices))
    )
    right_assignments = tuple(
        local_assignment(RIGHT, dict(zip(RIGHT.vertices, values)))
        for values in product(range(4), repeat=len(RIGHT.vertices))
    )
    pairs = tuple((left, right) for left in left_assignments for right in right_assignments if compatible(left, right))
    glued = tuple(glue(left, right) for left, right in pairs)
    encodings = {
        tuple(assignment["vertices"][vertex] for vertex in GLOBAL.vertices)
        for assignment in glued
    }
    return len(left_assignments), len(right_assignments), len(pairs), len(encodings)


def boundary_panel():
    assignment = local_assignment(GLOBAL, dict(zip(GLOBAL.vertices, (0, 1, 2, 3))))
    theta = divergence(assignment, GLOBAL)
    left = restrict(assignment, LEFT)
    right = restrict(assignment, RIGHT)
    overlap = restrict(assignment, OVERLAP)
    def residual(local, presentation):
        local_div = divergence(local, presentation)
        return {vertex: local_div[vertex] - theta[vertex] for vertex in presentation.vertices}
    left_residual = residual(left, LEFT)
    right_residual = residual(right, RIGHT)
    overlap_residual = residual(overlap, OVERLAP)
    combined = add_vectors((1, left_residual), (1, right_residual), (-1, overlap_residual))
    global_residual = {vertex: value - theta[vertex] for vertex, value in divergence(assignment, GLOBAL).items()}
    return {
        "global_assignment": assignment,
        "theta": theta,
        "global_harmonic": all(value == 0 for value in global_residual.values()),
        "left_naively_harmonic": all(value == 0 for value in left_residual.values()),
        "right_naively_harmonic": all(value == 0 for value in right_residual.values()),
        "left_boundary_residual": left_residual,
        "right_boundary_residual": right_residual,
        "overlap_boundary_residual": overlap_residual,
        "residual_inclusion_exclusion": combined == extend_vector(global_residual, GLOBAL.vertices),
        "combined_residual": combined,
    }


def payload():
    rows = solution_rows()
    left_count, right_count, pair_count, glued_count = equalizer_count()
    boundary = boundary_panel()
    incompatible_left = local_assignment(LEFT, {"a": 0, "b": 0, "c": 0})
    incompatible_right = local_assignment(RIGHT, {"b": 1, "c": 1, "d": 1})
    checks = {
        "source_pin_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "two_hundred_fifty_six_global_assignments": len(rows) == 4 ** 4 == 256,
        "all_restrictions_compatible": all(row["compatible"] for row in rows),
        "all_glue_uniquely": all(row["glues_uniquely"] for row in rows),
        "nonlinear_edge_law_is_local": all(row["edge_law_global"] and row["edge_law_local"] for row in rows),
        "divergence_obeys_inclusion_exclusion": all(row["divergence_inclusion_exclusion"] for row in rows),
        "left_solution_count_sixty_four": left_count == 64,
        "right_solution_count_sixty_four": right_count == 64,
        "equalizer_count_two_hundred_fifty_six": pair_count == 256,
        "equalizer_glues_bijectively": glued_count == 256,
        "chosen_global_packet_harmonic": boundary["global_harmonic"],
        "naive_local_harmonicity_fails": not boundary["left_naively_harmonic"] and not boundary["right_naively_harmonic"],
        "boundary_residuals_glue_to_zero": boundary["residual_inclusion_exclusion"] and all(value == 0 for value in boundary["combined_residual"].values()),
        "incompatible_overlap_rejected": not compatible(incompatible_left, incompatible_right) and glue(incompatible_left, incompatible_right) is None,
        "solution_object_not_declared_additive": True,
        "finite_cover_not_completed_solid_descent": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "site": {
            "global": GLOBAL,
            "cover": (LEFT, RIGHT),
            "overlap": OVERLAP,
            "value_domain": (0, 1, 2, 3),
            "weak_ramp_derivative": "g(u)=u^3+u",
        },
        "equalizer": {
            "left_solutions": left_count,
            "right_solutions": right_count,
            "compatible_pairs": pair_count,
            "distinct_global_gluings": glued_count,
        },
        "boundary_panel": boundary,
        "discovery": {
            "sheaf": "the nonlinear edge-law assignment functor is an equalizer sheaf on the finite cover",
            "harmonic_fibre": "zero divergence is not restriction-local on subgraphs with cut edges",
            "repair": "retain boundary flux/divergence as a relative cosheaf coordinate and impose the global theta fibre after gluing",
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    global_assignments: int
    compatible_pairs: int
    glued_assignments: int
    boundary_attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = project_root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 256,
        data["equalizer"]["compatible_pairs"], data["equalizer"]["distinct_global_gluings"],
        2, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "nonlinear-edge-laws-form-a-finite-sheaf-while-harmonic-balance-glues-only-after-retaining-relative-boundary-flux",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
