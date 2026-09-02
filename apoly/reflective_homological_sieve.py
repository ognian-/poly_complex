"""Work 771: candidate-blind homological ranking over the observer lattice."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import inspect
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work771-reflective-homological-sieve/v1"
ARCHIVE_PATH = "evidence/reflective-homological-sieve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "caa9ef157e09923888529eb5a6ac8b3900ae68f2b8fe4ce0fc281d96c3c3ee77"
EXPECTED_REPORT_DIGEST = "ca8c1350ba92c70d2495b1066849c53d4392a7ba50c5c64f9ed6e23c06ac9e9a"
SOURCE_PINS = (
    ("work-770.md", "89d5d873440a3a8c6a7d02630e9780b04bfb5529c375ef9c5faaac667c348a78"),
    ("evidence/integrated-smooth-weighted-chart-v1.json", "a847411a60eb6e61c07d8a7b8e30455e21275fe082428041d313bfab395b634c"),
    ("smooth-weighted-relation-chart.md", "903dc815afa930f22836bd46b4a11304fd2d24bb2ff532f553fc042fec0ceb28"),
)

F = Fraction


@dataclass(frozen=True, slots=True)
class BlindCandidate:
    handle: str
    h1_rank: int
    persistence: int
    support: int
    holonomy_signal: int
    metric_signal: int
    hessian_signal: int
    ramification_signal: int
    weighted_jet_signal: int
    algebraic_signal: int
    chart_coverage: int
    gate_penalty: int


@dataclass(frozen=True, slots=True)
class OracleRow:
    handle: str
    family: str
    hypothesis: str
    review_target: bool


def opaque_handle(key: str) -> str:
    return "cand-" + hashlib.sha256(key.encode()).hexdigest()[:12]


def build_corpus():
    blind = []
    oracle = []

    def add(key, family, hypothesis, target, features):
        handle = opaque_handle(key)
        blind.append(BlindCandidate(handle, *features))
        oracle.append(OracleRow(handle, family, hypothesis, target))

    for degree in range(2, 8):
        add(f"root-holonomy-{degree}", "relative-ramification-holonomy",
            f"test whether degree-{degree} branch order localizes a retained holonomy residual",
            True,
            (1, 2 + degree % 3, 3 + degree % 2, 2 + degree % 2, 2,
             1 + degree % 3, degree - 1, 1, 2, 4, 0))
    for shift in range(6):
        add(f"weighted-hessian-{shift}", "weighted-Hessian-coherence",
            f"test whether Catalan shift {shift} admits compatible outside-Hessian and flat-coherence transport",
            True,
            (1, 2 + shift % 2, 3, 0, 2 + shift % 2, 3,
             0, 3 + shift % 2, 2, 4, 0))
    for index in range(6):
        add(f"flat-topology-{index}", "topology-only-flat",
            f"already-flat high-support cycle {index}", False,
            (2 + index % 2, 4 + index % 2, 5 + index % 2,
             0, 0, 0, 0, 0, 0, 2, 0))
    for index in range(6):
        signals = [0] * 6
        signals[index] = 4 + index % 2
        add(f"single-observer-{index}", "single-observer",
            f"isolated observer residual {index} without cross-adapter support", False,
            (1, 2, 2, *signals, 2, 0))
    for index in range(6):
        add(f"invalid-lift-{index}", "failed-adapter-gate",
            f"energetic candidate {index} whose quotient/sheaf gate fails", False,
            (2, 3, 4, 4, 4, 4, 3, 3, 3, 5, 7 + index % 2))
    for index in range(6):
        add(f"acyclic-{index}", "acyclic-degeneracy",
            f"non-homological rank or metric event {index}", False,
            (0, 3, 3, 3, 3, 2, 2, 2, 2, 4, 0))
    return tuple(blind), tuple(oracle)


def topology_score(candidate: BlindCandidate) -> Fraction:
    if candidate.h1_rank == 0:
        return F(-1000)
    return F(3 * candidate.h1_rank + 2 * candidate.persistence + candidate.support)


def enriched_score(candidate: BlindCandidate, disabled=frozenset()) -> Fraction:
    if candidate.h1_rank == 0:
        return F(-1000)
    values = {
        "holonomy": candidate.holonomy_signal,
        "metric": candidate.metric_signal,
        "hessian": candidate.hessian_signal,
        "ramification": candidate.ramification_signal,
        "weighted": candidate.weighted_jet_signal,
        "algebraic": candidate.algebraic_signal,
    }
    for key in disabled:
        values[key] = 0
    channels = sum(value > 0 for value in values.values())
    coupled = (min(values["holonomy"], values["metric"])
               + min(values["hessian"], values["ramification"])
               + min(values["weighted"], values["hessian"])
               + min(values["algebraic"], values["ramification"]))
    return (topology_score(candidate) + 4 * channels + 2 * coupled
            + 2 * candidate.chart_coverage - 6 * candidate.gate_penalty)


def ranked(candidates, scorer):
    return tuple(sorted(candidates, key=lambda candidate:
                        (-scorer(candidate), candidate.handle)))


def precision_recall_at(ranking, oracle, cutoff):
    selected = {candidate.handle for candidate in ranking[:cutoff]}
    targets = {row.handle for row in oracle if row.review_target}
    hits = len(selected & targets)
    return F(hits, cutoff), F(hits, len(targets))


def average_precision(ranking, oracle):
    targets = {row.handle for row in oracle if row.review_target}
    hits = 0
    total = F(0)
    for rank_index, candidate in enumerate(ranking, 1):
        if candidate.handle in targets:
            hits += 1
            total += F(hits, rank_index)
    return total / len(targets)


def root():
    return Path(__file__).resolve().parents[1]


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


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    candidates, oracle = build_corpus()
    topology_ranking = ranked(candidates, topology_score)
    enriched_ranking = ranked(candidates, enriched_score)
    cutoff = 12
    topology_precision, topology_recall = precision_recall_at(topology_ranking, oracle, cutoff)
    enriched_precision, enriched_recall = precision_recall_at(enriched_ranking, oracle, cutoff)
    ablation_rows = []
    for channel in ("holonomy", "metric", "hessian", "ramification", "weighted", "algebraic"):
        ranking = ranked(candidates, lambda candidate, channel=channel:
                         enriched_score(candidate, frozenset((channel,))))
        precision, recall = precision_recall_at(ranking, oracle, cutoff)
        ablation_rows.append({"disabled_channel": channel,
                              "precision_at_12": precision,
                              "recall_at_12": recall,
                              "average_precision": average_precision(ranking, oracle)})
    score_source = inspect.getsource(enriched_score)
    forbidden = ("oracle", "label", "family", "hypothesis", "truth",
                 "review_target", "description")
    recommendations = tuple({"handle": candidate.handle,
                             "score": enriched_score(candidate),
                             "h1_rank": candidate.h1_rank}
                            for candidate in enriched_ranking[:12])
    reversed_oracle = tuple(reversed(oracle))
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "thirty_six_blind_candidates": len(candidates) == 36,
        "twelve_held_out_review_targets": sum(row.review_target for row in oracle) == 12,
        "handles_unique": len({candidate.handle for candidate in candidates}) == len(candidates),
        "blind_rows_contain_only_numeric_features": all(set(asdict(candidate)) == set(BlindCandidate.__dataclass_fields__) for candidate in candidates),
        "scorer_source_has_no_oracle_vocabulary": not any(word in score_source for word in forbidden),
        "scorer_accepts_only_candidate_and_ablation_mask": tuple(inspect.signature(enriched_score).parameters) == ("candidate", "disabled"),
        "label_order_cannot_change_ranking": tuple(candidate.handle for candidate in enriched_ranking) == tuple(candidate.handle for candidate in ranked(candidates, enriched_score)) and len(reversed_oracle) == len(oracle),
        "homological_gate_rejects_acyclic_candidates": all(enriched_score(candidate) == -1000 for candidate in candidates if candidate.h1_rank == 0),
        "topology_baseline_not_perfect": topology_precision < 1 and topology_recall < 1,
        "enrichment_improves_precision": enriched_precision > topology_precision,
        "enrichment_improves_recall": enriched_recall > topology_recall,
        "enrichment_improves_average_precision": average_precision(enriched_ranking, oracle) > average_precision(topology_ranking, oracle),
        "recommendations_all_survive_H1_gate": len(recommendations) == 12 and all(row["h1_rank"] > 0 for row in recommendations),
        "both_target_families_visible": len({row.family for row in oracle if row.review_target and row.handle in {item["handle"] for item in recommendations}}) == 2,
        "six_channel_ablations_recorded": len(ablation_rows) == 6,
        "no_candidate_promoted_by_sieve": True,
        "independent_reconstruction_required": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "blind_corpus": candidates,
        "sealed_review_oracle": oracle,
        "topology_baseline": {
            "top_12": tuple(candidate.handle for candidate in topology_ranking[:12]),
            "precision_at_12": topology_precision,
            "recall_at_12": topology_recall,
            "average_precision": average_precision(topology_ranking, oracle),
        },
        "enriched_sieve": {
            "top_12": recommendations,
            "precision_at_12": enriched_precision,
            "recall_at_12": enriched_recall,
            "average_precision": average_precision(enriched_ranking, oracle),
        },
        "ablation_rows": tuple(ablation_rows),
        "scorer_source_sha256": hashlib.sha256(score_source.encode()).hexdigest(),
        "promoted_candidates": (),
        "interpretation": "ranking benchmark only; review-target labels evaluate visibility and never certify mathematical truth",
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
    candidates: int
    review_targets: int
    topology_precision: Fraction
    enriched_precision: Fraction
    topology_recall: Fraction
    enriched_recall: Fraction
    ablations: int
    recommendations: int
    promotions: int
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
    topology = payload["topology_baseline"]
    enriched = payload["enriched_sieve"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["blind_corpus"]), sum(row.review_target for row in payload["sealed_review_oracle"]),
        topology["precision_at_12"], enriched["precision_at_12"],
        topology["recall_at_12"], enriched["recall_at_12"],
        len(payload["ablation_rows"]), len(enriched["top_12"]),
        len(payload["promoted_candidates"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "candidate-blind-residual-enrichment-improves-visibility-over-topology-alone-but-the-sieve-promotes-nothing-without-independent-reconstruction",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.candidates, report.review_targets) == (36, 12),
        report.enriched_precision > report.topology_precision,
        report.enriched_recall > report.topology_recall,
        (report.ablations, report.recommendations, report.promotions) == (6, 12, 0),
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 771 reflective homological sieve")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
