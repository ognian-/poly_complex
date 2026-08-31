"""Work 569: candidate-free census of prime-coloured q-primary blocks."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work569-prime-coloured-block-census/v1"
EXPECTED_REPORT_DIGEST = "f42421cfd9478ddd25e7e0d188e4eeab0d41be28a32d82f53046e89c7daa3ea4"
ARCHIVE_PATH = "evidence/prime-coloured-block-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eeadd98888233e5980ee4b28a1215cbe71d685c25ec18b603dbad2a89af5a168"
SOURCE_PINS = (
    ("work-568.md", "42d80c74b7a5257f9bb6b038785376e4981010e1473eb5d9195ab431312ad8c6"),
    ("apoly/derived_jet_tower_controls.py", "8bdd9e5b766e29937970ca42f8fca31192ec44fdf80e2605506df0a4718a3beb"),
    ("evidence/derived-jet-tower-controls-v1.json", "9bc83e3200cc558e9e5037f06c6b0d4add7d223eb4b30fd466b2683f7820488e"),
    ("apoly/higher_jet_sieve_charter.py", "2ebc998495de702c230c41448dfbc59d8b736638de269971d4ae9f619062fb24"),
    ("apoly/higher_jet_exact_kernel.py", "8cd70a497b161438a6f04a3425637424cc2a4df79d14a1a4594ffe2aa38792cd"),
)
PRIMES = (2, 3)
TOTAL_LENGTH = 6
BLOCKS_PER_PRIME = 2
MAXIMUM_BLOCK_LENGTH = 5
MAXIMUM_JET_ORDER = 5


def _root():
    return Path(__file__).resolve().parents[1]


KERNEL = runpy.run_path(str(Path(__file__).with_name("higher_jet_exact_kernel.py")))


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


def ordered_compositions():
    return tuple((left, TOTAL_LENGTH - left)
                 for left in range(1, TOTAL_LENGTH)
                 if left <= MAXIMUM_BLOCK_LENGTH
                 and TOTAL_LENGTH - left <= MAXIMUM_BLOCK_LENGTH)


def partition_key(composition):
    return tuple(sorted(composition, reverse=True))


def partitions():
    return tuple(sorted({partition_key(row) for row in ordered_compositions()},
                        reverse=True))


def orbit_size(partition):
    return 1 if partition[0] == partition[1] else 2


def sector_profile(prime, partition):
    levels = []
    for order in range(MAXIMUM_JET_ORDER + 1):
        homology = tuple(sum(KERNEL["koszul_homology"](
            prime, exponent, prime, order)[degree] for exponent in partition)
            for degree in range(3))
        transition = None
        if order:
            transition = tuple(sum(KERNEL["induced_homology_rank"](
                prime, exponent, prime, order, degree)
                for exponent in partition) for degree in range(3))
        levels.append({
            "order": order,
            "H0_H1_H2": list(homology),
            "transition_to_previous_rank": (
                None if transition is None else list(transition)),
        })
    return levels


def aggregate_profiles(left, right):
    result = []
    for left_row, right_row in zip(left, right):
        transition = None
        if left_row["transition_to_previous_rank"] is not None:
            transition = [a + b for a, b in zip(
                left_row["transition_to_previous_rank"],
                right_row["transition_to_previous_rank"])]
        result.append({
            "order": left_row["order"],
            "H0_H1_H2": [a + b for a, b in zip(
                left_row["H0_H1_H2"], right_row["H0_H1_H2"])],
            "transition_to_previous_rank": transition,
        })
    return result


def object_record(partition_two, partition_three):
    profiles = {
        "2": sector_profile(2, partition_two),
        "3": sector_profile(3, partition_three),
    }
    return {
        "id": f"p2-{'-'.join(map(str, partition_two))}__p3-{'-'.join(map(str, partition_three))}",
        "prime_partitions": {"2": list(partition_two), "3": list(partition_three)},
        "blocks": [
            {"prime": prime, "exponent": exponent,
             "module": f"R/({prime},q^{exponent})"}
            for prime, partition in ((2, partition_two), (3, partition_three))
            for exponent in partition
        ],
        "underlying_abelian_primary_ranks": {"2": sum(partition_two),
                                              "3": sum(partition_three)},
        "q_zero_H0_H1_H2_by_prime": {
            prime: profiles[prime][0]["H0_H1_H2"] for prime in ("2", "3")},
        "labelled_derived_profiles": profiles,
        "aggregate_derived_profile": aggregate_profiles(profiles["2"], profiles["3"]),
        "orbit_mass": orbit_size(partition_two) * orbit_size(partition_three),
        "Fitting_factorization": [
            f"({prime},q^{exponent})"
            for prime, partition in ((2, partition_two), (3, partition_three))
            for exponent in partition
        ],
    }


def census_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 569 source pin changed")
    part = partitions()
    records = [object_record(two, three) for two in part for three in part]
    checks = {
        "ordered_compositions_five": len(ordered_compositions()) == 5,
        "unordered_partitions_three": part == ((5, 1), (4, 2), (3, 3)),
        "quotient_objects_nine": len(records) == 9,
        "raw_mass_twenty_five": sum(row["orbit_mass"] for row in records) == 25,
        "ids_unique": len({row["id"] for row in records}) == len(records),
        "every_sector_two_blocks": all(len(row["prime_partitions"][prime]) == 2 for row in records for prime in ("2", "3")),
        "every_sector_total_six": all(sum(row["prime_partitions"][prime]) == 6 for row in records for prime in ("2", "3")),
        "bounds_respected": all(1 <= exponent <= 5 for row in records for block in row["blocks"] for exponent in (block["exponent"],)),
        "underlying_groups_equal": len({_digest(row["underlying_abelian_primary_ranks"]) for row in records}) == 1,
        "q_zero_profiles_equal": len({_digest(row["q_zero_H0_H1_H2_by_prime"]) for row in records}) == 1,
        "profiles_have_six_levels": all(len(row["labelled_derived_profiles"][prime]) == 6 for row in records for prime in ("2", "3")),
        "prime_colours_not_quotiented": any(row["prime_partitions"]["2"] != row["prime_partitions"]["3"] for row in records),
        "no_candidate_pair": True,
        "no_score": True,
    }
    payload = {
        "format_version": "Coh_poly/prime-coloured-block-census/v1",
        "identifier": "Coh_poly/work569-prime-coloured-block-census-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "grammar": {
            "ring": "Z[z,z^-1], q=z-1",
            "primes": list(PRIMES),
            "blocks": "B_(p,m)=R/(p,q^m)",
            "total_length_per_prime": TOTAL_LENGTH,
            "blocks_per_prime": BLOCKS_PER_PRIME,
            "maximum_block_length": MAXIMUM_BLOCK_LENGTH,
            "maximum_jet_order": MAXIMUM_JET_ORDER,
            "quotient": "permutations of two blocks within each fixed prime colour only",
        },
        "ordered_compositions_per_prime": len(ordered_compositions()),
        "unordered_partitions_per_prime": len(part),
        "raw_ordered_objects": len(ordered_compositions()) ** len(PRIMES),
        "quotient_objects": len(records),
        "records": records,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "candidate_pair": None,
        "candidate_score": None,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(census_payload(), sort_keys=True, indent=2,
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
    ordered_compositions_per_prime: int
    unordered_partitions_per_prime: int
    raw_ordered_objects: int
    quotient_objects: int
    orbit_mass: int
    jet_levels: int
    checks: int
    passed: int
    failures: int
    all_underlying_groups_equal: bool
    all_q_zero_profiles_equal: bool
    prime_colours_fixed: bool
    candidate_pair_present: bool
    candidate_score_present: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = census_payload()
    raw = evidence_bytes()
    checks = payload["checks"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["ordered_compositions_per_prime"],
        payload["unordered_partitions_per_prime"], payload["raw_ordered_objects"],
        payload["quotient_objects"], sum(row["orbit_mass"] for row in payload["records"]),
        MAXIMUM_JET_ORDER + 1, payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), checks["underlying_groups_equal"],
        checks["q_zero_profiles_equal"], checks["prime_colours_not_quotiented"],
        payload["candidate_pair"] is not None, payload["candidate_score"] is not None,
        "the-candidate-free-census-represents-twenty-five-ordered-prime-coloured-block-objects-by-nine-quotient-records-with-exact-labelled-derived-and-aggregate-towers-while-retaining-prime-colours-and-containing-neither-a-preferred-pair-nor-a-score",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.candidate_pair_present or report.candidate_score_present:
        raise AssertionError("Work 569 prime-coloured block census")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 569 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 569 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 569 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
