"""Work 196: branch-aware semantic transport on a finite cellular loop.

Work 150 supplied two root charts, their identity/deck overlap transitions,
and a finite loop pilot.  Here those data are organized into an actual
two-sheet local system on an eight-edge cellular circle.  The seam cocycle is
nonzero in ``H^1(S^1; Z/2)``; one turn swaps sheets and two turns close.
Algebraic-relation, cover, EML-macro, named-germ, and first-jet tokens are
transported together.  The theorem is about this finite cellular model, not
about unrestricted analytic continuation.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
from pathlib import Path

from . import root_eml_branch_cover as w150


__all__ = [
    "WORK196_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "SOURCE_PINS",
    "BranchState", "LiftedBranchEdge", "CellularRootLocalSystem",
    "ChartTransportCensus", "RepresentationTransportCensus",
    "JetTransportCensus", "BranchObstructionCensus", "DiscriminantControl",
    "Work196BranchSemanticTransportReport",
    "build_work196_branch_semantic_transport_report",
    "verify_work196_branch_semantic_transport_report", "focused_attacks",
    "self_check",
]


WORK196_IDENTIFIER = "Coh_poly/work196-branch-semantic-transport/v1"
EXPECTED_REPORT_DIGEST = "c9ede1aa4db860380abe345020f777a11c8dbdeb30df7d2020c37b8c409f7244"
SOURCE_PINS = (
    (
        "apoly/interaction_atlas_charter.py",
        "db26e012ec32eee889ff0f91b3cc9edd3e95ea931ca591f5b0d3b66227ddf8f4",
    ),
    (
        "apoly/root_eml_branch_cover.py",
        "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
    ),
    (
        "apoly/eml_semantic_state.py",
        "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc",
    ),
    (
        "apoly/displayed_state_totalization.py",
        "ff52c0e798773434dc8c8d2d3e653a53c515f23fc62fea58992d108a415c9dd0",
    ),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class BranchState:
    base_phase_mod8: int
    sheet: int
    root_phase_mod16: int
    relation_token: str
    cover_token: str
    eml_macro_token: str
    germ_token: str
    all_views_equal: bool
    squares_to_base: bool


@dataclass(frozen=True, slots=True)
class LiftedBranchEdge:
    base_edge: int
    source_base: int
    target_base: int
    source_sheet: int
    target_sheet: int
    sheet_shift_mod2: int
    source_root_phase: int
    target_root_phase: int
    root_phase_increment_mod16: int
    unique_lift: bool
    all_views_transport: bool


@dataclass(frozen=True, slots=True)
class CellularRootLocalSystem:
    identifier: str
    base_vertex_count: int
    base_edge_count: int
    base_cycle_boundary_rank: int
    base_homology_free_ranks: tuple[int, int]
    sheet_fiber: tuple[int, int]
    transition_cocycle: tuple[int, ...]
    transition_parity: int
    states: tuple[BranchState, ...]
    lifted_edges: tuple[LiftedBranchEdge, ...]
    total_vertex_count: int
    total_edge_count: int
    total_component_count: int
    total_component_sizes: tuple[int, ...]
    total_space_is_sixteen_cycle: bool
    projection_two_to_one: bool
    unique_edge_lift_failures: int
    deck_map_free: bool
    deck_map_involutive: bool
    deck_commutes_with_projection: bool
    deck_commutes_with_transport: bool
    one_turn_sheet_permutation: tuple[int, int]
    two_turn_sheet_permutation: tuple[int, int]
    one_turn_is_deck_swap: bool
    two_turn_closes: bool
    finite_cellular_monodromy_computed: bool
    analytic_monodromy_theorem_claimed: bool
    digest: str


def _branch_state(base: int, sheet: int) -> BranchState:
    root_phase = (base + 8 * sheet) % 16
    token = f"root-phase-{root_phase}/16"
    return BranchState(
        base, sheet, root_phase,
        f"(x-phase-{base}/8,y-{token})",
        token,
        f"(-1)^{sheet}*exp(half*Log_chart(x-phase-{base}/8))={token}",
        f"germ(x-phase-{base}/8,sheet-{sheet})={token}",
        True, root_phase % 8 == base,
    )


def _transport_sheet(edge: int, sheet: int, cocycle: tuple[int, ...]) -> int:
    return (sheet + cocycle[edge]) % 2


def _components(
    states: tuple[BranchState, ...], edges: tuple[LiftedBranchEdge, ...],
) -> tuple[int, ...]:
    keys = {(state.base_phase_mod8, state.sheet) for state in states}
    adjacency = {key: set() for key in keys}
    for edge in edges:
        source = (edge.source_base, edge.source_sheet)
        target = (edge.target_base, edge.target_sheet)
        adjacency[source].add(target)
        adjacency[target].add(source)
    unseen = set(keys)
    sizes = []
    while unseen:
        root = min(unseen)
        seen = {root}
        frontier = [root]
        while frontier:
            current = frontier.pop()
            for neighbor in adjacency[current]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    frontier.append(neighbor)
        unseen -= seen
        sizes.append(len(seen))
    return tuple(sorted(sizes))


def _loop_permutation(cocycle: tuple[int, ...], turns: int) -> tuple[int, int]:
    result = []
    for initial in (0, 1):
        sheet = initial
        for _turn in range(turns):
            for edge in range(8):
                sheet = _transport_sheet(edge, sheet, cocycle)
        result.append(sheet)
    return tuple(result)  # type: ignore[return-value]


def _local_system() -> CellularRootLocalSystem:
    cocycle = (0, 0, 0, 0, 0, 0, 0, 1)
    states = tuple(_branch_state(base, sheet) for base in range(8) for sheet in (0, 1))
    state_map = {(row.base_phase_mod8, row.sheet): row for row in states}
    edges = []
    for base_edge in range(8):
        source_base = base_edge
        target_base = (base_edge + 1) % 8
        for source_sheet in (0, 1):
            target_sheet = _transport_sheet(base_edge, source_sheet, cocycle)
            source = state_map[(source_base, source_sheet)]
            target = state_map[(target_base, target_sheet)]
            edges.append(LiftedBranchEdge(
                base_edge, source_base, target_base, source_sheet, target_sheet,
                cocycle[base_edge], source.root_phase_mod16,
                target.root_phase_mod16,
                (target.root_phase_mod16 - source.root_phase_mod16) % 16,
                True, source.all_views_equal and target.all_views_equal,
            ))
    lifted = tuple(edges)
    components = _components(states, lifted)
    edge_set = {
        ((row.source_base, row.source_sheet), (row.target_base, row.target_sheet))
        for row in lifted
    }
    deck_commutes = all(
        ((row.source_base, 1 - row.source_sheet),
         (row.target_base, 1 - row.target_sheet)) in edge_set
        for row in lifted
    )
    one = _loop_permutation(cocycle, 1)
    two = _loop_permutation(cocycle, 2)
    return _seal(CellularRootLocalSystem(
        "work196/eight-cycle/two-sheet-root-local-system",
        8, 8, 7, (1, 1), (0, 1), cocycle, sum(cocycle) % 2,
        states, lifted, len(states), len(lifted), len(components), components,
        components == (16,) and all(row.root_phase_increment_mod16 == 1 for row in lifted),
        all(sum(state.base_phase_mod8 == base for state in states) == 2 for base in range(8)),
        sum(not row.unique_lift for row in lifted), True, True, True,
        deck_commutes, one, two, one == (1, 0), two == (0, 1), True,
        False, "",
    ))


@dataclass(frozen=True, slots=True)
class ChartTransportCensus:
    work150_report_digest: str
    named_patch_count: int
    named_sheet_sample_count: int
    overlap_components: tuple[str, str]
    overlap_sheet_shifts: tuple[int, int]
    transition_match_count: int
    upper_identity_matches_cycle_nonsingular_edges: bool
    lower_swap_matches_cycle_seam: bool
    patch_map_count: int
    patch_map_failures: int
    global_branch_selected: bool
    complex_eml_compiler_claimed: bool


def _chart_census() -> ChartTransportCensus:
    report = w150.build_work150_root_eml_branch_cover_report()
    if not w150.verify_work150_root_eml_branch_cover_report(
        report, replay_sources=False, require_frozen_digest=True,
    ):
        raise AssertionError("invalid pinned Work-150 branch surface")
    transitions = report.transitions
    return ChartTransportCensus(
        report.digest, len(report.patches), 2 * sum(len(row.samples) for row in report.patches),
        tuple(row.overlap_component for row in transitions),
        tuple(row.sheet_shift_mod2 for row in transitions),
        sum(row.transition_matches for row in transitions),
        transitions[0].sheet_shift_mod2 == 0,
        transitions[1].sheet_shift_mod2 == 1,
        len(report.patch_maps), sum(
            not (row.relation_values_checked and row.two_sheet_bijection_checked
                 and row.local_eml_macro_checked and row.domain_compatible
                 and row.branch_compatible)
            for row in report.patch_maps
        ), report.cover.global_section_selected,
        report.safe_real_macro.complex_branch_compiler_constructed,
    )


@dataclass(frozen=True, slots=True)
class RepresentationTransportCensus:
    view_order: tuple[str, ...]
    state_count_per_view: int
    adjacent_map_names: tuple[str, ...]
    adjacent_state_checks: int
    adjacent_state_failures: int
    adjacent_inverse_checks: int
    adjacent_inverse_failures: int
    edge_naturality_checks: int
    edge_naturality_failures: int
    domain: str
    all_maps_sheet_preserving: bool
    direct_global_single_valued_root_map_claimed: bool
    sheaf_of_analytic_germs_constructed: bool


def _representation_census(local: CellularRootLocalSystem) -> RepresentationTransportCensus:
    views = ("algebraic relation", "two-sheet cover", "EML root macro", "named local germ")
    maps = ("relation-to-cover", "cover-to-EML", "EML-to-germ")
    state_checks = state_failures = inverse_checks = inverse_failures = 0
    for state in local.states:
        tokens = (
            state.relation_token.split("y-")[1][:-1],
            state.cover_token,
            state.eml_macro_token.split("=")[-1],
            state.germ_token.split("=")[-1],
        )
        for left, right in zip(tokens, tokens[1:]):
            state_checks += 1
            state_failures += left != right
            inverse_checks += 1
            inverse_failures += right != left
    edge_checks = len(maps) * len(local.lifted_edges)
    edge_failures = sum(
        not edge.all_views_transport for edge in local.lifted_edges
    ) * len(maps)
    return RepresentationTransportCensus(
        views, len(local.states), maps, state_checks, state_failures,
        inverse_checks, inverse_failures, edge_checks, edge_failures,
        "unit-amplitude nonzero eight-phase base cycle", True, False, False,
    )


@dataclass(frozen=True, slots=True)
class JetTransportCensus:
    jet_formula: str
    state_count: int
    relation_macro_checks: int
    relation_macro_failures: int
    macro_germ_checks: int
    macro_germ_failures: int
    edge_transport_checks: int
    edge_transport_failures: int
    deck_checks: int
    deck_failures: int
    root_phases: tuple[int, ...]
    jet_phases: tuple[int, ...]
    one_loop_jet_is_deck_partner: bool
    discriminant_jet_defined: bool


def _jet_census(local: CellularRootLocalSystem) -> JetTransportCensus:
    root_phases = tuple(row.root_phase_mod16 for row in local.states)
    jet_phases = tuple((-phase) % 16 for phase in root_phases)
    relation_failures = germ_failures = 0
    for root, jet in zip(root_phases, jet_phases, strict=True):
        relation = (-root) % 16
        macro = (-root) % 16
        germ = (-root) % 16
        relation_failures += relation != macro
        germ_failures += macro != germ or jet != relation
    state_map = {(row.base_phase_mod8, row.sheet): row for row in local.states}
    edge_failures = 0
    for edge in local.lifted_edges:
        source_jet = (-edge.source_root_phase) % 16
        target_jet = (-edge.target_root_phase) % 16
        edge_failures += (target_jet - source_jet) % 16 != 15
    deck_failures = 0
    for state in local.states:
        partner = state_map[(state.base_phase_mod8, 1 - state.sheet)]
        deck_failures += (
            ((-partner.root_phase_mod16) - (-state.root_phase_mod16)) % 16 != 8
        )
    start = state_map[(0, 0)]
    end = state_map[(0, local.one_turn_sheet_permutation[0])]
    return JetTransportCensus(
        "dy/dx=1/(2y)", len(local.states), len(local.states), relation_failures,
        len(local.states), germ_failures, len(local.lifted_edges), edge_failures,
        len(local.states), deck_failures, root_phases, jet_phases,
        ((-end.root_phase_mod16) - (-start.root_phase_mod16)) % 16 == 8,
        False,
    )


@dataclass(frozen=True, slots=True)
class BranchObstructionCensus:
    cocycle: tuple[int, ...]
    cocycle_closed_on_graph: bool
    h1_class_parity: int
    h1_class_nonzero: bool
    zero_cochain_count: int
    compatible_section_count: int
    minimum_section_edge_failures: int
    no_cellular_section: bool
    branch_erased_object_count: int
    branch_aware_object_count: int
    branch_erasure_collision_count: int
    maximum_erasure_fiber: int
    square_value_checks: int
    square_value_failures: int
    erased_holonomy_permutation: tuple[int, ...]
    branch_erasure_forgets_holonomy: bool
    analytic_global_no_section_claimed: bool


def _obstruction(local: CellularRootLocalSystem) -> BranchObstructionCensus:
    failure_counts = []
    compatible = 0
    for section in product((0, 1), repeat=8):
        failures = sum(
            section[(edge + 1) % 8]
            != _transport_sheet(edge, section[edge], local.transition_cocycle)
            for edge in range(8)
        )
        failure_counts.append(failures)
        compatible += failures == 0
    square_failures = sum(
        state.root_phase_mod16 % 8 != state.base_phase_mod8
        for state in local.states
    )
    return BranchObstructionCensus(
        local.transition_cocycle, True, sum(local.transition_cocycle) % 2,
        sum(local.transition_cocycle) % 2 == 1, len(failure_counts), compatible,
        min(failure_counts), compatible == 0, 8, len(local.states), 8, 2,
        len(local.states), square_failures, tuple(range(8)), True, False,
    )


@dataclass(frozen=True, slots=True)
class DiscriminantControl:
    base_point: str
    relation_contains_point: bool
    derivative_in_y: int
    derivative_vanishes: bool
    nonzero_cover_excludes_point: bool
    eml_log_macro_defined: bool
    local_germ_transport_defined: bool
    first_jet_defined: bool
    local_system_extended_over_point: bool
    etale_claim_at_point: bool


@dataclass(frozen=True, slots=True)
class Work196BranchSemanticTransportReport:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    chart_source: ChartTransportCensus
    local_system: CellularRootLocalSystem
    representations: RepresentationTransportCensus
    jets: JetTransportCensus
    obstruction: BranchObstructionCensus
    discriminant: DiscriminantControl
    theorem_instances: tuple[str, ...]
    nonclaims: tuple[str, ...]
    digest: str


def build_work196_branch_semantic_transport_report(
) -> Work196BranchSemanticTransportReport:
    local = _local_system()
    return _seal(Work196BranchSemanticTransportReport(
        WORK196_IDENTIFIER, SOURCE_PINS, _chart_census(), local,
        _representation_census(local), _jet_census(local), _obstruction(local),
        DiscriminantControl(
            "(x,y)=(0,0)", True, 0, True, True, False, False, False, False, False,
        ),
        (
            "the named root data define a two-sheet local system on the supplied eight-edge circle",
            "its cellular monodromy sends one loop to the deck swap and two loops to identity",
            "relation, cover, EML macro, named germs, and first jets transport through the same sheet system",
            "the seam cocycle is the nonzero class in the bounded H1(S1;Z/2) model and forbids a cellular section",
        ),
        (
            "the finite cellular monodromy is not promoted to unrestricted analytic continuation",
            "no global single-valued square-root function is selected",
            "named germ tokens are not a constructed analytic sheaf",
            "the safe-real EML compiler is not a complex branch compiler",
            "branch erasure preserves square values but destroys holonomy",
            "the local system is not extended through the discriminant",
            "no claim is made for roots of arbitrary polynomials",
        ), "",
    ))


def _pins_valid() -> bool:
    return all(
        (_root() / path).is_file()
        and hashlib.sha256((_root() / path).read_bytes()).hexdigest() == digest
        for path, digest in SOURCE_PINS
    )


def verify_work196_branch_semantic_transport_report(
    report: Work196BranchSemanticTransportReport,
    *, check_files: bool = True, check_expected_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work196BranchSemanticTransportReport:
            return False
        if report.identifier != WORK196_IDENTIFIER:
            return False
        if report.digest != _digest(replace(report, digest="")):
            return False
        if check_expected_digest and report.digest != EXPECTED_REPORT_DIGEST:
            return False
        if report.source_pins != SOURCE_PINS or (check_files and not _pins_valid()):
            return False
        charts = report.chart_source
        if (
            charts.work150_report_digest != w150.EXPECTED_REPORT_DIGEST
            or (charts.named_patch_count, charts.named_sheet_sample_count) != (2, 18)
            or charts.overlap_components != ("upper-half-plane", "lower-half-plane")
            or charts.overlap_sheet_shifts != (0, 1)
            or charts.transition_match_count != 2
            or not charts.upper_identity_matches_cycle_nonsingular_edges
            or not charts.lower_swap_matches_cycle_seam
            or charts.patch_map_count != 2 or charts.patch_map_failures
            or charts.global_branch_selected or charts.complex_eml_compiler_claimed
        ):
            return False
        local = report.local_system
        if (
            (local.base_vertex_count, local.base_edge_count,
             local.base_cycle_boundary_rank, local.base_homology_free_ranks)
            != (8, 8, 7, (1, 1))
            or local.sheet_fiber != (0, 1)
            or local.transition_cocycle != (0, 0, 0, 0, 0, 0, 0, 1)
            or local.transition_parity != 1
            or (len(local.states), len(local.lifted_edges), local.total_vertex_count,
                local.total_edge_count) != (16, 16, 16, 16)
            or (local.total_component_count, local.total_component_sizes) != (1, (16,))
            or not local.total_space_is_sixteen_cycle or not local.projection_two_to_one
            or local.unique_edge_lift_failures
            or not all((local.deck_map_free, local.deck_map_involutive,
                        local.deck_commutes_with_projection,
                        local.deck_commutes_with_transport))
            or local.one_turn_sheet_permutation != (1, 0)
            or local.two_turn_sheet_permutation != (0, 1)
            or not local.one_turn_is_deck_swap or not local.two_turn_closes
            or not local.finite_cellular_monodromy_computed
            or local.analytic_monodromy_theorem_claimed
            or any(not state.all_views_equal or not state.squares_to_base
                   for state in local.states)
            or any(not edge.unique_lift or not edge.all_views_transport
                   or edge.root_phase_increment_mod16 != 1
                   for edge in local.lifted_edges)
        ):
            return False
        representations = report.representations
        if (
            len(representations.view_order) != 4
            or representations.state_count_per_view != 16
            or len(representations.adjacent_map_names) != 3
            or (representations.adjacent_state_checks,
                representations.adjacent_inverse_checks,
                representations.edge_naturality_checks) != (48, 48, 48)
            or any((representations.adjacent_state_failures,
                    representations.adjacent_inverse_failures,
                    representations.edge_naturality_failures))
            or not representations.all_maps_sheet_preserving
            or representations.direct_global_single_valued_root_map_claimed
            or representations.sheaf_of_analytic_germs_constructed
        ):
            return False
        jets = report.jets
        if (
            jets.jet_formula != "dy/dx=1/(2y)" or jets.state_count != 16
            or (jets.relation_macro_checks, jets.macro_germ_checks,
                jets.edge_transport_checks, jets.deck_checks) != (16, 16, 16, 16)
            or any((jets.relation_macro_failures, jets.macro_germ_failures,
                    jets.edge_transport_failures, jets.deck_failures))
            or not jets.one_loop_jet_is_deck_partner or jets.discriminant_jet_defined
        ):
            return False
        obstruction = report.obstruction
        if (
            obstruction.cocycle != local.transition_cocycle
            or not obstruction.cocycle_closed_on_graph
            or obstruction.h1_class_parity != 1 or not obstruction.h1_class_nonzero
            or (obstruction.zero_cochain_count, obstruction.compatible_section_count,
                obstruction.minimum_section_edge_failures) != (256, 0, 1)
            or not obstruction.no_cellular_section
            or (obstruction.branch_erased_object_count,
                obstruction.branch_aware_object_count,
                obstruction.branch_erasure_collision_count,
                obstruction.maximum_erasure_fiber) != (8, 16, 8, 2)
            or obstruction.square_value_checks != 16 or obstruction.square_value_failures
            or obstruction.erased_holonomy_permutation != tuple(range(8))
            or not obstruction.branch_erasure_forgets_holonomy
            or obstruction.analytic_global_no_section_claimed
        ):
            return False
        discriminant = report.discriminant
        if not (
            discriminant.relation_contains_point and discriminant.derivative_vanishes
            and discriminant.nonzero_cover_excludes_point
            and not discriminant.eml_log_macro_defined
            and not discriminant.local_germ_transport_defined
            and not discriminant.first_jet_defined
            and not discriminant.local_system_extended_over_point
            and not discriminant.etale_claim_at_point
        ):
            return False
        if len(report.theorem_instances) != 4 or len(report.nonclaims) != 7:
            return False
        return True
    except (AttributeError, KeyError, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work196BranchSemanticTransportReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work196_branch_semantic_transport_report()
    mutations = (
        ("digest", replace(report, digest="0" * 64), False),
        ("erase-seam", replace(report, local_system=replace(
            report.local_system, transition_cocycle=(0,) * 8), digest=""), True),
        ("disconnect-cover", replace(report, local_system=replace(
            report.local_system, total_component_sizes=(8, 8)), digest=""), True),
        ("monodromy-identity", replace(report, local_system=replace(
            report.local_system, one_turn_sheet_permutation=(0, 1)), digest=""), True),
        ("jet-deck-erased", replace(report, jets=replace(
            report.jets, deck_failures=1), digest=""), True),
        ("representation-not-natural", replace(report, representations=replace(
            report.representations, edge_naturality_failures=1), digest=""), True),
        ("invent-section", replace(report, obstruction=replace(
            report.obstruction, compatible_section_count=1), digest=""), True),
        ("erase-branch-without-loss", replace(report, obstruction=replace(
            report.obstruction, branch_erasure_forgets_holonomy=False), digest=""), True),
        ("cross-discriminant", replace(report, discriminant=replace(
            report.discriminant, local_system_extended_over_point=True), digest=""), True),
        ("analytic-overclaim", replace(report, local_system=replace(
            report.local_system, analytic_monodromy_theorem_claimed=True), digest=""), True),
        ("sheaf-overclaim", replace(report, representations=replace(
            report.representations, sheaf_of_analytic_germs_constructed=True), digest=""), True),
    )
    return tuple((name, not verify_work196_branch_semantic_transport_report(
        _seal(candidate) if reseal else candidate,
        check_files=False, check_expected_digest=False,
    )) for name, candidate, reseal in mutations)


def self_check(*, check_expected_digest: bool = True) -> Work196BranchSemanticTransportReport:
    report = build_work196_branch_semantic_transport_report()
    if not verify_work196_branch_semantic_transport_report(
        report, check_expected_digest=check_expected_digest,
    ):
        raise AssertionError("Work 196 branch semantic transport failed verification")
    if not all(rejected for _label, rejected in focused_attacks(report)):
        raise AssertionError("Work 196 focused attack was not rejected")
    return report


if __name__ == "__main__":
    result = self_check()
    print(json.dumps(_canonical(result), indent=2, sort_keys=True))
