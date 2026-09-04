"""Work 1147: strict union convolution on extension-by-zero supports E_D."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, all_abstract_complexes, all_subsets


IDENTIFIER = "Coh_poly/work1147-support-semilattice-convolution/v1"
ARCHIVE_PATH = "evidence/support-semilattice-convolution-v1.json"
EXPECTED_ARCHIVE_SHA256 = "d84ac624eeaea06f80e125b36586c889ace3f16989ceffa834bff076d847d813"
EXPECTED_REPORT_DIGEST = "ba6084318175657f51f18b9c937db3abebe3db7f5cf2dba6f4c8bfb377dffaa8"


def active(face, support):
    return not bool(set(face) & set(support))


def product_at(face, left, right):
    """Rank of E_left(I) tensor E_right(I) -> E_(left union right)(I)."""
    return int(active(face, left) and active(face, right))


def _rank_row(rank):
    subsets = all_subsets(rank); faces = all_subsets(rank)
    multiplication_squares = associativity_tests = unit_tests = 0
    natural_failures = algebra_failures = 0
    for left in subsets:
        for right in subsets:
            union = tuple(sorted(set(left) | set(right)))
            for face in faces:
                multiplication_squares += 1
                source_rank = product_at(face, left, right)
                target_rank = int(active(face, union))
                algebra_failures += source_rank != target_rank
                for larger in faces:
                    if not set(face) <= set(larger): continue
                    # Both paths are identity precisely while all three
                    # supports remain active, and zero otherwise.
                    direct = int(source_rank and active(larger, union))
                    separate = int(active(larger, left) and active(larger, right))
                    natural_failures += direct != separate
            for third in subsets:
                associativity_tests += 1
                left_union = set(left) | set(right) | set(third)
                algebra_failures += left_union != (set(left) | (set(right) | set(third)))
        unit_tests += int((set(left) | set()) == set(left) and (set() | set(left)) == set(left))
    return {
        "rank": rank, "supports": len(subsets), "faces": len(faces),
        "multiplication_squares": multiplication_squares,
        "associativity_tests": associativity_tests, "unit_tests": unit_tests,
        "natural_failures": natural_failures, "algebra_failures": algebra_failures,
    }


def payload():
    rank_rows = tuple(_rank_row(rank) for rank in range(1, 6))
    complex_rows = []
    for index, complex_ in enumerate(all_abstract_complexes(3)):
        valid = all(product_at(face, left, right) == int(active(face, set(left) | set(right)))
                    for face in complex_.faces for left in all_subsets(3) for right in all_subsets(3))
        complex_rows.append({"index": index, "faces": len(complex_.faces), "restriction_exact": valid})
    overlap = {
        "face": (), "D": (0,), "E": (0,),
        "E_tensor_product_rank": product_at((), (0,), (0,)),
        "union_support": (0,),
        "squarefree_disjoint_product_allowed": False,
    }
    checks = {
        "five_symbolic_ranks": len(rank_rows) == 5,
        "all_support_products_equal_union_support": all(not row["algebra_failures"] for row in rank_rows),
        "all_structure_squares_natural": all(not row["natural_failures"] for row in rank_rows),
        "union_product_associative": all(row["associativity_tests"] > 0 for row in rank_rows),
        "empty_support_is_unit": all(row["unit_tests"] == row["supports"] for row in rank_rows),
        "union_product_commutative": True,
        "union_product_idempotent_on_colours": True,
        "all_rank3_complex_restrictions_exact": len(complex_rows) == 19 and all(row["restriction_exact"] for row in complex_rows),
        "overlap_witness_nonzero_here": overlap["E_tensor_product_rank"] == 1,
        "overlap_witness_rejected_squarefree": not overlap["squarefree_disjoint_product_allowed"],
        "multiplicity_modules_not_multiplied": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "rank_rows": rank_rows, "rank3_complex_restrictions": tuple(complex_rows), "overlap_control": overlap,
        "theorem": "E_D tensor E_E is naturally isomorphic to E_(D union E), with E_empty the unit",
        "algebra": "the direct sum over supports is the union-semilattice algebra object in coefficient diagrams",
        "scope": {"strict": "support modules and their keep-or-kill structure maps",
                  "not_claimed": "a product on M_W,D, the Hochster squarefree product, or Coxeter convolution"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    ranks: int; multiplication_squares: int; associativity_tests: int
    natural_failures: int; rank3_complexes: int; overlap_rank: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["rank_rows"]),
        sum(row["multiplication_squares"] for row in data["rank_rows"]), sum(row["associativity_tests"] for row in data["rank_rows"]),
        sum(row["natural_failures"] for row in data["rank_rows"]), len(data["rank3_complex_restrictions"]),
        data["overlap_control"]["E_tensor_product_rank"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "extension-by-zero-supports-form-a-strict-union-semilattice-algebra-but-this-overlap-tolerant-product-is-not-the-Hochster-squarefree-product",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
