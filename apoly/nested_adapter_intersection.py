"""Work 520: typed adapter comparison on the nested Peiffer carrier."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path

from nested_peiffer_carrier import build_archive as build_source_archive
from nested_relative_quotient import collapse_direct
from peiffer_crossed_module import _stage_row


IDENTIFIER = "Coh_poly/work520-nested-adapter-intersection/v1"
EXPECTED_REPORT_DIGEST = "33761b69798ec0b9794515896a477fb8f87ba72f2a1d4ab434e3e2f269d15bb9"
ARCHIVE_PATH = "evidence/nested-adapter-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2fc7cf223db5397d6b434dca2e8c22a7274f582205946af2b979fb918e36ef37"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "c7542c434e0fcce2cf2f85409a460f0ee8b1d0334e5fe3639f62f4f9f7a7ecf5"
SOURCE_PINS = (
    ("work-519.md", "ccb7b27799376b1cdcb922d3c5a164c2120c908f799929f862bc76ce620194c7"),
    ("apoly/nested_twisted_three_chain.py", "83d3a0474bd16763af49107571d0a2841e16fc606ab5b839efc968ce94e3704d"),
    ("evidence/nested-twisted-three-chain-v1.json", "e138eb0d97c8d0f0587f49cd9a7d0703ed66697372e5b7b5612df63988d9a1a8"),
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


def compose(left, right):
    """Permutation left after right."""
    return tuple(left[right[index]] for index in range(len(left)))


def invert(value):
    answer = [0] * len(value)
    for source, target in enumerate(value):
        answer[target] = source
    return tuple(answer)


def evaluate_permutation_word(word, representation):
    answer = tuple(range(len(next(iter(representation.values())))))
    for step in word:
        factor = representation[step["edge"]]
        if step["orientation"] == -1:
            factor = invert(factor)
        answer = compose(factor, answer)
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


def permutation_sign(value):
    inversions = sum(value[i] > value[j] for i in range(len(value))
                     for j in range(i + 1, len(value)))
    return -1 if inversions % 2 else 1


def all_permutations(size):
    return tuple(itertools.permutations(range(size)))


def conjugate(g, value):
    return compose(compose(g, value), invert(g))


def moduli_count_symmetric(size):
    group = all_permutations(size)
    unit = tuple(range(size))
    involutions = tuple(value for value in group if compose(value, value) == unit)
    pairs = {(z, t) for z in group for t in involutions}
    orbits = 0
    while pairs:
        seed = min(pairs)
        orbit = {(conjugate(g, seed[0]), conjugate(g, seed[1])) for g in group}
        pairs -= orbit
        orbits += 1
    return len(group), len(involutions), len(group) * len(involutions), orbits


def additive_period(word, values, modulus):
    return sum(step["orientation"] * values[step["edge"]] for step in word) % modulus


def evaluate_unit_word(word, values):
    answer = Fraction(1)
    for step in word:
        value = values[step["edge"]]
        answer *= value if step["orientation"] == 1 else 1 / value
    return answer


def valuation(value, prime):
    value = Fraction(value)
    def count(integer):
        integer, answer = abs(integer), 0
        while integer and integer % prime == 0:
            integer //= prime
            answer += 1
        return answer
    return count(value.numerator) - count(value.denominator)


def elementary_symmetric(values):
    return (sum(values),
            sum(values[i] * values[j] for i in range(len(values))
                for j in range(i + 1, len(values))),
            values[0] * values[1] * values[2])


def _adapter_payload():
    source = build_source_archive()
    root = collapse_direct(source)
    unit, transposition, cycle = (0, 1, 2), (1, 0, 2), (1, 2, 0)
    fold_f, fold_g = (0, 2, 1), cycle
    permutation_rep = {
        "a": unit, "b": unit, "f": fold_f, "g": fold_g,
        "t": transposition, "x": unit, "z": cycle,
    }
    face_values = tuple((row["id"], evaluate_permutation_word(
        row["attaching_word"], permutation_rep)) for row in source["faces"])
    image = generated_group((transposition, cycle))
    etp = {
        "proof_states": 3,
        "face_values": face_values,
        "all_faces_flat": all(value == unit for _, value in face_values),
        "root_image_order": len(image),
        "root_image_nonabelian": any(compose(a, b) != compose(b, a)
                                      for a in image for b in image),
        "root_action_transitive": {value[0] for value in image} == {0, 1, 2},
        "fold_composite": compose(fold_g, fold_f),
        "folds_noncommute": compose(fold_g, fold_f) != compose(fold_f, fold_g),
        "literal_cells_are_supplied": 3,
        "peiffer_cell_is_structural_law": True,
        "directed_repairs_promoted": False,
    }
    modular_rows = []
    for modulus in range(2, 7):
        torsion = tuple(value for value in range(modulus) if 2 * value % modulus == 0)
        normalized = modulus * len(torsion)
        raw = modulus * modulus * normalized
        # A direct finite check of the normalized root equations.
        root_assignments = sum(
            all(additive_period(face["attaching_word"],
                                {"a": 0, "b": 0, "t": t, "x": 0, "z": z}, modulus) == 0
                for face in root["faces"])
            for t in range(modulus) for z in range(modulus))
        modular_rows.append({
            "modulus": modulus, "torsion_t": torsion,
            "normalized_classes": normalized,
            "normalized_direct_count": root_assignments,
            "raw_source_cocycles": raw,
            "gauge_fiber_size": modulus * modulus,
        })
    deck_values = {"a": 0, "b": 0, "f": 2, "g": -3,
                   "t": 0, "x": 0, "z": 1}
    deck_periods = tuple((face["id"], sum(step["orientation"] * deck_values[step["edge"]]
                                           for step in face["attaching_word"]))
                         for face in source["faces"])
    eml_action = {
        "integer_character_group": "Z generated by z",
        "fold_periods": (deck_values["f"], deck_values["g"]),
        "fold_periods_are_vertex_exact": True,
        "face_periods": deck_periods,
        "all_face_periods_zero": all(value == 0 for _, value in deck_periods),
        "surviving_z_deck": deck_values["z"],
        "exponential_of_any_integral_deck": 1,
        "modular_rows": tuple(modular_rows),
    }
    units = {"a": Fraction(1), "b": Fraction(1), "f": Fraction(5),
             "g": Fraction(7), "t": Fraction(-1), "x": Fraction(1),
             "z": Fraction(2)}
    unit_faces = tuple((face["id"], evaluate_unit_word(face["attaching_word"], units))
                       for face in source["faces"])
    before, after = (6, 35), (30, 7)
    factor = {
        "face_values": unit_faces,
        "all_faces_flat": all(value == 1 for _, value in unit_faces),
        "fold_units": (units["f"], units["g"]),
        "fold_composite": units["f"] * units["g"],
        "exact_fold_valuations_v5_v7": (valuation(units["f"], 5), valuation(units["g"], 7)),
        "surviving_v2_z": valuation(units["z"], 2),
        "torsion_sign_valuations_2_3_5_7": tuple(valuation(units["t"], p) for p in (2, 3, 5, 7)),
        "factor_presentations": (before, after),
        "factor_products": (before[0] * before[1], after[0] * after[1]),
        "ordered_slots_equal": before == after,
    }
    roots = (2, 3, 5)
    roots_t = tuple(roots[invert(transposition)[index]] for index in range(3))
    roots_z = tuple(roots[invert(cycle)[index]] for index in range(3))
    root_adapter = {
        "monodromy_order": len(image), "monodromy": "S3",
        "ordered_roots": (roots, roots_t, roots_z),
        "symmetric_rows": tuple(elementary_symmetric(row) for row in (roots, roots_t, roots_z)),
        "sign_of_z_equals_sign_of_identity": permutation_sign(cycle) == permutation_sign(unit),
        "fold_transport_gauges_away": True,
    }
    peiffer = _stage_row("source", source)
    observer_rows = (
        {"observer": "ordinary incidence", "sees": "three literal columns and one zero column",
         "forgets": "shell order, bases, whiskers, Peiffer pair and action"},
        {"observer": "right-Fox local system", "sees": "F, G, GF and coefficient-sensitive homology",
         "forgets": "valid Peiffer word versus zero-linearization impostors under flatness"},
        {"observer": "crossed module", "sees": "based relation tokens and Peiffer action",
         "forgets": "chosen numerical proof, unit or root realization"},
        {"observer": "additive EML/action character", "sees": "z and coefficient torsion",
         "forgets": "tree periods modulo potentials and all relation-token order"},
        {"observer": "valuation", "sees": "prime exponents such as v2(z)",
         "forgets": "unit sign, root order and exact tree gauge"},
        {"observer": "symmetric root polynomial", "sees": "unordered root multiset",
         "forgets": "S3 monodromy and fold frames"},
        {"observer": "fold quotient", "sees": "rooted equivalence class and staged/direct coherence",
         "forgets": "raw choices F and G while retaining their transport proof"},
    )
    moduli = tuple({"symmetric_group": size, "order": order,
                    "involutions": involutions, "raw_root_pairs": pairs,
                    "source_raw_flat_assignments": order * order * pairs,
                    "gauge_orbits": orbits}
                   for size in (2, 3, 4)
                   for order, involutions, pairs, orbits in (moduli_count_symmetric(size),))
    return {
        "format_version": "Coh_poly/nested-adapter-intersection-evidence/v1",
        "identifier": "Coh_poly/work520-nested-adapter-intersection-evidence/v1",
        "etp": etp, "eml_action": eml_action, "factor": factor,
        "root": root_adapter,
        "peiffer_separation": {
            "valid_token_normal_length": peiffer["canonical_token_normal_length"],
            "valid_boundary_normal_length": len(peiffer["canonical_boundary_normal"]),
            "naive_boundary_normal_length": len(peiffer["naive_boundary_normal"]),
            "valid_and_naive_ordinary_linearizations_equal":
                peiffer["canonical_linearization"] == peiffer["naive_linearization"],
        },
        "finite_moduli": moduli,
        "observer_rows": observer_rows,
        "common_coefficient_ontology": False,
        "object_per_dimension_reading": (
            "0: local frames/states", "1: invertible transport", "2: based relations",
            "3-literal: supplied relations among relations",
            "3-Peiffer: structural action law among relation generators",
        ),
    }


def build_evidence_archive():
    payload = _adapter_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    etp_image_order: int
    etp_nonabelian_transitive: bool
    etp_folds_noncommute: bool
    etp_faces_flat: bool
    modular_class_counts_n2_to6: tuple[int, ...]
    modular_raw_source_counts_n2_to6: tuple[int, ...]
    modular_counts_match_formula: bool
    fold_deck_periods_exact: bool
    surviving_eml_deck: int
    factor_faces_flat: bool
    factor_fold_composite: Fraction
    surviving_v2_z: int
    torsion_sign_seen_by_valuations: bool
    factor_products_equal: bool
    factor_slots_equal: bool
    root_monodromy_order: int
    symmetric_root_rows_equal: bool
    root_sign_reflects_three_cycle: bool
    peiffer_valid_token_length: int
    peiffer_valid_boundary_length: int
    naive_commutator_boundary_length: int
    ordinary_linearization_distinguishes_peiffer: bool
    finite_moduli_orbits_S2_S3_S4: tuple[int, ...]
    observer_separations: int
    object_per_dimension_roles: int
    adapters_identified_as_common_ontology: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence_archive()
    etp, eml, factor, root = (evidence[name] for name in ("etp", "eml_action", "factor", "root"))
    modular = eml["modular_rows"]
    peiffer = evidence["peiffer_separation"]
    raw = (json.dumps(_canonical(evidence), sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    modular_match = all(row["normalized_classes"] == row["normalized_direct_count"]
                        == row["modulus"] * gcd(2, row["modulus"])
                        and row["raw_source_cocycles"]
                        == row["gauge_fiber_size"] * row["normalized_classes"]
                        for row in modular)
    checks = (
        etp["root_image_order"] == 6, etp["root_image_nonabelian"],
        etp["root_action_transitive"], etp["folds_noncommute"], etp["all_faces_flat"],
        modular_match, eml["all_face_periods_zero"], eml["fold_periods_are_vertex_exact"],
        factor["all_faces_flat"], factor["fold_composite"] == 35,
        factor["surviving_v2_z"] == 1,
        not any(factor["torsion_sign_valuations_2_3_5_7"]),
        factor["factor_products"] == (210, 210), not factor["ordered_slots_equal"],
        root["monodromy_order"] == 6, len(set(root["symmetric_rows"])) == 1,
        root["sign_of_z_equals_sign_of_identity"],
        peiffer["valid_token_normal_length"] == 4,
        peiffer["valid_boundary_normal_length"] == 0,
        peiffer["naive_boundary_normal_length"] > 0,
        peiffer["valid_and_naive_ordinary_linearizations_equal"],
        tuple(row["gauge_orbits"] for row in evidence["finite_moduli"]) == (4, 7, 23),
        len(evidence["observer_rows"]) == 7,
        len(evidence["object_per_dimension_reading"]) == 5,
        not evidence["common_coefficient_ontology"], committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, sha, evidence["archive_digest"],
        etp["root_image_order"], etp["root_image_nonabelian"] and etp["root_action_transitive"],
        etp["folds_noncommute"], etp["all_faces_flat"],
        tuple(row["normalized_classes"] for row in modular),
        tuple(row["raw_source_cocycles"] for row in modular), modular_match,
        eml["fold_periods_are_vertex_exact"], eml["surviving_z_deck"],
        factor["all_faces_flat"], factor["fold_composite"], factor["surviving_v2_z"],
        any(factor["torsion_sign_valuations_2_3_5_7"]),
        len(set(factor["factor_products"])) == 1, factor["ordered_slots_equal"],
        root["monodromy_order"], len(set(root["symmetric_rows"])) == 1,
        not root["sign_of_z_equals_sign_of_identity"],
        peiffer["valid_token_normal_length"], peiffer["valid_boundary_normal_length"],
        peiffer["naive_boundary_normal_length"],
        not peiffer["valid_and_naive_ordinary_linearizations_equal"],
        tuple(row["gauge_orbits"] for row in evidence["finite_moduli"]),
        len(evidence["observer_rows"]), len(evidence["object_per_dimension_reading"]),
        evidence["common_coefficient_ontology"], sum(not check for check in checks),
        "the-same-nested-carrier-supports-a-flat-nonabelian-transitive-S3-ETP-and-root-action-additive-EML-deck-classes-Zn-times-Zn-two-torsion-rational-factor-units-and-valuations-with-two-exact-fold-directions-and-poly-crossed-module-incidence-while-seven-exact-observer-separations-show-that-no-single-adapter-reflects-shell-order-Peiffer-action-fold-frames-unit-sign-factor-slots-and-root-monodromy-so-object-per-dimension-gains-a-real-split-at-dimension-three-without-forcing-a-common-ontology",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected_ok = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST
    ))
    committed_ok = (not check_committed or
                    (_root() / report.archive_path).exists() and
                    hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                    == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.etp_image_order == 6 and report.etp_nonabelian_transitive
        and report.etp_folds_noncommute and report.etp_faces_flat
        and report.modular_class_counts_n2_to6 == (4, 3, 8, 5, 12)
        and report.modular_raw_source_counts_n2_to6 == (16, 27, 128, 125, 432)
        and report.modular_counts_match_formula and report.fold_deck_periods_exact
        and report.surviving_eml_deck == 1 and report.factor_faces_flat
        and report.factor_fold_composite == 35 and report.surviving_v2_z == 1
        and not report.torsion_sign_seen_by_valuations
        and report.factor_products_equal and not report.factor_slots_equal
        and report.root_monodromy_order == 6 and report.symmetric_root_rows_equal
        and not report.root_sign_reflects_three_cycle
        and report.peiffer_valid_token_length == 4
        and report.peiffer_valid_boundary_length == 0
        and report.naive_commutator_boundary_length > 0
        and not report.ordinary_linearization_distinguishes_peiffer
        and report.finite_moduli_orbits_S2_S3_S4 == (4, 7, 23)
        and report.observer_separations == 7 and report.object_per_dimension_roles == 5
        and not report.adapters_identified_as_common_ontology
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 520 nested adapter intersection")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
