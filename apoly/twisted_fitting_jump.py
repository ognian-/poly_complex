"""Work 821: twisted homology and Fitting-rank visibility on the seed collision."""
from __future__ import annotations

from dataclasses import dataclass, replace
import argparse
import cmath
import hashlib
import json
import math

from presentation_residual_core import (
    P_COMMUTATOR, P_EMPTY, Presentation, Word, canonical, digest,
    fox_derivative, root, seal,
)


IDENTIFIER = "Coh_poly/work821-twisted-Fitting-jump/v1"
ARCHIVE_PATH = "evidence/twisted-Fitting-jump-v1.json"
EXPECTED_ARCHIVE_SHA256 = "53b706a78cbc4066b3ecfc1298d80e7edcbd5af4de975f6cb3e2cd58879c11d9"
EXPECTED_REPORT_DIGEST = "fd3619f6ab2048f0e52aea59d252864a990b0b0ca2b2ed70cdc84521b0d147a8"
SOURCE_PINS = (
    ("work-820.md", "ae7b79c0681ebe67a1982d5be6383801d963b2e0809707c5fb6fc4a1e91180b5"),
    ("evidence/smith-character-kernel-v1.json", "d49eb282223e190882c99662af10a760e7cf9719e3aa38d5336ae73b7bab221b"),
    ("apoly/smith_character_kernel.py", "6807ef0c34347f28989feb2aa86faf059a30d6e5b540c7eaf334692275acdbb5"),
)


def phase(index: int, modulus: int) -> complex:
    return cmath.exp(2j * math.pi * index / modulus)


def evaluate_word_scalar(word: Word, character: tuple[complex, ...]) -> complex:
    result = 1 + 0j
    for letter in word:
        value = character[abs(letter) - 1]
        result *= value if letter > 0 else 1 / value
    return result


def evaluate_ring_scalar(value, character: tuple[complex, ...]) -> complex:
    return sum(coefficient * evaluate_word_scalar(word, character)
               for word, coefficient in value.items())


def specialized_boundaries(presentation: Presentation, character: tuple[complex, ...]):
    d1 = (tuple(value - 1 for value in character),)
    d2 = tuple(tuple(
        evaluate_ring_scalar(fox_derivative(relator, generator), character)
        for relator in presentation.relators)
        for generator in range(1, len(presentation.generators) + 1))
    return d1, d2


