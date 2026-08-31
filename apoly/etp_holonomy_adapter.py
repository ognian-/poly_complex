"""Work 494: conditional ETP proof-holonomy adapter on the shared carrier.

Only invertible proof comparisons enter this local-system lane.  The three
literal faces impose identity, commutation, and involution relations on
proof automorphisms.  No directed repair and no 3-cell coherence is inferred.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from twisted_fox_intersection import identity, matrix, twisted_complex


IDENTIFIER = "Coh_poly/work494-etp-holonomy-adapter/v1"
EXPECTED_REPORT_DIGEST = "529213451b61b79d165b7f4d345ebe573c1221e4e67a8f28e1844da8d169f5d1"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-493.md", "c1a4ea9d195b524508dc6e5705256aa2ca5ae2a4582fa2fc503b5ff0b01c36a2"),
    ("apoly/nested_forest_holonomy.py", "29e501c6b3707cb3b95dbfd1ec8bfec3e595684bbb59d8466acc5565384efdff"),
    ("evidence/higher-incidence-carrier-v1.json", ARCHIVE_SHA256),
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


def compose(left, right):
    """Permutation composition left after right."""
    return tuple(left[right[index]] for index in range(len(left)))


def invert(value):
    result = [0] * len(value)
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def power(value, exponent):
    result = tuple(range(len(value)))
    for _ in range(exponent):
        result = compose(value, result)
    return result


def permutation_matrix(value):
    return matrix([[int(value[column] == row) for column in range(len(value))]
                   for row in range(len(value))])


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


def sign(value):
    inversions = sum(value[i] > value[j] for i in range(len(value))
                     for j in range(i + 1, len(value)))
    return -1 if inversions % 2 else 1


def evaluate_word(word, representation):
    unit = tuple(range(len(next(iter(representation.values())))))
    result = unit
    for generator, orientation in word:
        factor = representation[generator]
        if orientation == -1:
            factor = invert(factor)
        result = compose(result, factor)
    return result


def archive_words():
    raw = (_root() / "evidence/higher-incidence-carrier-v1.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("carrier archive pin")
    archive = json.loads(raw)
    words = tuple(tuple((step["edge"], step["orientation"])
                        for step in face["attaching_word"])
                  for face in archive["faces"])
    return archive, words


@dataclass(frozen=True, slots=True)
class RelationPanel:
    face: str
    word: str
    evaluates_to_identity: bool
    proof_reading: str


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool
    boundary: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    adapter_scope: str
    proof_states: int
    image_group_order: int
    image_group_is_nonabelian: bool
    image_group_has_order_four_element: bool
    image_group_nonidentity_involutions: int
    image_group_identification: str
    relations: tuple[RelationPanel, ...]
    all_face_relations_flat: bool
    main_component_fixed_proof_states: int
    main_component_linear_invariants: int
    side_component_root_choices: int
    twisted_core_homology_h2_h1_h0: tuple[int, int, int]
    trivial_rank_four_homology_h2_h1_h0: tuple[int, int, int]
    full_homology_with_side_root_h2_h1_h0: tuple[int, int, int]
    same_incidence_different_twisted_homology: bool
    nested_whisker_gauge_exact: bool
    path_order_load_bearing: bool
    sign_observer_reflects_proof_automorphism: bool
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    directed_repairs_promoted_to_units: bool
    three_cell_coherence_inferred: bool
    twisted_h2_called_proof_coherence_count: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive, words = archive_words()
    unit = (0, 1, 2, 3)
    k = unit
    x = (1, 0, 2, 3)
    y = (0, 1, 3, 2)
    t = (2, 3, 0, 1)
    representation = {"k": k, "t": t, "x": x, "y": y}
    relation_values = tuple(evaluate_word(word, representation) for word in words)
    relations = (
        RelationPanel("commute-x-y", "[x,y]", relation_values[0] == unit,
                      "the x and y proof automorphisms commute"),
        RelationPanel("kill-k", "k", relation_values[1] == unit,
                      "the k proof loop is null"),
        RelationPanel("torsion-t", "t^2", relation_values[2] == unit,
                      "the t proof automorphism is involutive"),
    )
    group = generated_group((x, y, t))
    nonabelian = any(compose(left, right) != compose(right, left)
                     for left in group for right in group)
    order_four = any(power(value, 4) == unit and power(value, 2) != unit
                     for value in group)
    involutions = sum(value != unit and power(value, 2) == unit for value in group)
    fixed = tuple(state for state in range(4)
                  if all(value[state] == state for value in group))
    orbits = []
    unseen = set(range(4))
    while unseen:
        state = min(unseen)
        orbit = {value[state] for value in group}
        unseen -= orbit
        orbits.append(orbit)

    matrices = {name: permutation_matrix(value)
                for name, value in representation.items()}
    generators = ("k", "t", "x", "y")
    _, _, _, composite, _, twisted_h = twisted_complex(matrices, words, generators)
    trivial_matrices = {name: identity(4) for name in generators}
    _, _, _, _, _, trivial_h = twisted_complex(trivial_matrices, words, generators)

    # Five invertible proof transports on the whiskers; composition order is
    # tested on the two-stage choice-a path.
    tree = {
        "choice-a-to-port": (1, 0, 2, 3),
        "choice-b-to-port": (0, 2, 1, 3),
        "choice-c-to-main": (0, 1, 3, 2),
        "choice-d-to-side": (3, 1, 2, 0),
        "history-port-to-main": (2, 1, 0, 3),
    }
    path = compose(tree["history-port-to-main"], tree["choice-a-to-port"])
    wrong_path = compose(tree["choice-a-to-port"], tree["history-port-to-main"])
    path_to_root = {
        "choice-a": path,
        "choice-b": compose(tree["history-port-to-main"], tree["choice-b-to-port"]),
        "choice-c": tree["choice-c-to-main"],
        "choice-d": tree["choice-d-to-side"],
        "history-port": tree["history-port-to-main"],
        "main-root": unit, "side-root": unit,
    }
    frames = {vertex: invert(value) for vertex, value in path_to_root.items()}
    edges = {edge["id"]: edge for edge in archive["edges"]}
    normalized = tuple(compose(
        compose(invert(frames[edges[edge_id]["target"]]), transport),
        frames[edges[edge_id]["source"]],
    ) for edge_id, transport in tree.items())
    gauge_exact = all(value == unit for value in normalized)

    bad_k = dict(representation, k=x)
    bad_xy = dict(representation, y=t)
    order_three = (1, 2, 0, 3)
    bad_t = dict(representation, t=order_three)
    nonbijective = (0, 0, 2, 3)
    attacks = (
        Attack("nontrivial-k-under-k-cell",
               evaluate_word(words[1], bad_k) != unit,
               "a supplied nullhomotopy forces k to identity"),
        Attack("noncommuting-x-y",
               evaluate_word(words[0], bad_xy) != unit,
               "the commutator face is an actual proof relation"),
        Attack("order-three-t",
               evaluate_word(words[2], bad_t) != unit,
               "the torsion face requires an involution"),
        Attack("directed-nonbijection",
               len(set(nonbijective)) != len(nonbijective),
               "noninvertible repair belongs to a directed adapter"),
        Attack("sign-reflection",
               sign(unit) == sign(t) and unit != t,
               "permutation sign forgets proof automorphisms"),
        Attack("fixed-state-versus-linear-invariant",
               len(fixed) == 0 and len(orbits) == 1,
               "set fixed points and linearized invariants differ"),
        Attack("missing-three-cell",
               "three_cells" not in archive,
               "no coherence between relation cells is inferred"),
    )
    full_h = (twisted_h[0], twisted_h[1], twisted_h[2] + 4)
    zero_composite = all(not entry for row in composite for entry in row)
    checks = (
        len(group) == 8, nonabelian, order_four, involutions == 5,
        all(row.evaluates_to_identity for row in relations),
        len(fixed) == 0, len(orbits) == 1,
        twisted_h == (4, 5, 1), trivial_h == (4, 8, 4),
        full_h == (4, 5, 5), zero_composite, gauge_exact,
        path != wrong_path, len(attacks) == 7,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS,
        "conditional interpretation of core loops as invertible proof automorphisms and faces as supplied proof relations",
        4, len(group), nonabelian, order_four, involutions, "D8", relations,
        all(row.evaluates_to_identity for row in relations), len(fixed),
        len(orbits), 4, twisted_h, trivial_h, full_h, twisted_h != trivial_h,
        gauge_exact, path != wrong_path, False, attacks,
        sum(row.rejected for row in attacks), False, False, False,
        sum(not check for check in checks),
        "the-shared-carrier-admits-a-flat-four-state-etp-proof-automorphism-adapter-with-order-eight-dihedral-image-k-killed-x-y-commuting-and-t-involutive-whose-twisted-core-homology-4-5-1-differs-from-trivial-rank-four-homology-4-8-4-while-five-bijective-whisker-comparisons-gauge-away-exactly-no-individual-main-proof-state-is-fixed-the-linear-invariant-space-has-one-orbit-and-sign-directed-repair-and-missing-three-cell-shadows-do-not-reflect-the-proof-system",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.proof_states == 4 and report.image_group_order == 8
        and report.image_group_is_nonabelian
        and report.image_group_has_order_four_element
        and report.image_group_nonidentity_involutions == 5
        and report.image_group_identification == "D8"
        and report.all_face_relations_flat
        and report.main_component_fixed_proof_states == 0
        and report.main_component_linear_invariants == 1
        and report.side_component_root_choices == 4
        and report.twisted_core_homology_h2_h1_h0 == (4, 5, 1)
        and report.trivial_rank_four_homology_h2_h1_h0 == (4, 8, 4)
        and report.full_homology_with_side_root_h2_h1_h0 == (4, 5, 5)
        and report.same_incidence_different_twisted_homology
        and report.nested_whisker_gauge_exact and report.path_order_load_bearing
        and not report.sign_observer_reflects_proof_automorphism
        and report.attacks_rejected == 7
        and not report.directed_repairs_promoted_to_units
        and not report.three_cell_coherence_inferred
        and not report.twisted_h2_called_proof_coherence_count
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 494 ETP holonomy adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
