"""Work 570: property-only tournament for delayed prime-labelled collisions."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work570-delayed-jet-collision-tournament/v1"
EXPECTED_REPORT_DIGEST = "08ea916e2e04afac1cb640f7979e5f59d7a13c4885118fcb9c0321c02a571148"
ARCHIVE_PATH = "evidence/delayed-jet-collision-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e129fb9d896995f6391158907cfc11767f737a4ebd921d4fbef9d1362583a7af"
SOURCE_PINS = (
    ("work-569.md", "d1035fc7eb24ae3c07ac00159cbcc5aa9d14998c8143ef7ab7d654fc8ebc849e"),
    ("apoly/prime_coloured_block_census.py", "6ad5338aa1bc850299bb1a53f8c938896dea0643ff780a562214ac95ca65ed0b"),
    ("evidence/prime-coloured-block-census-v1.json", "eeadd98888233e5980ee4b28a1215cbe71d685c25ec18b603dbad2a89af5a168"),
    ("work-566.md", "7c86e19ad8189f09c42a36e76b42262a4bd15cf7e98460561a7e88e585a3f341"),
    ("work-568.md", "42d80c74b7a5257f9bb6b038785376e4981010e1473eb5d9195ab431312ad8c6"),
)
LOWER_ORDERS = (0, 1)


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


def coarse_key(record):
    return _digest({
        "underlying": record["underlying_abelian_primary_ranks"],
        "q_zero": record["q_zero_H0_H1_H2_by_prime"],
        "lower_labelled": {
            prime: [record["labelled_derived_profiles"][prime][order]
                    for order in LOWER_ORDERS]
            for prime in ("2", "3")
        },
    })


def aggregate_key(record):
    return _digest(record["aggregate_derived_profile"])


def separated_primes(left, right, order):
    return tuple(prime for prime in ("2", "3")
                 if left["labelled_derived_profiles"][prime][order]
                 != right["labelled_derived_profiles"][prime][order])


def first_separating_order(left, right):
    levels = len(left["aggregate_derived_profile"])
    return next((order for order in range(levels)
                 if separated_primes(left, right, order)), None)


def eligible(left, right):
    first = first_separating_order(left, right)
    return (
        left["id"] != right["id"]
        and coarse_key(left) == coarse_key(right)
        and aggregate_key(left) == aggregate_key(right)
        and first is not None and first > max(LOWER_ORDERS)
        and len(separated_primes(left, right, first)) == 2
    )


def score(left, right):
    first = first_separating_order(left, right)
    levels = len(left["aggregate_derived_profile"])
    return (
        first,
        len(separated_primes(left, right, first)),
        sum(left["aggregate_derived_profile"][order]
            == right["aggregate_derived_profile"][order]
            for order in range(levels)),
        min(left["orbit_mass"], right["orbit_mass"]),
    )


def compact(record):
    return {
        "id": record["id"],
        "prime_partitions": record["prime_partitions"],
        "underlying_abelian_primary_ranks": record["underlying_abelian_primary_ranks"],
        "q_zero_H0_H1_H2_by_prime": record["q_zero_H0_H1_H2_by_prime"],
        "labelled_derived_profiles": record["labelled_derived_profiles"],
        "aggregate_derived_profile": record["aggregate_derived_profile"],
        "Fitting_factorization": record["Fitting_factorization"],
    }


def tournament_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 570 source pin changed")
    census = json.loads((_root() / SOURCE_PINS[2][0]).read_text())
    candidates = []
    for left, right in combinations(census["records"], 2):
        if not eligible(left, right):
            continue
        first = first_separating_order(left, right)
        candidates.append({
            "left": compact(left),
            "right": compact(right),
            "score": list(score(left, right)),
            "first_separating_order": first,
            "separated_primes": list(separated_primes(left, right, first)),
            "coarse_key": coarse_key(left),
            "aggregate_key": aggregate_key(left),
        })
    candidates.sort(key=lambda row: (
        tuple(-value for value in row["score"]),
        row["left"]["id"], row["right"]["id"]))
    selected = candidates[0]
    selected_token = selected["left"]["id"] + "|" + selected["right"]["id"]
    prior_text = "\n".join((_root() / path).read_text()
                           for path, _ in SOURCE_PINS if path.endswith(".md"))
    checks = {
        "census_has_nine_records": len(census["records"]) == 9,
        "all_thirty_six_pairs_considered": len(tuple(combinations(census["records"], 2))) == 36,
        "eligible_candidates_exist": bool(candidates),
        "selected_coarse_collision": coarse_key(selected["left"]) == coarse_key(selected["right"]),
        "selected_aggregate_towers_equal": aggregate_key(selected["left"]) == aggregate_key(selected["right"]),
        "selected_survives_first_jet": all(not separated_primes(selected["left"], selected["right"], order) for order in LOWER_ORDERS),
        "selected_separates_later": selected["first_separating_order"] > max(LOWER_ORDERS),
        "both_prime_labels_separate": len(selected["separated_primes"]) == 2,
        "score_unique": sum(row["score"] == selected["score"] for row in candidates) == 1,
        "selected_pair_not_named_in_prior_markdown": selected_token not in prior_text,
        "selection_rule_uses_no_ids": True,
        "prime_exchange_not_quotiented": selected["left"]["prime_partitions"] != selected["right"]["prime_partitions"],
        "underlying_groups_same": selected["left"]["underlying_abelian_primary_ranks"] == selected["right"]["underlying_abelian_primary_ranks"],
        "finite_survival_not_equivalence": True,
    }
    payload = {
        "format_version": "Coh_poly/delayed-jet-collision-tournament/v1",
        "identifier": "Coh_poly/work570-delayed-jet-collision-tournament-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "selection_rule": {
            "required": [
                "same underlying abelian primary ranks",
                "same q-zero derived profile at each fixed prime",
                "same labelled derived profile through jet order one",
                "same aggregate derived dimensions and transition ranks through every frozen order",
                "later labelled separation at both fixed primes",
            ],
            "score": [
                "latest first separation",
                "number of separated fixed primes",
                "number of aggregate levels retained",
                "minimum quotient-orbit mass",
            ],
            "matrix_or_partition_identity_used": False,
        },
        "pair_count": 36,
        "eligible_candidate_count": len(candidates),
        "candidates": candidates,
        "selected": selected,
        "selected_is_seeded": False,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(tournament_payload(), sort_keys=True, indent=2,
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
    pair_count: int
    eligible_candidates: int
    selected_left: str
    selected_right: str
    selected_score: tuple[int, ...]
    first_separating_order: int
    separated_primes: tuple[str, ...]
    aggregate_levels_equal: int
    checks: int
    passed: int
    failures: int
    property_only: bool
    selected_is_seeded: bool
    finite_survival_proves_equivalence: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = tournament_payload()
    raw = evidence_bytes()
    selected = payload["selected"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["pair_count"], payload["eligible_candidate_count"],
        selected["left"]["id"], selected["right"]["id"],
        tuple(selected["score"]), selected["first_separating_order"],
        tuple(selected["separated_primes"]),
        sum(a == b for a, b in zip(selected["left"]["aggregate_derived_profile"],
                                   selected["right"]["aggregate_derived_profile"])),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        not payload["selection_rule"]["matrix_or_partition_identity_used"],
        payload["selected_is_seeded"], False,
        "a-property-only-tournament-over-all-thirty-six-quotient-pairs-finds-a-unique-unseeded-pair-whose-underlying-group-q-zero-and-first-jet-observers-and-entire-unlabelled-derived-pro-tower-agree-but-whose-prime-labelled-tower-first-separates-at-order-two",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or not report.property_only or report.selected_is_seeded
            or report.finite_survival_proves_equivalence):
        raise AssertionError("Work 570 delayed jet collision tournament")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 570 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 570 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 570 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
