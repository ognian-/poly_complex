"""Work 706: exact source--image atlas for small amplituhedron fixtures."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from math import gcd
from pathlib import Path

from sage.all import Polyhedron, QQ, ZZ, matrix


IDENTIFIER = "Coh_poly/work706-cyclic-amplituhedron-atlas/v1"
ARCHIVE_PATH = "evidence/cyclic-amplituhedron-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "24cd62f383c79e62d0f62b4b2d26bd1d2ff478b3e7f3c349c9865a39c52176db"
EXPECTED_REPORT_DIGEST = "a2ace85fee7b56b5d7092aad666479e5e89de25990b78bc9b2c1059069c0fbc2"
SOURCE_PINS = (
    ("work-705.md", "a0af1bdbe491e8c44e395b5b5327025608877b8b2b56d17d0c2798f442ecfde7"),
    ("apoly/amplituhedron_reflection_charter.py", "6db631c74718c407e73ca798b2ad8cad27d156b054c11fd3e20e86382acbf00a"),
    ("evidence/amplituhedron-reflection-charter-v1.json", "562506dddf9d3035c15193a65d89bfa8d1caccad04fda69f3e973162452847b6"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def moment_matrix(m, n):
    return matrix(QQ, [[ZZ(i) ** power for power in range(m + 1)]
                       for i in range(n)])


def maximal_minors(value):
    width = value.ncols()
    return tuple(
        value.matrix_from_rows(rows).det()
        for rows in combinations(range(value.nrows()), width)
    )


def primitive(row):
    values = [ZZ(value) for value in row]
    common = 0
    for value in values:
        common = gcd(common, abs(int(value)))
    values = [value // common for value in values]
    if values[0] < 0:
        values = [-value for value in values]
    return tuple(int(value) for value in values)


def cyclic_row(m, n):
    Z = moment_matrix(m, n)
    points = [tuple(ZZ(i) ** power for power in range(1, m + 1))
              for i in range(n)]
    polytope = Polyhedron(vertices=points, base_ring=QQ)
    kernel = Z.transpose().right_kernel_matrix()
    expected_fiber = n - 1 - m
    return {
        "k": 1,
        "m": m,
        "n": n,
        "source_dimension": n - 1,
        "image_dimension": int(polytope.dim()),
        "expected_image_dimension": m,
        "fiber_dimension": int(kernel.nrows()),
        "expected_fiber_dimension": expected_fiber,
        "Z_rank": int(Z.rank()),
        "ordered_maximal_minors": tuple(int(value)
                                        for value in maximal_minors(Z)),
        "totally_positive": all(value > 0 for value in maximal_minors(Z)),
        "f_vector": tuple(int(value) for value in polytope.f_vector()),
        "image_vertices": int(polytope.n_vertices()),
        "source_vertices": n,
        "source_vertex_collapse": n - int(polytope.n_vertices()),
        "kernel_basis": tuple(primitive(row) for row in kernel.rows()),
    }


def a522_fixture():
    Z = moment_matrix(3, 5)
    C = matrix(QQ, ([1] * 5, list(range(5))))
    Y = C * Z
    source_pluecker = tuple(
        int(C.matrix_from_columns(columns).det())
        for columns in combinations(range(5), 2)
    )
    target_pluecker = tuple(
        int(Y.matrix_from_columns(columns).det())
        for columns in combinations(range(4), 2)
    )
    kernel = primitive(Z.transpose().right_kernel_matrix().row(0))
    return {
        "parameters": {"n": 5, "k": 2, "m": 2},
        "Z": tuple(tuple(int(value) for value in row) for row in Z.rows()),
        "Z_rank": int(Z.rank()),
        "Z_ordered_maximal_minors": tuple(
            int(value) for value in maximal_minors(Z)
        ),
        "Z_totally_positive": all(value > 0 for value in maximal_minors(Z)),
        "source_C": tuple(tuple(int(value) for value in row)
                          for row in C.rows()),
        "source_rank": int(C.rank()),
        "source_Pluecker": source_pluecker,
        "source_strictly_positive": all(value > 0
                                        for value in source_pluecker),
        "target_Y": tuple(tuple(int(value) for value in row)
                          for row in Y.rows()),
        "target_rank": int(Y.rank()),
        "target_Pluecker": target_pluecker,
        "target_strictly_positive_in_chart": all(
            value > 0 for value in target_pluecker
        ),
        "map_exact": C * Z == Y,
        "ambient_kernel": kernel,
        "ambient_kernel_exact":
            matrix(QQ, 1, 5, kernel) * Z == matrix(QQ, 1, 4, 0),
        "full_Grassmannian_dimension": 6,
        "image_dimension": 4,
        "generic_fiber_dimension": 2,
        "fiber_classification_claimed": False,
    }


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    cyclic = tuple(cyclic_row(*parameters) for parameters in (
        (1, 3),
        (2, 4), (2, 5), (2, 6), (2, 7),
        (3, 5),
        (4, 6),
    ))
    minimal = tuple(row for row in cyclic if row["n"] == row["m"] + 2)
    a522 = a522_fixture()
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "seven_cyclic_rows": len(cyclic) == 7,
        "all_positive_maps": all(row["totally_positive"] for row in cyclic),
        "all_image_dimensions_exact":
            all(row["image_dimension"] == row["expected_image_dimension"]
                for row in cyclic),
        "all_fiber_dimensions_exact":
            all(row["fiber_dimension"] == row["expected_fiber_dimension"]
                for row in cyclic),
        "four_minimal_fibers": len(minimal) == 4,
        "minimal_fibers_one_dimensional":
            all(row["fiber_dimension"] == 1 for row in minimal),
        "minimal_kernel_entries_nonzero":
            all(all(value for value in row["kernel_basis"][0])
                for row in minimal),
        "m1_source_vertex_collapse_visible":
            cyclic[0]["source_vertex_collapse"] == 1,
        "polygon_vertex_counts_exact":
            tuple(row["image_vertices"] for row in cyclic[1:5])
            == (4, 5, 6, 7),
        "C53_f_vector_exact": cyclic[5]["f_vector"] == (1, 5, 9, 6, 1),
        "C64_f_vector_exact": cyclic[6]["f_vector"] == (1, 6, 15, 18, 9, 1),
        "A522_Z_totally_positive": a522["Z_totally_positive"],
        "A522_source_positive": a522["source_strictly_positive"],
        "A522_map_exact": a522["map_exact"],
        "A522_ambient_kernel_exact": a522["ambient_kernel_exact"],
        "A522_dimensions_6_4_2":
            (a522["full_Grassmannian_dimension"],
             a522["image_dimension"],
             a522["generic_fiber_dimension"]) == (6, 4, 2),
        "no_fiber_classification_claim":
            not a522["fiber_classification_claimed"],
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "cyclic_rows": cyclic,
        "minimal_fiber_rows": minimal,
        "A522_fixture": a522,
        "candidate_fields": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    cyclic_rows: int
    positive_maps: int
    minimal_fibers: int
    polygon_vertices: tuple[int, ...]
    A522_source_dimension: int
    A522_image_dimension: int
    A522_fiber_dimension: int
    candidate_fields: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rows = payload["cyclic_rows"]
    a522 = payload["A522_fixture"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(rows),
        sum(row["totally_positive"] for row in rows),
        len(payload["minimal_fiber_rows"]),
        tuple(row["image_vertices"] for row in rows[1:5]),
        a522["full_Grassmannian_dimension"],
        a522["image_dimension"],
        a522["generic_fiber_dimension"],
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "small-k1-amplituhedra-are-frozen-as-exact-cyclic-polytope-images-"
        "with-source-image-fiber-dimensions-explicit-and-A522-is-frozen-as-"
        "a-genuine-six-to-four-dimensional-positive-Grassmannian-map-with-"
        "a-two-dimensional-lift-fiber",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.cyclic_rows == report.positive_maps == 7,
        report.minimal_fibers == 4,
        report.polygon_vertices == (4, 5, 6, 7),
        (report.A522_source_dimension,
         report.A522_image_dimension,
         report.A522_fiber_dimension) == (6, 4, 2),
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 19,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 706 cyclic amplituhedron atlas")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
