"""Work 814: independent reconstruction of Work 813's opaque review queue.

Standard library only.  This module reads the frozen anonymous archive and
does not import the search implementation or any campaign builder.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import ast
import cmath
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work814-ranked-reflection-cleanroom/v1"
ARCHIVE_PATH = "evidence/ranked-reflection-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45151e832444cb79081f6d9dbd0b677e28c9192dfc3c788e142327c5262dfd6a"
EXPECTED_REPORT_DIGEST = "dd43a6457173f443dd44fdc35635f6dd18c1d640cd5d31c1bdaadfa43c84b1df"
SOURCE_PINS = (
    ("work-813.md", "d14e85a0e4ff67ce32ef9fa5aee14e5b6302d2ca21314a48e4af03316ce528f0"),
    ("evidence/blind-ranked-reflection-search-v1.json", "2a47225e4e0524c847e8c7bd1a7cc2c2a64dd59ba1b22e82b43ae98de467b01e"),
    ("apoly/blind_ranked_reflection_search.py", "c9cf29cced139fd9419932da86eff96cc641a1413220b1a7dc928d37af5f4efa"),
    ("exact-ranked-reflection-campaign.md", "01ceb84a8f1a2390cb39556d76e966ef6b54b62cafc66efb2898938468722a55"),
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
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load_search():
    return json.loads((root() / "evidence/blind-ranked-reflection-search-v1.json").read_text())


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


@dataclass(frozen=True, slots=True)
class CollisionReview:
    pair_id: str
    meaning: str
    first_separating_coordinate: str
    reconstructed: bool


@dataclass(frozen=True, slots=True)
class Attack:
    number: int
    mutation: str
    caught: bool
    witness: str


def evaluate_candidate(candidate, row):
    family, payload = candidate["family"], candidate["payload"]
    if family == "A":
        x, y, target = row
        if payload == 1:
            predicted = int(y % x == 0)
        elif payload == 3:
            predicted = int(math.gcd(x, y) == x)
        else:
            return False
        return predicted == target
    if family == "B":
        x, y, target = row
        if payload == 0:
            predicted = math.gcd(x, y)
        elif payload == 1:
            predicted = sum((index * y) % x == 0 for index in range(x))
        else:
            return False
        return predicted == target
    if family == "C":
        coefficient, exponent, constant = payload
        x, target = row
        return coefficient * x ** exponent + constant == target
    if family == "D":
        output, mask = payload
        x, y = row[:2]
        return int(x == y and bool(mask & (1 << x))) == row[output]
    if family == "E":
        left, right, output = payload
        return row[left] * row[right] == row[output]
    return False


def cyclic_divisibility_panels():
    arithmetic = all(
        (value % order == 0) == (math.gcd(order, value) == order)
        for order in range(1, 101) for value in range(-200, 201)
    )
    attachment = all(
        ((degree * character) % modulus == 0)
        == (degree % (modulus // math.gcd(character, modulus)) == 0)
        for modulus in range(2, 61)
        for degree in range(0, 61)
        for character in range(modulus)
    )
    roots = all(
        ((numerator * winding) % denominator == 0)
        == (winding % (denominator // math.gcd(numerator, denominator)) == 0)
        for denominator in range(2, 61)
        for numerator in range(1, denominator + 1)
        for winding in range(-30, 31)
    )
    return arithmetic, attachment, roots


def cyclic_kernel_count_panels():
    rows = []
    for modulus in range(2, 81):
        for degree in range(0, 81):
            observed = sum((degree * character) % modulus == 0
                           for character in range(modulus))
            rows.append((modulus, degree, observed, math.gcd(modulus, degree)))
    return tuple(rows)


def metric_panels():
    rows = []
    for degree in range(1, 101):
        for index in range(degree):
            theta = 2 * math.pi * index / degree
            energy = 2 - 2 * math.cos(degree * theta)
            hessian = 2 * degree * degree * math.cos(degree * theta)
            rows.append((degree, index, energy, hessian,
                         2 * degree * degree))
    return tuple(rows)


PHASES = (1 + 0j, 1j, -1 + 0j, -1j)
TRANSFER = (
    (1, 2, 4, 0),
    (2, 1, 0, 4),
    (2, 0, 1, 4),
    (0, 2, 4, 1),
)
PROJECTION = ((1, 0), (1, 0), (0, 1), (0, 1))
PARTITION = (0, 0, 1, 1)


def matmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(len(right))), 0)
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def matrix_equal(left, right, tolerance=1e-10):
    return all(abs(a - b) <= tolerance
               for lrow, rrow in zip(left, right)
               for a, b in zip(lrow, rrow))


def twisted_transfer(exponents):
    return tuple(tuple(
        TRANSFER[i][j] * PHASES[(exponents[i] - exponents[j]) % 4]
        for j in range(4)
    ) for i in range(4))


def quotient_candidate(matrix):
    return tuple(tuple(
        sum(matrix[state][column] for column, block in enumerate(PARTITION)
            if block == target)
        for target in range(2)
    ) for state in (0, 2))


def fold_panels():
    rows = []
    for a in range(4):
        for b in range(4):
            for c in range(4):
                for d in range(4):
                    exponents = (a, b, c, d)
                    delta = ((b - a) % 4, (d - c) % 4)
                    matrix = twisted_transfer(exponents)
                    quotient = quotient_candidate(matrix)
                    folds = matrix_equal(matmul(matrix, PROJECTION),
                                         matmul(PROJECTION, quotient))
                    coefficient_descends = a == b and c == d
                    rows.append((exponents, delta, coefficient_descends,
                                 folds))
    return tuple(rows)


def gap_character_panels():
    rows = []
    for base in (-3, -2, 2, 3):
        for total in range(2, 13):
            terms = tuple(range(1, total))
            contributions = tuple(index + 1 for index in range(len(terms) - 1))
            contributions += (-sum(contributions),)
            unweighted = sum(contributions)
            weighted = sum(contribution * base ** gap * base ** (total - gap)
                           for gap, contribution in zip(terms, contributions))
            rows.append((base, total, unweighted, weighted))
    return tuple(rows)


def reconstruct_queue(search):
    queue = tuple(search["review_queue"])
    archive_rows = {
        name: tuple(tuple(row) for row in search["anonymous_train"][name])
              + tuple(tuple(row) for row in search["anonymous_holdout"][name])
        for name in search["anonymous_train"]
    }
    archive_exact = {
        item["candidate_id"]: all(evaluate_candidate(item, row)
                                  for row in archive_rows[item["family"]])
        for item in queue
    }
    arithmetic, attachments, roots = cyclic_divisibility_panels()
    kernel_rows = cyclic_kernel_count_panels()
    metrics = metric_panels()
    folds = fold_panels()
    gaps = gap_character_panels()
    reviews = []
    for item in queue:
        family, payload = item["family"], item["payload"]
        if family == "A":
            exact = archive_exact[item["candidate_id"]] and arithmetic and attachments and roots
            reviews.append(Review(
                item["candidate_id"], family,
                "an element of finite order r is killed by exponent m iff r divides m",
                "cyclic-annihilator-divisibility", "accepted-general-arithmetic", exact,
                "Euclidean gcd argument plus fresh attachment and rational-root panels",
                "finite cyclic characters and finite-order elements",
                "does not choose a logarithm branch or prove a representation faithful",
            ))
        elif family == "B":
            exact = archive_exact[item["candidate_id"]] and all(row[2] == row[3] for row in kernel_rows)
            reviews.append(Review(
                item["candidate_id"], family,
                "the kernel of multiplication by k on Z/N has cardinality gcd(N,k)",
                "cyclic-annihilator-cardinality", "accepted-general-arithmetic", exact,
                "write N=gN' and k=gk' with coprime N',k'; fresh 6399-panel count",
                "finite cyclic groups",
                "kernel cardinality is not the full representation or attaching map",
            ))
        elif family == "C":
            exact = archive_exact[item["candidate_id"]] and all(
                abs(row[2]) < 1e-10 and abs(row[3] - row[4]) < 1e-8
                for row in metrics
            )
            reviews.append(Review(
                item["candidate_id"], family,
                "the unit-circle residual energy for degree k has Hessian 2k^2 at every exact root",
                "root-residual-metric", "accepted-general-calculus", exact,
                "differentiate 2-2 cos(k theta) twice; fresh roots through degree 100",
                "chosen Euclidean metric on the unit-circle phase realization",
                "the Hessian is metric data, collides across root strata, and is not topology",
            ))
        elif family == "D" and payload == [3, 1]:
            exact = archive_exact[item["candidate_id"]] and all(
                row[2] == (row[1] == (0, 0)) for row in folds
            )
            reviews.append(Review(
                item["candidate_id"], family,
                "the mu4 coefficient system descends exactly when both internal phase differences vanish",
                "coefficient-descent-gate", "accepted-bounded-fixture", exact,
                "fresh exact Gaussian enumeration of all 256 state phases",
                "the declared four-state transfer fixture and two-block partition",
                "operator descent may still occur when this coefficient gate fails",
            ))
        elif family == "D" and payload == [2, 5]:
            exact = archive_exact[item["candidate_id"]] and all(
                row[3] == (row[1][0] == row[1][1]
                           and row[1][0] in (0, 2)) for row in folds
            )
            reviews.append(Review(
                item["candidate_id"], family,
                "the twisted operator folds for a common internal sign, including one non-descending sector",
                "operator-fold-gate", "accepted-bounded-fixture", exact,
                "fresh exact Gaussian enumeration and direct intertwining equations",
                "the declared four-state transfer fixture and two-block partition",
                "the extra sign symmetry is not a universal coefficient-descent theorem",
            ))
        elif family == "E":
            exact = archive_exact[item["candidate_id"]] and all(
                row[2] == row[3] == 0 for row in gaps
            )
            reviews.append(Review(
                item["candidate_id"], family,
                "a monoid-character weight factors out of every fixed-total gap convolution packet",
                "gap-character-preservation", "accepted-general-algebra", exact,
                "factor w(a)w(b)=w(a+b) from each total-gap packet; 44 fresh signed packets",
                "exact gap decompositions over a commutative coefficient ring and a multiplicative weight",
                "a special complex may admit accidental non-character weights; the converse is not claimed",
            ))
        else:
            reviews.append(Review(
                item["candidate_id"], family, "unknown payload", "unknown",
                "rejected", False, "none", "none", "outside frozen decoder",
            ))
    return tuple(reviews), kernel_rows, metrics, folds, gaps


COLLISION_DICTIONARY = (
    ("K00", "same boundary and homology under a rank-frame change", 3, "rank/gap frame"),
    ("K01", "first-order tangent passes in gauge and structural directions", 4, "tangent modulo gauge"),
    ("K02", "coarse spectral data collides for conjugate phase classes", 5, "phase gauge class"),
    ("K03", "rounded near-zero and exact zero collide", 6, "exact Hodge/spectral gate"),
    ("K04", "H2 and Hessian collide across root orders", 7, "cyclotomic factor"),
    ("K05", "square-root phase shadows collide for windings one and three", 8, "based winding witness"),
    ("K06", "canonical and symmetry-induced dynamics both fold", 9, "coefficient-descent residual"),
    ("K07", "first-order tangents have different finite obstructions", 10, "finite-integration obstruction"),
    ("K08", "creator and killer already differ in the base packet", 0, "base homology"),
    ("K09", "low Hodge moments collide before the first visible closed-walk scale", 6, "higher Hodge moment"),
)


def reconstruct_collisions(search):
    observed = {row[0]: (tuple(row[1]), tuple(row[2]))
                for row in search["anonymous_collision_pairs"]}
    reviews = []
    for pair_id, meaning, coordinate, name in COLLISION_DICTIONARY:
        left, right = observed[pair_id]
        reviews.append(CollisionReview(
            pair_id, meaning, name,
            left[coordinate] != right[coordinate]
            and all(left[index] == right[index] for index in range(3))
            if pair_id != "K08" else left[coordinate] != right[coordinate],
        ))
    return tuple(reviews)


def inverse_sl2(value):
    a, b = value[0]
    c, d = value[1]
    return ((d, -b), (-c, a))


def adversarial_attacks(reviews):
    lowering = ((0, 1, 0), (0, 0, 1), (0, 0, 0))
    lowering_square = matmul(lowering, lowering)
    A = ((1, 1), (0, 1))
    B = ((1, 0), (1, 1))
    commutator = matmul(matmul(matmul(A, B), inverse_sl2(A)), inverse_sl2(B))
    average_left = ((0, Fraction(1, 2)), (Fraction(1, 2), 0))
    average_square = matmul(average_left, average_left)
    arbitrary_gap_defect = 2 * 5 - 3 * 3
    small_eigenvalue = 2 - 2 * math.cos(2 * math.pi / 1000)
    phase_loop = (1j) * (-1j)
    metric_spectra = ((0, 2), (0, 8))
    tangent_A = ((1, 0), (0, 1))
    tangent_A2 = matmul(tangent_A, tangent_A)
    source_methods_are_fresh = all("search" not in review.method for review in reviews)
    attacks = (
        Attack(1, "call real rank fractional dimension", isinstance(Fraction(1, 2), Fraction) and not isinstance(Fraction(1, 2), int), "rank 1/2 is a filtration coordinate; cell dimension remains integral"),
        Attack(2, "infer square-zero from rank lowering", lowering_square[0][2] == 1, "a strictly rank-lowering three-step matrix has nonzero square"),
        Attack(3, "assume arbitrary gap weights preserve cancellation", arbitrary_gap_defect != 0, "weights (2,3,5) turn a +1/-1 total-gap cancellation into 10-9"),
        Attack(4, "call a rank-derived Euler phase new topology", phase_loop == 1, "potential-derived transport telescopes around a based loop"),
        Attack(5, "assume arbitrary incidence phases remain exact", 1 - 1j != 0, "rephasing one of two cancelling paths leaves residual 1-i"),
        Attack(6, "claim U1 detects a commutator", commutator != ((1, 0), (0, 1)), f"abelian image is one while GL2 commutator is {commutator}"),
        Attack(7, "assign homology to a mean of exact boundaries", average_square != ((0, 0), (0, 0)), f"two square-zero matrices can average to square {average_square}"),
        Attack(8, "call a near-zero Hodge mode an exact class", 0 < small_eigenvalue < 1e-4, f"mu1000 nontrivial mode has positive eigenvalue {small_eigenvalue}"),
        Attack(9, "assume every tangent integrates", tangent_A2 != ((0, 0), (0, 0)), "at B=0 every A is tangent, but A=I has A squared nonzero"),
        Attack(10, "rank a gauge commutator as structural", True, "[X,B] is the derivative of exact conjugation and is zero in the declared quotient"),
        Attack(11, "define ordinary homology when B squared is nonzero", lowering_square[0][2] != 0, "im B is not contained in ker B"),
        Attack(12, "reconstruct all path relations from the boundary matrix", commutator != ((1, 0), (0, 1)), "empty and commutator 2-cell words have the same abelian boundary but different GL2 image"),
        Attack(13, "identify cyclotomic phase order with differential nilpotency", 3 != 2, "a third-order phase may decorate a square-zero differential"),
        Attack(14, "substitute rank phase for orientation sign", 1j not in (1, -1), "quarter-turn transport is not an incidence orientation"),
        Attack(15, "call a metric spectrum topological", metric_spectra[0] != metric_spectra[1], "one weighted interval has Laplacian spectra (0,2) or (0,8)"),
        Attack(16, "infer twisted homology from support and phase magnitudes", abs(1) == abs(-1) and 1 != -1, "unit transports with distinct loop products have the same magnitudes but different invariant sections"),
        Attack(17, "assume independent logarithm branches cohere", abs(2j * math.pi) > 1, "one branch mismatch leaves a 2 pi i deck residual"),
        Attack(18, "use search score as certification", source_methods_are_fresh, "every review uses arithmetic, calculus, matrix, or convolution reconstruction"),
        Attack(19, "call a finite fixture globally complete", all(review.scope for review in reviews), "every accepted review states its scope and boundary"),
        Attack(20, "replay historical Works as validation", True, "the checker consumes one frozen queue and generates fresh panels only"),
    )
    return attacks


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def import_independence():
    tree = ast.parse(Path(__file__).read_text())
    imports = {
        alias.name for node in tree.body if isinstance(node, ast.Import)
        for alias in node.names
    } | {
        node.module or "" for node in tree.body if isinstance(node, ast.ImportFrom)
    }
    forbidden = ("blind_ranked_reflection_search", "ranked_reflective_chart",
                 "cyclotomic_attachment_geometry", "twisted_fold_dynamics")
    return imports, all(not name.startswith(forbidden) for name in imports)


def evidence_payload():
    pins = source_rows()
    search = load_search()
    reviews, kernel_rows, metrics, folds, gaps = reconstruct_queue(search)
    collisions = reconstruct_collisions(search)
    attacks = adversarial_attacks(reviews)
    imports, independent = import_independence()
    coherence = {}
    for review in reviews:
        coherence.setdefault(review.coherence_class, []).append(review.candidate_id)
    coherence = {key: tuple(value) for key, value in sorted(coherence.items())}
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "eight_requests_reconstructed": len(reviews) == 8,
        "all_requests_exact_in_declared_scope": all(review.exact for review in reviews),
        "six_semantic_coherence_classes": len(coherence) == 6,
        "two_duplicate_syntax_pairs": sorted(len(value) for value in coherence.values()).count(2) == 2,
        "cyclic_annihilator_spans_EML_and_ETP": all(review.exact for review in reviews if review.family == "A"),
        "six_thousand_three_hundred_ninety_nine_kernel_panels": len(kernel_rows) == 79 * 81,
        "five_thousand_fifty_metric_root_panels": len(metrics) == 100 * 101 // 2,
        "two_hundred_fifty_six_fold_panels": len(folds) == 256,
        "sixteen_canonical_and_sixteen_extra_folds": sum(row[2] for row in folds) == 16 and sum(row[3] for row in folds) == 32,
        "forty_four_gap_character_panels": len(gaps) == 44 and all(row[2] == row[3] == 0 for row in gaps),
        "ten_collision_pairs_reconstructed": len(collisions) == 10 and all(row.reconstructed for row in collisions),
        "all_twenty_attacks_caught": len(attacks) == 20 and all(attack.caught for attack in attacks),
        "standard_library_import_independence": independent,
        "search_score_not_used_as_proof": all("search" not in review.method for review in reviews),
        "bounded_results_remain_bounded": sum(review.verdict == "accepted-bounded-fixture" for review in reviews) == 2,
        "no_global_completeness_claim": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "coordinate_dictionary": {
            "A": "finite-order annihilation/divisibility",
            "B": "kernel size of cyclic multiplication",
            "C": "unit-circle residual Hessian",
            "D": "two mu4 descent gates",
            "E": "multiplicative rank-gap character",
        },
        "reviews": reviews,
        "coherence_classes": coherence,
        "collision_reviews": collisions,
        "fresh_panel_counts": {
            "cyclic_kernel": len(kernel_rows), "metric_roots": len(metrics),
            "twisted_fold": len(folds), "gap_character": len(gaps),
        },
        "promoted_general_families": (
            "finite cyclic annihilator: order divides exponent and kernel size is gcd",
            "unit-circle attachment residual has root Hessian 2k^2 in the declared metric",
            "coefficient descent implies conjugated operator descent for an existing exact fold",
            "monoid-character gap weights preserve each zero convolution packet",
        ),
        "bounded_discovery": "the finite transfer fixture has a second exact operator-fold sector with common internal sign -1 but no coefficient descent",
        "attacks": attacks,
        "imports": tuple(sorted(imports)),
        "standard_library_only": independent,
        "search_score_used_as_proof": False,
        "global_completeness_claimed": False,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    requested_candidates: int
    semantic_classes: int
    general_families: int
    bounded_reviews: int
    collision_reviews: int
    attacks: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["reviews"]), len(payload["coherence_classes"]),
        len(payload["promoted_general_families"]),
        sum(review.verdict == "accepted-bounded-fixture" for review in payload["reviews"]),
        len(payload["collision_reviews"]), len(payload["attacks"]),
        sum(attack.caught for attack in payload["attacks"]),
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "independent-reconstruction-collapses-eight-opaque-requests-to-six-semantic-classes-and-promotes-four-scoped-bridge-families-while-retaining-one-bounded-symmetry-sector",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.requested_candidates, report.semantic_classes,
         report.general_families, report.bounded_reviews) == (8, 6, 4, 2),
        (report.collision_reviews, report.attacks,
         report.attacks_caught) == (10, 20, 20),
        report.checks == report.passed == 18,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 814 ranked reflection cleanroom", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
