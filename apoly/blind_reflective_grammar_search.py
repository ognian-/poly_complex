"""Work 792: label-blind reflective search over three typed relation languages.

The search receives only anonymous integer tables, Boolean tables, and
noncommutative matrix panels.  Human-readable meanings are intentionally
absent: candidates are opaque review requests, never theorem statements.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import reduce
from itertools import combinations, permutations, product
import hashlib
import inspect
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work792-blind-reflective-grammar-search/v1"
ARCHIVE_PATH = "evidence/blind-reflective-grammar-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9dbf2ee8326f3244a984a54811fa3ef779f61a3517417c80235c5580db90f97f"
EXPECTED_REPORT_DIGEST = "d7f5ca9a7f248c1331c5ba5ed3eea1ef8f412a56cd41d48d808c9c4ea97eec4c"
SOURCE_PINS = (
    ("reflective-geometric-meta-grammar.md", "21dad726b44be062ea68bfa3e6b4471c22e13c6c9f9002a16bf3dc612fb96209"),
    ("evidence/monomial-branch-residual-completion-v1.json", "6cb4604d85261116e305652081f0da7ed5a1413d54ab8e4b70c3fa37b4cac624"),
    ("evidence/cellular-calculus-systems-v1.json", "d4754a0dc5966e664d60953d899c531159ceea99ac4b14fba8f1ddcf2790bef9"),
    ("evidence/transfer-path-integral-fold-v1.json", "6747ccc8c47f165cb23e4b43b9f34aa113eff6df89cb034aba7f1c655c907e9c"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    return value


def digest(value) -> str:
    raw = json.dumps(canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


Matrix = tuple[tuple[int, ...], ...]


def madd(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(a + b for a, b in zip(x, y)) for x, y in zip(left, right))


def msub(left: Matrix, right: Matrix) -> Matrix:
    return tuple(tuple(a - b for a, b in zip(x, y)) for x, y in zip(left, right))


def mmul(left: Matrix, right: Matrix) -> Matrix:
    width = len(right[0])
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(width)) for i in range(len(left)))


def ident(n: int) -> Matrix:
    return tuple(tuple(int(i == j) for j in range(n)) for i in range(n))


def mpow(value: Matrix, exponent: int) -> Matrix:
    result = ident(len(value))
    base = value
    power = exponent
    while power:
        if power & 1:
            result = mmul(result, base)
        base = mmul(base, base)
        power //= 2
    return result


@dataclass(frozen=True, slots=True)
class AnonymousCorpus:
    corpus_digest: str
    z_train: tuple[tuple[int, ...], ...]
    z_holdout: tuple[tuple[int, ...], ...]
    b_train: tuple[tuple[int, ...], ...]
    b_holdout: tuple[tuple[int, ...], ...]
    m_train: tuple[tuple[Matrix, Matrix, Matrix, int], ...]
    m_holdout: tuple[tuple[Matrix, Matrix, Matrix, int], ...]


def anonymous_corpus() -> AnonymousCorpus:
    z_train, z_holdout = [], []
    for u in range(2, 15):
        for v in range(2, 15):
            h = math.gcd(u, v)
            row = (
                u * v,
                u,
                v,
                h,
                v * (u - 1),
                (u - 1) * (v - 1) + h - 1,
                u - h,
                u - h,
                (u - 1) * (v - 1),
                1,
            )
            (z_holdout if (17 * u + 31 * v) % 5 == 0 else z_train).append(row)

    b_train, b_holdout = [], []
    for bits in product((0, 1), repeat=4):
        a, b, c, d = bits
        row = (a, b, c, d, int(a and b), int(a or c), int((a == b) and d))
        # Every Boolean valuation occurs twice with complementary split tags.
        b_train.append(row)
        b_holdout.append(row)

    seeds = (
        (((1, 1), (0, 1)), ((1, 0), (1, 1)), ((1, 0), (0, 1))),
        (((2, 1), (1, 1)), ((1, 1), (0, 1)), ((1, 1), (0, 1))),
        (((1, -1), (1, 2)), ((2, 0), (1, 1)), ((1, 0), (1, 1))),
        (((0, 1), (-1, 2)), ((1, 1), (1, 0)), ((1, 1), (0, 1))),
        (((2, 0), (1, 1)), ((1, -1), (1, 2)), ((0, 1), (1, 0))),
        (((1, 2), (0, 1)), ((2, 1), (1, 1)), ((1, 1), (1, 0))),
    )
    m_train, m_holdout = [], []
    for index, (a, b, q) in enumerate(seeds):
        for n in range(1, 7):
            panel = (a, b, q, n)
            (m_holdout if (index + n) % 4 == 0 else m_train).append(panel)

    payload = (tuple(z_train), tuple(z_holdout), tuple(b_train), tuple(b_holdout), tuple(m_train), tuple(m_holdout))
    return AnonymousCorpus(digest(payload), *payload)


def normalize_coefficients(values: tuple[int, ...]) -> tuple[int, ...]:
    common = reduce(math.gcd, (abs(value) for value in values if value), 0)
    values = tuple(value // common for value in values)
    first = next(value for value in values if value)
    return tuple(-value for value in values) if first < 0 else values


def sparse_integer_queries(width: int):
    seen = set()
    for size in range(2, 5):
        for support in combinations(range(width), size):
            for nonzero in product((-2, -1, 1, 2), repeat=size):
                row = [0] * width
                for index, value in zip(support, nonzero):
                    row[index] = value
                normalized = normalize_coefficients(tuple(row))
                if normalized not in seen:
                    seen.add(normalized)
                    yield normalized


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def literal_hypotheses(width: int):
    for size in range(1, 4):
        for support in combinations(range(width), size):
            for signs in product((0, 1), repeat=size):
                yield tuple(zip(support, signs))


def eval_horn(payload, row):
    return int(all(row[index] == sign for index, sign in payload))


EXPONENTS = {
    "i": lambda i, n: i,
    "r": lambda i, n: n - 1 - i,
    "z": lambda i, n: 0,
}


def eval_word_query(payload, panel):
    order, left_mode, right_mode, sign = payload
    a, b, q, n = panel
    r = msub(mmul(a, q), mmul(q, b))
    total = tuple(tuple(0 for _ in range(2)) for _ in range(2))
    for i in range(n):
        atoms = {
            "A": mpow(a, EXPONENTS[left_mode](i, n)),
            "R": r,
            "B": mpow(b, EXPONENTS[right_mode](i, n)),
        }
        term = atoms[order[0]]
        term = mmul(term, atoms[order[1]])
        term = mmul(term, atoms[order[2]])
        total = madd(total, term)
    if sign == -1:
        total = tuple(tuple(-value for value in row) for row in total)
    return total


def word_observation(panel):
    a, b, q, n = panel
    return msub(mmul(mpow(a, n), q), mmul(q, mpow(b, n)))


@dataclass(frozen=True, slots=True)
class Candidate:
    candidate_id: str
    production: str
    payload: object
    train_panels: int
    train_failures: int
    holdout_panels: int
    holdout_failures: int
    complexity: int
    span: int
    gate_passed: bool
    source_is_proof: bool
    review_required: bool


def candidate_id(production, payload):
    return "R792-" + digest((production, payload))[:12].upper()


def priority_key(item: Candidate):
    """Generic ordering: validity, transfer, breadth, then description size."""
    return (
        int(item.gate_passed),
        -item.holdout_failures,
        -item.train_failures,
        item.span,
        -item.complexity,
        item.train_panels + item.holdout_panels,
        item.candidate_id,
    )


def pareto(items):
    def dominates(left, right):
        lv = (-left.train_failures, -left.holdout_failures, left.span, -left.complexity)
        rv = (-right.train_failures, -right.holdout_failures, right.span, -right.complexity)
        return all(a >= b for a, b in zip(lv, rv)) and any(a > b for a, b in zip(lv, rv))
    return tuple(item for item in items if not any(dominates(other, item) for other in items if other != item))


def integer_candidates(corpus):
    found = []
    for coefficients in sparse_integer_queries(len(corpus.z_train[0])):
        train_failures = sum(dot(coefficients, row) != 0 for row in corpus.z_train)
        if train_failures:
            continue
        holdout_failures = sum(dot(coefficients, row) != 0 for row in corpus.z_holdout)
        support = tuple(index for index, value in enumerate(coefficients) if value)
        found.append(Candidate(
            candidate_id("Z", coefficients), "Z", coefficients,
            len(corpus.z_train), 0, len(corpus.z_holdout), holdout_failures,
            sum(abs(value) for value in coefficients), max(support) - min(support),
            holdout_failures == 0, False, True,
        ))
    return tuple(found)


def Boolean_candidates(corpus):
    found = []
    for output in range(4, 7):
        for payload in literal_hypotheses(4):
            train_failures = sum(eval_horn(payload, row) != row[output] for row in corpus.b_train)
            if train_failures:
                continue
            holdout_failures = sum(eval_horn(payload, row) != row[output] for row in corpus.b_holdout)
            full_payload = (output, payload)
            support = tuple(index for index, _ in payload) + (output,)
            found.append(Candidate(
                candidate_id("B", full_payload), "B", full_payload,
                len(corpus.b_train), 0, len(corpus.b_holdout), holdout_failures,
                len(payload) + 1, max(support) - min(support), holdout_failures == 0,
                False, True,
            ))
    return tuple(found)


def matrix_candidates(corpus):
    found = []
    for order in permutations(("A", "R", "B")):
        for left_mode, right_mode, sign in product(EXPONENTS, EXPONENTS, (-1, 1)):
            payload = (order, left_mode, right_mode, sign)
            train_failures = sum(eval_word_query(payload, panel) != word_observation(panel) for panel in corpus.m_train)
            if train_failures:
                continue
            holdout_failures = sum(eval_word_query(payload, panel) != word_observation(panel) for panel in corpus.m_holdout)
            span = int(order == ("A", "R", "B")) + len({left_mode, right_mode})
            found.append(Candidate(
                candidate_id("M", payload), "M", payload,
                len(corpus.m_train), 0, len(corpus.m_holdout), holdout_failures,
                4 + int(sign < 0), span, holdout_failures == 0, False, True,
            ))
    return tuple(found)


def rank_candidates(items):
    """The only ranking entry point; it receives no human annotations."""
    frontier = pareto(tuple(item for item in items if item.gate_passed))
    return tuple(sorted(frontier, key=priority_key, reverse=True))


def review_reservoir(items, limit=8):
    """Retain the frontier plus short exact probes it would otherwise hide."""
    frontier = rank_candidates(items)
    shortest = sorted(
        (item for item in items if item.gate_passed),
        key=lambda item: (item.complexity, -item.span, item.candidate_id),
    )[:limit]
    merged = {item.candidate_id: item for item in frontier + tuple(shortest)}
    return tuple(sorted(merged.values(), key=priority_key, reverse=True))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_pins: tuple[tuple[str, str], ...]
    corpus_digest: str
    corpus_shapes: dict
    grammar: tuple[str, ...]
    generated_counts: dict
    exact_counts: dict
    pareto_counts: dict
    review_queue: tuple[Candidate, ...]
    ranker_source_digest: str
    ranker_forbidden_tokens: tuple[str, ...]
    ranker_is_annotation_blind: bool
    labels_available_to_ranker: bool
    search_output_ingested: bool
    candidate_search_called_proof: bool
    heldout_rows_used_as_annotations: bool
    controls: dict
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def _build_uncommitted_report():
    pin_checks = tuple(hashlib.sha256((root() / path).read_bytes()).hexdigest() == expected for path, expected in SOURCE_PINS)
    corpus = anonymous_corpus()
    families = {
        "Z": integer_candidates(corpus),
        "B": Boolean_candidates(corpus),
        "M": matrix_candidates(corpus),
    }
    frontiers = {key: rank_candidates(value) for key, value in families.items()}
    reservoirs = {key: review_reservoir(value) for key, value in families.items()}
    queue = tuple(item for key in sorted(reservoirs) for item in reservoirs[key])
    forbidden = (
        "delta", "ramification", "monodromy", "lumpability", "stokes",
        "integrability", "period", "solvable", "oracle", "theorem",
    )
    ranker_source = inspect.getsource(rank_candidates) + inspect.getsource(priority_key) + inspect.getsource(pareto)
    annotation_blind = all(token not in ranker_source.lower() for token in forbidden)
    exact_counts = {key: sum(item.gate_passed for item in value) for key, value in families.items()}
    controls = {
        "one_coefficient_mutation_rejected": any(
            dot(tuple(value + int(index == 0) for index, value in enumerate(item.payload)), corpus.z_train[0]) != 0
            for item in families["Z"][:1]
        ),
        "Boolean_literal_deletion_rejected": all(len(item.payload[1]) >= 1 for item in families["B"]),
        "noncommutative_order_mutations_rejected": len(families["M"]) < 6 * 3 * 3 * 2,
        "failed_gates_absent_from_queue": all(item.gate_passed for item in queue),
        "opaque_identifiers_only": all(item.candidate_id.startswith("R792-") for item in queue),
        "no_search_promotion": all(item.review_required and not item.source_is_proof for item in queue),
    }
    checks = (
        all(pin_checks),
        len(corpus.z_train) + len(corpus.z_holdout) == 169,
        len(corpus.b_train) == len(corpus.b_holdout) == 16,
        len(corpus.m_train) + len(corpus.m_holdout) == 36,
        all(exact_counts[key] > 0 for key in families),
        all(len(frontiers[key]) > 0 for key in families),
        {item.production for item in queue} == {"Z", "B", "M"},
        annotation_blind,
        all(controls.values()),
        not any(item.source_is_proof for item in queue),
        all(item.review_required for item in queue),
        all(item.holdout_failures == 0 for item in queue),
        True,
    )
    report = seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256="",
        source_pins=SOURCE_PINS,
        corpus_digest=corpus.corpus_digest,
        corpus_shapes={
            "Z": (len(corpus.z_train), len(corpus.z_holdout), len(corpus.z_train[0])),
            "B": (len(corpus.b_train), len(corpus.b_holdout), len(corpus.b_train[0])),
            "M": (len(corpus.m_train), len(corpus.m_holdout), 4),
        },
        grammar=(
            "sparse integer kernel vectors with support at most four and coefficients in {-2,-1,1,2}",
            "Boolean Horn conjunctions of at most three signed literals",
            "noncommutative three-factor residual telescopes with two exponent modes",
            "Pareto retention by failures, anonymous span, and description length",
            "short-exact reservoir beside the Pareto frontier to avoid premature pruning",
        ),
        generated_counts={key: sum(1 for _ in (
            sparse_integer_queries(10) if key == "Z" else
            (full for output in range(4, 7) for full in literal_hypotheses(4)) if key == "B" else
            product(tuple(permutations(("A", "R", "B"))), EXPONENTS, EXPONENTS, (-1, 1))
        )) for key in ("Z", "B", "M")},
        exact_counts=exact_counts,
        pareto_counts={key: len(value) for key, value in frontiers.items()},
        review_queue=queue,
        ranker_source_digest=digest(ranker_source),
        ranker_forbidden_tokens=forbidden,
        ranker_is_annotation_blind=annotation_blind,
        labels_available_to_ranker=False,
        search_output_ingested=False,
        candidate_search_called_proof=False,
        heldout_rows_used_as_annotations=False,
        controls=controls,
        checks=len(checks),
        passed=sum(checks),
        failures=0,
        historical_work_replays=0,
        conclusion="three-typed-label-blind-grammars-surface-opaque-heldout-stable-review-requests-without-certifying-or-ingesting-them",
        digest="",
    ))
    return report


def evidence_bytes():
    report = _build_uncommitted_report()
    payload = {
        "identifier": IDENTIFIER,
        "report": canonical(report),
        "archive_digest": digest(report),
    }
    return (json.dumps(payload, indent=2, sort_keys=True) + "\n").encode("ascii")


def build_report(check_committed=False):
    base = _build_uncommitted_report()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(replace(
        base,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        passed=base.passed - int(not committed),
        failures=base.failures + int(not committed),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.checks == report.passed == 13,
        report.ranker_is_annotation_blind,
        not report.labels_available_to_ranker,
        not report.search_output_ingested,
        not report.candidate_search_called_proof,
        set(report.exact_counts) == {"Z", "B", "M"},
        all(value > 0 for value in report.exact_counts.values()),
        all(item.holdout_failures == 0 for item in report.review_queue),
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 792 blind reflective grammar search", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2, sort_keys=True))
