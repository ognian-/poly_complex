"""Work 865: typed implication controls for distinct harmonic-metric regimes."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work865-harmonic-metric-regime-controls/v1"
ARCHIVE_PATH = "evidence/harmonic-metric-regime-controls-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d08239dfa12fbb55f524ac0f0b6b87bf5e8a024f72e947b856b4f502a3444980"
EXPECTED_REPORT_DIGEST = "08bd5768a84345f23c38c466c704c13e2c15178f67697f955fb930bbb4d1c6ae"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


REGIMES = (
    {
        "id": "archimedean-King-quiver",
        "harmonic_predicate": "Hermitian metric solves the King moment-map equation",
        "hypotheses": ("finite-dimensional complex quiver representation", "King weight", "declared moment map"),
        "proved_implications": (("polystable", "harmonic"), ("harmonic", "polystable")),
        "status": "proved theorem reviewed/used by the paper",
    },
    {
        "id": "nonarch-general-quiver",
        "harmonic_predicate": "associated graded Core is theta-star semistable",
        "hypotheses": ("complete spherically complete valued field", "diagonalizable finite norms", "paper's quiver data"),
        "proved_implications": (("polystable", "harmonic"), ("harmonic", "semistable")),
        "status": "paper Theorem 6.23",
    },
    {
        "id": "nonarch-nonexpansive",
        "harmonic_predicate": "non-expansive norm whose residue representation is semistable",
        "hypotheses": ("non-expansive subcategory", "lattice norms", "mass-discrete termination"),
        "proved_implications": (("semistable", "harmonic"), ("harmonic", "semistable")),
        "status": "paper Proposition 7.4",
    },
    {
        "id": "Lozenge-curvature",
        "harmonic_predicate": "curvature object F vanishes",
        "hypotheses": ("Lozenge algebra", "curvature object retained"),
        "proved_implications": (("F_zero", "adF_zero"),),
        "status": "paper local model plus Work 858 adapter",
    },
    {
        "id": "categorical-desideratum",
        "harmonic_predicate": "mass measure supported at one phase",
        "hypotheses": ("hypothetical categorical metric package",),
        "proved_implications": (),
        "status": "programmatic Section 4 desideratum",
    },
)

ATTACKS = (
    ("nonarch-general-quiver", "semistable", "harmonic", "paper A2 counterexample"),
    ("nonarch-general-quiver", "harmonic", "polystable", "paper D4 counterexample"),
    ("nonarch-general-quiver", "semistable", "polystable", "logical and source counterexamples"),
    ("Lozenge-curvature", "adF_zero", "F_zero", "Work 858 central-curvature counterexample"),
    ("categorical-desideratum", "polystable", "harmonic", "not a proved general theorem"),
)


def closure(edges):
    relation = set(edges)
    changed = True
    while changed:
        changed = False
        for left, middle in tuple(relation):
            for middle2, right in tuple(relation):
                if middle == middle2 and (left, right) not in relation:
                    relation.add((left, right)); changed = True
    return relation


def evidence_payload():
    closures = {row["id"]: closure(row["proved_implications"]) for row in REGIMES}
    attack_rows = tuple({
        "regime": regime, "proposed": (source, target), "counter": counter,
        "rejected": (source, target) not in closures[regime],
    } for regime, source, target, counter in ATTACKS)

    cross_imports = tuple({
        "from": source["id"], "to": target["id"],
        "same_word": "harmonic",
        "predicates_equal": source["harmonic_predicate"] == target["harmonic_predicate"],
        "automatic_import_allowed": False,
    } for i, source in enumerate(REGIMES) for target in REGIMES[i + 1:])

    source_controls = {
        "A2": {
            "status": "paper counterexample",
            "state": ("strictly-semistable", "no-harmonic-norm"),
            "refutes": "semistable=>harmonic in the general nonarch regime",
        },
        "D4": {
            "status": "paper counterexample",
            "state": ("semistable", "harmonic-norm", "not-polystable"),
            "refutes": "harmonic=>polystable in the general nonarch regime",
        },
        "central-Lozenge": {
            "status": "Work 858 exact fixture",
            "state": ("F-nonzero-central", "adF-zero"),
            "refutes": "residual-flat=>harmonic",
        },
    }
    checks = {
        "five_regimes": len(REGIMES) == 5,
        "harmonic_predicates_pairwise_distinct": len({row["harmonic_predicate"] for row in REGIMES}) == 5,
        "King_equivalence_retained": closures["archimedean-King-quiver"] >= {("polystable", "harmonic"), ("harmonic", "polystable")},
        "general_nonarch_one_way_retained": closures["nonarch-general-quiver"] >= {("polystable", "harmonic"), ("harmonic", "semistable")},
        "general_nonarch_composite_retained": ("polystable", "semistable") in closures["nonarch-general-quiver"],
        "nonexpansive_equivalence_retained": closures["nonarch-nonexpansive"] >= {("semistable", "harmonic"), ("harmonic", "semistable")},
        "five_false_implications_rejected": len(attack_rows) == 5 and all(row["rejected"] for row in attack_rows),
        "A2_counterexample_typed": source_controls["A2"]["status"] == "paper counterexample",
        "D4_counterexample_typed": source_controls["D4"]["status"] == "paper counterexample",
        "central_curvature_control_typed": source_controls["central-Lozenge"]["status"].startswith("Work 858"),
        "ten_cross_regime_imports_blocked": len(cross_imports) == 10 and all(not row["automatic_import_allowed"] for row in cross_imports),
        "spherical_completeness_retained": "spherically complete" in REGIMES[1]["hypotheses"][0],
        "removal_remains_open": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_status": "typed theorem-status adapter; paper theorems and paper counterexamples are imported, not reproved by finite search",
        "regimes": REGIMES,
        "inference_closures": {key: tuple(sorted(value)) for key, value in closures.items()},
        "rejected_implications": attack_rows,
        "cross_regime_imports": cross_imports,
        "source_controls": source_controls,
        "open_boundary": "Question 6.24 asks whether spherical completeness can be removed",
        "scope_warning": "harmonic names five typed predicates; equivalences transport only through an explicit adapter preserving the regime hypotheses",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    regimes: int
    proved_edges: int
    rejected_implications: int
    blocked_cross_imports: int
    source_counterexamples: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(REGIMES), sum(len(row["proved_implications"]) for row in REGIMES),
        sum(row["rejected"] for row in payload["rejected_implications"]),
        sum(not row["automatic_import_allowed"] for row in payload["cross_regime_imports"]),
        len(payload["source_controls"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "harmonicity-is-a-family-of-typed-predicates-whose-implications-do-not-migrate-across-metric-regimes-without-an-adapter",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.regimes, report.proved_edges) == (5, 7),
        (report.rejected_implications, report.blocked_cross_imports,
         report.source_counterexamples) == (5, 10, 3),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 865 harmonic metric regime controls", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
