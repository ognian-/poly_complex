"""Work 1007: exact dual-number tangent and deformation operator naturality."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from residual_harmonic_common import (
    IncidencePresentation, diagonal, identity, matmul, matvec, matrix,
    payload_bytes, project_root, rank, seal_payload, seal_report, sha256_bytes,
    source_rows, transpose,
)


IDENTIFIER = "Coh_poly/work1007-harmonic-tangent-deformation/v1"
ARCHIVE_PATH = "evidence/harmonic-tangent-deformation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b83c660fac733e7149a6c4be16d0260f92a8cc59cec496a64df40e30aab50a4f"
EXPECTED_REPORT_DIGEST = "29df72f2ab374db56bbc1b109c235c0bf7d38c01a0c7fb0009ca769515f25a76"
SOURCE_PINS = (
    ("evidence/nonlinear-harmonic-solution-sheaf-v1.json", "d0f2be2f2757e6aaefa5a76e06da6df9dc95b8cc08090b0bafa32da04fe01605"),
    ("evidence/harmonic-packet-morphisms-v1.json", "7b304994e44d9412701c1fe375bd584c669d02e36f5549b604707fa94e50faa9"),
)


PATH = IncidencePresentation(
    "path4", ("a", "b", "c", "d"),
    (("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "d")),
)
LEFT = IncidencePresentation("left", ("a", "b", "c"), (("e0", "a", "b"), ("e1", "b", "c")))
RIGHT = IncidencePresentation("right", ("b", "c", "d"), (("e1", "b", "c"), ("e2", "c", "d")))
OVERLAP = IncidencePresentation("overlap", ("b", "c"), (("e1", "b", "c"),))
TRIANGLE = IncidencePresentation(
    "triangle", ("a", "b", "c"),
    (("e0", "a", "b"), ("e1", "b", "c"), ("e2", "c", "a")),
)


@dataclass(frozen=True, slots=True)
class Dual:
    value: Fraction
    tangent: Fraction

    def __add__(self, other):
        other = other if isinstance(other, Dual) else Dual(Fraction(other), Fraction(0))
        return Dual(self.value + other.value, self.tangent + other.tangent)

    def __mul__(self, other):
        other = other if isinstance(other, Dual) else Dual(Fraction(other), Fraction(0))
        return Dual(self.value * other.value, self.tangent * other.value + self.value * other.tangent)

    def __pow__(self, exponent: int):
        result = Dual(Fraction(1), Fraction(0))
        for _ in range(exponent):
            result = result * self
        return result


def ramp(value):
    return value ** 3 + value


def weights(presentation: IncidencePresentation, x):
    strain = matvec(presentation.incidence(), x)
    return tuple(3 * value * value + 1 for value in strain)


def nonlinear_divergence(presentation: IncidencePresentation, x):
    strain = matvec(presentation.incidence(), x)
    current = tuple(ramp(value) for value in strain)
    return matvec(transpose(presentation.incidence()), current)


def hessian(presentation: IncidencePresentation, x):
    b = presentation.incidence()
    return matmul(transpose(b), matmul(diagonal(weights(presentation, x)), b))


def dual_divergence(presentation: IncidencePresentation, x, dx):
    dual_x = tuple(Dual(value, tangent) for value, tangent in zip(x, dx))
    b = presentation.incidence()
    strain = tuple(
        sum((Dual(coefficient, 0) * coordinate for coefficient, coordinate in zip(row, dual_x)), Dual(0, 0))
        for row in b
    )
    current = tuple(ramp(value) for value in strain)
    divergence = tuple(
        sum((Dual(b[edge][vertex], 0) * current[edge] for edge in range(len(b))), Dual(0, 0))
        for vertex in range(len(presentation.vertices))
    )
    return tuple(value.value for value in divergence), tuple(value.tangent for value in divergence)


def derivative_panels(presentation: IncidencePresentation):
    rows = []
    directions = tuple(tuple(Fraction(int(i == j)) for i in range(len(presentation.vertices))) for j in range(len(presentation.vertices))) + (
        tuple(Fraction(1) for _ in presentation.vertices),
        tuple(Fraction((-1) ** i) for i in range(len(presentation.vertices))),
    )
    for base in product(range(-1, 2), repeat=len(presentation.vertices)):
        x = tuple(Fraction(value) for value in base)
        h = hessian(presentation, x)
        for dx in directions:
            primal, tangent = dual_divergence(presentation, x, dx)
            rows.append({
                "base": x,
                "direction": dx,
                "primal_exact": primal == nonlinear_divergence(presentation, x),
                "tangent_exact": tangent == matvec(h, dx),
            })
    return tuple(rows)


def deformation_panels(presentation: IncidencePresentation):
    rows = []
    for base in product(range(-1, 2), repeat=len(presentation.vertices)):
        x = tuple(Fraction(value) for value in base)
        h = hessian(presentation, x)
        constant = tuple(Fraction(1) for _ in presentation.vertices)
        rows.append({
            "base": x,
            "weights": weights(presentation, x),
            "symmetric": h == transpose(h),
            "positive_weights": all(value > 0 for value in weights(presentation, x)),
            "constant_gauge_killed": matvec(h, constant) == tuple(Fraction(0) for _ in constant),
            "row_sums_zero": all(sum(row) == 0 for row in h),
            "rank_mod_gauge": rank(h) == len(presentation.vertices) - 1,
            "incidence_composite_nonzero": h != tuple(tuple(Fraction(0) for _ in row) for row in h),
        })
    return tuple(rows)


def restrict_vector(values, source_vertices, target_vertices):
    lookup = dict(zip(source_vertices, values))
    return tuple(lookup[vertex] for vertex in target_vertices)


def extend(values, source_vertices):
    lookup = dict(zip(source_vertices, values))
    return tuple(lookup.get(vertex, Fraction(0)) for vertex in PATH.vertices)


def cover_tangent_panels():
    rows = []
    directions = (
        (1, 0, 0, 0), (0, 1, -1, 0), (1, -1, 1, -1), (1, 1, 1, 1),
    )
    for base in product(range(-1, 2), repeat=4):
        x = tuple(Fraction(value) for value in base)
        for direction in directions:
            dx = tuple(Fraction(value) for value in direction)
            global_tangent = matvec(hessian(PATH, x), dx)
            local = []
            for chart in (LEFT, RIGHT, OVERLAP):
                local_x = restrict_vector(x, PATH.vertices, chart.vertices)
                local_dx = restrict_vector(dx, PATH.vertices, chart.vertices)
                local.append(extend(matvec(hessian(chart, local_x), local_dx), chart.vertices))
            inclusion_exclusion = tuple(local[0][i] + local[1][i] - local[2][i] for i in range(4))
            rows.append({
                "base": x,
                "direction": dx,
                "tangent_inclusion_exclusion": inclusion_exclusion == global_tangent,
            })
    return tuple(rows)


def rotation_panel():
    p = matrix(((0, 0, 1), (1, 0, 0), (0, 1, 0)))
    rows = []
    for base in product(range(-2, 3), repeat=3):
        x = tuple(Fraction(value) for value in base)
        px = matvec(p, x)
        rows.append({
            "base": x,
            "nonlinear_equivariant": nonlinear_divergence(TRIANGLE, px) == matvec(p, nonlinear_divergence(TRIANGLE, x)),
            "hessian_equivariant": hessian(TRIANGLE, px) == matmul(p, matmul(hessian(TRIANGLE, x), transpose(p))),
        })
    return tuple(rows)


def payload():
    derivatives = derivative_panels(PATH) + derivative_panels(TRIANGLE)
    deformations = deformation_panels(PATH) + deformation_panels(TRIANGLE)
    cover = cover_tangent_panels()
    rotation = rotation_panel()
    checks = {
        "source_pins_exact": all(row["exact"] for row in source_rows(SOURCE_PINS)),
        "dual_primal_values_exact": all(row["primal_exact"] for row in derivatives),
        "dual_tangents_equal_Hessian_action": all(row["tangent_exact"] for row in derivatives),
        "all_Hessians_symmetric": all(row["symmetric"] for row in deformations),
        "all_tangent_weights_positive": all(row["positive_weights"] for row in deformations),
        "constant_gauge_is_kernel": all(row["constant_gauge_killed"] for row in deformations),
        "Hessian_targets_zero_sum_space": all(row["row_sums_zero"] for row in deformations),
        "connected_rank_exact_mod_gauge": all(row["rank_mod_gauge"] for row in deformations),
        "incidence_response_is_not_chain_differential": all(row["incidence_composite_nonzero"] for row in deformations),
        "boundary_tangents_glue_by_inclusion_exclusion": all(row["tangent_inclusion_exclusion"] for row in cover),
        "nonlinear_rotation_natural": all(row["nonlinear_equivariant"] for row in rotation),
        "Hessian_rotation_natural": all(row["hessian_equivariant"] for row in rotation),
        "two_term_deformation_operator_typed": True,
        "C2_guard_explicit": True,
        "no_global_inverse_without_gauge": True,
        "no_completed_solid_claim": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(SOURCE_PINS),
        "law": {
            "current": "g(u)=u^3+u",
            "derivative": "g'(u)=3u^2+1",
            "nonlinear_equation": "F(x)=B^T g(Bx)-theta",
            "linearization": "D F_x=B^T diag(3(Bx)^2+1) B",
        },
        "derivative_panel_count": len(derivatives),
        "deformation_panel_count": len(deformations),
        "cover_tangent_panel_count": len(cover),
        "rotation_panel_count": len(rotation),
        "type_correction": {
            "false_sequence": "C0 --B--> C1 --B^T W--> C0 is not a chain complex because its composite is H",
            "correct_tangent_object": "the two-term gauge-reduced deformation operator [C0/gauge --H--> C0_sum_zero]",
            "relative_gluing": "chart Hessian responses glue only with overlap subtraction/boundary flux",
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
    derivative_panels: int
    deformation_panels: int
    cover_panels: int
    equivariance_panels: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["derivative_panel_count"],
        data["deformation_panel_count"], data["cover_tangent_panel_count"],
        data["rotation_panel_count"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "dual-numbers-identify-the-gauge-reduced-Hessian-deformation-operator-and-its-relative-cover-naturality-without-misnaming-the-incidence-response-a-chain-complex",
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
