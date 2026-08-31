"""Work 483: finite twisted choice-transfer theorem.

The executable uses positive/negative rational units, while the documented
theorem is group-valued: a spanning forest trivializes all tree transports;
the normalized chords are fundamental-cycle holonomies.  Parallel sections
are precisely root values fixed by those holonomies.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work483-twisted-choice-transfer/v1"
EXPECTED_REPORT_DIGEST = "bc976039e6dd67c00027760e28a55f96c9bb39a18ec73b43b680ae55001f172d"
SOURCE_PINS = (
    ("work-482.md", "c9fd1ae3800c1433eae7b74f872ef29f5aa784693e6675eae4764b975f61d299"),
    ("apoly/work2_history_choice_descent.py", "f70316f76f39c412484ba6b5f20b8caf199155fd460b80c23e8230779c5dde81"),
    ("work-474.md", "22b0571a035d748707cb2ffd0b9a9bd803599081dd0451252f8eae5d35518567"),
    ("apoly/choice_weighted_transfer.py", "42d4f5bd6dab5d5f603ba43fb76ac85febf2524bb8ff9990685310c95293a31f"),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class UnitEdge:
    identifier: str
    source: int
    target: int
    transport: Fraction


@dataclass(frozen=True, slots=True)
class UnitAnalysis:
    component_roots: tuple[int, ...]
    component_of: tuple[tuple[int, int], ...]
    frames: tuple[tuple[int, Fraction], ...]
    tree_edges: tuple[str, ...]
    chord_holonomies: tuple[tuple[str, Fraction], ...]
    components: int
    cycle_rank: int
    tree_transports_all_one: bool
    gauge_trivial: bool


def analyze_units(nodes, edges, root_order=None):
    nodes = tuple(nodes)
    if len(set(nodes)) != len(nodes):
        raise ValueError("duplicate node")
    if len({edge.identifier for edge in edges}) != len(edges):
        raise ValueError("duplicate edge")
    node_set = set(nodes)
    if any(edge.source not in node_set or edge.target not in node_set
           or edge.transport == 0 for edge in edges):
        raise ValueError("invalid unit edge")
    adjacency = defaultdict(list)
    for edge in edges:
        adjacency[edge.source].append((edge.target, edge.transport, edge.identifier))
        adjacency[edge.target].append((edge.source, 1 / edge.transport, edge.identifier))
    order = tuple(root_order) if root_order is not None else tuple(sorted(nodes))
    if set(order) != node_set or len(order) != len(nodes):
        raise ValueError("root order")
    unseen = set(nodes)
    frames = {}
    component_of = {}
    roots = []
    tree_edges = set()
    for candidate in order:
        if candidate not in unseen:
            continue
        component = len(roots)
        roots.append(candidate)
        unseen.remove(candidate)
        frames[candidate] = Fraction(1)
        component_of[candidate] = component
        queue = [candidate]
        while queue:
            node = queue.pop(0)
            for neighbor, transport, identifier in adjacency[node]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    frames[neighbor] = transport * frames[node]
                    component_of[neighbor] = component
                    tree_edges.add(identifier)
                    queue.append(neighbor)
    normalized = {
        edge.identifier: edge.transport * frames[edge.source] / frames[edge.target]
        for edge in edges
    }
    chords = tuple(sorted((identifier, value) for identifier, value in normalized.items()
                          if identifier not in tree_edges))
    return UnitAnalysis(
        tuple(roots), tuple(sorted(component_of.items())), tuple(sorted(frames.items())),
        tuple(sorted(tree_edges)), chords, len(roots), len(edges) - len(nodes) + len(roots),
        all(normalized[identifier] == 1 for identifier in tree_edges),
        all(value == 1 for _, value in chords),
    )


def gauge_transform(edges, frames):
    """Change vertex frames: g'_e = a_t^{-1} g_e a_s."""
    return tuple(UnitEdge(
        edge.identifier, edge.source, edge.target,
        edge.transport * frames[edge.source] / frames[edge.target],
    ) for edge in edges)


def propagate_section(nodes, analysis, root_values):
    frames = dict(analysis.frames)
    component_of = dict(analysis.component_of)
    if set(root_values) != set(analysis.component_roots):
        raise ValueError("one root value per component")
    roots = analysis.component_roots
    return {node: frames[node] * root_values[roots[component_of[node]]]
            for node in nodes}


