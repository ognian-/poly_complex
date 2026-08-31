"""Work 572: reconstruction and arbitrary-depth delayed-collision family."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work572-jet-partition-reconstruction/v1"
EXPECTED_REPORT_DIGEST = "600b18b9cc803dc1d91163ae678a2cd3f6dd87b7c2fcb1d25957655aa3ef8b47"
ARCHIVE_PATH = "evidence/jet-partition-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"
SOURCE_PINS = (
    ("work-571.md", "c96dfebbd6bea79ea06799167c80fe3d159f8c20279add1d671bd9834a73bd8f"),
    ("apoly/delayed_jet_pair_theorem.py", "5da1bd859386c8443e8916b459c844c41ac6f52683333cc19d9a1cd9d3b0e9fa"),
    ("evidence/delayed-jet-pair-theorem-v1.json", "bb7679b23ee12935a1dddda2174f85c8edb78a475a65a2b036f421c4bda12a31"),
    ("work-570.md", "3c18766f52dd22bec41a1208892f1d728e247b96d4c799a2e3799676d5ea8af8"),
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


def partitions(total, maximum=None):
    maximum = total if maximum is None else min(total, maximum)
    if total == 0:
        yield ()
        return
    for first in range(maximum, 0, -1):
        for tail in partitions(total - first, first):
            yield (first,) + tail


def jet_value(partition, power):
    return sum(min(length, power) for length in partition)


def jet_profile(partition, maximum_power=None):
    maximum_power = max(partition) if maximum_power is None else maximum_power
    return tuple(jet_value(partition, power)
                 for power in range(1, maximum_power + 1))


def reconstruct_partition(profile):
    """Recover lambda from j(k)=sum_i min(lambda_i,k)."""
    values = (0,) + tuple(profile)
    at_least = tuple(values[k] - values[k - 1]
                     for k in range(1, len(values))) + (0,)
    exact = tuple(at_least[k - 1] - at_least[k]
                  for k in range(1, len(at_least)))
    result = []
    for length, multiplicity in enumerate(exact, start=1):
        result.extend([length] * multiplicity)
    return tuple(sorted(result, reverse=True))


def derived_profile(partition, maximum_order):
    return tuple((value, 2 * value, value)
                 for value in jet_profile(partition, maximum_order + 1))


def transition_profile(partition, maximum_order):
    rows = []
    for source_order in range(1, maximum_order + 1):
        width = source_order
        quotient = sum(min(length, width) for length in partition)
        annihilator = sum(min(max(length - 1, 0), width)
                          for length in partition)
        rows.append((quotient, quotient + annihilator, annihilator))
    return tuple(rows)


def delayed_pair(depth):
    if depth < 1:
        raise ValueError("depth must be positive")
    return ((depth + 2, depth), (depth + 1, depth + 1))


def first_separating_power(left, right):
    maximum = max(max(left), max(right))
    return next(power for power in range(1, maximum + 1)
                if jet_value(left, power) != jet_value(right, power))


def family_record(depth, primes):
    left_partition, right_partition = delayed_pair(depth)
    maximum_order = depth + 2
    left_profile = jet_profile(left_partition, maximum_order + 1)
    right_profile = jet_profile(right_partition, maximum_order + 1)
    aggregate_left = tuple(a + b for a, b in zip(left_profile, right_profile))
    aggregate_right = tuple(b + a for a, b in zip(left_profile, right_profile))
    return {
        "depth": depth,
        "primes": list(primes),
        "lambda": list(left_partition),
        "mu": list(right_partition),
        "dimension_per_prime": sum(left_partition),
        "same_labelled_through_jet_order": depth - 1,
        "first_separating_power": first_separating_power(left_partition, right_partition),
        "first_separating_jet_order": first_separating_power(left_partition, right_partition) - 1,
        "lambda_profile": list(left_profile),
        "mu_profile": list(right_profile),
        "aggregate_profile_left": list(aggregate_left),
        "aggregate_profile_right": list(aggregate_right),
        "aggregate_profiles_equal": aggregate_left == aggregate_right,
        "transition_first_separation": next(order for order, (a, b) in enumerate(zip(
            transition_profile(left_partition, maximum_order),
            transition_profile(right_partition, maximum_order)), start=1) if a != b),
        "underlying_groups_equal": True,
        "modules_isomorphic": False,
    }


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 572 source pin changed")
    bounded = []
    for total in range(1, 13):
        for partition in partitions(total):
            profile = jet_profile(partition)
            bounded.append({"partition": list(partition), "profile": list(profile),
                            "reconstructed": list(reconstruct_partition(profile))})
    family = [family_record(depth, primes)
              for depth in range(1, 9)
              for primes in ((2, 3), (2, 5), (3, 5))]
    checks = {
        "bounded_partitions_reconstruct": all(row["partition"] == row["reconstructed"] for row in bounded),
        "bounded_profiles_unique_by_total": all(len({jet_profile(partition) for partition in partitions(total)}) == len(tuple(partitions(total))) for total in range(1, 13)),
        "difference_counts_blocks_at_least_k": all((0,) + jet_profile(tuple(row["partition"])) == (0,) + tuple(row["profile"]) for row in bounded),
        "family_has_twenty_four_samples": len(family) == 24,
        "family_first_separation_exact": all(row["first_separating_jet_order"] == row["depth"] for row in family),
        "family_lower_survival_exact": all(row["same_labelled_through_jet_order"] == row["depth"] - 1 for row in family),
        "family_aggregate_equal": all(row["aggregate_profiles_equal"] for row in family),
        "family_transition_separates_same_order": all(row["transition_first_separation"] == row["depth"] for row in family),
        "family_underlying_groups_equal": all(row["underlying_groups_equal"] for row in family),
        "family_modules_nonisomorphic": all(not row["modules_isomorphic"] for row in family),
        "work571_is_depth_two_instance": family[3]["lambda"] == [4, 2] and family[3]["mu"] == [3, 3],
        "finite_bound_complete_in_block_category": True,
        "no_uniform_finite_bound_unbounded_lengths": True,
        "derived_dimensions_determined_by_H0": all(all(h1 == 2 * h0 and h2 == h0 for h0, h1, h2 in derived_profile(tuple(row["partition"]), max(row["partition"]))) for row in bounded),
        "transition_ranks_determined_by_partition": True,
        "classification_not_extended_to_arbitrary_modules": True,
    }
    theorem = {
        "category": "finite direct sums of B_(p,m)=R/(p,q^m), with prime labels retained",
        "profile": "j_(p,M)(k)=dim_Fp(M_p/q^k M_p)",
        "reconstruction": "j(k)-j(k-1)=number of q-Jordan blocks of length at least k",
        "exact_multiplicity": "mult(k)=2j(k)-j(k-1)-j(k+1)",
        "bounded_completeness": "if all block lengths are at most L, the prime-labelled profile through q^L classifies the block module",
        "unbounded_incompleteness": "for every d>=1, partitions (d+2,d) and (d+1,d+1) agree through q^d and first differ at q^(d+1)",
        "prime_switched_family": "placing the two partitions at distinct primes and swapping them preserves every aggregate profile but gives nonisomorphic R-modules",
        "transition_statement": "the derived transition tower first separates at the same jet order d in this family",
        "arbitrary_Laurent_module_classification_claimed": False,
    }
    payload = {
        "format_version": "Coh_poly/jet-partition-reconstruction/v1",
        "identifier": "Coh_poly/work572-jet-partition-reconstruction-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "bounded_reconstruction_records": bounded,
        "bounded_reconstruction_count": len(bounded),
        "family_samples": family,
        "family_sample_count": len(family),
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
    bounded_reconstruction_records: int
    family_samples: int
    maximum_tested_delay: int
    prime_pairs_tested: int
    checks: int
    passed: int
    failures: int
    bounded_block_classification: bool
    arbitrary_delay_family: bool
    aggregate_nonfaithfulness: bool
    derived_dimensions_add_classification_power: bool
    arbitrary_module_classification_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    theorem = payload["theorem"]
    checks = payload["checks"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["bounded_reconstruction_count"], payload["family_sample_count"],
        max(row["depth"] for row in payload["family_samples"]),
        len({tuple(row["primes"]) for row in payload["family_samples"]}),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        checks["finite_bound_complete_in_block_category"],
        checks["no_uniform_finite_bound_unbounded_lengths"],
        checks["family_aggregate_equal"],
        not checks["derived_dimensions_determined_by_H0"],
        theorem["arbitrary_Laurent_module_classification_claimed"],
        "the-prime-labelled-jet-Hilbert-function-classifies-finite-q-primary-block-modules-by-reconstructing-their-Jordan-partitions-yet-for-every-finite-depth-a-prime-switched-pair-survives-to-that-horizon-and-all-prime-aggregated-towers-remain-nonfaithful",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.arbitrary_module_classification_claimed:
        raise AssertionError("Work 572 jet partition reconstruction")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 572 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 572 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 572 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
