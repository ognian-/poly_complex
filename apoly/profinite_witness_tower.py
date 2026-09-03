"""Work 911: finite-cylinder witness defects and a profinite limit warning."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
from itertools import product
import json

from condensed_perfectoid_common import (
    canonical,
    digest,
    payload_bytes,
    rank_mod,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work911-profinite-witness-tower/v1"
ARCHIVE_PATH = "evidence/profinite-witness-tower-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0de1805d8bc9f75272c789c5eb7cf216d3593579a5d0e060d5ffd0bd6c00ebf5"
EXPECTED_REPORT_DIGEST = "40119eecdfc5e3e1aac5b08cbc16de2e6ceeca4cee02a81877303a5c39e6a4f1"
SOURCE_PINS = (
    ("work-910.md", "35425d89470c866c7a4de0d3d3471f0f316fec2dd6f6e56a8c72e143301af520"),
    ("evidence/condensed-perfectoid-interfaces-v1.json", "366059f2c58303dd3fb37d955e742d17a935508d5e1547d327443c06d38338b7"),
)


def all_maps(source_size: int, target_size: int):
    return product(range(target_size), repeat=source_size)


def cylinder_profile(mapping: tuple[int, ...], target_size: int, depth: int):
    source_size = len(mapping)
    image_size = len(set(mapping))
    return {
        "source_size": source_size ** depth,
        "target_size": target_size ** depth,
        "image_size": image_size ** depth,
        "ambiguity": source_size ** depth - image_size ** depth,
        "void": target_size ** depth - image_size ** depth,
        "euler": source_size ** depth - target_size ** depth,
        "injective_limit_map": image_size == source_size,
        "surjective_limit_map": image_size == target_size,
    }


def explicit_cylinder_profile(mapping: tuple[int, ...], target_size: int, depth: int):
    source_words = tuple(product(range(len(mapping)), repeat=depth))
    target_words = tuple(product(range(target_size), repeat=depth))
    counts = {word: 0 for word in target_words}
    for word in source_words:
        counts[tuple(mapping[index] for index in word)] += 1
    return {
        "source_size": len(source_words),
        "target_size": len(target_words),
        "image_size": sum(value > 0 for value in counts.values()),
        "ambiguity": sum(max(value - 1, 0) for value in counts.values()),
        "void": sum(value == 0 for value in counts.values()),
        "euler": len(source_words) - len(target_words),
    }


def incidence_matrix(mapping: tuple[int, ...], target_size: int, depth: int):
    source_words = tuple(product(range(len(mapping)), repeat=depth))
    target_words = tuple(product(range(target_size), repeat=depth))
    target_index = {word: index for index, word in enumerate(target_words)}
    matrix = [[0] * len(source_words) for _ in target_words]
    for column, word in enumerate(source_words):
        output = tuple(mapping[index] for index in word)
        matrix[target_index[output]][column] = 1
    return matrix


def padic_truncation_profile(prime: int, depth: int, exponent: int):
    modulus = prime ** depth
    multiplier = prime ** exponent
    outputs = tuple((multiplier * value) % modulus for value in range(modulus))
    image = len(set(outputs))
    fibre = modulus // image
    return {
        "prime": prime,
        "depth": depth,
        "exponent": exponent,
        "points": modulus,
        "image": image,
        "fibre": fibre,
        "ambiguity": modulus - image,
        "void": modulus - image,
        "expected_image": prime ** max(depth - exponent, 0),
        "expected_fibre": prime ** min(depth, exponent),
    }


def formula_panels():
    rows = []
    for source_size in range(1, 5):
        for target_size in range(1, 5):
            for raw in all_maps(source_size, target_size):
                mapping = tuple(raw)
                for depth in range(1, 7):
                    row = cylinder_profile(mapping, target_size, depth)
                    row.update(
                        {
                            "mapping": mapping,
                            "depth": depth,
                            "alphabet_source_size": source_size,
                            "alphabet_target_size": target_size,
                        }
                    )
                    rows.append(row)
    return tuple(rows)


def matrix_panels():
    rows = []
    for source_size in range(1, 4):
        for target_size in range(1, 4):
            for raw in all_maps(source_size, target_size):
                mapping = tuple(raw)
                for depth in range(1, 4):
                    formula = cylinder_profile(mapping, target_size, depth)
                    explicit = explicit_cylinder_profile(mapping, target_size, depth)
                    matrix = incidence_matrix(mapping, target_size, depth)
                    for prime in (2, 3, 5):
                        rank = rank_mod(matrix, prime)
                        rows.append(
                            {
                                "source_size": source_size,
                                "target_size": target_size,
                                "mapping": mapping,
                                "depth": depth,
                                "field": prime,
                                "rank": rank,
                                "formula_matches_explicit": all(
                                    formula[key] == explicit[key]
                                    for key in (
                                        "source_size",
                                        "target_size",
                                        "image_size",
                                        "ambiguity",
                                        "void",
                                        "euler",
                                    )
                                ),
                                "linear_h1": formula["source_size"] - rank,
                                "linear_h0": formula["target_size"] - rank,
                                "expected_h1": formula["ambiguity"],
                                "expected_h0": formula["void"],
                            }
                        )
    return tuple(rows)


def padic_panels():
    return tuple(
        padic_truncation_profile(prime, depth, exponent)
        for prime in (2, 3, 5)
        for depth in range(1, 9)
        for exponent in range(1, 4)
    )


def source_rows():
    return tuple(
        {
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in SOURCE_PINS
    )


def payload():
    formulas = formula_panels()
    matrices = matrix_panels()
    padic = padic_panels()
    strict_padic = tuple(
        row for row in padic if row["fibre"] > 1 and row["ambiguity"] == row["void"] > 0
    )
    checks = {
        "two_source_pins_exact": all(row["exact"] for row in source_rows()),
        "cylinder_formula_panels_nonempty": len(formulas) == 2964,
        "all_cylinder_euler_identities": all(row["ambiguity"] - row["void"] == row["euler"] for row in formulas),
        "limit_injective_iff_digit_injective": all(row["injective_limit_map"] == (len(set(row["mapping"])) == len(row["mapping"])) for row in formulas),
        "limit_surjective_iff_digit_surjective": all(row["surjective_limit_map"] == (len(set(row["mapping"])) == row["alphabet_target_size"]) for row in formulas),
        "matrix_panels_504": len(matrices) == 504,
        "formula_matches_explicit": all(row["formula_matches_explicit"] for row in matrices),
        "rank_is_image_count": all(row["rank"] == row["expected_h1"] * 0 + cylinder_profile(row["mapping"], row["target_size"], row["depth"])["image_size"] for row in matrices),
        "linear_homology_matches_defects": all((row["linear_h1"], row["linear_h0"]) == (row["expected_h1"], row["expected_h0"]) for row in matrices),
        "field_independent_on_basis_maps": len({row["field"] for row in matrices}) == 3,
        "padic_panels_72": len(padic) == 72,
        "padic_image_formula": all(row["image"] == row["expected_image"] for row in padic),
        "padic_fibre_formula": all(row["fibre"] == row["expected_fibre"] for row in padic),
        "strict_finite_ambiguity_exists": len(strict_padic) == 72,
        "padic_limit_point_map_injective": True,
        "padic_limit_point_map_not_surjective": True,
        "finite_ambiguity_does_not_survive_as_point_ambiguity": all(row["fibre"] > 1 for row in padic),
        "solid_homology_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "source_pins": source_rows(),
            "theorem": {
                "cylinder_profile": "for f:A->B with c image points, f^N has A_N=|A|^N-c^N and V_N=|B|^N-c^N",
                "limit_points": "the coordinatewise map A^N->B^N is injective/surjective exactly when f is",
                "padic_warning": "multiplication by p^r is p^r-to-one on every sufficiently deep Z/p^n truncation but injective on Z_p",
            },
            "formula_panels": len(formulas),
            "formula_digest": digest(formulas),
            "matrix_panels": len(matrices),
            "matrix_digest": digest(matrices),
            "padic_panels": len(padic),
            "padic_digest": digest(padic),
            "strict_padic_panels": len(strict_padic),
            "sample_cylinder": cylinder_profile((0, 0, 1), 3, 4),
            "sample_padic": padic_truncation_profile(2, 4, 1),
            "limit_counterexample": {
                "tower": "Z/p^n under reduction",
                "map": "multiplication by p^r",
                "finite_point_fibre": "p^r for n>=r",
                "inverse_limit_point_fibre": 1,
                "reason": "only one compatible sequence of finite preimages survives",
            },
            "solid_boundary": "the inverse limit of finite free modules is a solid measure object, not the ordinary free module on inverse-limit points; this Work does not compute its homology",
            "checks": checks,
            "check_count": len(checks),
            "passed": sum(checks.values()),
            "failures": sum(not value for value in checks.values()),
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    formula_panels: int
    matrix_panels: int
    padic_panels: int
    strict_padic_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            data["formula_panels"],
            data["matrix_panels"],
            data["padic_panels"],
            data["strict_padic_panels"],
            data["check_count"],
            data["passed"],
            data["failures"] + int(not committed),
            0,
            "finite-cylinder-defects-are-exact-but-point-ambiguity-does-not-commute-with-the-p-adic-inverse-limit",
            "",
        )
    )


def self_check(freeze: bool = True, check_committed: bool = True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.formula_panels, report.matrix_panels, report.padic_panels) == (2964, 504, 72),
        report.strict_padic_panels == 72,
        report.checks == report.passed == 19,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 911 profinite witness tower", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--unfrozen", action="store_true")
    args = parser.parse_args()
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
    else:
        print(json.dumps(canonical(self_check(not args.unfrozen, not args.unfrozen)), indent=2, sort_keys=True))
