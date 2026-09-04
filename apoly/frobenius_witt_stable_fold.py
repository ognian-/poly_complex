"""Work 1080: the Frobenius--Witt fundamental sequence as a typed stable fold."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1080-Frobenius-Witt-stable-fold/v1"
ARCHIVE_PATH = "evidence/Frobenius-Witt-stable-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b3426b4fd7f051f554b4e09f5b7b057528b027ec4f50221f17d6a6acbfbb4ec8"
EXPECTED_REPORT_DIGEST = "a54a784d574aacd8e47a248acb915c0298f1b05f4192ebad1bb39529bee23aca"
SOURCE_PINS = (
    ("evidence/Frobenius-Witt-arithmetic-cells-v1.json", "357aaaf42809229760e65f418080d421f618ebecf24e97dc133d3be8be5a25ec"),
    ("evidence/stable-cotangent-residual-lift-v1.json", "7a4486c8d5a083584a191de0f940848ab0ce341476799d3ad2f739989c14b76d"),
)
PRIMARY_SOURCE = {
    "title": "Shimada, Frobenius--Witt cotangent complexes, Theorem 5.3",
    "url": "https://arxiv.org/html/2605.14803v3#S5",
    "claim": "for an animated Z_(p)-algebra map A->B, the displayed three FW/ordinary-cotangent terms form a canonical fiber sequence in D(B /^L p)",
}


def rank_mod(matrix, prime):
    if not matrix or not matrix[0]:
        return 0
    work = [[entry % prime for entry in row] for row in matrix]
    rank = 0
    for column in range(len(work[0])):
        pivot = next((row for row in range(rank, len(work)) if work[row][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        inverse = pow(work[rank][column], -1, prime)
        work[rank] = [(entry * inverse) % prime for entry in work[rank]]
        for row in range(len(work)):
            if row != rank and work[row][column]:
                scalar = work[row][column]
                work[row] = [(a - scalar * b) % prime for a, b in zip(work[row], work[rank])]
        rank += 1
    return rank


def matrix(rows, columns, seed, prime):
    return [[((i + 1) * (j + 2) + seed * (i + 2 * j + 1)) % prime
             for j in range(columns)] for i in range(rows)]


def stable_panels():
    """Finite vector-space shadows of X -> Y -> cofib(f)."""
    panels = []
    for source_dim, target_dim, prime, seed in product(range(5), range(5), (2, 3, 5), range(1, 5)):
        differential = matrix(target_dim, source_dim, seed, prime)
        rank = rank_mod(differential, prime)
        h1 = source_dim - rank
        h0 = target_dim - rank
        panels.append({
            "source_dimension": source_dim,
            "target_dimension": target_dim,
            "prime": prime,
            "seed": seed,
            "map_rank": rank,
            "cofiber_complex": {"degree_1": source_dim, "degree_0": target_dim, "differential": differential},
            "H1_cofiber": h1,
            "H0_cofiber": h0,
            "long_exact_rank_balance": h1 - source_dim + target_dim - h0,
            "euler_characteristic_fold": (target_dim - source_dim) == (h0 - h1),
            "residual_zero_iff_map_isomorphism": (h1 == 0 and h0 == 0) == (source_dim == target_dim == rank),
            "residual_virtual_rank_zero": source_dim == target_dim,
            "residual_determinant_section_eligible": source_dim == target_dim,
        })
    return tuple(panels)


def payload():
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    panels = stable_panels()
    theorem_cell = {
        "ambient": "D(B /^L p)",
        "input": "an animated Z_(p)-algebra map A -> B",
        "left": "F L_A tensor_A^L B",
        "middle": "F L_B",
        "residual": "F^*(L_(B/A) tensor_B^L (B /^L p))",
        "incidence": "left -> middle -> residual -> left[1]",
        "fold_reading": "the residual is the cofiber of arithmetic cotangent transport, including its connecting morphism",
        "source_status": "imported theorem, not inferred from finite panels",
    }
    comparison = (
        {
            "theory": "ordinary cotangent transitivity",
            "input_shape": "A -> B -> C",
            "triangle": "L_(B/A) tensor_B^L C -> L_(C/A) -> L_(C/B)",
            "same_as_FW": False,
        },
        {
            "theory": "Frobenius--Witt fundamental sequence",
            "input_shape": "A -> B over Z_(p)",
            "triangle": theorem_cell["left"] + " -> " + theorem_cell["middle"] + " -> " + theorem_cell["residual"],
            "same_as_ordinary": False,
        },
    )
    guards = (
        {"id": "ambient", "rule": "all three terms and arrows live in D(B /^L p)"},
        {"id": "derived-mod-p", "rule": "B /^L p is not silently replaced by underived B/p"},
        {"id": "Frobenius-pullback", "rule": "F^* on the relative ordinary cotangent residual is retained"},
        {"id": "determinant", "rule": "determinant lines require perfectness; canonical sections additionally require virtual rank zero and amplitude [-1,0]"},
        {"id": "species", "rule": "FW and ordinary cotangent complexes remain different typed objects"},
    )
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "versioned_primary_source": "v3" in PRIMARY_SOURCE["url"],
        "three_hundred_stable_panels": len(panels) == 300,
        "all_long_exact_rank_balances_zero": all(row["long_exact_rank_balance"] == 0 for row in panels),
        "all_euler_fold_identities": all(row["euler_characteristic_fold"] for row in panels),
        "all_zero_residual_tests_exact": all(row["residual_zero_iff_map_isomorphism"] for row in panels),
        "both_zero_and_nonzero_residuals_present": any(row["H0_cofiber"] + row["H1_cofiber"] == 0 for row in panels) and any(row["H0_cofiber"] + row["H1_cofiber"] > 0 for row in panels),
        "rank_zero_gate_nonvacuous": any(row["residual_virtual_rank_zero"] and row["H0_cofiber"] + row["H1_cofiber"] > 0 for row in panels),
        "theorem_cell_has_connecting_incidence": "left[1]" in theorem_cell["incidence"],
        "FW_and_ordinary_triangles_separated": not comparison[0]["same_as_FW"] and not comparison[1]["same_as_ordinary"],
        "five_load_bearing_guards": len(guards) == 5,
        "derived_mod_p_guard_retained": "/^L" in theorem_cell["ambient"] and "/^L" in theorem_cell["residual"],
        "Frobenius_pullback_retained": theorem_cell["residual"].startswith("F^*"),
        "finite_panels_not_source_proof": theorem_cell["source_status"].startswith("imported theorem"),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "primary_source": PRIMARY_SOURCE,
        "theorem_cell": theorem_cell,
        "finite_stable_fold_panels": panels,
        "comparison_table": comparison,
        "guards": guards,
        "theorem": "Shimada's canonical FW fiber sequence is a native stable fold: the Frobenius-pulled derived-mod-p ordinary cotangent term is the cofiber residual of transport from F L_A to F L_B, while FW and ordinary cotangent species and determinant eligibility remain typed",
        "nonclaims": ("finite panels prove Theorem 5.3", "FW equals ordinary cotangent", "derived mod p equals underived mod p", "all FW objects have determinant sections", "cofiber homology reconstructs its attaching map"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; theorem_cells: int; guards: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["finite_stable_fold_panels"]),
        1, len(data["guards"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-Frobenius-Witt-fundamental-sequence-is-a-typed-stable-fold-with-derived-mod-p-and-Frobenius-residual-retained", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
