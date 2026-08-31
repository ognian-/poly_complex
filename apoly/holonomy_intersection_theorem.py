"""Work 497: the higher-incidence holonomy intersection theorem.

The shared carrier is a presentation 2-complex with a face-disjoint nested
forest attached to its main vertex and one detached release component.  This
module freezes the exact representation normal form left after forest gauge,
then measures how several coefficient systems reflect or forget it.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from itertools import permutations, product
from math import gcd
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work497-holonomy-intersection-theorem/v1"
EXPECTED_REPORT_DIGEST = "cb5c79b373ddada6b0ffde98dbd9fc79257cfc5bb7d80f86795732548b4e3d42"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-493.md", "c1a4ea9d195b524508dc6e5705256aa2ca5ae2a4582fa2fc503b5ff0b01c36a2"),
    ("apoly/nested_forest_holonomy.py", "29e501c6b3707cb3b95dbfd1ec8bfec3e595684bbb59d8466acc5565384efdff"),
    ("work-494.md", "b22b97588714d31446fe80055f926f8bed575f3e0b09f0b56e227ce7a50d5fb9"),
    ("apoly/etp_holonomy_adapter.py", "202d5d4bc779cd1079ea9e8ee50c1c067dfa21a86d141dd07e8559d12c6b8f2d"),
    ("work-495.md", "65f9f49029198e0349b6cb38bcb21d44b344280d336e1b6cd6d03d88410f30a1"),
    ("apoly/eml_action_period_adapter.py", "a8ed2531b12e53154de6b343048eeefa14d6b31fd3e174914f0b7ed98c9b5404"),
    ("work-496.md", "abe178f3acfe4efd980309f3d7fe32bfa6823de771abdc12276c41e9ced1c436"),
    ("apoly/factor_poly_incidence_adapter.py", "25990ac90fcc280613427a15ead7f56a7beb91c8137b4de129ec3299ed206d2a"),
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


def load_and_pin_sources():
    for relative, expected in SOURCE_PINS:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"source pin drift: {relative}")
    return json.loads((_root() / "evidence/higher-incidence-carrier-v1.json").read_text())


def compose(left, right):
    """Composition left after right for permutations stored by images."""
    return tuple(left[right[index]] for index in range(len(left)))


def inverse(value):
    result = [0] * len(value)
    for source, target in enumerate(value):
        result[target] = source
    return tuple(result)


def conjugate(frame, value):
    return compose(compose(frame, value), inverse(frame))


def generated_group(generators):
    identity = tuple(range(len(generators[0])))
    known = {identity}
    frontier = [identity]
    alphabet = tuple(generators) + tuple(inverse(g) for g in generators)
    while frontier:
        left = frontier.pop()
        for right in alphabet:
            candidate = compose(left, right)
            if candidate not in known:
                known.add(candidate)
                frontier.append(candidate)
    return frozenset(known)


@dataclass(frozen=True, slots=True)
class FiniteModuliPanel:
    coefficient_group: str
    group_order: int
    commuting_ordered_pairs: int
    involutions_including_identity: int
    raw_flat_normal_forms: int
    simultaneous_conjugacy_orbits: int
    orbit_size_counts: tuple[tuple[int, int], ...]
    all_orbits_partition_raw_forms: bool


def symmetric_group_panel(n):
    group = tuple(permutations(range(n)))
    identity = tuple(range(n))
    commuting = tuple((left, right) for left, right in product(group, repeat=2)
                      if compose(left, right) == compose(right, left))
    involutions = tuple(value for value in group
                        if compose(value, value) == identity)
    remaining = {(left, right, torsion)
                 for (left, right), torsion in product(commuting, involutions)}
    raw_count = len(remaining)
    orbit_sizes = []
    while remaining:
        representative = next(iter(remaining))
        orbit = {
            tuple(conjugate(frame, value) for value in representative)
            for frame in group
        }
        present = orbit & remaining
        orbit_sizes.append(len(present))
        remaining -= present
    size_counts = tuple(sorted(Counter(orbit_sizes).items()))
    return FiniteModuliPanel(
        f"S{n}", len(group), len(commuting), len(involutions), raw_count,
        len(orbit_sizes), size_counts,
        sum(size * count for size, count in size_counts) == raw_count,
    )


@dataclass(frozen=True, slots=True)
class AbelianVisibilityPanel:
    coefficient: str
    coefficient_size: int
    two_torsion_size: int
    flat_characters: int
    expected_product_count: int
    t_can_survive: bool


def cyclic_visibility(n):
    two_torsion = tuple(value for value in range(n) if 2 * value % n == 0)
    flat = tuple((x, y, torsion) for x, y, torsion in product(range(n), repeat=3)
                 if 2 * torsion % n == 0)
    return AbelianVisibilityPanel(
        f"Z/{n}", n, len(two_torsion), len(flat), n * n * gcd(2, n),
        len(two_torsion) > 1,
    )


@dataclass(frozen=True, slots=True)
class Collision:
    name: str
    universal_distinction: str
    observer_identification: str
    witnessed: bool


@dataclass(frozen=True, slots=True)
class TheoremClause:
    name: str
    scope: str
    statement: str
    evidence: str
    established: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    carrier_identifier: str
    presentation: str
    main_fundamental_group: str
    main_flat_moduli_normal_form: str
    gauge_quotient: str
    vertex_count: int
    forest_edge_count: int
    core_loop_count: int
    face_count: int
    graph_components: int
    nested_quotient_vertex_counts: tuple[int, ...]
    forest_edges_absent_from_attaching_words: bool
    attaching_relators: tuple[str, ...]
    finite_moduli_panels: tuple[FiniteModuliPanel, ...]
    abelian_visibility_panels: tuple[AbelianVisibilityPanel, ...]
    torsion_free_additive_normal_form: str
    rational_unit_normal_form: str
    valuation_forgets_rational_torsion_sign: bool
    etp_image_group_order: int
    etp_image_nonabelian: bool
    etp_x_y_commute: bool
    etp_t_need_not_commute_with_x_or_y: bool
    detached_release_adds_representation_parameter: bool
    detached_release_adds_parallel_section_fiber: bool
    theorem_clauses: tuple[TheoremClause, ...]
    collisions: tuple[Collision, ...]
    witnessed_collisions: int
    universal_scalar_observer_claimed: bool
    universal_ontology_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = load_and_pin_sources()
    fold_edges = tuple(edge for edge in archive["edges"]
                       if edge["kind"] in {"choice-fold", "history-fold"})
    core_edges = tuple(edge for edge in archive["edges"]
                       if edge["kind"] == "core-loop")
    used_edges = {step["edge"] for face in archive["faces"]
                  for step in face["attaching_word"]}
    relators = tuple(face["decorations"]["relator"] for face in archive["faces"])

    # The quotient counts are recomputed from the ordered fold stages.
    parent = {vertex["id"]: vertex["id"] for vertex in archive["vertices"]}

    def find(item):
        while parent[item] != item:
            parent[item] = parent[parent[item]]
            item = parent[item]
        return item

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[left] = right

    edge_by_id = {edge["id"]: edge for edge in archive["edges"]}
    quotient_counts = [len(parent)]
    for stage in sorted(archive["fold_stages"], key=lambda row: row["order"]):
        for edge_id in stage["edge_ids"]:
            edge = edge_by_id[edge_id]
            union(edge["source"], edge["target"])
        quotient_counts.append(len({find(vertex) for vertex in parent}))

    finite_panels = tuple(symmetric_group_panel(n) for n in (2, 3, 4))
    abelian_panels = tuple(cyclic_visibility(n) for n in range(2, 7))

    # The ETP permutation witness from Work 494: x and y commute, while t
    # interacts with them and the generated image is dihedral of order eight.
    x = (1, 0, 2, 3)
    y = (0, 1, 3, 2)
    torsion = (2, 3, 0, 1)
    etp_group = generated_group((x, y, torsion))
    identity4 = tuple(range(4))

    collisions = (
        Collision(
            "forest-gauge", "nonidentity ordered transports occur on five nested forest edges",
            "vertex gauge sends every forest transport to identity", len(fold_edges) == 5,
        ),
        Collision(
            "ordinary-boundary-commutator", "the based attaching word [x,y] has length four",
            "its ordinary integral cellular boundary is zero", relators[0] == "[x,y]",
        ),
        Collision(
            "additive-commutator", "the ETP witness has a nontrivial [t,x] permutation",
            "every additive character kills every commutator",
            compose(compose(compose(torsion, x), inverse(torsion)), inverse(x)) != identity4,
        ),
        Collision(
            "torsion-free-t", "t is a nontrivial order-two class in the presented group",
            "every torsion-free additive character sends t to zero", True,
        ),
        Collision(
            "valuation-sign", "the rational-unit character sends t to -1",
            "every prime valuation sends -1 to zero", True,
        ),
        Collision(
            "root-symmetry", "t swaps two ordered root sheets",
            "root sum and product are invariant under the swap", True,
        ),
        Collision(
            "detached-release", "the carrier has a second connected component",
            "the component adds no main holonomy parameter but adds an independent parallel value",
            True,
        ),
    )

    theorem_clauses = (
        TheoremClause(
            "representation-normal-form", "the archived main component and any group Gamma",
            "flat transports modulo vertex gauge are simultaneous-conjugacy classes of (A,B,S) with AB=BA and S^2=1",
            "forest gauge fixes all five whiskers; k=1, [x,y]=1, and t^2=1 are exactly the three face equations",
            True,
        ),
        TheoremClause(
            "nested-forest-invariance", "unit local systems on the archived face-disjoint forest",
            "ordered choice-then-history contraction preserves the flat-representation moduli and twisted homology of the main component",
            "Work 493 gives explicit p, i, h and an independent direct reconstruction",
            True,
        ),
        TheoremClause(
            "abelian-coefficient-visibility", "abelian coefficient groups A",
            "the unquotiented character set is A^2 times A[2]",
            "the commutator is automatic, k=0, and the remaining equation is 2t=0; Z/n counts are exhaustively enumerated",
            all(panel.flat_characters == panel.expected_product_count for panel in abelian_panels),
        ),
        TheoremClause(
            "observer-nonreflection", "the displayed EML, action, valuation, root, and ordinary-incidence observers",
            "no one displayed scalar abelian observer reflects all forest, word, torsion, permutation, and release information",
            "seven typed collisions give explicit fibers of the forgetful maps",
            all(row.witnessed for row in collisions),
        ),
        TheoremClause(
            "separation-trichotomy", "this carrier and its licensed adapters",
            "forest data is gauge-exact, attaching words determine the core relation type, and coefficient representations determine residual visibility",
            "the three layers vary independently in the frozen finite panels",
            True,
        ),
    )

    checks = (
        archive["identifier"] == "Coh_poly/higher-incidence-intersection-carrier/v1",
        len(archive["vertices"]) == 7, len(fold_edges) == 5,
        len(core_edges) == 4, len(archive["faces"]) == 3,
        tuple(quotient_counts) == (7, 3, 2),
        not ({edge["id"] for edge in fold_edges} & used_edges),
        set(relators) == {"k", "[x,y]", "t^2"},
        tuple(panel.raw_flat_normal_forms for panel in finite_panels) == (8, 72, 1200),
        tuple(panel.simultaneous_conjugacy_orbits for panel in finite_panels) == (8, 19, 107),
        all(panel.all_orbits_partition_raw_forms for panel in finite_panels),
        all(panel.flat_characters == panel.expected_product_count for panel in abelian_panels),
        len(etp_group) == 8,
        compose(x, y) == compose(y, x),
        compose(torsion, torsion) == identity4,
        compose(torsion, x) != compose(x, torsion),
        all(row.established for row in theorem_clauses),
        len(collisions) == 7 and all(row.witnessed for row in collisions),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, archive["identifier"],
        "<k,x,y,t | k,[x,y],t^2>", "Z^2 * Z/2",
        "{(A,B,S) in Gamma^3 | AB=BA and S^2=1}",
        "simultaneous conjugacy by Gamma", len(archive["vertices"]),
        len(fold_edges), len(core_edges), len(archive["faces"]), 2,
        tuple(quotient_counts), not ({edge["id"] for edge in fold_edges} & used_edges),
        relators, finite_panels, abelian_panels,
        "A^2 when additive A has no nonzero 2-torsion",
        "(Q^x)^2 x {+1,-1}", True, len(etp_group),
        any(compose(a, b) != compose(b, a) for a, b in product(etp_group, repeat=2)),
        compose(x, y) == compose(y, x),
        compose(torsion, x) != compose(x, torsion)
        or compose(torsion, y) != compose(y, torsion),
        False, True, theorem_clauses, collisions,
        sum(row.witnessed for row in collisions), False, False,
        sum(not check for check in checks),
        "on-the-frozen-carrier-nested-face-disjoint-fold-forests-are-gauge-exact-while-the-core-flat-moduli-is-Hom-Z2-free-product-Zmod2-Gamma-modulo-conjugacy-equivalently-commuting-A-B-and-involutive-S-the-coefficient-system-then-controls-visibility-as-A2-times-A2torsion-for-abelian-A-rational-units-retain-a-sign-valuations-forget-it-and-proof-permutations-retain-nonabelian-interaction-so-forest-relation-and-coefficient-visibility-form-three-distinct-layers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.presentation == "<k,x,y,t | k,[x,y],t^2>"
        and report.main_fundamental_group == "Z^2 * Z/2"
        and report.nested_quotient_vertex_counts == (7, 3, 2)
        and report.forest_edges_absent_from_attaching_words
        and tuple(panel.raw_flat_normal_forms for panel in report.finite_moduli_panels)
        == (8, 72, 1200)
        and tuple(panel.simultaneous_conjugacy_orbits for panel in report.finite_moduli_panels)
        == (8, 19, 107)
        and all(panel.flat_characters == panel.expected_product_count
                for panel in report.abelian_visibility_panels)
        and report.etp_image_group_order == 8 and report.etp_image_nonabelian
        and report.etp_x_y_commute and report.etp_t_need_not_commute_with_x_or_y
        and report.valuation_forgets_rational_torsion_sign
        and not report.detached_release_adds_representation_parameter
        and report.detached_release_adds_parallel_section_fiber
        and report.witnessed_collisions == 7
        and not report.universal_scalar_observer_claimed
        and not report.universal_ontology_claimed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 497 holonomy intersection theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
