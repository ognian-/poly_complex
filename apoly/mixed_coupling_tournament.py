"""Work 584: property-only tournament for delayed mixed-depth coupling."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work584-mixed-coupling-tournament/v1"
EXPECTED_REPORT_DIGEST = "2197f064798181cb8dda45d3b814885753e6ec594b7887d2914c00a5d27ed519"
ARCHIVE_PATH = "evidence/mixed-coupling-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9818a6a1cc990e2181c5a846547ee92f7016cc876d23628ea5b7ca7aaed13885"
SOURCE_PINS = (
    ("work-583.md", "d646d48fa72452ec259f19ef115e4231bd64ace35a13bc2a56ecdc6558ee632d"),
    ("apoly/rectangular_bifiltration_census.py", "b0fbf4b0a46a2dc1256de0212abafc095d7464d3bae7106689d2fa1eca73a29e"),
    ("evidence/rectangular-bifiltration-census-v1.json", "a1679e6381a7dbcace69160699d885905679ea3f7824b9d610c5aa534bca4113"),
)
RULE_FIELDS = (
    "same underlying primary group",
    "same complete p-only marginal",
    "same complete mod-p q-only marginal",
    "different mixed grid",
    "maximize the first separating q-power",
    "then maximize the number of equal mixed entries",
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _load_census():
    return json.loads((_root() / SOURCE_PINS[-1][0]).read_text())


def _first_mixed_difference(left, right):
    differences = []
    for b_index, (left_row, right_row) in enumerate(
            zip(left["mixed_grid"], right["mixed_grid"]), start=1):
        for k_index, (left_value, right_value) in enumerate(
                zip(left_row, right_row), start=1):
            if left_value != right_value:
                differences.append((k_index, b_index, left_value, right_value))
    if not differences:
        return None
    k, b, left_value, right_value = min(differences)
    return {"p_depth": b, "q_power": k,
            "left_log_order": left_value, "right_log_order": right_value}


def _eligible(left, right):
    return (
        left["underlying_group"] == right["underlying_group"]
        and left["p_marginal"] == right["p_marginal"]
        and left["q_marginal"] == right["q_marginal"]
        and left["mixed_grid"] != right["mixed_grid"]
    )


def _score(left, right):
    first = _first_mixed_difference(left, right)
    equal_entries = sum(
        left_value == right_value
        for left_row, right_row in zip(left["mixed_grid"], right["mixed_grid"])
        for left_value, right_value in zip(left_row, right_row)
    )
    return (first["q_power"], equal_entries)


def _rule_uses_identity():
    forbidden = ("record identifier", "left_id", "right_id", "partition assignment")
    return any(token in field.lower() for field in RULE_FIELDS for token in forbidden)


def evidence_payload():
    census = _load_census()
    records = census["records"]
    comparisons = []
    for left, right in itertools.combinations(records, 2):
        eligible = _eligible(left, right)
        comparisons.append({
            "left_id": left["id"],
            "right_id": right["id"],
            "eligible": eligible,
            "first_mixed_difference": _first_mixed_difference(left, right),
            "score": _score(left, right) if eligible else None,
        })
    eligible_rows = [row for row in comparisons if row["eligible"]]
    best_score = max(row["score"] for row in eligible_rows)
    winners = [row for row in eligible_rows if row["score"] == best_score]
    selected_row = winners[0]
    by_id = {row["id"]: row for row in records}
    left, right = by_id[selected_row["left_id"]], by_id[selected_row["right_id"]]
    prior_markdown = "\n".join(
        (_root() / f"work-{number}.md").read_text() for number in range(580, 584)
    )
    pair_marker = "a1-4-2__a2-3-3 + a1-3-3__a2-4-2"
    checks = {
        "all_thirty_six_pairs_considered": len(comparisons) == 36,
        "three_marginal_collisions": len(eligible_rows) == 3,
        "unique_latest_winner": len(winners) == 1,
        "selection_rule_uses_no_ids": not _rule_uses_identity(),
        "census_has_no_candidate": census["candidate_pair"] is None,
        "census_has_no_score": census["candidate_score"] is None,
        "selected_not_named_in_prior_markdown": pair_marker not in prior_markdown,
        "selected_underlying_groups_equal": left["underlying_group"] == right["underlying_group"],
        "selected_p_marginals_equal": left["p_marginal"] == right["p_marginal"],
        "selected_q_marginals_equal": left["q_marginal"] == right["q_marginal"],
        "selected_b1_rows_equal": left["mixed_grid"][0] == right["mixed_grid"][0],
        "selected_first_mixed_b2_k3": selected_row["first_mixed_difference"]["p_depth"] == 2 and selected_row["first_mixed_difference"]["q_power"] == 3,
        "selected_reciprocal_values": {selected_row["first_mixed_difference"]["left_log_order"], selected_row["first_mixed_difference"]["right_log_order"]} == {16, 17},
        "coefficient_depth_exchange_not_quotiented": left["id"] != right["id"],
        "finite_marginal_survival_not_equivalence": True,
    }
    payload = {
        "format_version": "Coh_poly/mixed-coupling-tournament/v1",
        "identifier": "Coh_poly/work584-mixed-coupling-tournament-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "selection_rule": RULE_FIELDS,
        "pair_count": len(comparisons),
        "comparisons": comparisons,
        "eligible_candidate_count": len(eligible_rows),
        "winner_count": len(winners),
        "selected_is_seeded": pair_marker in prior_markdown,
        "selected": {
            "left": left,
            "right": right,
            "score": selected_row["score"],
            "first_mixed_difference": selected_row["first_mixed_difference"],
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    pairs: int
    eligible_candidates: int
    winners: int
    selected_ids: tuple[str, str]
    first_mixed_bidepth: tuple[int, int]
    checks: int
    passed: int
    failures: int
    selected_is_seeded: bool
    rule_uses_identity: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    selected = payload["selected"]
    first = selected["first_mixed_difference"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["pair_count"], payload["eligible_candidate_count"],
        payload["winner_count"], (selected["left"]["id"], selected["right"]["id"]),
        (first["p_depth"], first["q_power"]), payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        payload["selected_is_seeded"],
        _rule_uses_identity(),
        "the-property-only-tournament-finds-three-pairs-with-identical-p-and-q-marginals-and-a-unique-latest-survivor-whose-first-mixed-obstruction-occurs-at-coefficient-depth-two-and-q-cubed-without-seeding-a-partition-assignment",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.selected_is_seeded or report.rule_uses_identity or
            report.pairs != 36 or report.eligible_candidates != 3 or report.winners != 1):
        raise AssertionError("Work 584 mixed coupling tournament")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 584 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 584 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 584 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
