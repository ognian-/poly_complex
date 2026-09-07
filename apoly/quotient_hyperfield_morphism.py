"""Work 1780: subgroup enlargement gives guarded hyperfield morphisms."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import PrimeQuotientHyperfield

IDENTIFIER = "Coh_poly/work1780-quotient-hyperfield-morphism/v1"
ARCHIVE_PATH = "evidence/quotient-hyperfield-morphism-v1.json"


def morphism_packet(fine: PrimeQuotientHyperfield, coarse: PrimeQuotientHyperfield):
    if fine.prime != coarse.prime or not set(fine.subgroup) <= set(coarse.subgroup):
        raise ValueError("need subgroup inclusion over one prime field")
    mapping = tuple(coarse.class_of(cls[0]) for cls in fine.classes)
    add_rows = []
    for a, b in product(range(len(fine.classes)), repeat=2):
        image_sum = frozenset(mapping[z] for z in fine.add(a, b))
        target_sum = coarse.add(mapping[a], mapping[b])
        add_rows.append({
            "inputs": (a, b), "image_sum": tuple(sorted(image_sum)),
            "target_sum": tuple(sorted(target_sum)),
            "colax": image_sum <= target_sum, "exact": image_sum == target_sum,
            "new_coarse_outputs": tuple(sorted(target_sum - image_sum)),
        })
    n = len(fine.classes)
    return {
        "prime": fine.prime, "fine_subgroup": fine.subgroup,
        "coarse_subgroup": coarse.subgroup, "mapping": mapping,
        "zero_exact": mapping[0] == 0,
        "one_exact": mapping[1] == 1,
        "multiplication_exact": all(
            mapping[fine.mul(a, b)] == coarse.mul(mapping[a], mapping[b])
            for a, b in product(range(n), repeat=2)),
        "negation_exact": all(mapping[fine.neg(a)] == coarse.neg(mapping[a]) for a in range(n)),
        "addition_rows": tuple(add_rows),
        "colax_everywhere": all(row["colax"] for row in add_rows),
        "strong_everywhere": all(row["exact"] for row in add_rows),
    }


def payload():
    fine7 = PrimeQuotientHyperfield(7, (1, 6))
    coarse7 = PrimeQuotientHyperfield(7, tuple(range(1, 7)))
    fine13 = PrimeQuotientHyperfield(13, (1, 3, 4, 9, 10, 12))
    coarse13 = PrimeQuotientHyperfield(13, tuple(range(1, 13)))
    packets = (morphism_packet(fine7, coarse7), morphism_packet(fine13, coarse13))
    strict_rows = tuple({"prime": p["prime"], **row}
                        for p in packets for row in p["addition_rows"] if not row["exact"])
    checks = {
        "two_subgroup_enlargement_maps": len(packets) == 2,
        "zero_one_multiplication_negation_exact": all(
            p["zero_exact"] and p["one_exact"] and p["multiplication_exact"]
            and p["negation_exact"] for p in packets),
        "hyperaddition_colax": all(p["colax_everywhere"] for p in packets),
        "hyperaddition_not_always_strong": all(not p["strong_everywhere"] for p in packets),
        "strictness_has_named_missing_outputs": bool(strict_rows) and all(
            row["new_coarse_outputs"] for row in strict_rows),
        "coarsening_increases_ambiguity": any(
            len(row["target_sum"]) > len(row["image_sum"]) for row in strict_rows),
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "morphisms": packets, "strict_addition_rows": strict_rows,
        "theorem": "subgroup enlargement induces a hyperfield morphism with colax hyperaddition",
        "obstruction": "the image of a fine hypersum may omit coarse representative choices, so equality is stronger than morphism",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    morphisms: int; strict_addition_rows: int; checks: int; passed: int
    failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["morphisms"]),
        len(data["strict_addition_rows"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        "quotient-coarsening-is-colax-and-generally-not-strong", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

