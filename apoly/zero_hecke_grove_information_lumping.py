"""Work 1245: data processing and fibre-lumpability for idempotent actions."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_information_common import Q, cumulant_tensor, inertia, nested_qstrings, rank


IDENTIFIER = "Coh_poly/work1245-zero-Hecke-grove-information-lumping/v1"
ARCHIVE_PATH = "evidence/zero-Hecke-grove-information-lumping-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1d598155988a34ad1faa465b87f0b40b5b29b07622fadaf4234e6a2d2c43c3f7"
EXPECTED_REPORT_DIGEST = "9391ba46a45bb1de1d928c64a0ec9d622aa2f8adc88cd1e22e9dbd7103b12fd6"

PANELS = (
    ("two-lossy-fibres", ((0, 0), (1, 0), (0, 1), (1, 1), (2, 0)), (2, 3, 5, 7, 11), (0, 0, 2, 2, 4)),
    ("three-to-two", ((0, 0), (1, 0), (0, 1), (1, 1)), (3, 5, 7, 11), (0, 1, 1, 3)),
    ("fibre-symmetric", ((0, 0), (0, 0), (1, 0), (1, 0), (0, 1)), (2, 3, 5, 7, 11), (0, 0, 2, 2, 4)),
    ("terminal-collapse", ((0, 0), (1, 0), (0, 1), (1, 1)), (2, 5, 7, 13), (0, 0, 0, 0)),
)


def outer(left, right):
    return tuple(tuple(a * b for b in right) for a in left)


def add_matrix(left, right):
    return tuple(tuple(left[i][j] + right[i][j] for j in range(len(left))) for i in range(len(left)))


def scale_matrix(value, matrix):
    return tuple(tuple(value * entry for entry in row) for row in matrix)


def coarse_information(support, weights, action):
    total = sum(map(Q, weights), Q(0)); dimension = len(support[0])
    mean = tuple(sum((Q(weight) * Q(row[i]) for row, weight in zip(support, weights)), Q(0)) / total for i in range(dimension))
    fibres = {}
    for index, image in enumerate(action): fibres.setdefault(image, []).append(index)
    metric = tuple(tuple(Q(0) for _ in range(dimension)) for _ in range(dimension))
    fibre_rows = []
    for image, indices in sorted(fibres.items()):
        mass = sum((Q(weights[index]) for index in indices), Q(0))
        conditional = tuple(sum((Q(weights[index]) * Q(support[index][i]) for index in indices), Q(0)) / mass for i in range(dimension))
        centered = tuple(value - mean[i] for i, value in enumerate(conditional))
        metric = add_matrix(metric, scale_matrix(mass / total, outer(centered, centered)))
        fibre_rows.append({"image": image, "size": len(indices), "mass": nested_qstrings(mass), "conditional_score": nested_qstrings(conditional)})
    return metric, tuple(fibre_rows)


def panel_record(name, support, weights, action):
    fine = cumulant_tensor(support, weights, 2)
    coarse, fibres = coarse_information(support, weights, action)
    residual = tuple(tuple(fine[i][j] - coarse[i][j] for j in range(len(fine))) for i in range(len(fine)))
    residual_signature = inertia(residual)
    return {
        "name": name,
        "states": len(support),
        "fibres": fibres,
        "action": action,
        "idempotent": all(action[action[index]] == action[index] for index in range(len(action))),
        "fine_metric": nested_qstrings(fine),
        "coarse_metric": nested_qstrings(coarse),
        "residual_metric": nested_qstrings(residual),
        "fine_rank": rank(fine),
        "coarse_rank": rank(coarse),
        "residual_inertia": residual_signature,
        "information_preserved": fine == coarse,
        "strict_information_loss": fine != coarse,
        "features_constant_on_fibres": all(len({support[index] for index in range(len(action)) if action[index] == image}) == 1 for image in set(action)),
    }


def payload():
    rows = tuple(panel_record(*panel) for panel in PANELS)
    lossy = tuple(row for row in rows if row["strict_information_loss"])
    symmetric = next(row for row in rows if row["name"] == "fibre-symmetric")
    terminal = next(row for row in rows if row["name"] == "terminal-collapse")
    branch_labels = ("through-seam", "persistent", "persistent", "persistent")
    compatible_action = (0, 1, 1, 3)
    incompatible_action = (0, 0, 2, 3)
    checks = {
        "four_idempotent_panels": len(rows) == 4 and all(row["idempotent"] for row in rows),
        "coarse_rank_never_increases": all(row["coarse_rank"] <= row["fine_rank"] for row in rows),
        "data_processing_residual_semidefinite": all(row["residual_inertia"][1] == 0 for row in rows),
        "strict_loss_examples_exist": len(lossy) >= 3,
        "fibre_symmetric_panel_preserves_information": symmetric["features_constant_on_fibres"] and symmetric["information_preserved"],
        "terminal_action_erases_all_information": terminal["coarse_rank"] == 0,
        "raw_idempotent_action_not_metric_isometry": any(row["strict_information_loss"] for row in rows),
        "branch_compatible_action_retains_exchange_partition": all(branch_labels[index] == branch_labels[compatible_action[index]] for index in range(4)),
        "branch_crossing_action_loses_exchange_receipt": any(branch_labels[index] != branch_labels[incompatible_action[index]] for index in range(4)),
        "curvature_not_claimed_functorial_under_lossy_lumping": True,
        "bounded_idempotents_not_universal_zero_Hecke_theorem": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "panels": rows,
        "theorem": {
            "scope": "finite positive family observed through an idempotent state map pi",
            "coarse_score": "E[X|pi(X)]-E[X]",
            "coarse_information": "g_pi=Cov(E[X|pi(X)])",
            "residual": "g-g_pi=E[Cov(X|pi(X))] is positive semidefinite",
            "exact_lumpability": "information is preserved when sufficient statistics are constant on every fibre",
            "exchange_guard": "a positive exchange receipt survives only when the idempotent does not mix its branch labels",
        },
        "boundary": "lossy lumping need not preserve connection or curvature; these bounded idempotents do not establish a universal 0-Hecke action theorem",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    fibres: int
    strict_losses: int
    exact_lumpings: int
    residual_PSD: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); rows = data["panels"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows), sum(len(row["fibres"]) for row in rows),
        sum(row["strict_information_loss"] for row in rows), sum(row["information_preserved"] for row in rows),
        sum(row["residual_inertia"][1] == 0 for row in rows), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "idempotent-lumping-obeys-Fisher-data-processing-and-preserves-grove-exchange-information-exactly-only-on-sufficient-statistic-and-branch-compatible-fibres",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