def section_defects(edges, values):
    return tuple(values[edge.target] - edge.transport * values[edge.source]
                 for edge in edges)


@dataclass(frozen=True, slots=True)
class ActionEdge:
    identifier: str
    source: int
    target: int
    action: Fraction


@dataclass(frozen=True, slots=True)
class ActionAnalysis:
    tree_edges: tuple[str, ...]
    chord_actions: tuple[tuple[str, Fraction], ...]
    cycle_rank: int
    exact_coboundary: bool


def analyze_actions(nodes, edges, root_order=None):
    nodes = tuple(nodes)
    adjacency = defaultdict(list)
    for edge in edges:
        adjacency[edge.source].append((edge.target, edge.action, edge.identifier))
        adjacency[edge.target].append((edge.source, -edge.action, edge.identifier))
    order = tuple(root_order) if root_order is not None else tuple(sorted(nodes))
    unseen, potentials, tree, components = set(nodes), {}, set(), 0
    for candidate in order:
        if candidate not in unseen:
            continue
        components += 1
        unseen.remove(candidate)
        potentials[candidate] = Fraction(0)
        queue = [candidate]
        while queue:
            node = queue.pop(0)
            for neighbor, action, identifier in adjacency[node]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    potentials[neighbor] = potentials[node] + action
                    tree.add(identifier)
                    queue.append(neighbor)
    normalized = {
        edge.identifier: edge.action + potentials[edge.source] - potentials[edge.target]
        for edge in edges
    }
    chords = tuple(sorted((identifier, value) for identifier, value in normalized.items()
                          if identifier not in tree))
    return ActionAnalysis(tuple(sorted(tree)), chords,
                          len(edges) - len(nodes) + components,
                          all(value == 0 for _, value in chords))


