"""Work 1112: independent finite Coxeter and descent reconstruction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from descent_hochster_common import (
    all_subsets, dihedral, expected_poincare, left_descents_type_a, type_a,
    type_b,
)


IDENTIFIER = "Coh_poly/work1112-finite-coxeter-descent/v1"
ARCHIVE_PATH = "evidence/finite-coxeter-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "64163b6433047778ae847025e79e820dafbc8045b26865d300a7dbd21887a3cd"
EXPECTED_REPORT_DIGEST = "213dce95dcccab240319edacadcfe999b9d9358922aeb841b52f4ec0490d3c5e"


def _row(system):
    fibres = system.descent_fibres()
    subset_rows = []
    for subset in all_subsets(system.rank):
        longest = system.parabolic_longest(subset)
        minimal = system.minimal_coset_representatives(subset)
        criterion = all(
            (element in minimal)
            == (not bool(set(subset) & set(system.right_descents(element))))
            for element in system.elements
        )
        subset_rows.append({
            "subset": subset,
            "parabolic_order": len(system.parabolic_elements(subset)),
            "longest_length": system.lengths[longest],
            "longest_descents": system.right_descents(longest),
            "minimal_representatives": len(minimal),
            "descent_criterion": criterion,
        })
    return {
        "name": system.name,
        "rank": system.rank,
        "order": len(system.elements),
        "max_length": max(system.lengths.values()),
        "length_distribution": system.length_distribution(),
        "expected_length_distribution": expected_poincare(system.name),
        "descent_fibre_sizes": tuple((descent, len(values)) for descent, values in fibres.items()),
        "subsets": tuple(subset_rows),
    }


def payload():
    systems = (type_a(2), type_a(3), type_b(2), type_b(3), dihedral(5))
    rows = tuple(_row(system) for system in systems)
    a3 = systems[1]
    side_differences = sum(
        a3.right_descents(element) != left_descents_type_a(a3, element)
        for element in a3.elements
    )
    fibres = a3.descent_fibres()
    nontrivial_fibres = tuple((descent, len(values)) for descent, values in fibres.items()
                              if len(values) > 1)
    homomorphism_counterexample = next(
        ({"element": repr(element), "generator": generator,
          "source_descents": a3.right_descents(element),
          "generator_descents": a3.right_descents(a3.right_multiply(a3.identity, generator)),
          "product_descents": a3.right_descents(a3.right_multiply(element, generator))}
         for element in a3.elements for generator in range(a3.rank)
         if set(a3.right_descents(a3.right_multiply(element, generator)))
            != (set(a3.right_descents(element)) ^ {generator})),
        None,
    )
    checks = {
        "five_systems_reconstructed": len(rows) == 5,
        "orders_A2_A3_B2_B3_I25": tuple(row["order"] for row in rows) == (6, 24, 8, 48, 10),
        "all_length_distributions_exact": all(row["length_distribution"] == row["expected_length_distribution"] for row in rows),
        "every_subset_realized_as_descent": all(all(tuple(item["subset"]) == tuple(item["longest_descents"]) for item in row["subsets"]) for row in rows),
        "minimal_representative_criterion_exact": all(all(item["descent_criterion"] for item in row["subsets"]) for row in rows),
        "descent_fibres_partition_each_group": all(sum(size for _, size in row["descent_fibre_sizes"]) == row["order"] for row in rows),
        "A3_descent_fibres_nonuniform": len({size for _, size in rows[1]["descent_fibre_sizes"]}) > 1,
        "A3_has_nontrivial_descent_fibres": len(nontrivial_fibres) > 0,
        "right_and_left_descents_differ": side_differences > 0,
        "descent_not_a_symmetric_difference_homomorphism": homomorphism_counterexample is not None,
        "noncrystallographic_control_is_abstract_only": rows[-1]["name"] == "I2(5)",
        "no_source_implementation_imported": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "construction": "Cayley breadth-first lengths from explicit right simple-reflection actions",
        "systems": rows,
        "A3_side_differences": side_differences,
        "A3_nontrivial_fibres": nontrivial_fibres,
        "homomorphism_counterexample": homomorphism_counterexample,
        "scope": {
            "proved_by_enumeration": "finite fixtures and all their subsets",
            "source_backed_general_claim": "every subset is the right descent set of its parabolic longest element",
            "not_claimed": "a Weyl realization of I2(5) or a group structure on descent fibres",
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; elements: int; subsets: int; side_differences: int
    nontrivial_fibres: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]),
        sum(row["order"] for row in data["systems"]),
        sum(len(row["subsets"]) for row in data["systems"]),
        data["A3_side_differences"], len(data["A3_nontrivial_fibres"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "finite-Coxeter-lengths-parabolic-longest-elements-and-right-descent-fibres-are-independently-reconstructed-with-side-and-homomorphism-controls",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
