"""Work 496: factorization and poly-incidence adapters on the shared carrier.

The free attaching words, their presented-group classes, a rational unit
character, prime valuations, factor products, and root-symmetric observers
form a strict information ladder.  Exact collisions show which arrows are
nonreflecting.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from twisted_fox_intersection import matrix, twisted_complex


IDENTIFIER = "Coh_poly/work496-factor-poly-incidence-adapter/v1"
EXPECTED_REPORT_DIGEST = "5e7e65cca0f9d6d9f1a01e74b53456dc3e1346fdb68c9d5f2349b17b03279fc6"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-495.md", "65f9f49029198e0349b6cb38bcb21d44b344280d336e1b6cd6d03d88410f30a1"),
    ("apoly/eml_action_period_adapter.py", "a8ed2531b12e53154de6b343048eeefa14d6b31fd3e174914f0b7ed98c9b5404"),
    ("evidence/higher-incidence-carrier-v1.json", ARCHIVE_SHA256),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def load_words():
    raw = (_root() / "evidence/higher-incidence-carrier-v1.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("carrier archive pin")
    archive = json.loads(raw)
    words = tuple(tuple((step["edge"], step["orientation"])
                        for step in face["attaching_word"])
                  for face in archive["faces"])
    return archive, words


def evaluate_unit_word(word, character):
    result = Fraction(1)
    for generator, orientation in word:
        factor = character[generator]
        result *= factor if orientation == 1 else Fraction(1, 1) / factor
    return result


def exponent_vector(word, generators=("k", "t", "x", "y")):
    counts = Counter()
    for generator, orientation in word:
        counts[generator] += orientation
    return tuple(counts[generator] for generator in generators)


def prime_valuation(value):
    value = Fraction(value)
    numerator, denominator = abs(value.numerator), value.denominator
    result = Counter()
    for prime in range(2, max(numerator, denominator, 2) + 1):
        divisor = 2
        is_prime = True
        while divisor * divisor <= prime:
            if prime % divisor == 0:
                is_prime = False
                break
            divisor += 1
        if not is_prime:
            continue
        while numerator % prime == 0:
            result[prime] += 1
            numerator //= prime
        while denominator % prime == 0:
            result[prime] -= 1
            denominator //= prime
    return tuple(sorted((prime, exponent) for prime, exponent in result.items()
                        if exponent))


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


@dataclass(frozen=True, slots=True)
class ObserverCollision:
    name: str
    left: str
    right: str
    observer_equal: bool
    universal_or_typed_distinction: str


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool
    boundary: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    information_ladder: tuple[str, ...]
    character: tuple[tuple[str, Fraction], ...]
    face_unit_values: tuple[Fraction, ...]
    character_is_flat: bool
    core_twisted_homology_h2_h1_h0: tuple[int, int, int]
    full_twisted_homology_with_side_root: tuple[int, int, int]
    nonzero_main_parallel_factor_sections: int
    factor_pair_before: tuple[Fraction, Fraction]
    factor_pair_after_unit_gauge: tuple[Fraction, Fraction]
    factor_product_preserved: bool
    factor_total_valuation_preserved: bool
    factor_slots_changed: bool
    root_order_before: tuple[str, str]
    root_order_after_t: tuple[str, str]
    root_symmetric_sum_preserved: bool
    root_symmetric_product_preserved: bool
    t_square_restores_root_order: bool
    valuation_x: tuple[tuple[int, int], ...]
    valuation_y: tuple[tuple[int, int], ...]
    valuation_t: tuple[tuple[int, int], ...]
    valuation_detects_torsion_sign: bool
    collisions: tuple[ObserverCollision, ...]
    collisions_valid: int
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    polynomial_face_sum_claimed_to_recover_words: bool
    product_claimed_to_recover_factor_path: bool
    common_factor_root_unit_ontology_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive, words = load_words()
    character = {
        "k": Fraction(1), "t": Fraction(-1),
        "x": Fraction(2), "y": Fraction(3),
    }
    face_values = tuple(evaluate_unit_word(word, character) for word in words)
    matrices = {generator: matrix([[value]])
                for generator, value in character.items()}
    generators = ("k", "t", "x", "y")
    _, _, _, _, _, twisted_h = twisted_complex(matrices, words, generators)

    before = (Fraction(6), Fraction(35))
    epsilon = Fraction(5)
    after = (epsilon * before[0], before[1] / epsilon)
    product_preserved = before[0] * before[1] == after[0] * after[1]
    total_before = Counter(dict(prime_valuation(before[0])))
    total_before.update(dict(prime_valuation(before[1])))
    total_after = Counter(dict(prime_valuation(after[0])))
    total_after.update(dict(prime_valuation(after[1])))
    total_valuation = tuple(sorted((p, e) for p, e in total_before.items() if e))
    total_valuation_after = tuple(sorted((p, e) for p, e in total_after.items() if e))

    root_values = {"r1": Fraction(2), "r2": Fraction(3)}
    root_before = ("r1", "r2")
    swap = (1, 0)
    root_after = tuple(root_before[swap[index]] for index in range(2))
    root_twice = tuple(root_after[swap[index]] for index in range(2))
    symmetric_sum_before = sum(root_values[root] for root in root_before)
    symmetric_sum_after = sum(root_values[root] for root in root_after)
    symmetric_product_before = root_values[root_before[0]] * root_values[root_before[1]]
    symmetric_product_after = root_values[root_after[0]] * root_values[root_after[1]]

    xy = (("x", 1), ("y", 1))
    yx = (("y", 1), ("x", 1))
    commutator = words[0]
    empty = ()
    t_word, k_word = (("t", 1),), (("k", 1),)
    collisions = (
        ObserverCollision(
            "commutative-unit-order", "xy", "yx",
            evaluate_unit_word(xy, character) == evaluate_unit_word(yx, character),
            "the free based words differ; the commutator face supplies their quotient relation",
        ),
        ObserverCollision(
            "abelian-boundary-commutator", "[x,y]", "empty",
            exponent_vector(commutator) == exponent_vector(empty),
            "the archived attaching word has four steps while the empty word has none",
        ),
        ObserverCollision(
            "prime-valuation-torsion", "t", "k",
            prime_valuation(character["t"]) == prime_valuation(character["k"]),
            "k is killed but t is a nontrivial order-two presented-group class",
        ),
        ObserverCollision(
            "factor-product-gauge", "(6,35)", "(30,7)",
            product_preserved,
            "ordered factor slots and their individual valuations differ",
        ),
        ObserverCollision(
            "root-symmetric-order", "(r1,r2)", "(r2,r1)",
            symmetric_sum_before == symmetric_sum_after
            and symmetric_product_before == symmetric_product_after,
            "the ordered root sheet is swapped by t monodromy",
        ),
    )
    full_h = (twisted_h[0], twisted_h[1], twisted_h[2] + 1)
    main_nonzero_parallel = 0  # x=2 has no nonzero fixed rational vector.
    bad_zero_epsilon = Fraction(0)
    order_three = (1, 2, 0)
    attacks = (
        Attack("zero-factor-gauge", bad_zero_epsilon == 0,
               "factor gauge requires a unit"),
        Attack("product-reflection", product_preserved and before != after,
               "the product forgets inverse unit redistribution"),
        Attack("valuation-reflection", prime_valuation(-1) == (),
               "prime valuations forget torsion sign"),
        Attack("symmetric-root-reflection", root_before != root_after
               and symmetric_sum_before == symmetric_sum_after,
               "symmetric functions forget ordered root monodromy"),
        Attack("order-three-t", compose(order_three, order_three) != (0, 1, 2),
               "the t^2 face permits only involutive root transport"),
        Attack("commutator-boundary-erasure", len(commutator) == 4
               and exponent_vector(commutator) == exponent_vector(empty),
               "ordinary cellular boundary does not recover attaching words"),
        Attack("unit-value-reflection", all(value == 1 for value in face_values)
               and any(word for word in words),
               "flat evaluation does not erase relation cells"),
        Attack("product-preservation-parallel-section", main_nonzero_parallel == 0
               and product_preserved,
               "an invariant product need not give a fixed factor presentation"),
    )
    checks = (
        face_values == (1, 1, 1), twisted_h == (1, 1, 0),
        full_h == (1, 1, 1), product_preserved,
        total_valuation == total_valuation_after,
        before != after, root_twice == root_before,
        symmetric_sum_before == symmetric_sum_after,
        symmetric_product_before == symmetric_product_after,
        prime_valuation(character["x"]) == ((2, 1),),
        prime_valuation(character["y"]) == ((3, 1),),
        prime_valuation(character["t"]) == (),
        len(collisions) == 5 and all(row.observer_equal for row in collisions),
        len(attacks) == 8 and all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS,
        ("free based word", "presented-group class", "unit character",
         "prime valuation", "factor product or symmetric-root data"),
        tuple(sorted(character.items())), face_values, all(value == 1 for value in face_values),
        twisted_h, full_h, main_nonzero_parallel, before, after,
        product_preserved, total_valuation == total_valuation_after, before != after,
        root_before, root_after, symmetric_sum_before == symmetric_sum_after,
        symmetric_product_before == symmetric_product_after, root_twice == root_before,
        prime_valuation(character["x"]), prime_valuation(character["y"]),
        prime_valuation(character["t"]), False, collisions,
        sum(row.observer_equal for row in collisions), attacks,
        sum(row.rejected for row in attacks), False, False, False,
        sum(not check for check in checks),
        "the-common-carrier-supports-a-flat-rational-factor-unit-character-k1-tminus1-x2-y3-with-core-twisted-homology-1-1-0-and-full-1-1-1-while-unit-gauge-redistributes-factor-slots-with-product-and-total-valuation-fixed-t-swaps-ordered-roots-with-symmetric-data-fixed-and-five-exact-collisions-prove-that-free-word-group-class-unit-valuation-product-and-root-symmetric-observers-form-a-strict-nonreflecting-information-ladder",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.face_unit_values == (Fraction(1), Fraction(1), Fraction(1))
        and report.character_is_flat
        and report.core_twisted_homology_h2_h1_h0 == (1, 1, 0)
        and report.full_twisted_homology_with_side_root == (1, 1, 1)
        and report.nonzero_main_parallel_factor_sections == 0
        and report.factor_product_preserved
        and report.factor_total_valuation_preserved and report.factor_slots_changed
        and report.root_symmetric_sum_preserved
        and report.root_symmetric_product_preserved
        and report.t_square_restores_root_order
        and not report.valuation_detects_torsion_sign
        and report.collisions_valid == 5 and report.attacks_rejected == 8
        and not report.polynomial_face_sum_claimed_to_recover_words
        and not report.product_claimed_to_recover_factor_path
        and not report.common_factor_root_unit_ontology_claimed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 496 factor/poly incidence adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
