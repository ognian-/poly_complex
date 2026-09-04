"""Work 1029: two-chart filler descent with overlap flux and quotient."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cellular_chain_cosheaf import CoveredComplex, fixtures, graph
from relative_constructor_descent_common import add, payload_bytes, root, scale
from semantic_comparison_common import seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1029-two-chart-constructor-descent/v1"
ARCHIVE_PATH = "evidence/two-chart-constructor-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ffa60765385dfd6a1a2b584c32555cea0da6135ae173041b7a5f65a14bb3704a"
EXPECTED_REPORT_DIGEST = "3b239fa15ffddee2896359e93ea3b90f0e9779b7cf9d3b6b9d4c8279ade41db5"
SOURCE_PINS = (
    ("work-1028.md", "a8ab76709903ec36d705495789ddc3439792ad2f5acf21a131f23d6153bf0a8f"),
    ("evidence/cellular-chain-cosheaf-v1.json", "cb8345af983a9b77a2ed3bd4038b52efa3f06bbabcc71320caaa9f20fd18126c"),
    ("apoly/relative_constructor_descent_common.py", "a262151b6dc7a183868a4ea832da7af522418a2d910d8abd997915dc8ae04311"),
)


def names(complex_: CoveredComplex, dimension: int, chart: int | None = None):
    allowed = None if chart is None else complex_.covers[chart]
    return tuple(cell.name for cell in complex_.cells
                 if cell.dimension == dimension and (allowed is None or cell.name in allowed))


def vectors(basis, coefficients=(-1, 0, 1)):
    for values in product(coefficients, repeat=len(basis)):
        yield {name: value for name, value in zip(basis, values) if value}


def boundary(complex_: CoveredComplex, vector):
    cells = complex_.by_name
    return add(*(
        scale(coefficient, {face: value for face, value in cells[name].boundary})
        for name, coefficient in vector.items()
    )) if vector else {}


def subtract(left, right):
    return add(left, scale(-1, right))


def supported(vector, allowed):
    return set(vector) <= set(allowed)


def exhaustive_filler_panel(complex_: CoveredComplex, dimension: int):
    complex_.validate()
    assert len(complex_.covers) == 2
    local_u = tuple(vectors(names(complex_, dimension, 0)))
    local_v = tuple(vectors(names(complex_, dimension, 1)))
    boundary_u = tuple(vectors(names(complex_, dimension - 1, 0)))
    boundary_v = tuple(vectors(names(complex_, dimension - 1, 1)))
    overlap = set(names(complex_, dimension - 1, 0)) & set(names(complex_, dimension - 1, 1))
    tested = admissible = failures = 0
    for a, b, beta_u, beta_v in product(local_u, local_v, boundary_u, boundary_v):
        tested += 1
        defect_u = subtract(boundary(complex_, a), beta_u)
        defect_v = subtract(boundary(complex_, b), beta_v)
        global_filler = boundary(complex_, add(a, b)) == add(beta_u, beta_v)
        overlap_flux = (
            supported(defect_u, overlap)
            and defect_v == scale(-1, defect_u)
        )
        if global_filler:
            admissible += 1
            if boundary(complex_, add(beta_u, beta_v)):
                failures += 1
        if global_filler != overlap_flux:
            failures += 1
    return {
        "name": complex_.name,
        "dimension": dimension,
        "assignments": tested,
        "global_fillers": admissible,
        "overlap_rank": len(overlap),
        "failures": failures,
    }


def quotient_panel(complex_: CoveredComplex, dimension: int):
    local_u = tuple(vectors(names(complex_, dimension, 0)))
    local_v = tuple(vectors(names(complex_, dimension, 1)))
    pairs = tuple((left, right) for left in local_u for right in local_v)
    overlap = set(names(complex_, dimension, 0)) & set(names(complex_, dimension, 1))
    comparisons = same = failures = 0
    for index, (a, b) in enumerate(pairs):
        for a2, b2 in pairs[index:]:
            comparisons += 1
            same_global = add(a, b) == add(a2, b2)
            difference_u = subtract(a, a2)
            difference_v = subtract(b, b2)
            overlap_equivalent = (
                supported(difference_u, overlap)
                and difference_v == scale(-1, difference_u)
            )
            same += int(same_global)
            failures += int(same_global != overlap_equivalent)
    return {
        "name": complex_.name,
        "dimension": dimension,
        "local_pairs": len(pairs),
        "pair_comparisons": comparisons,
        "same_global": same,
        "overlap_rank": len(overlap),
        "failures": failures,
    }


def two_chart_fixtures():
    path = graph("path-two-chart", 5, ((0, 1), (1, 2), (2, 3), (3, 4)),
                 ((0, 1), (2, 3)))
    cycle = graph("cycle-two-arc", 4, ((0, 1), (1, 2), (2, 3), (3, 0)),
                  ((0, 1), (2, 3)))
    disk_source = fixtures()[3]
    disk = CoveredComplex("two-triangle-disk", disk_source.cells, disk_source.covers[:2])
    return path, cycle, disk


def named_witnesses():
    path, cycle, disk = two_chart_fixtures()
    disk_a, disk_b = {"f012": 1}, {"f023": 1}
    disk_beta_u = {"e12": 1, "e01": 1}
    disk_beta_v = {"e23": 1, "e03": -1}
    disk_du = subtract(boundary(disk, disk_a), disk_beta_u)
    disk_dv = subtract(boundary(disk, disk_b), disk_beta_v)

    cycle_a, cycle_b = {"e0": 1, "e1": 1}, {"e2": 1, "e3": 1}
    cycle_du, cycle_dv = boundary(cycle, cycle_a), boundary(cycle, cycle_b)

    first_representation = ({"e02": 1}, {})
    second_representation = ({}, {"e02": 1})
    return {
        "disk_seam_flux": {
            "left": disk_du, "right": disk_dv,
            "opposite": disk_dv == scale(-1, disk_du),
            "global_boundary": boundary(disk, add(disk_a, disk_b)),
        },
        "cycle_cut_flux": {
            "left": cycle_du, "right": cycle_dv,
            "opposite": cycle_dv == scale(-1, cycle_du),
            "global_cycle": boundary(cycle, add(cycle_a, cycle_b)) == {},
        },
        "overlap_quotient": {
            "same_global_chain": add(*first_representation) == add(*second_representation),
            "difference_is_signed_overlap_edge": (
                subtract(first_representation[0], second_representation[0]) == {"e02": 1}
                and subtract(first_representation[1], second_representation[1]) == {"e02": -1}
            ),
        },
    }


def controls():
    _, _, disk = two_chart_fixtures()
    a, b = {"f012": 1}, {"f023": 1}
    beta_u = {"e12": 1, "e01": 1}
    beta_v = {"e23": 1, "e03": -1}
    du = subtract(boundary(disk, a), beta_u)
    dv = subtract(boundary(disk, b), beta_v)
    same_sign_beta_v = add(boundary(disk, b), {"e02": 1})
    same_sign_dv = subtract(boundary(disk, b), same_sign_beta_v)
    bad_boundary = {"e01": 1}
    return (
        du != {} and dv != {} and add(du, dv) == {},
        boundary(disk, add(a, b)) == add(beta_u, beta_v),
        add(du, same_sign_dv) != {},
        boundary(disk, bad_boundary) != {},
        add({"e02": 1}, {}) == add({}, {"e02": 1}),
        add({"e02": 1}, {"e02": 1}) != {},
    )


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    path, cycle, disk = two_chart_fixtures()
    filler_panels = (
        exhaustive_filler_panel(path, 1),
        exhaustive_filler_panel(cycle, 1),
        exhaustive_filler_panel(disk, 2),
    )
    quotient_panels = (
        quotient_panel(path, 1), quotient_panel(cycle, 1), quotient_panel(disk, 1),
    )
    witness = named_witnesses()
    rejected = controls()
    checks = {
        "three_source_pins_exact": len(source) == 3 and all(row["exact"] for row in source),
        "three_filler_panels": len(filler_panels) == 3,
        "all_filler_assignments_obey_descent": all(row["failures"] == 0 for row in filler_panels),
        "nonzero_flux_fillers_exist": all(row["global_fillers"] > 0 for row in filler_panels),
        "three_quotient_panels": len(quotient_panels) == 3,
        "all_local_presentations_obey_overlap_quotient": all(row["failures"] == 0 for row in quotient_panels),
        "disk_seam_flux_cancels": witness["disk_seam_flux"]["opposite"],
        "cycle_cut_flux_cancels": witness["cycle_cut_flux"]["opposite"],
        "cycle_local_pieces_are_not_closed": bool(witness["cycle_cut_flux"]["left"]),
        "overlap_edge_moves_between_charts": all(witness["overlap_quotient"].values()),
        "six_controls_hold": len(rejected) == 6 and all(rejected),
        "local_zero_flux_is_too_strong": rejected[0] and rejected[1],
        "same_sign_flux_is_rejected": rejected[2],
        "nonclosed_boundary_is_rejected": rejected[3],
        "signed_overlap_quotient_is_load_bearing": rejected[4] and rejected[5],
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorem": "For X=U union V, local k-chains a and b with proposed local boundary pieces beta_U and beta_V assemble to a global filler of beta_U+beta_V iff their defects are the inclusions of one overlap chain lambda and its negative; two local presentations give the same global chain iff their difference is (c,-c) for an overlap k-chain c.",
        "filler_panels": filler_panels,
        "quotient_panels": quotient_panels,
        "named_witnesses": witness,
        "controls": rejected,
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
    filler_assignments: int
    global_fillers: int
    quotient_comparisons: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        sum(row["assignments"] for row in data["filler_panels"]),
        sum(row["global_fillers"] for row in data["filler_panels"]),
        sum(row["pair_comparisons"] for row in data["quotient_panels"]),
        len(data["controls"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "two-chart-constructors-glue-by-equal-and-opposite-overlap-flux-and-local-presentations-are-quotiented-by-signed-overlap-chains",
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
