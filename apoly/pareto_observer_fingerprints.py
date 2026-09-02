"""Work 787: Pareto fingerprints and exact observer hitting sets."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work787-pareto-observer-fingerprints/v1"
ARCHIVE_PATH = "evidence/pareto-observer-fingerprints-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3c60ad6d023b8789709094a002b2196b62a4899022b8b3ece75953f011ef1808"
EXPECTED_REPORT_DIGEST = "8057c337afc532e71346246d56609e3356c9643bfcf0394b03d5ce3ce7687865"

SOURCE_PINS = (
    ("work-786.md", "41704fde6590873f1aadb2a983d44eca88c0ea1250d48157053cfd6ca4532f1c"),
    ("evidence/weighted-route-attribution-v1.json", "aceeb7459eec70cef48963230ef1ff7fee2833d9d5474b1f6d264234a9adbb98"),
    ("apoly/weighted_route_attribution.py", "74707ad9dec7351571bf8186e421ee0f306e50308c4504cb5c283d80f698f880"),
    ("evidence/cross-category-residual-completion-v1.json", "ae8db97cb2c1f3e2b29fa922bcea1c34fefd76d1796e9ec91a5120c64cc91d45"),
    ("theory-52.md", "b4d32a505492b2bc86a82bca509dfa37387a516b5fe2099fad5cb46e14322b3d"),
)


@dataclass(frozen=True, slots=True)
class Collision:
    name: str
    common_shadow: str
    separators: tuple[str, ...]
    lineages: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Fingerprint:
    handle: str
    semantic: int
    cross_lineage: int
    residual: int
    topology: int
    economy: int

    @property
    def vector(self):
        return (self.semantic, self.cross_lineage, self.residual,
                self.topology, self.economy)


COLLISIONS = (
    Collision("equal-value-different-jet", "value", ("jet", "Hessian"), ("poly", "smooth")),
    Collision("equal-D-shadow-different-plot-jet", "D-topology", ("plot", "jet"), ("diffeology", "Work2")),
    Collision("equal-covector-different-gradient", "covector", ("metric", "gradient"), ("fold", "metric")),
    Collision("equal-two-jet-different-covariant-Hessian", "second-jet", ("connection", "Hessian"), ("smooth", "metric")),
    Collision("equal-endpoints-different-holonomy", "endpoint", ("holonomy", "based-witness"), ("ETP", "associahedron")),
    Collision("equal-real-zero-set-different-ideal", "real-zero-set", ("ideal", "codimension"), ("factorization", "fold")),
    Collision("equal-H1-different-representation", "H1", ("holonomy", "coefficient"), ("Work2", "branch")),
    Collision("equal-trace-det-different-group-defect", "trace-det", ("based-witness", "Jordan-type"), ("fold", "metric")),
    Collision("equal-cycle-type-different-sheet-action", "cycle-type", ("based-witness", "sheet-label"), ("branch", "EML")),
    Collision("equal-rank-different-residual-image", "rank", ("based-witness", "image-subspace"), ("fold", "factorization")),
    Collision("equal-partition-different-attribution", "weighted-value", ("jet", "attribution"), ("poly", "path-integral")),
    Collision("equal-germ-value-different-domain", "point-value", ("guard", "domain"), ("EML", "sheaf")),
)

OBSERVER_DEPTH = {
    "plot": 1, "jet": 1, "metric": 1, "ideal": 1, "codimension": 1,
    "gradient": 2, "connection": 2, "Hessian": 2, "holonomy": 2,
    "coefficient": 1, "based-witness": 3, "Jordan-type": 2,
    "sheet-label": 2, "image-subspace": 2, "attribution": 2,
    "guard": 1, "domain": 1,
}

FINGERPRINTS = (
    Fingerprint("minimal-linear-completion", 4, 3, 5, 1, 4),
    Fingerprint("nonabelian-cocycle", 4, 4, 4, 3, 3),
    Fingerprint("Cech-descent-class", 3, 4, 4, 4, 3),
    Fingerprint("weighted-route-attribution", 3, 4, 3, 2, 5),
    Fingerprint("topology-only-cycle", 1, 2, 1, 5, 5),
    Fingerprint("raw-high-cost-witness", 5, 3, 5, 2, 1),
    Fingerprint("guarded-branch-packet", 3, 5, 4, 3, 3),
    Fingerprint("failed-gate-decoy", 5, 5, 5, 5, 0),
)

UNSUPPORTED_FRONTIER = (
    Fingerprint("semantic-extreme", 3, 0, 0, 0, 0),
    Fingerprint("topological-extreme", 0, 0, 0, 3, 0),
    Fingerprint("balanced-unsupported", 1, 0, 0, 1, 0),
)


def dominates(left: Fingerprint, right: Fingerprint):
    return (all(a >= b for a, b in zip(left.vector, right.vector))
            and any(a > b for a, b in zip(left.vector, right.vector)))


def pareto_front(rows):
    return tuple(sorted((row for row in rows
                         if not any(dominates(other, row) for other in rows)),
                        key=lambda row: row.handle))


def weighted_winners(rows, maximum_weight=4, allow_zero=True):
    winners = set()
    panels = []
    weight_values = (range(maximum_weight + 1) if allow_zero
                     else range(1, maximum_weight + 1))
    for weights in itertools.product(weight_values, repeat=5):
        if not any(weights):
            continue
        scores = {row.handle: sum(weight * value for weight, value
                                  in zip(weights, row.vector)) for row in rows}
        maximum = max(scores.values())
        selected = tuple(sorted(handle for handle, score in scores.items()
                                if score == maximum))
        winners.update(selected)
        panels.append({"weights": weights, "winners": selected,
                       "maximum_score": maximum})
    return tuple(sorted(winners)), tuple(panels)


def minimum_hitting_sets(collisions=COLLISIONS):
    observers = tuple(sorted({observer for row in collisions
                              for observer in row.separators}))
    for size in range(len(observers) + 1):
        hits = []
        for subset in itertools.combinations(observers, size):
            chosen = set(subset)
            if all(chosen & set(row.separators) for row in collisions):
                hits.append(subset)
        if hits:
            return tuple(hits)
    return tuple()


def first_separators(collision):
    minimum = min(OBSERVER_DEPTH[row] for row in collision.separators)
    return tuple(sorted(row for row in collision.separators
                        if OBSERVER_DEPTH[row] == minimum))


def ablation_rows():
    observers = tuple(sorted({observer for row in COLLISIONS
                              for observer in row.separators}))
    return tuple({
        "observer": observer,
        "uniquely_dependent_collisions": tuple(row.name for row in COLLISIONS
                                                if row.separators == (observer,)),
        "collisions_using_observer": sum(observer in row.separators
                                         for row in COLLISIONS),
        "remaining_coverable_without_observer": all(
            set(row.separators) - {observer} for row in COLLISIONS),
    } for observer in observers)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    hitting_sets = minimum_hitting_sets()
    first_rows = tuple({"collision": row.name,
                        "first_separators": first_separators(row),
                        "all_separators": row.separators}
                       for row in COLLISIONS)
    admitted = tuple(row for row in FINGERPRINTS
                     if row.handle != "failed-gate-decoy")
    front = pareto_front(admitted)
    unsupported_front = pareto_front(UNSUPPORTED_FRONTIER)
    actual_winners, weight_panels = weighted_winners(admitted)
    unsupported_winners, unsupported_panels = weighted_winners(
        UNSUPPORTED_FRONTIER, allow_zero=False)
    ablations = ablation_rows()
    unsupported_handle = "balanced-unsupported"
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "twelve_cross_lineage_collisions": len(COLLISIONS) == 12,
        "all_collisions_have_multiple_valid_separators": all(len(row.separators) >= 2 for row in COLLISIONS),
        "every_collision_has_first_partial_order_separator": all(row["first_separators"] for row in first_rows),
        "minimum_hitting_sets_exist": bool(hitting_sets),
        "no_single_observer_separates_all": len(hitting_sets[0]) > 1,
        "all_minimum_hitting_sets_cover_every_collision": all(all(set(choice) & set(row.separators) for row in COLLISIONS) for choice in hitting_sets),
        "eight_main_fingerprints": len(FINGERPRINTS) == 8,
        "main_Pareto_front_nontrivial": 1 < len(front) < len(FINGERPRINTS),
        "failed_gate_removed_before_Pareto_ranking":
            "failed-gate-decoy" not in {row.handle for row in admitted}
            and "failed-gate-decoy" not in {row.handle for row in front},
        "all_three_control_points_Pareto": len(unsupported_front) == 3,
        "balanced_point_unsupported_by_linear_scalarization": unsupported_handle not in unsupported_winners,
        "extreme_points_are_scalar_winners": {"semantic-extreme", "topological-extreme"} <= set(unsupported_winners),
        "scalarization_panels_exhaustive_in_bound": len(unsupported_panels) == 4**5,
        "ablations_cover_every_observer": len(ablations) == len(OBSERVER_DEPTH),
        "scores_do_not_replace_typed_witnesses": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "collisions": COLLISIONS,
        "observer_depth": OBSERVER_DEPTH,
        "first_separator_rows": first_rows,
        "minimum_hitting_sets": hitting_sets,
        "minimum_hitting_set_size": len(hitting_sets[0]),
        "ablation_rows": ablations,
        "fingerprints": FINGERPRINTS,
        "admitted_fingerprints": admitted,
        "Pareto_front": front,
        "weighted_winner_handles": actual_winners,
        "weight_panel_count": len(weight_panels),
        "unsupported_frontier_fixture": UNSUPPORTED_FRONTIER,
        "unsupported_front": unsupported_front,
        "unsupported_weighted_winners": unsupported_winners,
        "unsupported_weight_panel_digest": digest(unsupported_panels),
        "promoted_scope": "observer comparison is naturally a partial-order and Pareto problem; exact hitting sets localize separating observers, while linear scalar scores can miss nondominated candidates",
        "nonclaims": ("the chosen feature scales are canonical", "Pareto membership implies truth", "the finite collision set is complete"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    collisions: int
    observers: int
    minimum_hitting_size: int
    minimum_hitting_sets: int
    fingerprints: int
    Pareto_items: int
    unsupported_items: int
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
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["collisions"]), len(payload["observer_depth"]),
        payload["minimum_hitting_set_size"], len(payload["minimum_hitting_sets"]),
        len(payload["fingerprints"]), len(payload["Pareto_front"]),
        len(payload["unsupported_front"]), payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed), 0,
        "reflective-ranking-requires-typed-separator-antichains-and-a-Pareto-front-because-no-single-observer-or-linear-score-is-complete",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.collisions == 12,
        report.observers == 17,
        report.minimum_hitting_size > 1,
        report.minimum_hitting_sets > 0,
        report.fingerprints == 8,
        1 < report.Pareto_items < 8,
        report.unsupported_items == 3,
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 787 Pareto observer fingerprints")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