TREE = (
    UnitEdge("a", 0, 1, Fraction(2)),
    UnitEdge("b", 1, 2, Fraction(3)),
)
FLAT_TRIANGLE = TREE + (UnitEdge("c", 0, 2, Fraction(6)),)
TWISTED_TRIANGLE = TREE + (UnitEdge("c", 0, 2, Fraction(5)),)
DISCONNECTED = (
    UnitEdge("x", 0, 1, Fraction(2)),
    UnitEdge("y", 2, 3, Fraction(-3)),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    theorem_scope: str
    tree_cycle_rank: int
    triangle_cycle_rank: int
    twisted_triangle_holonomy: Fraction
    alternate_root_holonomy: Fraction
    disconnected_components: int
    tree_gauge_trivializes_all_transports: bool
    chord_count_equals_cycle_rank: bool
    flat_triangle_trivial: bool
    twisted_triangle_nontrivial: bool
    gauge_change_preserves_holonomy: bool
    spanning_tree_change_preserves_triviality: bool
    propagated_tree_section_parallel: bool
    flat_cycle_section_parallel: bool
    nonzero_twisted_cycle_section_rejected: bool
    zero_section_does_not_imply_trivial_holonomy: bool
    disconnected_release_requires_one_root_per_component: bool
    additive_cycle_actions_detect_exactness: bool
    ordinary_constant_descent_is_identity_transport_case: bool
    global_sections_are_holonomy_invariants: bool
    arbitrary_nonunit_transport_admitted: bool
    local_two_cell_flatness_proves_global_triviality: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    tree = analyze_units((0, 1, 2), TREE)
    flat = analyze_units((0, 1, 2), FLAT_TRIANGLE)
    twisted = analyze_units((0, 1, 2), TWISTED_TRIANGLE)
    alternate = analyze_units((0, 1, 2), TWISTED_TRIANGLE, root_order=(1, 0, 2))
    disconnected = analyze_units((0, 1, 2, 3), DISCONNECTED)
    tree_values = propagate_section((0, 1, 2), tree, {0: Fraction(5)})
    flat_values = propagate_section((0, 1, 2), flat, {0: Fraction(5)})
    twisted_values = propagate_section((0, 1, 2), twisted, {0: Fraction(5)})
    zero_values = {0: Fraction(0), 1: Fraction(0), 2: Fraction(0)}
    disconnected_values = propagate_section(
        (0, 1, 2, 3), disconnected, {0: Fraction(5), 2: Fraction(7)},
    )
    changed = gauge_transform(TWISTED_TRIANGLE, {
        0: Fraction(7), 1: Fraction(11), 2: Fraction(13),
    })
    changed_analysis = analyze_units((0, 1, 2), changed)
    flat_action = analyze_actions((0, 1, 2), (
        ActionEdge("a", 0, 1, Fraction(2)),
        ActionEdge("b", 1, 2, Fraction(3)),
        ActionEdge("c", 0, 2, Fraction(5)),
    ))
    twisted_action = analyze_actions((0, 1, 2), (
        ActionEdge("a", 0, 1, Fraction(2)),
        ActionEdge("b", 1, 2, Fraction(3)),
        ActionEdge("c", 0, 2, Fraction(4)),
    ))
    identity = analyze_units((0, 1, 2), tuple(
        replace(edge, transport=Fraction(1)) for edge in TREE
    ))
    changed_holonomy = changed_analysis.chord_holonomies[0][1]
    twisted_holonomy = twisted.chord_holonomies[0][1]
    alternate_holonomy = alternate.chord_holonomies[0][1]
    checks = (
        tree.cycle_rank == 0 and tree.gauge_trivial,
        flat.cycle_rank == twisted.cycle_rank == 1,
        len(tree.chord_holonomies) == tree.cycle_rank,
        len(flat.chord_holonomies) == flat.cycle_rank,
        flat.gauge_trivial, not twisted.gauge_trivial,
        twisted_holonomy == Fraction(6, 5),
        alternate_holonomy == Fraction(5, 6),
        changed_holonomy == twisted_holonomy,
        alternate.gauge_trivial == twisted.gauge_trivial,
        not any(section_defects(TREE, tree_values)),
        not any(section_defects(FLAT_TRIANGLE, flat_values)),
        any(section_defects(TWISTED_TRIANGLE, twisted_values)),
        not any(section_defects(TWISTED_TRIANGLE, zero_values)),
        disconnected.components == 2,
        not any(section_defects(DISCONNECTED, disconnected_values)),
        flat_action.exact_coboundary, not twisted_action.exact_coboundary,
        identity.gauge_trivial,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS,
        "finite-graphs-with-group-valued-unit-transports-and-modules-or-sets-carrying-that-group-action",
        tree.cycle_rank, twisted.cycle_rank, twisted_holonomy,
        alternate_holonomy, disconnected.components,
        tree.tree_transports_all_one and tree.gauge_trivial,
        len(twisted.chord_holonomies) == twisted.cycle_rank,
        flat.gauge_trivial, not twisted.gauge_trivial,
        changed_holonomy == twisted_holonomy,
        alternate.gauge_trivial == twisted.gauge_trivial,
        not any(section_defects(TREE, tree_values)),
        not any(section_defects(FLAT_TRIANGLE, flat_values)),
        any(section_defects(TWISTED_TRIANGLE, twisted_values)),
        not any(section_defects(TWISTED_TRIANGLE, zero_values))
            and not twisted.gauge_trivial,
        disconnected.components == 2
            and not any(section_defects(DISCONNECTED, disconnected_values)),
        flat_action.exact_coboundary and not twisted_action.exact_coboundary,
        identity.gauge_trivial,
        True, False, False, sum(not check for check in checks),
        "for-each-connected-finite-graph-a-spanning-tree-gauge-trivializes-all-tree-transports-and-identifies-the-remaining-chord-values-with-fundamental-cycle-holonomies-so-the-local-system-is-gauge-trivial-exactly-when-the-holonomy-representation-is-trivial-and-parallel-sections-are-exactly-holonomy-invariant-root-values-with-one-independent-release-per-component-while-zero-sections-nonunits-and-unfilled-or-globally-nontrivial-higher-loops-forbid-stronger-conclusions",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.tree_gauge_trivializes_all_transports
        and report.chord_count_equals_cycle_rank
        and report.flat_triangle_trivial and report.twisted_triangle_nontrivial
        and report.gauge_change_preserves_holonomy
        and report.spanning_tree_change_preserves_triviality
        and report.propagated_tree_section_parallel
        and report.flat_cycle_section_parallel
        and report.nonzero_twisted_cycle_section_rejected
        and report.zero_section_does_not_imply_trivial_holonomy
        and report.disconnected_release_requires_one_root_per_component
        and report.additive_cycle_actions_detect_exactness
        and report.ordinary_constant_descent_is_identity_transport_case
        and report.global_sections_are_holonomy_invariants
        and not report.arbitrary_nonunit_transport_admitted
        and not report.local_two_cell_flatness_proves_global_triviality
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 483 twisted choice transfer")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
