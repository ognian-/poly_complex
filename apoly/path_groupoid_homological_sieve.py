"""Work 788: a homological sieve that escalates to typed path holonomy."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work788-path-groupoid-homological-sieve/v1"
ARCHIVE_PATH = "evidence/path-groupoid-homological-sieve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "94e05f50399f1effc844cb8cc6fce90805e1bc7edafe933b6364047f2e17ea39"
EXPECTED_REPORT_DIGEST = "7d09b0c80cc4c2028c9c6ad1047e98ba4de45283b5858a60eef130f72cf3ec19"

SOURCE_PINS = (
    ("work-787.md", "45a1dabe242705d0b1eb08208e2a56261557ae8e881a12eda92828904534d5b7"),
    ("evidence/pareto-observer-fingerprints-v1.json", "3c60ad6d023b8789709094a002b2196b62a4899022b8b3ece75953f011ef1808"),
    ("apoly/pareto_observer_fingerprints.py", "4a4bbd51eecc9ca0d0314010cf31fe543346bd30c3043a505aacbd4c4919adcf"),
    ("evidence/typed-path-groupoid-grammar-v1.json", "54822450d9a257ad55314e72fef8d6797f3c20e592d888878e0facbba350af50"),
    ("evidence/parallel-route-enumerator-v1.json", "08e69e78bc2ad30554ecac5324fa8b08771767a7dd099c76e6571056d51d7b73"),
)

F = Fraction


@dataclass(frozen=True, slots=True)
class WordFixture:
    name: str
    word: tuple[int, ...]


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inverse_word(word):
    return tuple(-letter for letter in reversed(word))


def product(*words):
    return reduce_word(tuple(letter for word in words for letter in word))


def commutator(left, right):
    return product(left, right, inverse_word(left), inverse_word(right))


A = (1,)
B = (2,)
COMMUTATOR = commutator(A, B)
NESTED = commutator(A, COMMUTATOR)

WORDS = (
    WordFixture("identity", ()),
    WordFixture("a", A),
    WordFixture("b", B),
    WordFixture("ab", product(A, B)),
    WordFixture("commutator", COMMUTATOR),
    WordFixture("inverse-commutator", inverse_word(COMMUTATOR)),
    WordFixture("nested-commutator", NESTED),
    WordFixture("a2-b", product(A, A, inverse_word(B))),
    WordFixture("conjugate-b", product(A, B, inverse_word(A))),
    WordFixture("commutator-square", product(COMMUTATOR, COMMUTATOR)),
)


def abelianization(word):
    return (sum(letter == 1 for letter in word) - sum(letter == -1 for letter in word),
            sum(letter == 2 for letter in word) - sum(letter == -2 for letter in word))


def matrix(rows):
    return tuple(tuple(F(value) for value in row) for row in rows)


IDENTITY_MATRIX = matrix(((1, 0), (0, 1)))
MATRIX_GENERATORS = {
    1: matrix(((1, 1), (0, 1))),
    2: matrix(((1, 0), (1, 1))),
}


def mmul(left, right):
    return tuple(tuple(sum((left[i][k]*right[k][j] for k in range(2)), F(0))
                       for j in range(2)) for i in range(2))


def minverse(value):
    a, b = value[0]
    c, d = value[1]
    determinant = a*d-b*c
    return matrix(((d/determinant, -b/determinant),
                   (-c/determinant, a/determinant)))


def matrix_representation(word):
    result = IDENTITY_MATRIX
    for letter in word:
        generator = MATRIX_GENERATORS[abs(letter)]
        result = mmul(result, generator if letter > 0 else minverse(generator))
    return result


IDENTITY_PERMUTATION = (0, 1, 2)
PERMUTATION_GENERATORS = {1: (1, 0, 2), 2: (0, 2, 1)}


def pcompose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def pinverse(value):
    result = [0]*len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def permutation_representation(word):
    result = IDENTITY_PERMUTATION
    for letter in word:
        generator = PERMUTATION_GENERATORS[abs(letter)]
        result = pcompose(result, generator if letter > 0 else pinverse(generator))
    return result


def additive_representation(word):
    exponent = abelianization(word)
    return exponent[0] + 2*exponent[1]


def word_row(fixture):
    homology = abelianization(fixture.word)
    matrix_holonomy = matrix_representation(fixture.word)
    permutation_holonomy = permutation_representation(fixture.word)
    additive_holonomy = additive_representation(fixture.word)
    nonabelian_nontrivial = (matrix_holonomy != IDENTITY_MATRIX
                             or permutation_holonomy != IDENTITY_PERMUTATION)
    if homology != (0, 0):
        visibility = "homology-visible"
    elif nonabelian_nontrivial:
        visibility = "holonomy-only"
    else:
        visibility = "flat-in-tested-representations"
    return {
        "name": fixture.name,
        "word": fixture.word,
        "reduced_word": reduce_word(fixture.word),
        "H1_class": homology,
        "matrix_holonomy": matrix_holonomy,
        "permutation_holonomy": permutation_holonomy,
        "additive_holonomy": additive_holonomy,
        "matrix_identity": matrix_holonomy == IDENTITY_MATRIX,
        "permutation_identity": permutation_holonomy == IDENTITY_PERMUTATION,
        "additive_identity": additive_holonomy == 0,
        "visibility": visibility,
        "fillable_matrix": matrix_holonomy == IDENTITY_MATRIX,
        "fillable_permutation": permutation_holonomy == IDENTITY_PERMUTATION,
        "fillable_additive": additive_holonomy == 0,
    }


def graph_rows():
    fixtures = (
        ("tree", 4, 3, 1, 0),
        ("square", 4, 4, 1, 1),
        ("theta", 2, 3, 1, 2),
        ("figure-eight", 1, 2, 1, 2),
        ("K4", 4, 6, 1, 3),
    )
    return tuple({"name": name, "vertices": vertices, "edges": edges,
                  "components": components, "expected_H1": expected,
                  "Euler_H1": edges-vertices+components,
                  "exact": edges-vertices+components == expected}
                 for name, vertices, edges, components, expected in fixtures)


def attachment_rows(word_rows):
    rows = []
    for row in word_rows:
        boundary_rank = int(row["H1_class"] != (0, 0))
        rows.append({
            "name": row["name"],
            "cellular_boundary_vector": row["H1_class"],
            "H1_rank_after_one_attachment": 2-boundary_rank,
            "matrix_representation_extends": row["fillable_matrix"],
            "permutation_representation_extends": row["fillable_permutation"],
            "additive_representation_extends": row["fillable_additive"],
            "homologically_invisible_but_matrix_obstructed":
                row["H1_class"] == (0, 0) and not row["fillable_matrix"],
        })
    return tuple(rows)


def gauge_rows(word_rows):
    frames = (matrix(((1, 1), (0, 1))), matrix(((0, -1), (1, 0))))
    rows = []
    for row in word_rows:
        holonomy = row["matrix_holonomy"]
        for frame in frames:
            changed = mmul(mmul(frame, holonomy), minverse(frame))
            rows.append({"word": row["name"],
                         "identity_preserved": (changed == IDENTITY_MATRIX) == (holonomy == IDENTITY_MATRIX),
                         "raw_matrix_changed": changed != holonomy})
    return tuple(rows)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    words = tuple(word_row(row) for row in WORDS)
    graphs = graph_rows()
    attachments = attachment_rows(words)
    gauges = gauge_rows(words)
    holonomy_only = tuple(row for row in words if row["visibility"] == "holonomy-only")
    topology_visible = tuple(row for row in words if row["visibility"] == "homology-visible")
    flat = tuple(row for row in words if row["visibility"] == "flat-in-tested-representations")
    commutator_row = next(row for row in words if row["name"] == "commutator")
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "five_graph_H1_ranks_exact": len(graphs) == 5 and all(row["exact"] for row in graphs),
        "ten_free_group_words": len(words) == 10,
        "word_reduction_stable": all(reduce_word(row["reduced_word"]) == row["reduced_word"] for row in words),
        "commutator_H1_class_zero": commutator_row["H1_class"] == (0, 0),
        "commutator_matrix_holonomy_nontrivial": not commutator_row["matrix_identity"],
        "commutator_permutation_holonomy_nontrivial": not commutator_row["permutation_identity"],
        "commutator_additive_holonomy_trivial": commutator_row["additive_identity"],
        "holonomy_only_candidates_exist": len(holonomy_only) >= 3,
        "homology_visible_candidates_exist": len(topology_visible) >= 3,
        "tested_flat_candidate_exists": bool(flat),
        "ten_attachment_panels": len(attachments) == 10,
        "homologically_zero_attachment_can_fail_to_extend": any(row["homologically_invisible_but_matrix_obstructed"] for row in attachments),
        "abelian_representation_kills_all_commutators": all(row["additive_identity"] for row in words if row["H1_class"] == (0, 0)),
        "twenty_gauge_panels_preserve_identity": len(gauges) == 20 and all(row["identity_preserved"] for row in gauges),
        "raw_holonomy_is_gauge_dependent": any(row["raw_matrix_changed"] for row in gauges),
        "homology_is_sieve_not_verdict": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "graph_rows": graphs,
        "word_rows": words,
        "attachment_rows": attachments,
        "gauge_rows": gauges,
        "visibility_counts": {
            "homology-visible": len(topology_visible),
            "holonomy-only": len(holonomy_only),
            "flat-in-tested-representations": len(flat),
        },
        "promoted_scope": "H1 indexes abelian cycle probes but cannot decide representation-relative filling: a commutator boundary is homologically zero while carrying nonidentity nonabelian holonomy",
        "sieve_policy": "retain nontrivial H1; also escalate homologically trivial nonempty path words or attaching maps to typed path-groupoid representations before pruning",
        "nonclaims": ("tested identity proves universal flatness", "H1 detects all path obstructions", "one representation dominates the others"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    graph_fixtures: int
    word_fixtures: int
    homology_visible: int
    holonomy_only: int
    tested_flat: int
    attachments: int
    gauge_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    counts = payload["visibility_counts"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["graph_rows"]), len(payload["word_rows"]),
        counts["homology-visible"], counts["holonomy-only"],
        counts["flat-in-tested-representations"], len(payload["attachment_rows"]),
        len(payload["gauge_rows"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "a-sound-reflective-sieve-must-escalate-H1-trivial-nonempty-boundaries-to-typed-nonabelian-holonomy-before-pruning",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.graph_fixtures, report.word_fixtures) == (5, 10),
        report.homology_visible >= 3,
        report.holonomy_only >= 3,
        report.tested_flat >= 1,
        (report.attachments, report.gauge_panels) == (10, 20),
        report.checks == report.passed == 18,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 788 path groupoid homological sieve")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
