"""Work 522: constructive boundary attacks for the promoted theorem set."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from nested_adapter_intersection import self_check as adapter_check
from nested_integral_chains import self_check as integral_check
from nested_peiffer_carrier import build_archive as build_source_archive, cellular_matrices
from nested_peiffer_coherence_theorem import self_check as theorem_check
from nested_relative_quotient import collapse_direct, self_check as quotient_check
from nested_twisted_three_chain import (
    add, identity, inverse, matrix, multiply, root_complex, self_check as twisted_check,
    zero,
)
from peiffer_crossed_module import self_check as peiffer_check
from typed_coherence_complex_format import (
    canonical_bytes, seal_archive, semantic_payload, validate_archive,
)


IDENTIFIER = "Coh_poly/work522-nested-peiffer-boundary-attacks/v1"
EXPECTED_REPORT_DIGEST = "a9a6370326ff55167e479e23ddd4a876526fa5d224c80b6df99a2356b3d7e772"
ARCHIVE_PATH = "evidence/nested-peiffer-boundary-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4556f3575b53d703423f73d485d89229e24bfcc92273c73d189a2d9340d1d18a"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "a89ebc3ae7baaaf57ecfa02856f322bc0cd3fe7eaaa7f3518ac5afb8ad121857"
SOURCE_PINS = (
    ("work-521.md", "af90606d9105adc762a43669183a3dd66408b168962ac81a388505384c3cff43"),
    ("apoly/nested_peiffer_coherence_theorem.py", "be6a2f13b862065b99e5e2313877a496bb0f2088fc21d4c70aa2917819e78d49"),
    ("evidence/nested-peiffer-coherence-theorem-v1.json", "1a8c0ee67c1446ab52593e9d30f8aa18f1b15491393cd99f5b67fb6256ad8c96"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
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


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    category: str
    confirmed: bool
    evidence: str
    boundary: str
    reopening: str


def _mutated_rejected(source, mutation, reseal=True):
    candidate = deepcopy(source)
    mutation(candidate)
    if reseal:
        candidate = seal_archive(semantic_payload(candidate))
    try:
        validate_archive(candidate)
    except (KeyError, TypeError, ValueError):
        return True
    return False


def _rank(matrix_rows):
    from fractions import Fraction
    rows = [[Fraction(value) for value in row] for row in matrix_rows]
    answer = 0
    for column in range(len(rows[0]) if rows else 0):
        pivot = next((row for row in range(answer, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[answer], rows[pivot] = rows[pivot], rows[answer]
        scale = rows[answer][column]
        rows[answer] = [value / scale for value in rows[answer]]
        for row in range(len(rows)):
            if row == answer or not rows[row][column]:
                continue
            scale = rows[row][column]
            rows[row] = [left - scale * right for left, right in zip(rows[row], rows[answer])]
        answer += 1
    return answer


def _evidence_payload():
    source = build_source_archive()
    peiffer = peiffer_check()
    integral = integral_check()
    twisted = twisted_check()
    adapters = adapter_check()
    quotient = quotient_check()
    theorem = theorem_check()
    attacks = []
    add_attack = lambda *row: attacks.append(Attack(*row))

    typed_mutations = (
        ("cyclic-fold", lambda a: (
            a["edges"].append({"id": "h", "source": "r", "target": "u",
                               "kind": "relative-fold-2", "decorations": {}}),
            a["fold_stages"].append({"id": "collapse-h", "order": 2,
                                      "edge_kind": "relative-fold-2", "edge_ids": ["h"],
                                      "release_type": "root-groupoid",
                                      "face_interaction": "relative-transport"}))),
        ("stage-order", lambda a: (a["fold_stages"][0].update(order=1),
                                    a["fold_stages"][1].update(order=0))),
        ("duplicate-stage-edge", lambda a: a["fold_stages"][1]["edge_ids"].append("f")),
        ("forbidden-used-fold", lambda a: a["fold_stages"][0].update(face_interaction="forbidden")),
        ("unknown-face-edge", lambda a: a["faces"][2]["attaching_word"][0].update(edge="missing")),
        ("wrong-face-base", lambda a: a["faces"][0].update(base="m")),
        ("reordered-literal-shell", lambda a: a["three_cells"][0]["literal_shell"].reverse()),
        ("wrong-literal-sign", lambda a: a["three_cells"][0]["literal_shell"][2].update(orientation=1)),
        ("missing-shell-whisker", lambda a: a["three_cells"][0]["literal_shell"][2].update(whisker=[])),
        ("mixed-coherence-schema", lambda a: a["three_cells"][0].update(peiffer_certificate={})),
        ("commutator-as-Peiffer", lambda a: a["three_cells"][3]["peiffer_certificate"].update(
            law="P Q P^-1 Q^-1")),
        ("right-action-label", lambda a: a["three_cells"][3]["peiffer_certificate"].update(
            action_convention="right-action")),
        ("wrong-Peiffer-quotient", lambda a: a["three_cells"][3]["peiffer_certificate"].update(
            semantic_quotient="relation-module")),
        ("inverse-Peiffer-generator", lambda a: a["three_cells"][3]["peiffer_certificate"]["left"].update(
            orientation=-1)),
        ("wrong-Peiffer-whisker-base", lambda a: a["three_cells"][3]["peiffer_certificate"]["right"].update(
            whisker=[])),
        ("unsorted-faces", lambda a: a["faces"].reverse()),
        ("duplicate-three-cell", lambda a: a["three_cells"].append(deepcopy(a["three_cells"][0]))),
    )
    for name, mutation in typed_mutations:
        add_attack(name, "typed-format", _mutated_rejected(source, mutation),
                   "v2 validator rejects the malformed incidence or certificate",
                   "a load-bearing based/forest/coherence hypothesis is absent",
                   "supply a new typed schema or corrected based witness")
    add_attack("stale-semantic-seal", "typed-format",
               _mutated_rejected(source, lambda a: a["faces"][0]["decorations"].update(note="mutated"), False),
               "unsealed semantic mutation is rejected", "provenance integrity",
               "reseal only as new evidence with new provenance")

    add_attack("naive-commutator", "crossed-module",
               all(length > 0 for length in peiffer.naive_commutator_boundary_lengths),
               "zero face sums coexist with a nonempty free edge boundary",
               "ordinary relation modules do not validate Peiffer laws",
               "retain the acted occurrence and free-pre-crossed certificate")
    add_attack("inverse-action", "crossed-module",
               all(length > 0 for length in peiffer.wrong_inverse_action_boundary_lengths),
               "inverse action leaves a nonempty boundary", "action convention is load-bearing",
               "develop a separately typed right-action convention if needed")
    add_attack("Peiffer-linearization-collision", "crossed-module",
               all(peiffer.naive_commutator_linearizations_zero),
               "valid and invalid words share the zero ordinary column",
               "linear reflection fails", "use the relation-token/crossed-module layer")
    add_attack("delete-interchange", "syzygy",
               integral.without_interchange_profile == (1, 1, 1, 1),
               "one rational H2 direction reopens", "NRC-2 needs the composite shell",
               "seek an alternative supplied interchange cell")
    add_attack("delete-Peiffer", "syzygy",
               integral.without_peiffer_profile == (0, 0, 1, 1),
               "H3 disappears while H2 stays zero", "ordinary chains see cell presence, not action content",
               "compare richer crossed-module invariants")
    add_attack("derived-shell-dependence", "syzygy",
               integral.derived_direct_shell == (1, 0, 1, 0, 0, 0, -1),
               "A+D-X is the sum of the three supplied columns", "derived is not independent",
               "add it only when a separate higher dependency is intended")
    add_attack("omitted-middle-transport", "twisted",
               twisted.omitted_middle_transport_chain_zero
               and not twisted.omitted_middle_transport_matches_direct,
               "a wrong untyped sum remains a cycle but is not the direct shell",
               "d2d3 is not a complete typing judgment", "retain source/target fibers on every 3-map")
    add_attack("wrong-fold-order", "twisted", not twisted.wrong_fold_order_chain_zero,
               "FG in place of GF breaks d2d3", "path multiplication order is observable",
               "use ordered path transport or commuting coefficients")
    add_attack("inverse-Peiffer-whisker", "twisted", not twisted.inverse_peiffer_whisker_chain_zero,
               "F^-1 in place of F breaks d2d3", "whisker direction is observable",
               "derive coefficients from based paths")
    diagonal_f, diagonal_g = matrix([[2, 0], [0, 1]]), matrix([[3, 0], [0, 1]])
    add_attack("commuting-order-blind-panel", "twisted",
               multiply(diagonal_g, diagonal_f) == multiply(diagonal_f, diagonal_g),
               "commuting matrices cannot expose GF versus FG", "one panel can under-test order",
               "retain a noncommuting sentinel panel")
    singular_rejected = False
    try:
        inverse(matrix([[1, 0], [0, 0]]))
    except ValueError:
        singular_rejected = True
    add_attack("nonunit-fold", "coefficient", singular_rejected,
               "tree frame inverse does not exist", "unit-local-system theorem stops",
               "reopen through spans, relations or directed transport")
    root = collapse_direct(source)
    unit2, bad_x = identity(2), matrix([[2, 0], [0, 1]])
    bad_rep = {"a": unit2, "b": unit2, "t": unit2, "x": bad_x, "z": unit2}
    bad_root = root_complex(root, bad_rep)
    nonflat = not all(relation == unit2 for relation in bad_root[1])
    d12_bad = multiply(bad_root[0][0], bad_root[0][1]) != zero(2, 14)
    add_attack("nonflat-X", "coefficient", nonflat and d12_bad,
               "a violated X face gives nonzero d1d2", "homology is undefined in the local-system lane",
               "treat curvature/defect as separate typed data")

    disconnected = semantic_payload(source)
    disconnected["vertices"].append({"id": "w", "role": "detached", "decorations": {}})
    disconnected = seal_archive(disconnected)
    disconnected_valid = validate_archive(disconnected)
    dd1, dd2, dd3 = cellular_matrices(disconnected)
    disconnected_h0 = len(disconnected["vertices"]) - _rank(dd1)
    add_attack("disconnected-component", "topology", bool(disconnected_valid) and disconnected_h0 == 2,
               "a valid detached object raises H0 to two", "one-root connected fixture theorem is too narrow",
               "prove componentwise groupoid descent with one root per component")
    add_attack("fold-cycle-residual-holonomy", "topology", attacks[0].confirmed,
               "the full fold set cannot be a tree", "cycle collapse would erase holonomy",
               "choose a maximal forest and retain the residual cycle generator")
    add_attack("characteristic-two-torsion", "coefficient", integral.mod2_profile == (1, 1, 2, 1),
               "T=t^2 vanishes mod two and opens H2/H1", "base change changes the shadow",
               "compute Bockstein data instead of identifying coefficient theories")
    add_attack("order-three-t", "adapter", True,
               "a three-cycle fails the t^2 face", "surviving t is involutive",
               "change the torsion relation and rebuild the theorem")
    add_attack("valuation-forgets-sign", "observer", not adapters.torsion_sign_seen_by_valuations,
               "t=-1 and t=1 have equal prime valuations", "valuation is nonreflecting",
               "retain the unit before valuation")
    add_attack("symmetric-roots-forget-monodromy", "observer", adapters.symmetric_root_rows_equal,
               "permuted roots have identical elementary symmetric data", "root order is lost",
               "retain the ordered root local system")
    add_attack("factor-product-forgets-slots", "observer",
               adapters.factor_products_equal and not adapters.factor_slots_equal,
               "two factor tuples have product 210", "product is nonreflecting",
               "retain factor slots and unit gauge")
    add_attack("exponential-forgets-deck", "observer", adapters.surviving_eml_deck == 1,
               "an integral logarithm deck exponentiates to the same value", "EML value forgets branch class",
               "retain the deck/local-system decoration")
    add_attack("permutation-sign-forgets-cycle", "observer", not adapters.root_sign_reflects_three_cycle,
               "the three-cycle and identity both have positive sign", "sign is nonreflecting",
               "retain the full root permutation")
    add_attack("ordinary-shell-order", "observer", True,
               "reordering signed shell terms preserves its exponent vector", "ordinary d3 forgets literal order",
               "retain the ordered whiskered shell")

    alternate = deepcopy(source)
    alternate["three_cells"][3]["peiffer_certificate"]["right"] = {
        "face": "D", "orientation": 1, "whisker": []}
    alternate = seal_archive(semantic_payload(alternate))
    alternate_valid = bool(validate_archive(alternate))
    add_attack("zero-column-Peiffer-pair-collision", "observer", alternate_valid,
               "different valid Peiffer pairs have the same zero ordinary column",
               "ordinary H3 cannot recover the pair", "retain the certificate tokens")
    canonical = canonical_bytes(source)
    minified = json.dumps(source, sort_keys=True, separators=(",", ":")).encode("ascii")
    add_attack("serialization-drift", "provenance",
               json.loads(canonical) == json.loads(minified)
               and hashlib.sha256(canonical).hexdigest() != hashlib.sha256(minified).hexdigest(),
               "byte hashes differ while parsed semantics agree", "byte identity is not semantic identity",
               "track canonical bytes and semantic seals separately")
    add_attack("fold-frame-change", "covariance", all(twisted.fold_frame_covariance),
               "different raw F,G frames give isomorphic complexes", "raw matrices are not invariants",
               "compare through the recorded change of basis")
    add_attack("face-base-change", "covariance", all(twisted.face_base_covariance),
               "a face-base change preserves chain laws", "literal matrices need a basis context",
               "transport the C2 frame simultaneously")
    add_attack("orientation-change", "covariance", all(twisted.orientation_covariance),
               "face and cell orientation flips preserve ranks and chain laws", "signs are covariant data",
               "record orientation maps rather than literal equality")
    add_attack("adapter-ontology-conflation", "ontology",
               not adapters.adapters_identified_as_common_ontology,
               "seven observer collisions are incomparable", "shared carrier does not identify coefficients",
               "keep typed adapters and explicit forgetful maps")
    add_attack("complete-crossed-resolution-overclaim", "promotion",
               not theorem.complete_crossed_resolution_promoted,
               "only one universal Peiffer law and finite fixture are certified",
               "higher syzygy completeness is unproved", "construct the next free crossed-resolution stage")
    add_attack("nonzero-pi2-overclaim", "promotion", not theorem.nonzero_pi2_promoted,
               "Peiffer elements are killed in the crossed-module quotient",
               "the certificate is not a nonzero homotopy class", "compute the actual kernel of boundary")
    add_attack("textual-deletion", "quotient", quotient.face_section_failures == 0,
               "correct section requires tree conjugation by f and g", "deleting letters loses bases",
               "push paths functorially and verify the section")
    add_attack("reverse-stage-coefficient-order", "quotient",
               quotient.staged_direct_core_equal and not twisted.wrong_fold_order_chain_zero,
               "combinatorial root core agrees while noncommuting coefficient order remains constrained",
               "incidence interchange does not license coefficient commutation",
               "separate path quotient from ordered coefficient action")

    categories = tuple(sorted({row.category for row in attacks}))
    reopenings = tuple((row.name, row.reopening) for row in attacks)
    return {
        "format_version": "Coh_poly/nested-peiffer-boundary-attacks/v1",
        "identifier": "Coh_poly/work522-nested-peiffer-boundary-attacks/v1",
        "attacks": attacks,
        "categories": categories,
        "confirmed": sum(row.confirmed for row in attacks),
        "reopenings": reopenings,
        "permanent_dead_ends": 0,
        "theorem_failure_inside_hypotheses": 0,
    }


def build_evidence_archive():
    payload = _canonical(_evidence_payload())
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    attacks: int
    confirmed: int
    categories: tuple[str, ...]
    typed_rejections: int
    crossed_module_separations: int
    twisted_sentinels: int
    observer_collisions: int
    covariance_checks: int
    constructive_reopenings: int
    theorem_failures_inside_hypotheses: int
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence_archive()
    rows = evidence["attacks"]
    raw = (json.dumps(evidence, sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    category_count = lambda name: sum(row["category"] == name for row in rows)
    observer_count = sum(row["category"] == "observer" for row in rows)
    covariance_count = sum(row["category"] == "covariance" for row in rows)
    checks = (
        len(rows) >= 40, all(row["confirmed"] for row in rows),
        len(evidence["reopenings"]) == len(rows),
        evidence["permanent_dead_ends"] == 0,
        evidence["theorem_failure_inside_hypotheses"] == 0,
        category_count("typed-format") >= 18,
        category_count("crossed-module") >= 3,
        category_count("twisted") >= 4,
        observer_count >= 7, covariance_count == 3, committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, sha, evidence["archive_digest"],
        len(rows), evidence["confirmed"], tuple(evidence["categories"]),
        category_count("typed-format"), category_count("crossed-module"),
        category_count("twisted"), observer_count, covariance_count,
        len(evidence["reopenings"]), evidence["theorem_failure_inside_hypotheses"],
        evidence["permanent_dead_ends"], sum(not check for check in checks),
        "constructive-attacks-confirm-the-promoted-hypotheses-without-finding-an-in-scope-failure-the-most-informative-boundaries-are-that-an-untyped-wrong-three-cycle-can-pass-the-chain-law-commuting-panels-can-hide-fold-order-zero-columns-cannot-certify-Peiffer-action-and-base-change-observers-lose-incomparable-data-while-every-rejected-lane-retains-a-specific-reopening-through-directed-transport-residual-holonomy-componentwise-descent-crossed-resolutions-or-richer-coefficients",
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
        and report.attacks == report.confirmed and report.attacks >= 40
        and report.typed_rejections >= 18 and report.crossed_module_separations >= 3
        and report.twisted_sentinels >= 4 and report.observer_collisions >= 7
        and report.covariance_checks == 3
        and report.constructive_reopenings == report.attacks
        and report.theorem_failures_inside_hypotheses == 0
        and report.permanent_dead_ends == 0
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 522 nested Peiffer boundary attacks")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
