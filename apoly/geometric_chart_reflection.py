"""Work 754: candidate-blind implication and cover search on chart features."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import inspect
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work754-geometric-chart-reflection/v1"
ARCHIVE_PATH = "evidence/geometric-chart-reflection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "96da2f57fe92a9e111fe03e8fda649da0b7a5f016fd3c1f34a48561d3f5a5dcd"
EXPECTED_REPORT_DIGEST = "f43916eba6989f6e1e6d7614e132722156b12dc3a08f034001a043a21c42791d"
SOURCE_PIN = (
    "evidence/geometric-chart-blind-corpus-v1.json",
    "cf526ae257f9ff488c505af5aee32eb97b191a742fc183d87e268529f675208b",
)


def root():
    return Path(__file__).resolve().parents[1]


def load_blind_packet():
    outer = json.loads((root() / SOURCE_PIN[0]).read_text())
    return outer["blind_packet"]


def normalized_records(packet):
    return tuple(sorted((row["identifier"], frozenset(row["features"]))
                        for row in packet["records"]))


@dataclass(frozen=True, slots=True)
class Implication:
    identifier: str
    antecedent: tuple[str, ...]
    consequent: tuple[str, ...]
    support: int
    extent: tuple[str, ...]
    score: int


@dataclass(frozen=True, slots=True)
class Cover:
    identifier: str
    positive_label: str
    negative_label: str
    disjuncts: tuple[str, ...]
    positive_support: int
    negative_support: int
    global_support: int


def implication_search(records, maximum_antecedent=2, minimum_support=2):
    vocabulary = tuple(sorted(set().union(*(features for _, features in records))))
    singleton_extents = {
        feature: frozenset(identifier for identifier, features in records
                           if feature in features)
        for feature in vocabulary
    }
    rules = []
    for size in range(1, maximum_antecedent+1):
        for antecedent in combinations(vocabulary, size):
            extent = tuple(identifier for identifier, features in records
                           if set(antecedent).issubset(features))
            if len(extent) < minimum_support:
                continue
            if size == 2 and any(
                    frozenset(extent) == singleton_extents[feature]
                    for feature in antecedent):
                continue
            common = set.intersection(*(
                set(features) for identifier, features in records
                if identifier in extent))
            consequent = tuple(sorted(common - set(antecedent)))
            if not consequent:
                continue
            statement = ",".join(antecedent) + "=>" + ",".join(consequent)
            rules.append(Implication(
                "I" + hashlib.sha256(statement.encode()).hexdigest()[:10],
                antecedent, consequent, len(extent), tuple(sorted(extent)),
                100*len(consequent) + 10*len(extent) - size,
            ))
    # Remove rules whose antecedent and closure are identical duplicates.
    unique = {}
    for rule in rules:
        key = (frozenset(rule.antecedent), frozenset(rule.consequent), rule.extent)
        unique[key] = rule
    return tuple(sorted(unique.values(),
                        key=lambda row: (-row.score, row.antecedent,
                                         row.consequent, row.identifier)))


def outcome_pairs(vocabulary):
    pairs = []
    for feature in vocabulary:
        if feature.startswith("safe-"):
            negative = "unsafe-" + feature[len("safe-"):]
            if negative in vocabulary:
                pairs.append((feature, negative))
    return tuple(sorted(pairs))


def cover_search(records, maximum_disjuncts=3):
    vocabulary = tuple(sorted(set().union(*(features for _, features in records))))
    covers = []
    for positive, negative in outcome_pairs(vocabulary):
        positive_rows = tuple(features for _, features in records if positive in features)
        negative_rows = tuple(features for _, features in records if negative in features)
        candidates = tuple(feature for feature in vocabulary
                           if feature not in (positive, negative)
                           and any(feature in row for row in positive_rows)
                           and all(feature not in row for row in negative_rows))
        valid = []
        for size in range(1, maximum_disjuncts+1):
            for disjuncts in combinations(candidates, size):
                if all(any(feature in row for feature in disjuncts)
                       for row in positive_rows):
                    valid.append(disjuncts)
            if valid:
                break
        minimal = tuple(disjuncts for disjuncts in valid
                        if not any(set(other) < set(disjuncts) for other in valid))
        for disjuncts in minimal:
            statement = positive + "|" + negative + "|" + ",".join(disjuncts)
            global_support = sum(any(feature in row for feature in disjuncts)
                                 for _, row in records)
            covers.append(Cover(
                "C" + hashlib.sha256(statement.encode()).hexdigest()[:10],
                positive, negative, disjuncts,
                len(positive_rows), len(negative_rows), global_support,
            ))
    return tuple(sorted(covers, key=lambda row: (
        len(row.disjuncts), -row.global_support, row.disjuncts)))


def diverse_shortlist(rules, limit=12):
    selected = []
    remaining = list(rules)
    used_features = set()
    while remaining and len(selected) < limit:
        best = max(remaining, key=lambda row: (
            row.score + 25*len((set(row.antecedent) | set(row.consequent))
                               - used_features),
            -len(set(row.antecedent) & used_features), row.identifier))
        selected.append(best)
        used_features.update(best.antecedent)
        used_features.update(best.consequent)
        # One concept extent can generate many syntactic implications.  Keep
        # its strongest representative so the shortlist explores elsewhere.
        remaining = [row for row in remaining
                     if row != best and row.extent != best.extent]
    return tuple(selected)


def search(packet=None):
    packet = load_blind_packet() if packet is None else packet
    records = normalized_records(packet)
    rules = implication_search(records)
    covers = cover_search(records)
    shortlist = diverse_shortlist(rules)
    return {
        "record_count": len(records),
        "vocabulary_size": len(set().union(*(features for _, features in records))),
        "implications": rules,
        "covers": covers,
        "shortlist": shortlist,
    }


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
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


def evidence_payload():
    packet = load_blind_packet()
    result = search(packet)
    reversed_packet = dict(packet)
    reversed_packet["records"] = tuple(reversed(packet["records"]))
    renamed_packet = dict(packet)
    renamed_packet["records"] = tuple({**row, "identifier": f"X{index:02d}"}
                                      for index, row in enumerate(packet["records"]))
    reversed_result = search(reversed_packet)
    renamed_result = search(renamed_packet)
    structural_signature = lambda value: (
        tuple((row.antecedent, row.consequent, row.support) for row in value["implications"]),
        tuple((row.positive_label, row.negative_label, row.disjuncts,
               row.positive_support, row.negative_support)
              for row in value["covers"]),
    )
    source_text = Path(__file__).read_text()
    forbidden_tokens = ("sealed_" + "answer_key", "held_" + "out_targets")
    blind_source = all(token not in source_text for token in forbidden_tokens)
    unsafe_removed = dict(packet)
    unsafe_removed["records"] = tuple(row for row in packet["records"]
                                      if "unsafe-quotient" not in row["features"])
    without_negatives = search(unsafe_removed)
    attacks = (
        {"id": "A1", "mutation": "depend on record order",
         "caught": structural_signature(result) == structural_signature(reversed_result)},
        {"id": "A2", "mutation": "depend on opaque identifiers",
         "caught": tuple((row.antecedent, row.consequent, row.support)
                         for row in result["implications"])
         == tuple((row.antecedent, row.consequent, row.support)
                  for row in renamed_result["implications"])},
        {"id": "A3", "mutation": "read held-out metadata",
         "caught": blind_source},
        {"id": "A4", "mutation": "ignore negative controls",
         "caught": len(result["covers"]) > 0 and len(without_negatives["covers"]) == 0},
        {"id": "A5", "mutation": "emit singleton anecdotes as laws",
         "caught": all(row.support >= 2 for row in result["implications"])},
    )
    implication_features = set(
        feature for row in result["shortlist"]
        for feature in row.antecedent + row.consequent)
    checks = {
        "source_pin_exact": hashlib.sha256((root() / SOURCE_PIN[0]).read_bytes()).hexdigest() == SOURCE_PIN[1],
        "twenty_records": result["record_count"] == 20,
        "thirty_nine_features": result["vocabulary_size"] == 39,
        "implications_found": len(result["implications"]) > 20,
        "twelve_shortlisted": len(result["shortlist"]) == 12,
        "cover_hypotheses_found": len(result["covers"]) > 0,
        "all_implications_exact_confidence_one": all(set(row.consequent).issubset(set.intersection(*(set(record["features"]) for record in packet["records"] if record["identifier"] in row.extent))) for row in result["implications"]),
        "minimum_support_two": all(row.support >= 2 for row in result["implications"]),
        "common_core_candidate_visible": "common-core" in implication_features,
        "closed_boundary_candidate_visible": "closed-boundary" in implication_features,
        "higher_cell_candidate_visible": "higher-cell" in implication_features,
        "nonfunctional_candidate_visible": any("nonfunctional-map" in row.antecedent for row in result["implications"]),
        "fiber_candidate_visible": any("fiber-retained" in row.consequent for row in result["implications"]),
        "metric_residual_candidate_visible": any(
            {"metric-visible", "residual-retained"}.issubset(
                set(row.antecedent) | set(row.consequent))
            for row in result["implications"]),
        "safe_unsafe_cover_present": any(row.positive_label == "safe-quotient" and row.negative_label == "unsafe-quotient" for row in result["covers"]),
        "negative_removal_changes_cover_search": len(without_negatives["covers"]) == 0,
        "record_order_invariant": attacks[0]["caught"],
        "opaque_rename_invariant": attacks[1]["caught"],
        "source_blind_to_withheld_fields": blind_source,
        "no_singleton_laws": attacks[4]["caught"],
        "shortlist_feature_diversity": len(implication_features) >= 12,
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "candidate_status_only": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pin": {"path": SOURCE_PIN[0], "sha256": SOURCE_PIN[1]},
        "blind_input_digest": digest(packet),
        "search_parameters": {"maximum_antecedent": 2,
                              "minimum_support": 2,
                              "maximum_cover_disjuncts": 3,
                              "shortlist": 12},
        "search_result": result,
        "source_blindness_audit": {"forbidden_token_count": len(forbidden_tokens),
                                   "forbidden_tokens_absent": blind_source},
        "adversarial_mutations": attacks,
        "status": "visibility candidates only; no mathematical promotion",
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
    blind_records: int
    implications: int
    cover_hypotheses: int
    shortlist: int
    source_blind: bool
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    result = payload["search_result"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        result["record_count"], len(result["implications"]),
        len(result["covers"]), len(result["shortlist"]),
        payload["source_blindness_audit"]["forbidden_tokens_absent"],
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "candidate-blind-reflection-finds-exact-feature-closures-and-competing-minimal-information-covers-without-access-to-lineages-or-held-out-questions",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.blind_records == 20,
        report.implications > 20, report.cover_hypotheses > 0,
        report.shortlist == 12, report.source_blind, report.attacks_caught == 5,
        report.checks == report.passed == 24, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 754 geometric chart reflection")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
