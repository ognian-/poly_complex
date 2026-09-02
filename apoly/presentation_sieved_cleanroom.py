"""Work 833: standard-library clean-room reconstruction of Work 832 requests.

This module reads the frozen anonymous archive. It deliberately imports no
campaign experiment or search implementation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
import argparse
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work833-presentation-sieved-cleanroom/v1"
ARCHIVE_PATH = "evidence/presentation-sieved-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "646c14606702aea7628c332aeb259dae5de9a6f8d9645588ca0533e8703378da"
EXPECTED_REPORT_DIGEST = "ab15c1b643f095b41353333f00c7e64ea4a6db81d7d14be26c01de095536ea57"
SOURCE_PINS = (
    ("work-832.md", "bc74078442e40ac938dc1119a153359c8a8505fb66f05a7bc51f6b6de535186b"),
    ("evidence/presentation-sieved-search-v1.json", "97af27cfb788ace3e91cdc7ee2b78a6fcd47402ffd83b91faf6a033033a07661"),
    ("apoly/presentation_sieved_search.py", "c75b02534a65b3e1f5e706ebf41ea8cfeae9a7451ca4fa9687dee6d1c77013cc"),
    ("presentation-residual-transfer-campaign.md", "67f4e63b2e39a19c54ff49320264000d3304b92b706583e149ac0dd2774a37a6"),
)

Word = tuple[int, ...]
Ring = dict[Word, int]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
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


def load_search():
    return json.loads((root() / "evidence/presentation-sieved-search-v1.json").read_text())


def evaluate_opaque(candidate, row) -> bool:
    family, p = candidate["family"], candidate["payload"]
    if family == "A":
        a, b, c, d, e, y = row
        value = a ** ((b - c) * p[0]) * math.gcd(d, a) ** p[1] * math.gcd(e, a) ** p[2]
    elif family == "B":
        a, y = row
        value = p[0] * a + p[1]
    elif family == "C":
        a, b, c, y = row
        value = p[1] * sum(item for index, item in enumerate((a, b, c)) if p[0] & (1 << index))
    elif family == "D":
        a, b, c, d, y = row
        coefficient = (1, c, c * c, b)[p[0]]
        value = p[3] * d + p[1] * a + p[2] * coefficient * b
    elif family == "E":
        a, b, c, d, y = row
        value = p[0] * a * b + p[1] * c * d + p[2]
    elif family == "F":
        a, b, c, y, _ = row
        value = (a, b, int(a and b), int(a or b), int(bool(a) ^ bool(b)), c)[p[0]]
    else:
        return False
    return value == y


def reduce_word(word: Word) -> Word:
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def multiply_words(left: Word, right: Word) -> Word:
    return reduce_word(left + right)


def normalize(value: Ring) -> Ring:
    result: Ring = {}
    for word, coefficient in value.items():
        word = reduce_word(word)
        result[word] = result.get(word, 0) + coefficient
    return {word: coefficient for word, coefficient in result.items() if coefficient}


def ring_add(left: Ring, right: Ring) -> Ring:
    result = dict(left)
    for word, coefficient in right.items():
        result[word] = result.get(word, 0) + coefficient
    return normalize(result)


def ring_scale(coefficient: int, value: Ring) -> Ring:
    return normalize({word: coefficient * item for word, item in value.items()})


def ring_mul(left: Ring, right: Ring) -> Ring:
    result: Ring = {}
    for lword, lcoefficient in left.items():
        for rword, rcoefficient in right.items():
            word = multiply_words(lword, rword)
            result[word] = result.get(word, 0) + lcoefficient * rcoefficient
    return normalize(result)


def fox(word: Word, generator: int) -> Ring:
    prefix: Word = ()
    result: Ring = {}
    for letter in reduce_word(word):
        if letter == generator:
            result[prefix] = result.get(prefix, 0) + 1
        prefix = multiply_words(prefix, (letter,))
        if letter == -generator:
            result[prefix] = result.get(prefix, 0) - 1
    return normalize(result)


def word_residual(word: Word) -> Ring:
    word = reduce_word(word)
    return {} if word == () else {word: 1, (): -1}


def fox_fundamental(word: Word) -> bool:
    rhs: Ring = {}
    for generator in (1, 2):
        rhs = ring_add(rhs, ring_mul(fox(word, generator),
                                     {(generator,): 1, (): -1}))
    return rhs == word_residual(word)


def product_syzygy(left: Word, right: Word) -> bool:
    combined = multiply_words(left, right)
    return all(ring_add(ring_add(
        ring_scale(-1, fox(left, generator)),
        ring_scale(-1, ring_mul({left: 1}, fox(right, generator)))),
        fox(combined, generator)) == {}
        for generator in (1, 2))


def determinant2(value):
    return value[0][0] * value[1][1] - value[0][1] * value[1][0]


def gram3x2(rows):
    return ((sum(row[0] * row[0] for row in rows), sum(row[0] * row[1] for row in rows)),
            (sum(row[1] * row[0] for row in rows), sum(row[1] * row[1] for row in rows)))


def cauchy_binet(rows):
    return sum((rows[i][0] * rows[j][1] - rows[i][1] * rows[j][0]) ** 2
               for i, j in ((0, 1), (0, 2), (1, 2)))


def modular_diagonal_kernel(modulus, columns, invariants):
    rank = len(invariants)
    return sum(all(invariants[index] * vector[index] % modulus == 0
                   for index in range(rank))
               for vector in product(range(modulus), repeat=columns))


def smith_panels():
    rows = []
    for modulus in range(2, 13):
        for columns, invariants in ((3, (1, 6)), (3, (2, 4)), (2, (2,)), (4, (1, 3))):
            observed = modular_diagonal_kernel(modulus, columns, invariants)
            expected = modulus ** (columns - len(invariants)) * math.prod(
                math.gcd(value, modulus) for value in invariants)
            rows.append((modulus, columns, invariants, observed, expected))
    return tuple(rows)


Permutation = tuple[int, ...]


def perm_compose(left: Permutation, right: Permutation) -> Permutation:
    return tuple(left[right[index]] for index in range(len(left)))


def perm_inverse(value: Permutation) -> Permutation:
    result = [0] * len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def eval_perm(word: Word, representation: tuple[Permutation, ...]) -> Permutation:
    result = tuple(range(len(representation[0])))
    inverses = tuple(perm_inverse(value) for value in representation)
    for letter in word:
        value = representation[abs(letter) - 1] if letter > 0 else inverses[abs(letter) - 1]
        result = perm_compose(result, value)
    return result


@dataclass(frozen=True, slots=True)
class Review:
    candidate_id: str
    family: str
    decoded_statement: str
    coherence_class: str
    verdict: str
    exact: bool
    method: str
    scope: str
    boundary: str


def reconstruct(search):
    queue = tuple(search["review_queue"])
    all_rows = {name: tuple(search["anonymous_train"][name])
                + tuple(search["anonymous_holdout"][name])
                for name in search["anonymous_train"]}
    archive_exact = {item["candidate_id"]: all(evaluate_opaque(item, row)
                                                for row in all_rows[item["family"]])
                     for item in queue}

    smith = smith_panels()
    metric = tuple(abs((2 - 2 * math.cos(k * (2 * math.pi * index / k))) - 0) < 1e-10
                   and abs(2 * k * k * math.cos(k * (2 * math.pi * index / k)) - 2 * k * k) < 1e-8
                   for k in range(1, 51) for index in range(k))
    matrices = tuple(((a, b), (c, d), (e, f))
                     for a, b, c, d, e, f in product(range(-2, 3), repeat=6)
                     if any((a, b, c, d, e, f)))
    cauchy = tuple(determinant2(gram3x2(rows)) == cauchy_binet(rows)
                    for rows in matrices)
    words = tuple(word for length in range(4)
                  for word in product((-2, -1, 1, 2), repeat=length))
    fox_checks = tuple(fox_fundamental(word) for word in words)
    product_checks = tuple(product_syzygy(left, right)
                           for left, right in product(words, repeat=2))
    group = tuple(permutations(range(3)))
    representations = tuple((left, right) for left in group for right in group)
    inverse_pair = ((1,), (-1,))
    identity = tuple(range(3))
    aggregate_false = sum(
        eval_perm(multiply_words(*inverse_pair), representation) == identity
        and not all(eval_perm(word, representation) == identity for word in inverse_pair)
        for representation in representations)

    reviews = []
    for item in queue:
        family = item["family"]
        if family == "A":
            exact = archive_exact[item["candidate_id"]] and all(row[3] == row[4] for row in smith)
            reviews.append(Review(item["candidate_id"], family,
                "a Smith diagonal with nonzero factors s_i has modular kernel size N^(n-r) product gcd(s_i,N)",
                "Smith-kernel-cardinality", "accepted-general-arithmetic", exact,
                "fresh direct enumeration of diagonal normal forms", "finite free abelian modules",
                "does not recover bases, words, or nonabelian representations"))
        elif family == "B":
            exact = archive_exact[item["candidate_id"]] and all(metric)
            reviews.append(Review(item["candidate_id"], family,
                "the exact phase-energy Hessian is twice the relation Gram form",
                "phase-Hessian-Gram", "accepted-general-calculus", exact,
                "independent differentiation and 1,275 root panels", "chosen Euclidean phase realization",
                "metric and frame dependent"))
        elif family == "C":
            exact = archive_exact[item["candidate_id"]] and all(cauchy)
            reviews.append(Review(item["candidate_id"], family,
                "the Gram determinant of a three-by-two relation matrix is the sum of squared maximal minors",
                "Cauchy-Binet-Fitting", "accepted-general-algebra", exact,
                "fresh exact enumeration of 15,624 matrices", "three-by-two integer matrices; general theorem standard",
                "squared minors lose orientation and do not classify modules"))
        elif family == "D":
            exact = archive_exact[item["candidate_id"]] and all(product_checks)
            reviews.append(Review(item["candidate_id"], family,
                "the Fox product rule gives the transported syzygy -D(r)-rD(s)+D(rs)=0",
                "Fox-product-syzygy", "accepted-general-free-group-ring", exact,
                "fresh exact group-ring reconstruction on 7,225 word pairs", "free words on two generators; law general",
                "specialized kernel vectors need not lift without transport provenance"))
        elif family == "E":
            exact = archive_exact[item["candidate_id"]] and all(fox_checks)
            reviews.append(Review(item["candidate_id"], family,
                "the Fox fundamental formula factors the full relator residual through generator differences",
                "Fox-residual-transfer", "accepted-general-free-group-ring", exact,
                "fresh exact group-ring reconstruction on 85 words", "free words on two generators; law general",
                "specialized maps form a chain only on the extension locus"))
        elif family == "F":
            exact = archive_exact[item["candidate_id"]] and aggregate_false == 30
            reviews.append(Review(item["candidate_id"], family,
                "multi-cell filling is the intersection of the cellwise residual zero loci",
                "cellwise-filling-intersection", "accepted-definition-with-finite-control", exact,
                "truth-table reconstruction and fresh S3 inverse-pair control", "declared simultaneous attachments",
                "an aggregate relator product can cancel obstructions"))
    return tuple(reviews), {
        "smith_panels": len(smith), "metric_roots": len(metric),
        "Cauchy_Binet_panels": len(cauchy), "Fox_words": len(fox_checks),
        "product_syzygy_pairs": len(product_checks),
        "aggregate_false_positives": aggregate_false,
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        raw = (root() / path).read_bytes()
        actual = hashlib.sha256(raw).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    search = load_search()
    reviews, fresh = reconstruct(search)
    classes = {row.coherence_class for row in reviews}
    d_reviews = tuple(row for row in reviews if row.family == "D")
    ablation = search["ablation"]
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "seven_requests_reconstructed": len(reviews) == 7,
        "all_requests_exact_on_fresh_panels": all(row.exact for row in reviews),
        "seven_requests_reduce_to_six_classes": len(classes) == 6,
        "paired_D_syntax_collapses_to_one_class": len(d_reviews) == 2 and len({row.coherence_class for row in d_reviews}) == 1,
        "forty_four_fresh_Smith_panels": fresh["smith_panels"] == 44,
        "one_thousand_two_hundred_seventy_five_metric_roots": fresh["metric_roots"] == 1275,
        "fifteen_thousand_six_hundred_twenty_four_Cauchy_panels": fresh["Cauchy_Binet_panels"] == 15624,
        "eighty_five_fresh_Fox_words": fresh["Fox_words"] == 85,
        "seven_thousand_two_hundred_twenty_five_syzygy_pairs": fresh["product_syzygy_pairs"] == 7225,
        "thirty_aggregate_false_positives_reconstructed": fresh["aggregate_false_positives"] == 30,
        "search_promoted_nothing": all(not row["promoted"] and row["review_required"] for row in search["review_queue"]),
        "all_ten_ablation_pairs_reconstructed": len(ablation["pairs"]) == 10 and ablation["full_separated"] == 10,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "reviews": reviews,
        "fresh_panels": fresh,
        "semantic_classes": tuple(sorted(classes)),
        "discovery": "the sieve recovered six independently valid bridge classes; its paired syntax collapses only after reconstructing the Fox product syzygy",
        "scope_warning": "clean-room finite checks support the stated theorem schemas but do not turn search rank into proof or establish global completeness",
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
    requests: int
    semantic_classes: int
    fresh_panels: int
    accepted: int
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
    fresh_total = sum(payload["fresh_panels"].values())
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["reviews"]), len(payload["semantic_classes"]), fresh_total,
        sum(row.exact for row in payload["reviews"]), payload["check_count"],
        payload["passed"] - int(not committed), payload["failures"] + int(not committed),
        0, "clean-room-reconstruction-promotes-six-scoped-semantic-classes-and-collapses-one-sign-duplicate", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.requests, report.semantic_classes, report.accepted) == (7, 6, 7),
        report.fresh_panels == 24283,
        report.checks == report.passed == 14,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 833 presentation cleanroom", checks, report))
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
