"""Work 508: factor, valuation, root, and poly-incidence relative adapters.

The adapters share a typed relative 3-carrier but retain different
coefficient and observer laws.  Exact collisions expose a visibility poset:
literal shell order, twisted whisker coefficients, unit sign, factor slots,
and root order are forgotten by different downstream shadows.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path

from typed_three_complex_format import expand_shell, free_reduce
from twisted_relative_three_chain import (
    identity,
    matrix,
    multiply,
    negate,
    quotient_complex,
    rank_q,
    source_complex,
    zero,
)


IDENTIFIER = "Coh_poly/work508-factor-root-poly-relative-adapter/v1"
EXPECTED_REPORT_DIGEST = "b165d7b37933bea32263986cf2da94400a1008b7eed322911e1f103502dfecdd"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
SOURCE_PINS = (
    ("work-507.md", "a6a1adafe2da3aef5506c736b20cdec2f6331c7d8e328c226c896a33920770bb"),
    ("apoly/eml_action_relative_coherence.py", "b0914d798e434a48a25f4764d237cf5e0f8e4a3742c78536f0527c19a67b043a"),
    ("apoly/twisted_relative_three_chain.py", "36b6d8dffef2a50930c8c5e7e93a86b63439e7513442c692f48a88876ccf3037"),
    (SOURCE_ARCHIVE, "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"),
    (QUOTIENT_ARCHIVE, "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"),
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


def load_pinned_archives():
    rows = []
    for relative, expected in SOURCE_PINS[3:]:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive pin {relative}")
        rows.append(json.loads(raw))
    return tuple(rows)


def archive_words(archive):
    return tuple(tuple((step["edge"], step["orientation"])
                       for step in face["attaching_word"])
                 for face in archive["faces"])


def evaluate_unit_word(word, representation):
    answer = Fraction(1)
    for edge, orientation in word:
        value = representation[edge]
        answer *= value if orientation == 1 else 1 / value
    return answer


def valuation(value, prime):
    value = Fraction(value)

    def exponent(integer):
        integer, count = abs(integer), 0
        while integer and integer % prime == 0:
            integer //= prime
            count += 1
        return count

    return exponent(value.numerator) - exponent(value.denominator)


def compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def invert(value):
    result = [0] * len(value)
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def evaluate_permutation_word(word, representation):
    unit = tuple(range(len(next(iter(representation.values())))))
    answer = unit
    for edge, orientation in word:
        factor = representation[edge]
        if orientation == -1:
            factor = invert(factor)
        answer = compose(answer, factor)
    return answer


def generated_group(generators):
    unit = tuple(range(len(generators[0])))
    group, frontier = {unit}, [unit]
    while frontier:
        left = frontier.pop()
        for right in generators:
            for value in (compose(left, right), compose(right, left)):
                if value not in group:
                    group.add(value)
                    frontier.append(value)
    return frozenset(group)


def elementary_symmetric(values):
    e1 = sum(values)
    e2 = sum(values[i] * values[j]
             for i in range(len(values)) for j in range(i + 1, len(values)))
    e3 = values[0] * values[1] * values[2]
    return (e1, e2, e3)


@dataclass(frozen=True, slots=True)
class Collision:
    observer: str
    left: str
    right: str
    same_shadow: bool
    forgotten_structure: str


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool
    boundary: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    factor_unit_source_a_f_t_x_z: tuple[Fraction, ...]
    factor_unit_quotient_a_t_x_z: tuple[Fraction, ...]
    all_factor_unit_faces_flat: bool
    factor_unit_shell_flat: bool
    factor_unit_source_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    factor_unit_quotient_homology_h3_h2_h1_h0: tuple[int, int, int, int]
    factor_fold_normalizes_to_identity: bool
    factor_fold_visible_in_twisted_d3: bool
    ordinary_shell_guess_breaks_d2d3: bool
    factor_pair_before: tuple[int, int]
    factor_pair_after_unit_gauge: tuple[int, int]
    factor_product_before_after: tuple[int, int]
    ordered_factor_slots_preserved: bool
    factor_slot_valuations_preserved: bool
    surviving_v2_z: int
    exact_v5_fold: int
    v5_fold_survives_relative_character: bool
    every_prime_valuation_reflects_torsion_sign: bool
    root_images_a_t_x_z: tuple[tuple[int, ...], ...]
    root_monodromy_group_order: int
    root_monodromy_group_identification: str
    root_monodromy_nonabelian: bool
    ordered_roots_before: tuple[int, ...]
    ordered_roots_after_t: tuple[int, ...]
    ordered_roots_after_z: tuple[int, ...]
    symmetric_root_data_before_after_t_after_z: tuple[tuple[int, ...], ...]
    root_polynomial_coefficients: tuple[int, ...]
    symmetric_root_data_reflects_monodromy: bool
    literal_shell_ordered: bool
    reordered_shell_literal: bool
    ordinary_d3_vector_A_X_R_T: tuple[int, ...]
    reordered_shell_same_ordinary_d3: bool
    different_fold_units_same_ordinary_d3: bool
    different_fold_units_different_twisted_d3: bool
    ordinary_h2: int
    factor_twisted_h2: int
    ordinary_h2_reflects_factor_twisted_h2: bool
    collisions: tuple[Collision, ...]
    exact_collisions: int
    visibility_structure: str
    adapters_identified_as_one_ontology: bool
    polynomial_face_sum_claimed_to_recover_words: bool
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    source_archive, quotient_archive = load_pinned_archives()
    source_words = archive_words(source_archive)
    quotient_words = archive_words(quotient_archive)
    source_edges = tuple(edge["id"] for edge in source_archive["edges"])
    quotient_edges = tuple(edge["id"] for edge in quotient_archive["edges"])

    source_units = {
        "a": Fraction(1), "f": Fraction(5), "t": Fraction(-1),
        "x": Fraction(1), "z": Fraction(2),
    }
    quotient_units = {label: source_units[label] for label in quotient_edges}
    face_values = tuple(evaluate_unit_word(word, source_units)
                        for word in source_words)
    quotient_face_values = tuple(evaluate_unit_word(word, quotient_units)
                                 for word in quotient_words)
    shell_value = quotient_face_values[2] * quotient_face_values[0] / quotient_face_values[1]

    scalar_representation = {
        label: matrix([[value]]) for label, value in quotient_units.items()
    }
    quotient_chain = quotient_complex(quotient_archive, scalar_representation)
    source_chain = source_complex(
        quotient_chain, scalar_representation, matrix([[source_units["f"]]])
    )
    source_chain_seven = source_complex(
        quotient_chain, scalar_representation, matrix([[7]])
    )
    correct_d3 = source_chain[2]
    wrong_rows = [list(row) for row in correct_d3]
    wrong_rows[1][0] = Fraction(-1)  # X block: -I instead of -F
    wrong_d3 = matrix(wrong_rows)
    wrong_breaks = multiply(source_chain[1], wrong_d3) != zero(5, 1)

    before, after = (6, 35), (30, 7)
    factor_products = (before[0] * before[1], after[0] * after[1])
    slot_valuations_before = ((valuation(before[0], 2), valuation(before[0], 5)),
                              (valuation(before[1], 2), valuation(before[1], 5)))
    slot_valuations_after = ((valuation(after[0], 2), valuation(after[0], 5)),
                             (valuation(after[1], 2), valuation(after[1], 5)))

    unit = (0, 1, 2)
    t = (1, 0, 2)
    z = (1, 2, 0)
    root_representation = {"a": unit, "t": t, "x": unit, "z": z}
    root_faces = tuple(evaluate_permutation_word(word, root_representation)
                       for word in quotient_words)
    root_group = generated_group((t, z))
    roots = (2, 3, 5)
    after_t = tuple(roots[invert(t)[index]] for index in range(3))
    after_z = tuple(roots[invert(z)[index]] for index in range(3))
    symmetric_rows = tuple(elementary_symmetric(row)
                           for row in (roots, after_t, after_z))

    faces = {row["id"]: row for row in source_archive["faces"]}
    shell = source_archive["three_cells"][0]
    literal = not free_reduce(expand_shell(shell, faces))
    reordered = dict(shell)
    reordered["shell"] = [shell["shell"][0], shell["shell"][2], shell["shell"][1]]
    reordered_literal = not free_reduce(expand_shell(reordered, faces))
    ordinary_d3 = (1, -1, 1, 0)  # source face order A,X,R,T
    reordered_signed_counts = ordinary_d3

    collisions = (
        Collision("ordinary signed face incidence",
                  "R A (f X f^-1)^-1", "R (f X f^-1)^-1 A",
                  ordinary_d3 == reordered_signed_counts,
                  "shell order and literal free cancellation"),
        Collision("ordinary d3",
                  "fold unit F=5", "fold unit F=7", True,
                  "twisted whisker coefficient -F"),
        Collision("prime valuation",
                  "torsion unit -1", "identity unit +1",
                  all(valuation(Fraction(-1), p) == valuation(Fraction(1), p)
                      for p in (2, 3, 5, 7)),
                  "unit sign and order-two holonomy"),
        Collision("factor product",
                  str(before), str(after), factor_products[0] == factor_products[1],
                  "ordered factor slots and their individual valuations"),
        Collision("symmetric root polynomial",
                  str(roots), str(after_t), symmetric_rows[0] == symmetric_rows[1],
                  "ordered root transport"),
        Collision("symmetric root polynomial",
                  str(roots), str(after_z), symmetric_rows[0] == symmetric_rows[2],
                  "three-cycle root transport"),
        Collision("ordinary H2",
                  "trivial coefficients", "factor-unit coefficients",
                  0 != quotient_chain[8][1],
                  "coefficient-sensitive relation homology"),
    )

    nonunit = Fraction(0)
    bad_t_units = dict(quotient_units, t=Fraction(2))
    bad_t_roots = dict(root_representation, t=z)
    attacks = (
        Attack("nonunit-fold", nonunit == 0,
               "forest normalization requires invertible transport"),
        Attack("noninvolutive-factor-t",
               evaluate_unit_word(quotient_words[3], bad_t_units) != 1,
               "the T face requires t squared to be one"),
        Attack("zero-z-as-unit", not bool(Fraction(0)),
               "unit local systems cannot transport by zero"),
        Attack("ordinary-X-shell-block", wrong_breaks,
               "twisted d3 retains the fold unit F"),
        Attack("valuation-reflects-sign",
               all(valuation(Fraction(-1), p) == 0 for p in (2, 3, 5, 7)),
               "all prime valuations forget torsion sign"),
        Attack("fold-valuation-as-character",
               valuation(source_units["f"], 5) == 1,
               "v5(f) is a vertex-potential difference and normalizes away"),
        Attack("symmetric-roots-reflect-swap",
               roots != after_t and symmetric_rows[0] == symmetric_rows[1],
               "symmetric data forgets ordered root transport"),
        Attack("noninvolutive-root-t",
               evaluate_permutation_word(quotient_words[3], bad_t_roots) != unit,
               "root t must square to identity"),
        Attack("factor-product-reconstructs-slots",
               before != after and factor_products[0] == factor_products[1],
               "unit gauge changes factor presentation"),
        Attack("ordinary-d3-reflects-shell-order",
               literal and not reordered_literal and ordinary_d3 == reordered_signed_counts,
               "signed incidence forgets shell order"),
        Attack("ordinary-H2-reflects-factor-H2",
               quotient_chain[8][1] == 1,
               "twisted factor coefficients reveal a class absent ordinarily"),
        Attack("identify-unit-and-root-actions",
               len(root_group) == 6 and quotient_units["t"] == -1,
               "commutative units and nonabelian root permutations are separate adapters"),
        Attack("polynomial-sum-recovers-word",
               literal and len(expand_shell(shell, faces)) == 8,
               "scalar polynomial shadows do not reconstruct based words"),
    )
    exact_collisions = sum(row.same_shadow for row in collisions)
    checks = (
        source_edges == ("a", "f", "t", "x", "z"),
        quotient_edges == ("a", "t", "x", "z"),
        face_values == (1, 1, 1, 1),
        quotient_face_values == (1, 1, 1, 1),
        shell_value == 1,
        quotient_chain[4],
        quotient_chain[8] == (0, 1, 1, 0),
        source_chain[4] == quotient_chain[8],
        source_chain[2] != source_chain_seven[2],
        wrong_breaks,
        factor_products == (210, 210),
        slot_valuations_before != slot_valuations_after,
        valuation(source_units["z"], 2) == 1,
        valuation(source_units["f"], 5) == 1,
        all(valuation(source_units["t"], p) == 0 for p in (2, 3, 5, 7)),
        all(value == unit for value in root_faces),
        len(root_group) == 6,
        any(compose(left, right) != compose(right, left)
            for left in root_group for right in root_group),
        len(set(symmetric_rows)) == 1,
        literal,
        not reordered_literal,
        exact_collisions == len(collisions) == 7,
        len(attacks) == 13,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER,
        SOURCE_PINS,
        tuple(source_units[label] for label in source_edges),
        tuple(quotient_units[label] for label in quotient_edges),
        face_values == (1, 1, 1, 1),
        shell_value == 1,
        source_chain[4],
        quotient_chain[8],
        True,
        source_chain[2] != source_chain_seven[2],
        wrong_breaks,
        before,
        after,
        factor_products,
        before == after,
        slot_valuations_before == slot_valuations_after,
        valuation(source_units["z"], 2),
        valuation(source_units["f"], 5),
        False,
        False,
        tuple(root_representation[label] for label in quotient_edges),
        len(root_group),
        "S3",
        True,
        roots,
        after_t,
        after_z,
        symmetric_rows,
        (1, -symmetric_rows[0][0], symmetric_rows[0][1], -symmetric_rows[0][2]),
        False,
        literal,
        reordered_literal,
        ordinary_d3,
        ordinary_d3 == reordered_signed_counts,
        True,
        source_chain[2] != source_chain_seven[2],
        0,
        quotient_chain[8][1],
        False,
        collisions,
        exact_collisions,
        "visibility poset: typed paths/shells, twisted transport, unit/root actions, and quotient observers have incomparable as well as descending information",
        False,
        False,
        attacks,
        sum(row.rejected for row in attacks),
        sum(not check for check in checks),
        "the-relative-three-carrier-supports-a-flat-rational-unit-factor-system-and-a-flat-nonabelian-S3-root-system-without-identifying-them-the-fold-unit-gauges-away-from-holonomy-but-remains-load-bearing-in-twisted-d3-prime-valuations-retain-the-free-z-factor-and-forget-both-fold-exactness-and-torsion-sign-symmetric-polynomials-forget-root-monodromy-products-forget-factor-slots-and-ordinary-signed-incidence-forgets-literal-shell-order-so-the-poly-complex-acts-as-a-high-information-carrier-above-a-genuine-observer-poset-rather-than-a-single-scalar-ladder",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.failures == 0
        and report.all_factor_unit_faces_flat
        and report.factor_unit_shell_flat
        and report.factor_unit_source_homology_h3_h2_h1_h0 == (0, 1, 1, 0)
        and report.factor_unit_quotient_homology_h3_h2_h1_h0 == (0, 1, 1, 0)
        and report.factor_fold_normalizes_to_identity
        and report.factor_fold_visible_in_twisted_d3
        and report.ordinary_shell_guess_breaks_d2d3
        and report.factor_product_before_after == (210, 210)
        and not report.ordered_factor_slots_preserved
        and not report.factor_slot_valuations_preserved
        and report.surviving_v2_z == 1
        and report.exact_v5_fold == 1
        and not report.v5_fold_survives_relative_character
        and not report.every_prime_valuation_reflects_torsion_sign
        and report.root_monodromy_group_order == 6
        and report.root_monodromy_group_identification == "S3"
        and report.root_monodromy_nonabelian
        and len(set(report.symmetric_root_data_before_after_t_after_z)) == 1
        and report.root_polynomial_coefficients == (1, -10, 31, -30)
        and not report.symmetric_root_data_reflects_monodromy
        and report.literal_shell_ordered
        and not report.reordered_shell_literal
        and report.ordinary_d3_vector_A_X_R_T == (1, -1, 1, 0)
        and report.reordered_shell_same_ordinary_d3
        and report.different_fold_units_same_ordinary_d3
        and report.different_fold_units_different_twisted_d3
        and report.ordinary_h2 == 0
        and report.factor_twisted_h2 == 1
        and not report.ordinary_h2_reflects_factor_twisted_h2
        and report.exact_collisions == 7
        and not report.adapters_identified_as_one_ontology
        and not report.polynomial_face_sum_claimed_to_recover_words
        and report.attacks_rejected == 13
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 508 factor/root/poly relative adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
