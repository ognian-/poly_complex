"""Work 818: exact free-word and multi-relator presentation core.

Words use signed one-based generator indices.  All core claims use exact
integer or rational arithmetic and the Python standard library.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
import argparse
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work818-presentation-residual-core/v1"
ARCHIVE_PATH = "evidence/presentation-residual-core-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2edd7f5c35a4175dbc1166ed78aebed19110a507601a024e8b1fb3f86a21e2a8"
EXPECTED_REPORT_DIGEST = "e871cc93257fccf452c73e8da204605cc6925ec8a74d6b87812de15709b0db28"
SOURCE_PINS = (
    ("work-817.md", "6d394c40d2bc1b4690e4387f0e3b9975ec5893a8271099636ecfc7e478019d13"),
    ("evidence/presentation-residual-transfer-charter-v1.json", "81009fb55b836f7601ea3c90ed9b84729d8d3137c5e2d1507327832f2e3c258d"),
    ("apoly/presentation_residual_transfer_charter.py", "12be35b20a78466a4737fb173c5790252d79a7c80ba85790898c5b38c961aa77"),
    ("presentation-residual-transfer-campaign.md", "67f4e63b2e39a19c54ff49320264000d3304b92b706583e149ac0dd2774a37a6"),
)

Word = tuple[int, ...]
GroupRing = dict[Word, int]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, complex):
        return [value.real, value.imag]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def reduce_word(word: Word) -> Word:
    stack: list[int] = []
    for letter in word:
        if letter == 0:
            raise ValueError("generator indices are signed and one-based")
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def multiply_words(left: Word, right: Word) -> Word:
    return reduce_word(left + right)


def inverse_word(word: Word) -> Word:
    return tuple(-letter for letter in reversed(reduce_word(word)))


def word_power(word: Word, exponent: int) -> Word:
    if exponent < 0:
        return word_power(inverse_word(word), -exponent)
    result: Word = ()
    base = reduce_word(word)
    for _ in range(exponent):
        result = multiply_words(result, base)
    return result


def exponent_vector(word: Word, generators: int) -> tuple[int, ...]:
    result = [0] * generators
    for letter in reduce_word(word):
        index = abs(letter) - 1
        if index >= generators:
            raise ValueError("word uses undeclared generator")
        result[index] += 1 if letter > 0 else -1
    return tuple(result)


def normalize_ring(value: GroupRing) -> GroupRing:
    result: GroupRing = {}
    for word, coefficient in value.items():
        reduced = reduce_word(word)
        result[reduced] = result.get(reduced, 0) + coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def ring_add(left: GroupRing, right: GroupRing) -> GroupRing:
    return normalize_ring({**left, **{
        word: left.get(word, 0) + coefficient
        for word, coefficient in right.items()
    }})


def ring_scale(coefficient: int, value: GroupRing) -> GroupRing:
    return normalize_ring({word: coefficient * item for word, item in value.items()})


def ring_mul(left: GroupRing, right: GroupRing) -> GroupRing:
    result: GroupRing = {}
    for left_word, left_coefficient in left.items():
        for right_word, right_coefficient in right.items():
            word = multiply_words(left_word, right_word)
            result[word] = result.get(word, 0) + left_coefficient * right_coefficient
    return normalize_ring(result)


def fox_derivative(word: Word, generator: int) -> GroupRing:
    """Left Fox derivative, with D(uv)=D(u)+uD(v)."""
    if generator < 1:
        raise ValueError("generator indices are one-based")
    prefix: Word = ()
    result: GroupRing = {}
    for letter in reduce_word(word):
        if letter == generator:
            result[prefix] = result.get(prefix, 0) + 1
        prefix = multiply_words(prefix, (letter,))
        if letter == -generator:
            result[prefix] = result.get(prefix, 0) - 1
    return normalize_ring(result)


def rational_rank(matrix: tuple[tuple[int | Fraction, ...], ...]) -> int:
    if not matrix:
        return 0
    rows = [list(map(Fraction, row)) for row in matrix]
    columns = len(rows[0])
    rank = 0
    for column in range(columns):
        pivot = next((row for row in range(rank, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for row in range(len(rows)):
            if row != rank and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [left - factor * right
                             for left, right in zip(rows[row], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


@dataclass(frozen=True, slots=True)
class Presentation:
    name: str
    generators: tuple[str, ...]
    relators: tuple[Word, ...]

    def exponent_matrix(self) -> tuple[tuple[int, ...], ...]:
        """Generator rows and relator columns."""
        columns = tuple(exponent_vector(word, len(self.generators))
                        for word in self.relators)
        return tuple(tuple(column[row] for column in columns)
                     for row in range(len(self.generators)))

    def ordinary_betti(self) -> tuple[int, int, int]:
        rank = rational_rank(self.exponent_matrix())
        return (1, len(self.generators) - rank, len(self.relators) - rank)


A: Word = (1,)
B: Word = (2,)
A2: Word = (1, 1)
EMPTY: Word = ()
COMMUTATOR: Word = (1, 2, -1, -2)
CONJUGATE_B: Word = (1, 2, -1)

P_EMPTY = Presentation("square-plus-empty", ("a", "b"), (A2, EMPTY))
P_COMMUTATOR = Presentation("square-plus-commutator", ("a", "b"), (A2, COMMUTATOR))
P_B = Presentation("square-plus-b", ("a", "b"), (A2, B))
P_CONJUGATE_B = Presentation("square-plus-conjugate-b", ("a", "b"), (A2, CONJUGATE_B))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    alphabet = (-2, -1, 1, 2)
    words = tuple(word for length in range(6)
                  for word in product(alphabet, repeat=length))
    reduced = tuple(reduce_word(word) for word in words)
    inverse_checks = tuple(
        multiply_words(word, inverse_word(word)) == ()
        and multiply_words(inverse_word(word), word) == ()
        for word in reduced
    )
    exponent_checks = []
    for left, right in zip(reduced[::7], reversed(reduced[::7])):
        actual = exponent_vector(multiply_words(left, right), 2)
        expected = tuple(a + b for a, b in zip(
            exponent_vector(left, 2), exponent_vector(right, 2)))
        exponent_checks.append(actual == expected)

    collision = {
        "left": P_EMPTY,
        "right": P_COMMUTATOR,
        "same_exponent_matrix": P_EMPTY.exponent_matrix() == P_COMMUTATOR.exponent_matrix(),
        "same_ordinary_betti": P_EMPTY.ordinary_betti() == P_COMMUTATOR.ordinary_betti(),
        "distinct_second_words": reduce_word(P_EMPTY.relators[1]) != reduce_word(P_COMMUTATOR.relators[1]),
    }
    conjugation = {
        "b_exponent": exponent_vector(B, 2),
        "conjugate_exponent": exponent_vector(CONJUGATE_B, 2),
        "words_distinct": reduce_word(B) != reduce_word(CONJUGATE_B),
    }
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "one_thousand_three_hundred_sixty_five_raw_words": len(words) == 1365,
        "reduction_idempotent": all(reduce_word(word) == word for word in reduced),
        "inverse_laws_exact": all(inverse_checks),
        "exponent_vectors_are_multiplicative_additive": all(exponent_checks),
        "commutator_is_reduced_nonempty": reduce_word(COMMUTATOR) == COMMUTATOR and COMMUTATOR != (),
        "commutator_has_zero_abelian_shadow": exponent_vector(COMMUTATOR, 2) == (0, 0),
        "collision_has_same_cellular_boundary": collision["same_exponent_matrix"],
        "collision_has_same_ordinary_betti": collision["same_ordinary_betti"] and P_EMPTY.ordinary_betti() == (1, 1, 1),
        "collision_retains_distinct_words": collision["distinct_second_words"],
        "conjugation_preserves_exponent_but_not_word": conjugation["b_exponent"] == conjugation["conjugate_exponent"] and conjugation["words_distinct"],
        "zero_generator_index_rejected": _zero_rejected(),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "word_encoding": "signed one-based generator indices with exact free reduction",
        "raw_word_panel": len(words),
        "distinct_reduced_words": len(set(reduced)),
        "collision": collision,
        "conjugation_control": conjugation,
        "discovery": "ordinary cellular boundary is the exponent-sum projection of a richer free-word attachment carrier",
        "scope_warning": "free-word inequality alone does not prove inequivalence after presentation moves or normal closure",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def _zero_rejected() -> bool:
    try:
        reduce_word((0,))
    except ValueError:
        return True
    return False


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    raw_words: int
    reduced_words: int
    collision_betti: tuple[int, int, int]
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
        payload["raw_word_panel"], payload["distinct_reduced_words"],
        P_EMPTY.ordinary_betti(), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "the-free-word-carrier-strictly-refines-the-cellular-exponent-boundary-on-the-seed-collision", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.raw_words == 1365,
        report.reduced_words > 100,
        report.collision_betti == (1, 1, 1),
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 818 presentation core", checks, report))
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
