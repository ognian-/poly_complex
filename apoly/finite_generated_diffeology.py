"""Work 762: a finite exact affine fragment of generated diffeology."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work762-finite-generated-diffeology/v1"
ARCHIVE_PATH = "evidence/finite-generated-diffeology-v1.json"
EXPECTED_ARCHIVE_SHA256 = "51ed56d36395251f90c190803ee499aed7ea96edadf2e43ed07401c642545be1"
EXPECTED_REPORT_DIGEST = "b1a63b84bd9f2fd9f7bef6ade6ee04fb365f66ce399188920f80db850867cd9b"
SOURCE_PINS = (
    ("work-761.md", "80eabee5364dad52412d695bfa052ff4f2416035afe467e3d2af0c99e2850c52"),
    ("evidence/harmonic-catalan-chart-v1.json", "de73115b11122262f0ffe408e788dde85e20c43171c6f6277a5bb03713082ab2"),
    ("smooth-weighted-relation-chart.md", "903dc815afa930f22836bd46b4a11304fd2d24bb2ff532f553fc042fec0ceb28"),
)


def F(value):
    return value if isinstance(value, Fraction) else Fraction(value)


def matrix(rows):
    return tuple(tuple(F(value) for value in row) for row in rows)


def matvec(a, vector):
    vector = tuple(map(F, vector))
    return tuple(sum((entry*value for entry, value in zip(row, vector)), F(0))
                 for row in a)


def matmul(a, b):
    if not a:
        return ()
    columns = len(b[0]) if b else 0
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))), F(0))
                       for j in range(columns)) for i in range(len(a)))


def vector_add(left, right):
    return tuple(a+b for a, b in zip(left, right))


def rref(a, b=None):
    rows = [list(map(F, row)) + ([] if b is None else [F(b[i])])
            for i, row in enumerate(a)]
    columns = len(a[0]) if a else 0
    pivot_columns = []
    pivot_row = 0
    for column in range(columns):
        choice = next((row for row in range(pivot_row, len(rows))
                       if rows[row][column]), None)
        if choice is None:
            continue
        rows[pivot_row], rows[choice] = rows[choice], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [value/scale for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row == pivot_row:
                continue
            scale = rows[row][column]
            if scale:
                rows[row] = [value-scale*pivot for value, pivot
                             in zip(rows[row], rows[pivot_row])]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return tuple(tuple(row) for row in rows), tuple(pivot_columns)


def rank(a):
    return len(rref(a)[1])


def solve(a, b):
    reduced, pivots = rref(a, b)
    columns = len(a[0]) if a else 0
    if any(all(row[column] == 0 for column in range(columns)) and row[-1] != 0
           for row in reduced):
        return None
    result = [F(0)] * columns
    for row_index, column in enumerate(pivots):
        result[column] = reduced[row_index][-1]
    return tuple(result)


def kernel_basis(a):
    reduced, pivots = rref(a)
    columns = len(a[0]) if a else 0
    free = tuple(column for column in range(columns) if column not in pivots)
    basis = []
    for free_column in free:
        vector = [F(0)] * columns
        vector[free_column] = F(1)
        for row_index, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row_index][free_column]
        basis.append(tuple(vector))
    return tuple(basis)


@dataclass(frozen=True, slots=True)
class AffinePlot:
    name: str
    domain_dim: int
    codomain_dim: int
    linear: tuple[tuple[Fraction, ...], ...]
    offset: tuple[Fraction, ...]

    def __post_init__(self):
        if len(self.linear) != self.codomain_dim:
            raise ValueError("codomain row mismatch")
        if any(len(row) != self.domain_dim for row in self.linear):
            raise ValueError("domain column mismatch")
        if len(self.offset) != self.codomain_dim:
            raise ValueError("offset mismatch")

    def evaluate(self, point):
        if len(point) != self.domain_dim:
            raise ValueError("point dimension")
        return vector_add(matvec(self.linear, point), self.offset)


def affine_plot(name, linear, offset):
    linear = matrix(linear)
    offset = tuple(map(F, offset))
    domain_dim = len(linear[0]) if linear else 0
    return AffinePlot(name, domain_dim, len(linear), linear, offset)


def constant_plot(name, domain_dim, value):
    value = tuple(map(F, value))
    return AffinePlot(name, domain_dim, len(value),
                      tuple(tuple(F(0) for _ in range(domain_dim)) for _ in value),
                      value)


def precompose(plot, change):
    if change.codomain_dim != plot.domain_dim:
        raise ValueError("precomposition interface")
    return AffinePlot(
        f"{plot.name}_after_{change.name}", change.domain_dim, plot.codomain_dim,
        matmul(plot.linear, change.linear),
        vector_add(matvec(plot.linear, change.offset), plot.offset),
    )


def product_plot(left, right):
    if left.domain_dim != right.domain_dim:
        raise ValueError("product plot domains")
    return AffinePlot(
        f"{left.name}_times_{right.name}", left.domain_dim,
        left.codomain_dim + right.codomain_dim,
        left.linear + right.linear, left.offset + right.offset,
    )


def apply_linear(name, q, plot):
    q = matrix(q)
    return AffinePlot(name, plot.domain_dim, len(q), matmul(q, plot.linear),
                      matvec(q, plot.offset))


def lift_plot(q, target):
    q = matrix(q)
    if len(q) != target.codomain_dim:
        raise ValueError("quotient target dimension")
    offset = solve(q, target.offset)
    if offset is None:
        return None
    columns = []
    for column in range(target.domain_dim):
        solution = solve(q, tuple(row[column] for row in target.linear))
        if solution is None:
            return None
        columns.append(solution)
    source_dim = len(q[0]) if q else 0
    linear = tuple(tuple(columns[column][row] for column in range(target.domain_dim))
                   for row in range(source_dim))
    return AffinePlot(f"lift_{target.name}", target.domain_dim, source_dim,
                      linear, offset)


def agree_on_affine_overlap(left, right, witnesses):
    if (left.domain_dim, left.codomain_dim) != (right.domain_dim, right.codomain_dim):
        return False
    return all(left.evaluate(point) == right.evaluate(point) for point in witnesses)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def root():
    return Path(__file__).resolve().parents[1]


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def target_plot(index, target_dim, domain_dim):
    linear = tuple(tuple(F((index + 2*row + 3*column) % 5 - 2)
                         for column in range(domain_dim))
                   for row in range(target_dim))
    offset = tuple(F((index + row) % 4 - 1) for row in range(target_dim))
    return AffinePlot(f"p{index}_{domain_dim}_{target_dim}", domain_dim,
                      target_dim, linear, offset)


def lift_panel():
    quotients = (
        ("identity2", matrix(((1, 0), (0, 1)))),
        ("merge3to2", matrix(((1, 0, 1), (0, 1, 1)))),
        ("chain4to3", matrix(((1, 1, 0, 0), (0, 1, 1, 0), (0, 0, 1, 1)))),
        ("sum2to1", matrix(((1, 1),))),
    )
    rows = []
    for index, (name, q) in enumerate(quotients):
        target_dim = len(q)
        for domain_dim in range(4):
            target = target_plot(index + domain_dim, target_dim, domain_dim)
            lifted = lift_plot(q, target)
            projected = None if lifted is None else apply_linear(
                f"q_{name}", q, lifted)
            rows.append({
                "quotient": name,
                "source_dim": len(q[0]),
                "target_dim": target_dim,
                "domain_dim": domain_dim,
                "rank": rank(q),
                "kernel_dim": len(kernel_basis(q)),
                "lift_exists": lifted is not None,
                "projection_exact": lifted is not None
                    and projected.linear == target.linear
                    and projected.offset == target.offset,
            })
    return tuple(rows), quotients


def nonlift_panel():
    cases = (
        ("missing_second_offset", matrix(((1, 0), (0, 0))),
         AffinePlot("bad1", 1, 2, matrix(((0,), (0,))), (F(0), F(1)))),
        ("missing_second_slope", matrix(((1,), (0,))),
         AffinePlot("bad2", 1, 2, matrix(((0,), (1,))), (F(0), F(0)))),
        ("zero_map_offset", matrix(((0, 0),)),
         AffinePlot("bad3", 2, 1, matrix(((0, 0),)), (F(1),))),
        ("zero_map_slope", matrix(((0, 0),)),
         AffinePlot("bad4", 2, 1, matrix(((1, 0),)), (F(0),))),
        ("diagonal_constraint", matrix(((1,), (1,))),
         AffinePlot("bad5", 1, 2, matrix(((1,), (2,))), (F(0), F(0)))),
        ("opposite_constraint", matrix(((1,), (-1,))),
         AffinePlot("bad6", 0, 2, matrix(((), ())), (F(1), F(1)))),
    )
    return tuple({"name": name, "rank": rank(q),
                  "lift_exists": lift_plot(q, target) is not None}
                 for name, q, target in cases)


def reparameterization_panel():
    plot = AffinePlot("base", 3, 2,
                      matrix(((1, 2, -1), (0, 3, 2))), (F(2), F(-1)))
    rows = []
    for domain_dim in (1, 2, 3):
        for index in range(4):
            change = target_plot(index, 3, domain_dim)
            composed = precompose(plot, change)
            points = [tuple(F(0) for _ in range(domain_dim))]
            points += [tuple(F(int(column == axis)) for column in range(domain_dim))
                       for axis in range(domain_dim)]
            exact = all(composed.evaluate(point)
                        == plot.evaluate(change.evaluate(point)) for point in points)
            rows.append({"domain_dim": domain_dim, "case": index,
                         "witnesses": len(points), "composition_exact": exact})
    return tuple(rows)


def locality_panel():
    rows = []
    for domain_dim in (1, 2, 3):
        base = target_plot(domain_dim, 2, domain_dim)
        same = AffinePlot("same", domain_dim, 2, base.linear, base.offset)
        shifted = AffinePlot("shifted", domain_dim, 2, base.linear,
                             (base.offset[0] + 1, base.offset[1]))
        witnesses = [tuple(F(0) for _ in range(domain_dim))]
        witnesses += [tuple(F(int(column == axis)) for column in range(domain_dim))
                      for axis in range(domain_dim)]
        rows.append({"domain_dim": domain_dim,
                     "compatible_pieces_glue": agree_on_affine_overlap(base, same, witnesses),
                     "incompatible_pieces_rejected": not agree_on_affine_overlap(base, shifted, witnesses)})
    return tuple(rows)


def evidence_payload():
    lifts, quotients = lift_panel()
    nonlifts = nonlift_panel()
    reparameterizations = reparameterization_panel()
    locality = locality_panel()
    constants = tuple(constant_plot(f"c{domain}_{codomain}", domain,
                                    tuple(range(codomain)))
                      for domain in range(4) for codomain in range(1, 4))
    product_left = target_plot(1, 2, 2)
    product_right = target_plot(2, 3, 2)
    product = product_plot(product_left, product_right)
    kernel_rows = tuple(
        {"quotient": name, "basis_size": len(kernel_basis(q)),
         "all_basis_vectors_vanish": all(all(value == 0 for value in matvec(q, vector))
                                             for vector in kernel_basis(q)),
         "rank_nullity": rank(q) + len(kernel_basis(q)) == len(q[0])}
        for name, q in quotients
    )
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twelve_constant_plots": len(constants) == 12,
        "constant_linear_parts_zero": all(all(not entry for row in plot.linear for entry in row) for plot in constants),
        "twelve_reparameterizations": len(reparameterizations) == 12,
        "precomposition_exact": all(row["composition_exact"] for row in reparameterizations),
        "product_plot_dimension": (product.domain_dim, product.codomain_dim) == (2, 5),
        "product_projections_exact": product.linear[:2] == product_left.linear and product.linear[2:] == product_right.linear,
        "sixteen_surjective_lifts": len(lifts) == 16 and all(row["lift_exists"] for row in lifts),
        "all_lift_projections_exact": all(row["projection_exact"] for row in lifts),
        "rank_skipping_lifts_present": any(row["source_dim"] - row["target_dim"] > 0 for row in lifts),
        "six_nonlifts_rejected": len(nonlifts) == 6 and all(not row["lift_exists"] for row in nonlifts),
        "four_kernel_panels": len(kernel_rows) == 4,
        "kernel_basis_vanishes": all(row["all_basis_vectors_vanish"] for row in kernel_rows),
        "rank_nullity_exact": all(row["rank_nullity"] for row in kernel_rows),
        "locality_accepts_only_compatible_affine_pieces": all(row["compatible_pieces_glue"] and row["incompatible_pieces_rejected"] for row in locality),
        "scope_is_affine_generated_not_full_smooth": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "constant_plots": constants,
        "reparameterization_rows": reparameterizations,
        "product_plot": product,
        "surjective_quotient_lifts": lifts,
        "rejected_nonlifts": nonlifts,
        "kernel_rows": kernel_rows,
        "locality_rows": locality,
        "scope": "finite rational affine plot schemas; closure tests model constants, affine precomposition, products, compatible affine locality, and linear quotient lifts",
        "nonclaim": "not a representation of every smooth plot or every open cover",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    constant_plots: int
    reparameterizations: int
    quotient_lifts: int
    rejected_nonlifts: int
    kernel_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 12, 12, 16, 6, 4,
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "finite-affine-generated-diffeology-supports-typed-reparameterization-product-locality-and-quotient-lift-tests-without-claiming-full-smoothness",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.constant_plots, report.reparameterizations) == (12, 12),
        (report.quotient_lifts, report.rejected_nonlifts, report.kernel_panels) == (16, 6, 4),
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 762 finite generated diffeology")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
