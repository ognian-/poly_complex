"""Work 602: property-only tournament on the frozen CRT census."""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work602-crt-sign-tournament/v1"
EXPECTED_REPORT_DIGEST = "880f5738090803cf2e01ed7abe549e2a1d9a71702f0f906cad0196e41246a071"
ARCHIVE_PATH = "evidence/crt-sign-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0e2e572549c7b3d4647b856b807ff9b38120aba21ef380e85e4cb465f2687fb7"
SOURCE_PINS = (
    ("work-601.md", "af01c573953e0fc47ee56c4f41235b736de318417647d8b0b553133b8383e581"),
    ("apoly/crt_orientation_census.py", "90683a806ed5827eb2b3a9f3c5dd184d405b772dd398dd28b1b5c14a41c06a86"),
    ("evidence/crt-orientation-census-v1.json", "b28900b92313cbe8bf563272d73a680252390af18834ac88dff3e39a278c360d"),
)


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
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def sign_set(left, right, modulus):
    return tuple(sign for sign in (1, -1)
                 if right % modulus == (sign * left) % modulus)


def inspect_object(row):
    modulus = row["modulus"]
    left, right = row["pair"]
    local = tuple({
        "modulus": component["modulus"],
        "signs": sign_set(left, right, component["modulus"]),
    } for component in row["prime_power_components"])
    global_signs = sign_set(left, right, modulus)
    every_local = all(entry["signs"] for entry in local)
    rigid = sum(len(entry["signs"]) == 1 for entry in local)
    required_signs = tuple(sorted({sign for entry in local
                                   for sign in entry["signs"]}))
    eligible = every_local and not global_signs
    return {
        "id": row["id"],
        "modulus": modulus,
        "pair": row["pair"],
        "local_signs": local,
        "global_signs": global_signs,
        "every_local_signed_equivalence": every_local,
        "global_signed_equivalence": bool(global_signs),
        "rigid_components": rigid,
        "distinct_required_signs": len(required_signs),
        "eligible": eligible,
        "ranking_key": [modulus, -rigid, -len(required_signs)],
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 602 source pin changed")
    census = json.loads((root() / SOURCE_PINS[2][0]).read_text())
    inspected = tuple(inspect_object(row) for row in census["objects"])
    eligible = tuple(row for row in inspected if row["eligible"])
    best_key = min(row["ranking_key"] for row in eligible)
    winners = tuple(row for row in eligible if row["ranking_key"] == best_key)
    distribution = Counter(row["modulus"] for row in eligible)
    selection_rule = {
        "eligibility": (
            "the pair is signed-equivalent on every maximal prime-power CRT "
            "component and has no single global sign"
        ),
        "ranking": (
            "minimize N, then maximize rigid local components, then maximize "
            "the number of distinct locally required signs"
        ),
        "identity_tie_break": None,
        "winner_may_be_multiple": True,
    }
    checks = {
        "all_1111_objects_inspected": len(inspected) == census["quotient_objects"] == 1111,
        "census_had_no_candidate": census["candidate_pair"] is None,
        "census_had_no_score": census["candidate_score"] is None,
        "thirty_eligible_objects": len(eligible) == 30,
        "seven_eligible_moduli": len(distribution) == 7,
        "eligible_distribution_exact": dict(sorted(distribution.items()))
        == {12: 2, 15: 4, 20: 4, 21: 6, 24: 4, 28: 6, 30: 4},
        "earliest_modulus_twelve": best_key[0] == 12,
        "two_complementary_winners": len(winners) == 2,
        "winner_pairs_exact": {tuple(row["pair"]) for row in winners}
        == {(1, 5), (1, 7)},
        "winner_components_four_and_three": all(
            tuple(entry["modulus"] for entry in row["local_signs"]) == (4, 3)
            for row in winners
        ),
        "winner_signatures_complementary": {
            tuple(entry["signs"][0] for entry in row["local_signs"])
            for row in winners
        } == {(1, -1), (-1, 1)},
        "winner_has_no_global_sign": all(not row["global_signs"] for row in winners),
        "all_eligible_have_mixed_sign_requirement": all(
            row["distinct_required_signs"] == 2 for row in eligible
        ),
        "property_only_rule": selection_rule["identity_tie_break"] is None,
        "multiple_winner_not_hidden": selection_rule["winner_may_be_multiple"]
        and len(winners) == 2,
        "selected_was_not_seeded": all(
            row["id"] not in (census["candidate_pair"] or ()) for row in winners
        ),
    }
    payload = {
        "format_version": "Coh_poly/crt-sign-tournament/v1",
        "identifier": "Coh_poly/work602-crt-sign-tournament-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "selection_rule": selection_rule,
        "object_count": len(inspected),
        "eligible_count": len(eligible),
        "eligible_modulus_distribution": dict(sorted(distribution.items())),
        "winner_key": best_key,
        "winner_count": len(winners),
        "winners": winners,
        "selected_is_seeded": False,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    objects: int
    eligible: int
    eligible_moduli: int
    winner_modulus: int
    winner_count: int
    winner_pairs: tuple[tuple[int, int], ...]
    winner_signatures: tuple[tuple[int, ...], ...]
    selected_is_seeded: bool
    identity_tie_break_used: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    winners = payload["winners"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), payload["object_count"],
        payload["eligible_count"], len(payload["eligible_modulus_distribution"]),
        payload["winner_key"][0], payload["winner_count"],
        tuple(tuple(row["pair"]) for row in winners),
        tuple(tuple(entry["signs"][0] for entry in row["local_signs"])
              for row in winners),
        payload["selected_is_seeded"],
        payload["selection_rule"]["identity_tie_break"] is not None,
        "the-unseeded-property-only-tournament-finds-thirty-local-global-sign-failures-and-two-honest-complementary-earliest-winners-at-N-twelve-namely-actions-one-versus-five-and-one-versus-seven-with-local-signatures-plus-minus-and-minus-plus",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 16,
        report.objects == 1111,
        report.eligible == 30 and report.eligible_moduli == 7,
        report.winner_modulus == 12 and report.winner_count == 2,
        set(report.winner_pairs) == {(1, 5), (1, 7)},
        set(report.winner_signatures) == {(1, -1), (-1, 1)},
        not report.selected_is_seeded,
        not report.identity_tie_break_used,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 602 CRT sign tournament")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