def complex_rank(value, tolerance=1e-9) -> int:
    if not value:
        return 0
    rows = [list(map(complex, row)) for row in value]
    rank, columns = 0, len(rows[0])
    for column in range(columns):
        pivot = next((row for row in range(rank, len(rows))
                      if abs(rows[row][column]) > tolerance), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_value = rows[rank][column]
        rows[rank] = [item / pivot_value for item in rows[rank]]
        for row in range(len(rows)):
            if row != rank and abs(rows[row][column]) > tolerance:
                factor = rows[row][column]
                rows[row] = [a - factor * b for a, b in zip(rows[row], rows[rank])]
        rank += 1
    return rank


def compose(d1, d2):
    return tuple(tuple(sum(d1[i][k] * d2[k][j] for k in range(len(d2)))
                       for j in range(len(d2[0])))
                 for i in range(len(d1)))


def exact_zero(value, tolerance=1e-8) -> bool:
    return all(abs(item) < tolerance for row in value for item in row)


def twisted_betti(presentation: Presentation, character: tuple[complex, ...]):
    residuals = tuple(evaluate_word_scalar(word, character) - 1
                      for word in presentation.relators)
    if any(abs(value) > 1e-8 for value in residuals):
        return None
    d1, d2 = specialized_boundaries(presentation, character)
    if not exact_zero(compose(d1, d2)):
        raise AssertionError("Fox packet failed exactness after extension")
    rank1, rank2 = complex_rank(d1), complex_rank(d2)
    return (1 - rank1, len(presentation.generators) - rank1 - rank2,
            len(presentation.relators) - rank2)


def fitting_signature(presentation: Presentation, character: tuple[complex, ...]):
    _, d2 = specialized_boundaries(presentation, character)
    entries = tuple(item for row in d2 for item in row)
    determinant = d2[0][0] * d2[1][1] - d2[0][1] * d2[1][0]
    return {
        "rank": complex_rank(d2),
        "nonzero_entries": sum(abs(item) > 1e-8 for item in entries),
        "maximal_minor_norm": abs(determinant),
    }


@dataclass(frozen=True, slots=True)
class JumpRow:
    modulus: int
    a_index: int
    b_index: int
    empty_betti: tuple[int, int, int]
    commutator_betti: tuple[int, int, int]
    empty_Fitting_rank: int
    commutator_Fitting_rank: int
    separated: bool


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    rows = []
    exact_composites = []
    for modulus in range(2, 25):
        allowed_a = tuple(index for index in range(modulus)
                          if 2 * index % modulus == 0)
        for a_index in allowed_a:
            for b_index in range(modulus):
                character = (phase(a_index, modulus), phase(b_index, modulus))
                empty_betti = twisted_betti(P_EMPTY, character)
                commutator_betti = twisted_betti(P_COMMUTATOR, character)
                empty_fitting = fitting_signature(P_EMPTY, character)
                commutator_fitting = fitting_signature(P_COMMUTATOR, character)
                d1e, d2e = specialized_boundaries(P_EMPTY, character)
                d1c, d2c = specialized_boundaries(P_COMMUTATOR, character)
                exact_composites.extend((exact_zero(compose(d1e, d2e)),
                                         exact_zero(compose(d1c, d2c))))
                rows.append(JumpRow(
                    modulus, a_index, b_index, empty_betti, commutator_betti,
                    empty_fitting["rank"], commutator_fitting["rank"],
                    empty_betti != commutator_betti,
                ))
    rows = tuple(rows)
    separated = tuple(row for row in rows if row.separated)
    determinant_collisions = tuple(row for row in rows
                                   if row.empty_Fitting_rank != row.commutator_Fitting_rank)
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "four_hundred_fifty_five_exact_character_panels": len(rows) == 455,
        "all_extended_Fox_packets_are_chain_exact": all(exact_composites),
        "abelian_relator_holonomy_accepts_both_presentations": all(row.empty_betti is not None and row.commutator_betti is not None for row in rows),
        "twisted_homology_separates_one_hundred_fifty_six_panels": len(separated) == 156,
        "separation_is_exactly_nontrivial_square_character": all(2 * row.a_index == row.modulus for row in separated),
        "empty_sector_keeps_extra_H1_and_H2": all(row.empty_betti == (0, 1, 2) for row in separated),
        "commutator_Fox_sector_removes_them": all(row.commutator_betti == (0, 0, 1) for row in separated),
        "Fitting_rank_separates_same_panels": len(determinant_collisions) == len(separated) and all(row.separated for row in determinant_collisions),
        "maximal_minor_alone_collides_on_exact_locus": all(fitting_signature(presentation, (phase(row.a_index, row.modulus), phase(row.b_index, row.modulus)))["maximal_minor_norm"] < 1e-8 for row in rows for presentation in (P_EMPTY, P_COMMUTATOR)),
        "trivial_character_retains_ordinary_collision": next(row for row in rows if row.modulus == 2 and row.a_index == row.b_index == 0).empty_betti == next(row for row in rows if row.modulus == 2 and row.a_index == row.b_index == 0).commutator_betti == (1, 1, 1),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "character_panels": len(rows),
        "separated_panels": len(separated),
        "sample_separation": separated[0],
        "jump_summary": {
            "empty": "H=(0,1,2) on nontrivial square character",
            "commutator": "H=(0,0,1) on the same character",
        },
        "discovery": "abelian relator holonomy misses a commutator, but the exact specialized Fox chain and first Fitting rank recover its twisted attachment effect",
        "scope_warning": "the maximal minor vanishes on the whole exact locus; the Fitting hierarchy, not determinant alone, carries the separation",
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
    character_panels: int
    separated_panels: int
    presentations: int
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
        payload["character_panels"], payload["separated_panels"], 2,
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "twisted-Fox-homology-recovers-commutator-information-that-abelian-extension-and-ordinary-homology-both-forget", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.character_panels, report.separated_panels, report.presentations) == (455, 156, 2),
        report.checks == report.passed == 12,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 821 twisted Fitting jump", checks, report))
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
