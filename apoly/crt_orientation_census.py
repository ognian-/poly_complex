"""Work 601: candidate-free CRT orientation grammar and census."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work601-crt-orientation-census/v1"
EXPECTED_REPORT_DIGEST = "157a34beaad3bfa58a32a4f46f9e47fcd3f1c8b2d4439e9bb39c12f3d4cbda50"
ARCHIVE_PATH = "evidence/crt-orientation-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b28900b92313cbe8bf563272d73a680252390af18834ac88dff3e39a278c360d"
SOURCE_PINS = (
    ("work-600.md", "94fa0121f22b9ef13b4c3580726cff30bf46db2f61fc06a88e41c9a901c66530"),
    ("apoly/orientation_reversal_criterion.py", "e3da9633ab78482fb56dc11e527d0d7e722f745de5e47ee28ece8699d7a0227f"),
    ("evidence/orientation-reversal-criterion-v1.json", "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"),
    ("work-597.md", "16efb9dd4e0284f3492bc11f4f6425e019a1b4115b91cca71f96aae9b6880852"),
    ("apoly/rank_d_orientation_reopening_charter.py", "ee72bd76b611b3c02bc895e508118789762e6da2fe118ab5ae45e5ad2863a593"),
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


def prime_power_components(modulus):
    remaining = modulus
    components = []
    prime = 2
    while prime * prime <= remaining:
        if remaining % prime == 0:
            power = 1
            while remaining % prime == 0:
                remaining //= prime
                power *= prime
            components.append(power)
        prime += 1
    if remaining > 1:
        components.append(remaining)
    return tuple(components)


def units(modulus):
    return tuple(value for value in range(modulus) if gcd(value, modulus) == 1)


def pair_orbit(pair, modulus):
    left, right = pair
    return {
        (left, right),
        (right, left),
        ((-left) % modulus, (-right) % modulus),
        ((-right) % modulus, (-left) % modulus),
    }


def canonical_pair(pair, modulus):
    return min(pair_orbit(pair, modulus))


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 601 source pin changed")
    modulus_records = []
    objects = []
    raw_total = 0
    for modulus in range(2, 31):
        unit_values = units(modulus)
        raw = tuple((left, right) for left in unit_values for right in unit_values)
        quotient = tuple(sorted({canonical_pair(pair, modulus) for pair in raw}))
        components = prime_power_components(modulus)
        raw_total += len(raw)
        modulus_records.append({
            "modulus": modulus,
            "prime_power_components": components,
            "component_count": len(components),
            "units": len(unit_values),
            "raw_ordered_pairs": len(raw),
            "quotient_pairs": len(quotient),
            "orbit_mass": sum(len(pair_orbit(pair, modulus)) for pair in quotient),
        })
        objects.extend({
            "id": f"N{modulus}:{left}:{right}",
            "modulus": modulus,
            "pair": [left, right],
            "prime_power_components": [
                {"modulus": component,
                 "left": left % component,
                 "right": right % component}
                for component in components
            ],
        } for left, right in quotient)

    grammar = {
        "rank": 1,
        "modulus_range": [2, 30],
        "actions": "all units a,b in Z/N",
        "raw_objects": "ordered action pairs (a,b)",
        "quotient": "pair exchange and simultaneous global negation only",
        "localization": "restriction to every maximal prime-power CRT factor",
        "candidate_property_present": False,
        "selection_score_present": False,
        "orientation_signs_computed": False,
    }
    checks = {
        "twenty_nine_moduli": len(modulus_records) == 29,
        "range_exact": (modulus_records[0]["modulus"],
                        modulus_records[-1]["modulus"]) == (2, 30),
        "rank_one_only": grammar["rank"] == 1,
        "unit_actions_only": all(
            gcd(entry, row["modulus"]) == 1
            for row in objects for entry in row["pair"]
        ),
        "prime_power_components_pairwise_coprime": all(
            all(gcd(left, right) == 1 for i, left in enumerate(row["prime_power_components"])
                for right in row["prime_power_components"][i + 1:])
            for row in modulus_records
        ),
        "prime_power_components_multiply_to_N": all(
            __import__("math").prod(row["prime_power_components"]) == row["modulus"]
            for row in modulus_records
        ),
        "raw_mass_matches_totient_squares": all(
            row["raw_ordered_pairs"] == row["units"] ** 2 for row in modulus_records
        ),
        "all_objects_are_canonical": all(
            tuple(row["pair"]) == canonical_pair(tuple(row["pair"]), row["modulus"])
            for row in objects
        ),
        "object_ids_unique": len({row["id"] for row in objects}) == len(objects),
        "no_candidate_property": not grammar["candidate_property_present"],
        "no_selection_score": not grammar["selection_score_present"],
        "no_orientation_signs": not grammar["orientation_signs_computed"],
        "simultaneous_not_independent_negation": "simultaneous" in grammar["quotient"],
        "composite_multi_component_objects_present": any(
            row["component_count"] >= 2 for row in modulus_records
        ),
        "census_nonempty": bool(objects) and raw_total > len(objects),
    }
    payload = {
        "format_version": "Coh_poly/crt-orientation-census/v1",
        "identifier": "Coh_poly/work601-crt-orientation-census-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "grammar": grammar,
        "modulus_records": modulus_records,
        "objects": objects,
        "raw_ordered_objects": raw_total,
        "quotient_objects": len(objects),
        "candidate_pair": None,
        "candidate_score": None,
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
    moduli: int
    raw_ordered_objects: int
    quotient_objects: int
    multi_component_moduli: int
    candidate_pair: object
    candidate_score: object
    orientation_signs_computed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rows = payload["modulus_records"]
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), len(rows),
        payload["raw_ordered_objects"], payload["quotient_objects"],
        sum(row["component_count"] >= 2 for row in rows),
        payload["candidate_pair"], payload["candidate_score"],
        payload["grammar"]["orientation_signs_computed"],
        "the-frozen-rank-one-CRT-grammar-enumerates-every-unit-action-pair-for-moduli-two-through-thirty-modulo-only-pair-exchange-and-simultaneous-global-reversal-with-no-candidate-score-or-local-sign-test-embedded",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        not report.failures,
        report.checks == report.passed == 15,
        report.moduli == 29,
        report.raw_ordered_objects > report.quotient_objects > 0,
        report.multi_component_moduli > 0,
        report.candidate_pair is None,
        report.candidate_score is None,
        not report.orientation_signs_computed,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 601 CRT orientation census")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
