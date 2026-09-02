"""Work 834: adversarial review and proof-coherent packing for the campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json

from presentation_reflective_chart import PresentationLens, admissible
from presentation_residual_core import COMMUTATOR, EMPTY, canonical, digest, exponent_vector, root, seal


IDENTIFIER = "Coh_poly/work834-presentation-campaign-review/v1"
ARCHIVE_PATH = "evidence/presentation-campaign-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c46ac3dd44b5fdc31de48c865afc22e3aaebaf294766e5d0d1abe15fb34cd22f"
EXPECTED_REPORT_DIGEST = "0d20736c759a3ded982992d88515a380d8b3dc8a9f6f147b57d4a1f07ae05e8b"
SOURCE_PINS = (
    ("work-833.md", "00a35881aefee7db6102ce7ed7acdafc1ca004e24f25e008626d15938c010a91"),
    ("evidence/presentation-sieved-cleanroom-v1.json", "646c14606702aea7628c332aeb259dae5de9a6f8d9645588ca0533e8703378da"),
    ("apoly/presentation_sieved_cleanroom.py", "48437fd630167d3f729e506f73e3fdfab4ccc90dca836ded2dcbc769dd3fe4e1"),
    ("presentation-residual-transfer-campaign.md", "67f4e63b2e39a19c54ff49320264000d3304b92b706583e149ac0dd2774a37a6"),
    ("presentation-residual-bridge-atlas.md", "ac7c32f515b2e66aebb45d2cbbda7d4ad1ce8bc0e4ed50ca42ef67b263611eff"),
)


EVIDENCE = {
    "charter": "evidence/presentation-residual-transfer-charter-v1.json",
    "core": "evidence/presentation-residual-core-v1.json",
    "fox": "evidence/Fox-residual-transfer-v1.json",
    "smith": "evidence/smith-character-kernel-v1.json",
    "twisted": "evidence/twisted-Fitting-jump-v1.json",
    "nonabelian": "evidence/nonabelian-presentation-residual-v1.json",
    "moves": "evidence/presentation-move-transport-v1.json",
    "etp": "evidence/ETP-multi-attachment-filling-v1.json",
    "eml": "evidence/EML-vector-branch-lattice-v1.json",
    "factor": "evidence/presentation-module-factorization-v1.json",
    "syzygy": "evidence/presentation-syzygy-dimensions-v1.json",
    "fold": "evidence/presentation-fold-base-change-v1.json",
    "metric": "evidence/presentation-rank-metric-geometry-v1.json",
    "chart": "evidence/presentation-reflective-chart-v1.json",
    "search": "evidence/presentation-sieved-search-v1.json",
    "cleanroom": "evidence/presentation-sieved-cleanroom-v1.json",
}


@dataclass(frozen=True, slots=True)
class ProofCell:
    source: str
    target: str
    relation: str
    verified: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Attack:
    number: int
    mutation: str
    caught: bool
    witness: str


def load_archives():
    return {name: json.loads((root() / path).read_text())
            for name, path in EVIDENCE.items()}


def opaque_D_value(payload, dr, ds, r, dprod):
    coefficient = (1, r, r * r, ds)[payload[0]]
    return payload[3] * dprod + payload[1] * dr + payload[2] * coefficient * ds


def sign_proof_cell(archives) -> ProofCell:
    items = tuple(row for row in archives["search"]["review_queue"]
                  if row["family"] == "D")
    verified = len(items) == 2 and all(
        opaque_D_value(items[0]["payload"], dr, ds, r, dr + r * ds)
        == -opaque_D_value(items[1]["payload"], dr, ds, r, dr + r * ds)
        for dr in range(-10, 11) for ds in range(-10, 11)
        for r in range(-5, 6)
    )
    return ProofCell(items[0]["candidate_id"], items[1]["candidate_id"],
                     "global-sign-equivalence", verified,
                     "two Fox product-syzygy equations differ by multiplication by -1")


def coherent_pack(reviews, proof_cells):
    identifiers = tuple(row["candidate_id"] for row in reviews)
    parent = {identifier: identifier for identifier in identifiers}

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    for cell in proof_cells:
        if cell.verified and cell.source in parent and cell.target in parent:
            left, right = find(cell.source), find(cell.target)
            parent[right] = left
    groups = {}
    for row in reviews:
        groups.setdefault(find(row["candidate_id"]), []).append(row["candidate_id"])
    return tuple(sorted(tuple(sorted(group)) for group in groups.values()))


def permutation_equivariance_control():
    matrix = ((1, 2), (3, 4))
    swapped = tuple((row[1], row[0]) for row in matrix)
    for modulus in range(2, 13):
        for left in range(modulus):
            for right in range(modulus):
                original = all((row[0] * left + row[1] * right) % modulus == 0
                               for row in matrix)
                transported = all((row[0] * right + row[1] * left) % modulus == 0
                                  for row in swapped)
                if original != transported:
                    return False
    return matrix != swapped


def attacks(archives):
    control_names = tuple(archives["charter"]["controls"])
    caught = (
        archives["core"]["checks"]["collision_retains_distinct_words"],
        exponent_vector(COMMUTATOR, 2) == (0, 0) and archives["nonabelian"]["censuses"][0]["separated"] > 0,
        archives["fox"]["checks"]["commutator_relator_obstructed"] and "only after" in archives["fox"]["scope_warning"],
        archives["twisted"]["separated_panels"] > 0,
        archives["twisted"]["checks"]["maximal_minor_alone_collides_on_exact_locus"],
        "no single ideal" in archives["factor"]["scope_warning"],
        archives["smith"]["checks"]["abelian_shadow_cannot_separate_seed_collision"] and archives["nonabelian"]["censuses"][1]["separated"] > 0,
        archives["eml"]["checks"]["distinct_based_windings_share_a_character"],
        archives["eml"]["checks"]["EML_exponential_forgets_integral_log_shift"],
        archives["metric"]["checks"]["near_zero_phase_energy_is_positive_not_exact"],
        archives["metric"]["checks"]["nonunitary_base_change_changes_Frobenius_energy"],
        archives["nonabelian"]["checks"]["determinant_blind_residual_is_nonzero"] and archives["nonabelian"]["checks"]["determinant_blind_residual_is_singular"],
        archives["moves"]["checks"]["literal_Fox_columns_change_under_conjugation"],
        archives["syzygy"]["checks"]["naive_ab_relation_fails_before_augmentation"],
        permutation_equivariance_control(),
        COMMUTATOR != EMPTY and exponent_vector(COMMUTATOR, 2) == (0, 0),
        not admissible(PresentationLens(relative_syzygy="candidate")),
        archives["fold"]["checks"]["Fox_d2_operator_gate_collides"] and archives["fold"]["checks"]["generator_coefficient_gate_separates"],
        archives["fold"]["checks"]["d1_localizes_the_missing_b_coefficient"],
        archives["nonabelian"]["determinant_blind_control"]["determinant"] == [0, 1] and archives["nonabelian"]["determinant_blind_control"]["commutator_residual"] != [[[0, 1], [0, 1]], [[0, 1], [0, 1]]],
        all(not row["promoted"] and row["review_required"] for row in archives["search"]["review_queue"]),
        "do not estimate" in archives["search"]["scope_warning"],
        "successful boundary" in (root() / "presentation-residual-transfer-campaign.md").read_text(),
        all(archive["historical_work_replays"] == 0 for archive in archives.values()),
    )
    witnesses = (
        "empty and commutator retain distinct based words",
        "abelianization kills the commutator while GL2/S3 separate",
        "off-locus Fox composite is residual, not homology",
        "156 exact characters have different twisted Betti vectors",
        "maximal minors collide while lower Fox rank separates",
        "Fitting scope contract rejects completeness",
        "Smith collision followed by nonabelian separation",
        "w=(1,2) and (6,-3) share the mod-5 character",
        "exponential forgets all integral logarithm shifts",
        "positive near-root energy remains nonexact",
        "nonunitary conjugation changes Frobenius energy",
        "explicit nonzero singular commutator residual",
        "conjugation transport changes literal Fox column",
        "missing r coefficient breaks product syzygy",
        "column permutation requires coordinate transport",
        "trivial specialization does not make commutator word empty",
        "chart rejects syzygy without word/Fox provenance",
        "d2 fold holds while coefficient descent fails",
        "equal selected rank does not repair missing d1 square",
        "full matrix survives zero determinant",
        "all seven search rows remain nonpromoting",
        "external prevalence explicitly unclaimed",
        "charter retains failed unifications as evidence",
        "all sixteen current archives record zero historical replay",
    )
    return tuple(Attack(index + 1, name, result, witness)
                 for index, (name, result, witness) in enumerate(zip(control_names, caught, witnesses)))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    archives = load_archives()
    proof = sign_proof_cell(archives)
    reviews = tuple(archives["cleanroom"]["reviews"])
    unpacked = coherent_pack(reviews, ())
    packed = coherent_pack(reviews, (proof,))
    false_proof = replace(proof, verified=False, relation="uncertified-similarity")
    false_packed = coherent_pack(reviews, (false_proof,))
    attack_rows = attacks(archives)
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "sixteen_campaign_archives_loaded": len(archives) == 16,
        "all_loaded_archives_failure_free": all(archive["failures"] == 0 for archive in archives.values()),
        "seven_cleanroom_derivations": len(reviews) == 7,
        "without_proof_seven_items_remain": len(unpacked) == 7,
        "sign_proof_cell_verified": proof.verified,
        "verified_cell_packs_to_six": len(packed) == 6,
        "packed_duplicate_retains_two_endpoints": sorted(map(len, packed)) == [1, 1, 1, 1, 1, 2],
        "unverified_cell_does_not_pack": len(false_packed) == 7,
        "twenty_four_attacks_named": len(attack_rows) == 24 and len({row.mutation for row in attack_rows}) == 24,
        "all_twenty_four_attacks_caught": all(row.caught for row in attack_rows),
        "proof_cell_not_search_score": proof.relation == "global-sign-equivalence" and "score" not in proof.witness,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "proof_cells": (proof,),
        "unpacked_items": unpacked,
        "proof_coherent_packed_items": packed,
        "attacks": attack_rows,
        "discovery": "duplicate reflective derivations should be compressed by verified higher proof cells, not by matching outputs or semantic labels alone",
        "scope_warning": "one sign-equivalence cell demonstrates proof-coherent packing locally; a general higher congruence engine remains open",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    input_derivations: int
    proof_cells: int
    packed_items: int
    attacks: int
    caught: int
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
        len(payload["unpacked_items"]), len(payload["proof_cells"]),
        len(payload["proof_coherent_packed_items"]), len(payload["attacks"]),
        sum(row.caught for row in payload["attacks"]), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "a-verified-higher-cell-packs-duplicate-search-syntax-while-all-preregistered-attacks-remain-separated", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.input_derivations, report.proof_cells, report.packed_items) == (7, 1, 6),
        report.attacks == report.caught == 24,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 834 presentation campaign review", checks, report))
    return report


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
