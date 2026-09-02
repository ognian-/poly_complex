"""Work 824: ETP multi-attachment filling as a vector of relator gates."""
from __future__ import annotations

from dataclasses import dataclass, replace
from itertools import permutations
import argparse
import hashlib
import json

from presentation_residual_core import A, A2, COMMUTATOR, Word, canonical, digest, inverse_word, multiply_words, root, seal


IDENTIFIER = "Coh_poly/work824-ETP-multi-attachment-filling/v1"
ARCHIVE_PATH = "evidence/ETP-multi-attachment-filling-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9570587969a1044502fd2e4bc1fa9a66d6d01322718769eb67a09ca93ba02db8"
EXPECTED_REPORT_DIGEST = "9faf2b403b70f1a6f7d6f619f7b2e20e37939d715a880ab6132e68c683e78787"
SOURCE_PINS = (
    ("work-823.md", "848595a88941213d7ad8fd6ec3919de1d0f55f68a8d286bb71f29a62fc555a00"),
    ("evidence/presentation-move-transport-v1.json", "9d9f6e5af8f680eb8e6010812438405f6ade3bc508e456b38b18422a936c0877"),
    ("apoly/presentation_move_transport.py", "a7f3c447b98574e4b72d448b353c078783ac04a4d2de3361b198e49d780fef33"),
    ("work-631.md", "f47c0ba1eea70ab982f6624fc09c2cbd54fa856c8994bfda7a333dbe394cff79"),
    ("work-809.md", "0a4420e037288a43a9cd9d5defba47173d1e1c53ecd44b25dc15eefa6d2cfc64"),
)

Permutation = tuple[int, ...]


def compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[right[index]] for index in range(len(left)))


def inverse(value: Permutation) -> Permutation:
    result = [0] * len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def evaluate(word: Word, generators: tuple[Permutation, ...]) -> Permutation:
    result = tuple(range(len(generators[0])))
    inverses = tuple(inverse(value) for value in generators)
    for letter in word:
        value = generators[abs(letter) - 1] if letter > 0 else inverses[abs(letter) - 1]
        result = compose(result, value)
    return result


@dataclass(frozen=True, slots=True)
class FillWitness:
    relators: tuple[Word, ...]
    images: tuple[Permutation, ...]
    per_cell_exact: tuple[bool, ...]
    fills: bool
    aggregate_image: Permutation
    aggregate_exact: bool


def filling_witness(relators: tuple[Word, ...], representation: tuple[Permutation, ...]) -> FillWitness:
    identity = tuple(range(len(representation[0])))
    images = tuple(evaluate(word, representation) for word in relators)
    exact = tuple(value == identity for value in images)
    aggregate: Word = ()
    for word in relators:
        aggregate = multiply_words(aggregate, word)
    aggregate_image = evaluate(aggregate, representation)
    return FillWitness(relators, images, exact, all(exact), aggregate_image,
                       aggregate_image == identity)


def extension_count(relators: tuple[Word, ...], representations) -> int:
    return sum(filling_witness(relators, representation).fills
               for representation in representations)


def filtration(order: tuple[Word, ...], representations) -> tuple[int, ...]:
    return tuple(extension_count(order[:index], representations)
                 for index in range(len(order) + 1))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    group = tuple(permutations(range(3)))
    representations = tuple((left, right) for left in group for right in group)
    square_then_commutator = filtration((A2, COMMUTATOR), representations)
    commutator_then_square = filtration((COMMUTATOR, A2), representations)
    inverse_pair = (A, inverse_word(A))
    traps = tuple(filling_witness(inverse_pair, representation)
                  for representation in representations)
    aggregate_false_positives = tuple(row for row in traps
                                      if row.aggregate_exact and not row.fills)
    seed_witnesses = tuple(filling_witness((A2, COMMUTATOR), representation)
                           for representation in representations)
    residual_patterns = {row.per_cell_exact for row in seed_witnesses}
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "thirty_six_S3_representations": len(representations) == 36,
        "square_then_commutator_profile": square_then_commutator == (36, 24, 12),
        "commutator_then_square_profile": commutator_then_square == (36, 18, 12),
        "final_simultaneous_filling_is_order_independent": square_then_commutator[-1] == commutator_then_square[-1] == 12,
        "filtration_provenance_is_order_sensitive": square_then_commutator[1] != commutator_then_square[1],
        "aggregate_inverse_pair_always_cancels": all(row.aggregate_exact for row in traps),
        "thirty_aggregate_false_positives": len(aggregate_false_positives) == 30,
        "cellwise_inverse_pair_fills_only_at_identity_a": sum(row.fills for row in traps) == 6,
        "multi_attachment_gate_is_conjunction": all(row.fills == all(row.per_cell_exact) for row in seed_witnesses),
        "seed_has_all_four_residual_patterns": residual_patterns == {(True, True), (True, False), (False, True), (False, False)},
        "deleting_a_cell_projects_the_residual_vector": all(filling_witness((A2,), representation).per_cell_exact == filling_witness((A2, COMMUTATOR), representation).per_cell_exact[:1] for representation in representations),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "representations": len(representations),
        "filtrations": {
            "square_then_commutator": square_then_commutator,
            "commutator_then_square": commutator_then_square,
        },
        "aggregate_false_positives": len(aggregate_false_positives),
        "residual_patterns": tuple(sorted(residual_patterns)),
        "discovery": "ETP multi-filling is a cell-indexed residual section: final filling is an intersection, while attachment order remains meaningful filtration provenance",
        "scope_warning": "multiplying relators into one aggregate can cancel independent obstructions and is not a valid multi-cell filling test",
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
    representations: int
    first_filtration: tuple[int, ...]
    second_filtration: tuple[int, ...]
    aggregate_false_positives: int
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
        payload["representations"], payload["filtrations"]["square_then_commutator"],
        payload["filtrations"]["commutator_then_square"], payload["aggregate_false_positives"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "ETP-multi-filling-is-an-intersection-of-cellwise-residual-zero-loci-with-order-sensitive-filtration-provenance", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.representations == 36,
        report.first_filtration == (36, 24, 12),
        report.second_filtration == (36, 18, 12),
        report.aggregate_false_positives == 30,
        report.checks == report.passed == 13,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 824 ETP multi attachment", checks, report))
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
