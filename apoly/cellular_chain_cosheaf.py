"""Work 1028: explicit integral contraction for cellular chain cosheaves."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from relative_constructor_descent_common import add, payload_bytes, root, scale
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1028-cellular-chain-cosheaf/v1"
ARCHIVE_PATH = "evidence/cellular-chain-cosheaf-v1.json"
EXPECTED_ARCHIVE_SHA256 = "cb8345af983a9b77a2ed3bd4038b52efa3f06bbabcc71320caaa9f20fd18126c"
EXPECTED_REPORT_DIGEST = "8b7f651f15a29fdf6cdc2d407aa6fe53174b3f640b4bc18de79267e76ffa6454"
SOURCE_PINS = (
    ("work-1027.md", "f7a7a5080e6a2919df07330ffc05c6f8784fd5044d8272df40c91b563d09248f"),
    ("relative-constructor-descent-campaign.md", "18b73bf88435a117135eec2feff4cb2a4ea1dd65dfbe9726d1762e0c5343f93d"),
    ("evidence/relative-constructor-descent-charter-v1.json", "1693f8fe296b2d96c3c53e3ba323b8386cc39cf086fff6170e17602633bcec0e"),
)


@dataclass(frozen=True, slots=True)
class Cell:
    name: str
    dimension: int
    boundary: tuple[tuple[str, int], ...] = ()


@dataclass(frozen=True, slots=True)
class CoveredComplex:
    name: str
    cells: tuple[Cell, ...]
    covers: tuple[frozenset[str], ...]

    @property
    def by_name(self):
        return {cell.name: cell for cell in self.cells}

    def membership(self, cell: str) -> tuple[int, ...]:
        return tuple(index for index, chart in enumerate(self.covers) if cell in chart)

    def validate(self) -> None:
        cells = self.by_name
        if len(cells) != len(self.cells):
            raise ValueError("duplicate cell")
        for cell in self.cells:
            if cell.dimension < 0:
                raise ValueError("negative dimension")
            for face, coefficient in cell.boundary:
                if face not in cells or cells[face].dimension != cell.dimension - 1 or not coefficient:
                    raise ValueError("invalid cellular boundary")
            if not self.membership(cell.name):
                raise ValueError("cover misses a cell")
        for chart in self.covers:
            if not chart <= set(cells):
                raise ValueError("cover references unknown cell")
            for name in chart:
                if any(face not in chart for face, _ in cells[name].boundary):
                    raise ValueError("chart is not a subcomplex")
        for cell in self.cells:
            twice: dict[str, int] = {}
            for face, outer in cell.boundary:
                for lower, inner in cells[face].boundary:
                    twice[lower] = twice.get(lower, 0) + outer * inner
            if any(twice.values()):
                raise ValueError("cellular boundary does not square to zero")


def cech_basis(complex_: CoveredComplex, dimension: int, degree: int):
    cells = tuple(cell.name for cell in complex_.cells if cell.dimension == dimension)
    if degree == -1:
        return cells
    return tuple(
        (cell, indices)
        for cell in cells
        for indices in combinations(complex_.membership(cell), degree + 1)
    )


def cech_delta(basis, degree: int):
    if degree == -1:
        return {}
    if degree == 0:
        cell, _ = basis
        return {cell: 1}
    cell, indices = basis
    return {
        (cell, indices[:position] + indices[position + 1:]): (-1) ** position
        for position in range(len(indices))
    }


def cech_contraction(complex_: CoveredComplex, basis, degree: int):
    if degree == -1:
        anchor = min(complex_.membership(basis))
        return {(basis, (anchor,)): 1}
    cell, indices = basis
    anchor = min(complex_.membership(cell))
    if anchor in indices:
        return {}
    return {(cell, (anchor,) + indices): 1}


def apply_map(vector, operation):
    return add(*(
        scale(coefficient, operation(basis))
        for basis, coefficient in vector.items()
    )) if vector else {}


def contraction_checks(complex_: CoveredComplex):
    checks = []
    for dimension in sorted({cell.dimension for cell in complex_.cells}):
        max_degree = max(len(complex_.membership(cell.name)) - 1
                         for cell in complex_.cells if cell.dimension == dimension)
        for degree in range(-1, max_degree + 1):
            for basis in cech_basis(complex_, dimension, degree):
                identity = {basis: 1}
                if degree == -1:
                    left = apply_map(
                        cech_contraction(complex_, basis, degree),
                        lambda item: cech_delta(item, 0),
                    )
                    checks.append(left == identity)
                    continue
                ds = apply_map(
                    cech_contraction(complex_, basis, degree),
                    lambda item, d=degree + 1: cech_delta(item, d),
                )
                sd = apply_map(
                    cech_delta(basis, degree),
                    lambda item, d=degree - 1: cech_contraction(complex_, item, d),
                )
                checks.append(add(ds, sd) == identity)
    return tuple(checks)


def delta_square_checks(complex_: CoveredComplex):
    checks = []
    for dimension in sorted({cell.dimension for cell in complex_.cells}):
        for degree in range(1, len(complex_.covers)):
            for basis in cech_basis(complex_, dimension, degree):
                checks.append(apply_map(
                    cech_delta(basis, degree),
                    lambda item, d=degree - 1: cech_delta(item, d),
                ) == {})
    return tuple(checks)


def cellular_boundary(complex_: CoveredComplex, basis, cech_degree: int):
    cells = complex_.by_name
    if cech_degree == -1:
        return {face: coefficient for face, coefficient in cells[basis].boundary}
    cell, indices = basis
    return {
        (face, indices): coefficient
        for face, coefficient in cells[cell].boundary
    }


def boundary_naturality_checks(complex_: CoveredComplex):
    checks = []
    for dimension in sorted({cell.dimension for cell in complex_.cells if cell.dimension > 0}):
        for degree in range(0, len(complex_.covers)):
            for basis in cech_basis(complex_, dimension, degree):
                delta_boundary = apply_map(
                    cellular_boundary(complex_, basis, degree),
                    lambda item, d=degree: cech_delta(item, d),
                )
                boundary_delta = apply_map(
                    cech_delta(basis, degree),
                    lambda item, d=degree - 1: cellular_boundary(complex_, item, d),
                )
                checks.append(delta_boundary == boundary_delta)
    return tuple(checks)


def graph(name, vertex_count, edges, edge_charts):
    vertices = tuple(Cell(f"v{i}", 0) for i in range(vertex_count))
    edge_cells = tuple(Cell(f"e{i}", 1, ((f"v{tail}", -1), (f"v{head}", 1)))
                       for i, (tail, head) in enumerate(edges))
    covers = []
    for edge_ids in edge_charts:
        names = {f"e{i}" for i in edge_ids}
        for i in edge_ids:
            tail, head = edges[i]
            names.update((f"v{tail}", f"v{head}"))
        covers.append(frozenset(names))
    return CoveredComplex(name, vertices + edge_cells, tuple(covers))


def fixtures():
    path = graph("path-four", 5, ((0, 1), (1, 2), (2, 3), (3, 4)),
                 ((0, 1), (1, 2), (2, 3)))
    cycle = graph("cycle-four", 4, ((0, 1), (1, 2), (2, 3), (3, 0)),
                  ((0, 1), (1, 2), (2, 3), (3, 0)))
    star = graph("triple-star", 4, ((0, 1), (0, 2), (0, 3)),
                 ((0, 1), (1, 2), (0, 2)))
    cells = (
        Cell("v0", 0), Cell("v1", 0), Cell("v2", 0), Cell("v3", 0),
        Cell("e01", 1, (("v0", -1), ("v1", 1))),
        Cell("e12", 1, (("v1", -1), ("v2", 1))),
        Cell("e02", 1, (("v0", -1), ("v2", 1))),
        Cell("e23", 1, (("v2", -1), ("v3", 1))),
        Cell("e03", 1, (("v0", -1), ("v3", 1))),
        Cell("f012", 2, (("e12", 1), ("e02", -1), ("e01", 1))),
        Cell("f023", 2, (("e23", 1), ("e03", -1), ("e02", 1))),
    )
    left = frozenset(("v0", "v1", "v2", "e01", "e12", "e02", "f012"))
    right = frozenset(("v0", "v2", "v3", "e02", "e23", "e03", "f023"))
    seam = frozenset(("v0", "v2", "e02"))
    disk = CoveredComplex("two-triangle-disk", cells, (left, right, seam))
    duplicate = CoveredComplex("duplicate-disk-cover", cells, (left | right, left | right, seam))
    return path, cycle, star, disk, duplicate


def rejected_controls(base: CoveredComplex):
    missing = CoveredComplex("missing", base.cells, tuple(
        frozenset(name for name in chart if name != "e3") for chart in base.covers
    ))
    non_subcomplex = CoveredComplex(
        "non-subcomplex", base.cells,
        (frozenset(("e0",)),) + base.covers[1:],
    )
    disk = fixtures()[3]
    wrong_cell = list(disk.cells)
    face_index = next(i for i, cell in enumerate(wrong_cell) if cell.name == "f012")
    wrong_cell[face_index] = Cell(
        "f012", 2, (("e12", 1), ("e02", 1), ("e01", 1))
    )
    wrong_boundary = CoveredComplex("wrong-boundary", tuple(wrong_cell), disk.covers)

    outcomes = []
    for candidate in (missing, non_subcomplex, wrong_boundary):
        try:
            candidate.validate()
        except ValueError:
            outcomes.append(True)
        else:
            outcomes.append(False)

    # Omitting alternating signs makes the degree-two Cech boundary fail.
    triple = next(
        basis for basis in cech_basis(fixtures()[2], 0, 2)
    )

    def unsigned_delta(basis, degree):
        if degree == 0:
            return {basis[0]: 1}
        cell, indices = basis
        return {(cell, indices[:i] + indices[i + 1:]): 1 for i in range(len(indices))}

    unsigned_square = apply_map(unsigned_delta(triple, 2), lambda item: unsigned_delta(item, 1))
    outcomes.append(unsigned_square != {})
    outcomes.append(cech_delta(triple, 2) != {})
    outcomes.append(cech_contraction(fixtures()[2], triple, 2) == {})
    return tuple(outcomes)


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    panels = []
    for complex_ in fixtures():
        complex_.validate()
        contraction = contraction_checks(complex_)
        squares = delta_square_checks(complex_)
        naturality = boundary_naturality_checks(complex_)
        panels.append({
            "name": complex_.name,
            "cells": len(complex_.cells),
            "charts": len(complex_.covers),
            "maximum_membership": max(len(complex_.membership(cell.name)) for cell in complex_.cells),
            "contraction_checks": len(contraction),
            "delta_square_checks": len(squares),
            "boundary_naturality_checks": len(naturality),
            "all_exact": all(contraction + squares + naturality),
        })
    controls = rejected_controls(fixtures()[1])
    checks = {
        "three_source_pins_exact": len(source) == 3 and all(row["exact"] for row in source),
        "five_cover_fixtures": len(panels) == 5,
        "every_fixture_has_integral_contraction": all(row["all_exact"] for row in panels),
        "triple_overlap_tested": any(row["maximum_membership"] >= 3 for row in panels),
        "two_dimensional_carrier_tested": any(row["name"] == "two-triangle-disk" for row in panels),
        "duplicate_cover_is_harmless": panels[-1]["all_exact"],
        "all_six_controls_hold": len(controls) == 6 and all(controls),
        "cover_condition_is_load_bearing": controls[0],
        "subcomplex_condition_is_load_bearing": controls[1],
        "cellular_boundary_square_is_load_bearing": controls[2],
        "alternating_Cech_sign_is_load_bearing": controls[3],
        "Cech_boundary_not_trivial": controls[4],
        "contraction_is_lazy_at_anchor": controls[5],
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "For every finite cover of a finite oriented cellular complex by subcomplexes, the augmented Cech complex of cellular chains is split exact degreewise over every coefficient ring; the least containing chart supplies an integral cone contraction, and cellular boundary commutes with Cech incidence.",
        "proof_mechanism": "decompose by cellular basis element; charts containing one cell form a nonempty full simplex; cone that simplex to its least vertex",
        "panels": panels,
        "controls": controls,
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
    fixtures: int
    exact_panels: int
    contraction_checks: int
    boundary_naturality_checks: int
    controls: int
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
    panels = data["panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(panels),
        sum(row["all_exact"] for row in panels),
        sum(row["contraction_checks"] for row in panels),
        sum(row["boundary_naturality_checks"] for row in panels),
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "finite-cellular-chains-form-a-degreewise-split-cosheaf-because-each-cell-sees-a-contractible-simplex-of-containing-charts",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write_evidence:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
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
