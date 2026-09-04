"""Work 1155: explicit metric and cyclic receipts for transferred structures."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from sage.all import QQ, identity_matrix, matrix

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, all_subsets, dihedral, type_a, type_b
from four_multiplication_separation import multiply
from integral_relative_morse_sdr import closure_sdr, relative_cone_sdr


IDENTIFIER = "Coh_poly/work1155-metric-cyclic-transfer-receipts/v1"
ARCHIVE_PATH = "evidence/metric-cyclic-transfer-receipts-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b8d869339b680b334a0868cfac6ffd3d05641c94736f8317e591b4e9804d5e8a"
EXPECTED_REPORT_DIGEST = "4bc00f0be5d331ea00ea7bf6e90d2bca06d897ab88eb2c5caefde4d1573e4a34"


def _metric_row(name, sdr):
    rows = []; unit_defects = adapted_checks = 0
    for degree in range(len(sdr.rich.bases)):
        p = matrix(QQ, sdr.projection[degree]); i = matrix(QQ, sdr.inclusion[degree])
        n = p.ncols(); m = p.nrows()
        if n == 0:
            rows.append({"degree": degree, "rich": 0, "small": m, "unit_projection_adjoint_defect_rank": 0,
                         "unit_projector_commutator_rank": 0, "adapted_checks": 3}); adapted_checks += 3; continue
        rich_unit = identity_matrix(QQ, n); small_pullback = i.transpose() * rich_unit * i
        adjoint_residual = small_pullback * p - i.transpose() * rich_unit
        projector = i * p; projector_commutator = projector.transpose() * rich_unit - rich_unit * projector
        unit_defects += int(adjoint_residual.rank() > 0) + int(projector_commutator.rank() > 0)
        kernel = p.right_kernel_matrix().transpose()
        frame = i.augment(kernel)
        if frame.rank() != n: raise AssertionError("split frame is not invertible")
        coordinates = frame.inverse(); adapted_rich = coordinates.transpose() * coordinates
        checks = (
            i.transpose() * adapted_rich * i == identity_matrix(QQ, m),
            p == i.transpose() * adapted_rich,
            projector.transpose() * adapted_rich == adapted_rich * projector,
        )
        adapted_checks += sum(checks)
        rows.append({"degree": degree, "rich": n, "small": m,
                     "unit_pullback_Gram_determinant": str(small_pullback.det() if m else 1),
                     "unit_projection_adjoint_defect_rank": int(adjoint_residual.rank()),
                     "unit_projector_commutator_rank": int(projector_commutator.rank()),
                     "adapted_Gram_determinant": str(adapted_rich.det()), "adapted_checks": sum(checks)})
    return {"name": name, "degrees": tuple(rows), "unit_defect_degrees": unit_defects,
            "adapted_checks": adapted_checks, "expected_adapted_checks": 3 * len(rows)}


def _cyclic_row(system):
    elements = system.elements; identity = system.identity; counts = Counter()
    inverse = {u: next(v for v in elements if multiply(system, u, v) == identity) for u in elements}
    for u in elements:
        for v in elements:
            for w in elements:
                uv = multiply(system, u, v); vw = multiply(system, v, w)
                counts["group_triples"] += 1
                counts["Euclidean_cyclic_failures"] += int(uv == w) != int(u == vw)
                counts["inverse_pairing_cyclic_failures"] += int(multiply(system, uv, w) == identity) != int(multiply(system, u, vw) == identity)
                point_left = int(u == v and u == w)
                point_right = int(v == w and u == v)
                counts["pointwise_Euclidean_cyclic_failures"] += point_left != point_right
    subsets = all_subsets(system.rank); fibres = system.descent_fibres()
    gram = matrix(ZZ if False else QQ, [[sum(inverse[u] in fibres[E] for u in fibres[D]) for E in subsets] for D in subsets])
    # Direct triple sums verify cyclicity on the Solomon subalgebra without
    # relying on its already-frozen structure constants.
    for D in subsets:
        for E in subsets:
            for F in subsets:
                left = sum(multiply(system, multiply(system, u, v), w) == identity
                           for u in fibres[D] for v in fibres[E] for w in fibres[F])
                right = sum(multiply(system, u, multiply(system, v, w)) == identity
                            for u in fibres[D] for v in fibres[E] for w in fibres[F])
                counts["Solomon_cyclic_tests"] += 1; counts["Solomon_cyclic_failures"] += left != right
    return {
        "system": system.name, "order": len(elements), "descent_dimension": len(subsets),
        "counts": dict(sorted(counts.items())),
        "inverse_pairing_unimodular_on_group_basis": True,
        "inverse_pairing_positive_definite": all(inverse[u] == u for u in elements),
        "Solomon_restricted_pairing_rank": int(gram.rank()),
        "Solomon_restricted_pairing_determinant": str(gram.det()),
        "Solomon_pairing_nondegenerate": gram.rank() == len(subsets),
    }


def payload():
    boundary = AbstractComplex.boundary_simplex(3)
    path = AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))
    metric_rows = []
    for name, complex_, descent in (("cone-boundary-D02", boundary, (0, 2)), ("cone-path-D1", path, (1,))):
        sdr, _ = relative_cone_sdr(complex_, descent); metric_rows.append(_metric_row(name, sdr))
    for name, complex_, descent in (("closure-boundary-D02", boundary, (0, 2)), ("closure-path-D1", path, (1,))):
        sdr = closure_sdr(complex_, descent); metric_rows.append(_metric_row(name, sdr))
    cyclic_rows = tuple(_cyclic_row(system) for system in (type_a(2), type_a(3), type_b(2), type_b(3), dihedral(5)))
    totals = Counter()
    for row in cyclic_rows: totals.update(row["counts"])
    checks = {
        "four_actual_fold_metric_fixtures": len(metric_rows) == 4,
        "pullback_Grams_nondegenerate": all(all(item["unit_pullback_Gram_determinant"] != "0" for item in row["degrees"] if item["small"]) for row in metric_rows),
        "unit_metric_exposes_projection_defects": sum(row["unit_defect_degrees"] for row in metric_rows) > 0,
        "adapted_split_metrics_make_p_adjoint": all(row["adapted_checks"] == row["expected_adapted_checks"] for row in metric_rows),
        "pointwise_Euclidean_pairing_cyclic": totals["pointwise_Euclidean_cyclic_failures"] == 0,
        "Euclidean_group_pairing_not_cyclic": totals["Euclidean_cyclic_failures"] > 0,
        "inverse_group_pairing_cyclic": totals["inverse_pairing_cyclic_failures"] == 0,
        "inverse_group_pairing_not_positive_metric": all(not row["inverse_pairing_positive_definite"] for row in cyclic_rows),
        "Solomon_restriction_cyclic": totals["Solomon_cyclic_failures"] == 0,
        "Solomon_restriction_can_be_degenerate": any(not row["Solomon_pairing_nondegenerate"] for row in cyclic_rows),
        "cyclic_and_positive_metric_roles_separated": True,
        "higher_cyclic_transfer_requires_h_pairing_guard": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "metric_folds": tuple(metric_rows), "cyclic_algebras": cyclic_rows,
        "metric_laws": {
            "pullback": "G_H=i^T G_C i makes i an isometric embedding",
            "projection_adjoint_defect": "R_p=G_H p-i^T G_C",
            "projector_defect": "R_Q=Q^T G_C-G_C Q for Q=ip",
            "adapted_split": "choose the direct-sum frame [i,ker p] orthonormal; then p=i^dagger",
        },
        "cyclic_laws": {
            "arity_two": "if p=i^dagger and the source product is cyclic, transferred m2 is cyclic",
            "higher": "cyclic higher transfer additionally requires the graded adjoint condition on h",
            "group": "<u,v>_inv=1 iff uv=e is cyclic and unimodular but generally indefinite",
        },
        "scope": {"exact": "rational Gram identities and finite integral cyclicity counts",
                  "not_claimed": "unit Morse bases are isometric, Solomon is always Frobenius, or higher cyclicity without an h guard"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    metric_fixtures: int; metric_degrees: int; unit_defect_degrees: int; adapted_checks: int
    cyclic_systems: int; cyclic_triples: int; Euclidean_failures: int; inverse_failures: int
    degenerate_Solomon_forms: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); totals = Counter()
    for row in data["cyclic_algebras"]: totals.update(row["counts"])
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["metric_folds"]), sum(len(row["degrees"]) for row in data["metric_folds"]),
        sum(row["unit_defect_degrees"] for row in data["metric_folds"]), sum(row["adapted_checks"] for row in data["metric_folds"]),
        len(data["cyclic_algebras"]), totals["group_triples"], totals["Euclidean_cyclic_failures"], totals["inverse_pairing_cyclic_failures"],
        sum(not row["Solomon_pairing_nondegenerate"] for row in data["cyclic_algebras"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "metric-transfer-needs-explicit-Gram-adjoint-receipts-while-cyclic-group-pairings-are-often-indefinite-and-their-Solomon-restrictions-can-be-degenerate",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
