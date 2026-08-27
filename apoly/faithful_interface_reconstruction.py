"""Work 155: cross-sector faithful common-interface reconstruction.

Three genuinely distinct sectors satisfy the same literal hypotheses.  Each
has three finite representations mapping bijectively to one retained semantic
interface.  The unique interface-commuting adapters therefore form a canonical
thin groupoid on the released finite fiber and preserve and reflect every
relation defined on that interface.

The analytic root charts, F3 factor graphs, and Work-137 tree paths are the
positive instances.  Colored-P4 forgetting, coefficient projections, erased
root chart labels, the raw-fresh factor view, and sink-only path summaries are
sharp nonfaithful controls.  This is a theorem schema shared across sectors,
not an arrow or ontology identifying those sectors.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
from itertools import product
import json
from pathlib import Path
from typing import Callable

from . import colored_p4_tower as w149
from . import root_eml_branch_cover as w150
from . import factor_graph_adapter as w151
from . import coefficient_micro_adapter as w152
from . import branching_reconstruction as w153
from . import composed_adapter_atlas as w154


__all__ = [
    "WORK155_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "PositiveSector", "InterfacePoint", "FaithfulRepresentation",
    "CanonicalAdapter", "AdapterFamilyScreen", "ArrangementTransportScreen",
    "CrossSectorInstance", "HypothesisControl",
    "Work155FaithfulInterfaceReconstructionReport", "SOURCE_PINS",
    "build_work155_faithful_interface_reconstruction_report",
    "verify_work155_faithful_interface_reconstruction_report",
    "focused_attacks", "self_check",
]


WORK155_IDENTIFIER = "Coh_poly/work155-faithful-interface-reconstruction/v1"
EXPECTED_REPORT_DIGEST = "99cbdc33783fc227ce5c2b9812e0f82828ae8cc919559ebd2b7e96da82c7640a"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str


SOURCE_PINS = (
    ArtifactPin(
        149, "apoly/colored_p4_tower.py",
        "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3",
        "Coh_poly/work149-colored-p4-tower/v1",
        "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3",
    ),
    ArtifactPin(
        150, "apoly/root_eml_branch_cover.py",
        "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
        "Coh_poly/work150-root-eml-branch-cover/v1",
        "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15",
    ),
    ArtifactPin(
        151, "apoly/factor_graph_adapter.py",
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
        "Coh_poly/work151-factor-graph-adapter/v1",
        "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83",
    ),
    ArtifactPin(
        152, "apoly/coefficient_micro_adapter.py",
        "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9",
        "Coh_poly/work152-coefficient-micro-adapter/v1",
        "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0",
    ),
    ArtifactPin(
        153, "apoly/branching_reconstruction.py",
        "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e",
        "Coh_poly/work153-branching-reconstruction/v1",
        "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd",
    ),
    ArtifactPin(
        154, "apoly/composed_adapter_atlas.py",
        "51b332b6a194cf9933411538908c0e29cf496dceabfeb706e7ffda0d216db8eb",
        "Coh_poly/work154-composed-adapter-atlas/v1",
        "99db8cce85583467ce68a8791b61a68b8265c7219085448cad8273f9f6f1df36",
    ),
)


class PositiveSector(str, Enum):
    ROOT = "root-local-branch"
    FACTOR = "F3-factor-graph"
    BRANCHING = "Work137-tree-path"


@dataclass(frozen=True, slots=True)
class InterfacePoint:
    identifier: str
    coordinates: tuple[str, ...]
    coordinate_schema: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class FaithfulRepresentation:
    identifier: str
    sector: PositiveSector
    representation_kind: str
    source_points: tuple[str, ...]
    interface_points: tuple[InterfacePoint, ...]
    map_table: tuple[tuple[str, str], ...]
    source_count: int
    interface_count: int
    image_count: int
    fiber_census: tuple[tuple[int, int], ...]
    total_function: bool
    injective: bool
    surjective: bool
    bijective: bool
    domain: str
    branch_or_label_policy: str
    evidence_digests: tuple[str, ...]
    global_unrestricted_scope_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CanonicalAdapter:
    identifier: str
    sector: PositiveSector
    source_representation: str
    target_representation: str
    common_interface_count: int
    map_table: tuple[tuple[str, str], ...]
    map_count: int
    interface_commutation_checks: int
    interface_commutation_failures: int
    target_fiber_choice_checks: int
    alternative_choice_count: int
    unique_interface_commuting_map: bool
    injective: bool
    surjective: bool
    bijective: bool
    identity_adapter: bool
    inverse_adapter_identifier: str
    exact_on_released_fiber: bool
    global_representation_equivalence_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class AdapterFamilyScreen:
    identifier: str
    sector: PositiveSector
    representation_identifiers: tuple[str, str, str]
    representation_count: int
    canonical_adapter_count: int
    identity_adapter_count: int
    identity_point_checks: int
    identity_failures: int
    inverse_pair_checks: int
    inverse_point_checks: int
    inverse_failures: int
    composition_triple_count: int
    composition_point_checks: int
    composition_failures: int
    all_adapters_unique: bool
    all_adapters_bijective: bool
    identities_exact: bool
    inverses_exact: bool
    composition_exact: bool
    canonical_thin_groupoid_on_released_fiber: bool
    global_groupoid_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class ArrangementTransportScreen:
    identifier: str
    sector: PositiveSector
    interface_relation_names: tuple[str, ...]
    relation_count: int
    adapter_count: int
    ordered_interface_pair_count: int
    preservation_reflection_checks: int
    preservation_reflection_failures: int
    every_relation_defined_on_common_interface: bool
    every_relation_preserved: bool
    every_relation_reflected: bool
    relation_ontology_shared_across_sectors: bool
    digest: str


@dataclass(frozen=True, slots=True)
class CrossSectorInstance:
    identifier: str
    sector: PositiveSector
    representation_count: int
    interface_count: int
    every_map_total: bool
    every_map_bijective: bool
    common_interface_literal: bool
    domains_and_labels_retained: bool
    arrangements_factor_through_interface: bool
    same_literal_hypotheses_satisfied: bool
    adapter_family: AdapterFamilyScreen
    arrangement_transport: ArrangementTransportScreen
    global_sector_identification_claimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class HypothesisControl:
    identifier: str
    source_sector: str
    proposed_map: str
    source_size_or_rank: int
    target_size_or_rank: int
    image_size_or_rank: int
    kernel_size_or_rank: int
    injective: bool
    surjective: bool
    bijective: bool
    failed_literal_hypothesis: str
    theorem_admitted: bool
    disposition: str
    evidence_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work155FaithfulInterfaceReconstructionReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    theorem_name: str
    theorem_hypotheses: tuple[str, ...]
    theorem_conclusions: tuple[str, ...]
    representations: tuple[FaithfulRepresentation, ...]
    adapters: tuple[CanonicalAdapter, ...]
    instances: tuple[CrossSectorInstance, ...]
    controls: tuple[HypothesisControl, ...]
    positive_sector_count: int
    representation_count: int
    interface_point_count: int
    canonical_adapter_count: int
    composition_triple_count: int
    composition_point_checks: int
    composition_failures: int
    arrangement_relation_count: int
    arrangement_transport_checks: int
    arrangement_transport_failures: int
    control_count: int
    same_literal_theorem_hypotheses_in_distinct_sectors: bool
    arrangement_plus_adapter_theorem_promoted: bool
    cross_sector_arrow_constructed: bool
    global_ontology_claimed: bool
    formal_theorem_names: tuple[str, ...]
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _canonical(value: object) -> object:
    if isinstance(value, Enum):
        return value.value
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


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _pins_valid(pins: object) -> bool:
    return (
        type(pins) is tuple and pins == SOURCE_PINS
        and all(hashlib.sha256((_root() / row.path).read_bytes()).hexdigest()
                == row.sha256 for row in pins)
    )


def _fiber_census(
    interface_ids: tuple[str, ...], map_table: tuple[tuple[str, str], ...],
) -> tuple[tuple[int, int], ...]:
    fibers = Counter(target for _source, target in map_table)
    sizes = Counter(fibers.get(identifier, 0) for identifier in interface_ids)
    return tuple(sorted(sizes.items()))


def _representation(
    identifier: str, sector: PositiveSector, kind: str,
    source_points: tuple[str, ...], interface_points: tuple[InterfacePoint, ...],
    map_table: tuple[tuple[str, str], ...], domain: str, policy: str,
    evidence: tuple[str, ...], *, global_scope: bool = False,
) -> FaithfulRepresentation:
    source_unique = len(set(source_points)) == len(source_points)
    table_sources = tuple(source for source, _target in map_table)
    interface_ids = tuple(row.identifier for row in interface_points)
    targets = tuple(target for _source, target in map_table)
    total = source_unique and len(map_table) == len(source_points) \
        and set(table_sources) == set(source_points) \
        and len(set(table_sources)) == len(table_sources) \
        and set(targets).issubset(interface_ids)
    injective = total and len(set(targets)) == len(targets)
    surjective = total and set(targets) == set(interface_ids)
    return _seal(FaithfulRepresentation(
        identifier, sector, kind, source_points, interface_points, map_table,
        len(source_points), len(interface_points), len(set(targets)),
        _fiber_census(interface_ids, map_table), total, injective, surjective,
        injective and surjective, domain, policy, evidence, global_scope, "",
    ))


def _root_representations(
    report: w150.Work150RootEmlBranchCoverReport,
) -> tuple[FaithfulRepresentation, ...]:
    interface: list[InterfacePoint] = []
    relation: list[tuple[str, str]] = []
    cover: list[tuple[str, str]] = []
    eml: list[tuple[str, str]] = []
    for patch in report.patches:
        patch_name = "minus" if patch.identifier.endswith("U-minus") else "plus"
        for sample in patch.samples:
            for sheet, root in enumerate((sample.branch_zero, sample.branch_one)):
                target = (f"root/interface/{patch_name}/{sample.identifier}/"
                          f"a{root.amplitude}/p{root.phase_mod8}")
                interface.append(_seal(InterfacePoint(
                    target,
                    (patch_name, sample.identifier, str(root.amplitude),
                     str(root.phase_mod8)),
                    ("patch", "base-sample", "root-amplitude", "root-phase-mod8"),
                    "",
                )))
                relation.append((f"root/relation/{patch_name}/{sample.identifier}/y{sheet}", target))
                cover.append((f"root/cover/{patch_name}/{sample.identifier}/s{sheet}", target))
                eml.append((f"root/eml/{patch_name}/{sample.identifier}/m{sheet}", target))
    points = tuple(interface)
    evidence = tuple(row.digest for row in report.patch_maps)
    domain = "finite samples in named U_minus and U_plus logarithm patches"
    return (
        _representation(
            "work155/root/relation", PositiveSector.ROOT, "algebraic relation roots",
            tuple(source for source, _target in relation), points, tuple(relation),
            domain, "patch label and root branch retained", evidence,
        ),
        _representation(
            "work155/root/cover", PositiveSector.ROOT, "two-sheet cover records",
            tuple(source for source, _target in cover), points, tuple(cover),
            domain, "patch label and sheet retained", evidence,
        ),
        _representation(
            "work155/root/eml", PositiveSector.ROOT, "local EML macro records",
            tuple(source for source, _target in eml), points, tuple(eml),
            domain, "named Log patch and sheet retained", evidence,
        ),
    )


def _factor_representations(
    report: w151.Work151FactorGraphAdapterReport,
) -> tuple[FaithfulRepresentation, ...]:
    wanted = (
        "work151/view/factored",
        "work151/view/distributed-shared",
        "work151/view/explicit-copy",
    )
    view_map = {row.identifier: row for row in report.views}
    common = tuple(sorted(report.common_boundary_support))
    interface = tuple(_seal(InterfacePoint(
        "factor/interface/" + "/".join(map(str, boundary)),
        tuple(map(str, boundary)), ("x", "y", "z", "output"), "",
    )) for boundary in common)
    target_by_boundary = {
        tuple(map(int, row.coordinates)): row.identifier for row in interface
    }
    results = []
    kinds = ("factored relation assignments", "distributed shared assignments",
             "explicit-copy assignments")
    for identifier, kind in zip(wanted, kinds, strict=True):
        view = view_map[identifier]
        indices = tuple(view.assignment_fields.index(field)
                        for field in view.boundary_ports)
        table = []
        for position, assignment in enumerate(view.solution_assignments):
            boundary = tuple(assignment[index] for index in indices)
            source = f"factor/{identifier.rsplit('/', 1)[-1]}/{position}/" \
                + "/".join(map(str, assignment))
            table.append((source, target_by_boundary[boundary]))
        results.append(_representation(
            "work155/" + identifier.removeprefix("work151/view/"),
            PositiveSector.FACTOR, kind,
            tuple(source for source, _target in table), interface, tuple(table),
            "complete F3 solution fixture",
            "four boundary ports retained; internal witness unique",
            (view.digest,), global_scope=True,
        ))
    return tuple(results)


def _branch_representations(
    report: w153.Work153BranchingReconstructionReport,
) -> tuple[FaithfulRepresentation, ...]:
    records = report.work137_adapter.endpoint_records
    interface = tuple(_seal(InterfacePoint(
        "branch/interface/" + ">".join(row.source_path), row.source_path,
        tuple(f"vertex-{index}" for index in range(len(row.source_path))), "",
    )) for row in records)
    path_table = tuple((f"branch/path/{index}/" + ">".join(row.source_path),
                        interface[index].identifier)
                       for index, row in enumerate(records))
    terminal_table = tuple((f"branch/terminals/{index}/" + ">".join(row.terminal_signature),
                            interface[index].identifier)
                           for index, row in enumerate(records))
    hull_table = tuple((f"branch/hull/{index}/" + ">".join(row.reconstructed_path),
                        interface[index].identifier)
                       for index, row in enumerate(records))
    evidence = (report.work137_adapter.digest, report.finite_screen.digest)
    domain = "eight Work137 path words in the positive underlying-tree scope"
    return (
        _representation(
            "work155/branch/path", PositiveSector.BRANCHING, "labelled path words",
            tuple(source for source, _target in path_table), interface, path_table,
            domain, "full ordered path retained", evidence,
        ),
        _representation(
            "work155/branch/terminals", PositiveSector.BRANCHING,
            "complete intrinsic endpoint signatures",
            tuple(source for source, _target in terminal_table), interface,
            terminal_table, domain, "singleton convention and endpoint order retained",
            evidence,
        ),
        _representation(
            "work155/branch/hull", PositiveSector.BRANCHING,
            "unique-path hull words",
            tuple(source for source, _target in hull_table), interface, hull_table,
            domain, "underlying tree and path order retained", evidence,
        ),
    )


def _canonical_adapters(
    representations: tuple[FaithfulRepresentation, ...],
) -> tuple[CanonicalAdapter, ...]:
    rows = []
    for left, right in product(representations, repeat=2):
        if left.sector != right.sector:
            continue
        left_map = dict(left.map_table)
        right_inverse = {target: source for source, target in right.map_table}
        table = tuple((source, right_inverse[left_map[source]])
                      for source in left.source_points)
        right_map = dict(right.map_table)
        failures = sum(right_map[target] != left_map[source]
                       for source, target in table)
        targets = tuple(target for _source, target in table)
        rows.append(_seal(CanonicalAdapter(
            f"work155/adapter/{left.identifier.removeprefix('work155/')}-to-"
            f"{right.identifier.removeprefix('work155/')}",
            left.sector, left.identifier, right.identifier, left.interface_count,
            table, len(table), len(table), failures, len(table), 0,
            failures == 0 and right.injective,
            len(set(targets)) == len(targets),
            set(targets) == set(right.source_points),
            len(set(targets)) == len(targets)
                and set(targets) == set(right.source_points),
            left.identifier == right.identifier and all(source == target
                                                        for source, target in table),
            f"work155/adapter/{right.identifier.removeprefix('work155/')}-to-"
            f"{left.identifier.removeprefix('work155/')}",
            failures == 0, False, "",
        )))
    return tuple(rows)


def _adapter_family(
    sector: PositiveSector, representations: tuple[FaithfulRepresentation, ...],
    adapters: tuple[CanonicalAdapter, ...],
) -> AdapterFamilyScreen:
    reps = tuple(row for row in representations if row.sector == sector)
    rows = tuple(row for row in adapters if row.sector == sector)
    rep_map = {row.identifier: row for row in reps}
    adapter_map = {(row.source_representation, row.target_representation): row
                   for row in rows}
    identity_checks = identity_failures = 0
    inverse_pair_checks = inverse_checks = inverse_failures = 0
    for row in rows:
        table = dict(row.map_table)
        if row.source_representation == row.target_representation:
            for source in rep_map[row.source_representation].source_points:
                identity_checks += 1
                identity_failures += int(table[source] != source)
        inverse = dict(adapter_map[(row.target_representation,
                                    row.source_representation)].map_table)
        inverse_pair_checks += 1
        for source in rep_map[row.source_representation].source_points:
            inverse_checks += 1
            inverse_failures += int(inverse[table[source]] != source)
    triple_count = composition_checks = composition_failures = 0
    for first_rep, middle_rep, target_rep in product(reps, repeat=3):
        triple_count += 1
        first = dict(adapter_map[(first_rep.identifier, middle_rep.identifier)].map_table)
        second = dict(adapter_map[(middle_rep.identifier, target_rep.identifier)].map_table)
        direct = dict(adapter_map[(first_rep.identifier, target_rep.identifier)].map_table)
        for source in first_rep.source_points:
            composition_checks += 1
            composition_failures += int(second[first[source]] != direct[source])
    return _seal(AdapterFamilyScreen(
        f"work155/family/{sector.value}", sector,
        tuple(row.identifier for row in reps), len(reps), len(rows),
        sum(row.identity_adapter for row in rows), identity_checks,
        identity_failures, inverse_pair_checks, inverse_checks, inverse_failures,
        triple_count, composition_checks, composition_failures,
        all(row.unique_interface_commuting_map for row in rows),
        all(row.bijective for row in rows), identity_failures == 0,
        inverse_failures == 0, composition_failures == 0,
        len(reps) == 3 and len(rows) == 9 and identity_failures == 0
            and inverse_failures == 0 and composition_failures == 0,
        False, "",
    ))


def _relation_definitions(
    sector: PositiveSector,
) -> tuple[tuple[str, Callable[[tuple[str, ...], tuple[str, ...]], bool]], ...]:
    if sector == PositiveSector.ROOT:
        return (
            ("same named patch", lambda left, right: left[0] == right[0]),
            ("same base sample", lambda left, right: left[1] == right[1]),
            ("same root amplitude", lambda left, right: left[2] == right[2]),
            ("deck partners", lambda left, right:
             left[:3] == right[:3]
             and (int(left[3]) - int(right[3])) % 8 == 4),
        )
    if sector == PositiveSector.FACTOR:
        return (
            ("equal boundary", lambda left, right: left == right),
            ("same x", lambda left, right: left[0] == right[0]),
            ("same input triple", lambda left, right: left[:3] == right[:3]),
            ("same output", lambda left, right: left[3] == right[3]),
            ("Hamming distance one", lambda left, right:
             sum(a != b for a, b in zip(left, right, strict=True)) == 1),
        )
    return (
        ("same initial vertex", lambda left, right: left[0] == right[0]),
        ("same terminal vertex", lambda left, right: left[-1] == right[-1]),
        ("vertex overlap", lambda left, right: bool(set(left) & set(right))),
        ("comparable vertex support", lambda left, right:
         set(left).issubset(right) or set(right).issubset(left)),
    )


def _arrangement_transport(
    sector: PositiveSector, representations: tuple[FaithfulRepresentation, ...],
    adapters: tuple[CanonicalAdapter, ...],
) -> ArrangementTransportScreen:
    reps = {row.identifier: row for row in representations if row.sector == sector}
    rows = tuple(row for row in adapters if row.sector == sector)
    relations = _relation_definitions(sector)
    interface = {row.identifier: row.coordinates
                 for row in next(iter(reps.values())).interface_points}
    checks = failures = 0
    for adapter in rows:
        left = reps[adapter.source_representation]
        right = reps[adapter.target_representation]
        left_q = dict(left.map_table)
        right_q = dict(right.map_table)
        mapping = dict(adapter.map_table)
        for source_left, source_right in product(left.source_points, repeat=2):
            before_left = interface[left_q[source_left]]
            before_right = interface[left_q[source_right]]
            after_left = interface[right_q[mapping[source_left]]]
            after_right = interface[right_q[mapping[source_right]]]
            for _name, relation in relations:
                checks += 1
                failures += int(
                    relation(before_left, before_right)
                    != relation(after_left, after_right)
                )
    interface_count = next(iter(reps.values())).interface_count
    return _seal(ArrangementTransportScreen(
        f"work155/arrangement/{sector.value}", sector,
        tuple(name for name, _relation in relations), len(relations), len(rows),
        interface_count ** 2, checks, failures, True, failures == 0,
        failures == 0, False, "",
    ))


def _instances(
    representations: tuple[FaithfulRepresentation, ...],
    adapters: tuple[CanonicalAdapter, ...],
) -> tuple[CrossSectorInstance, ...]:
    rows = []
    for sector in PositiveSector:
        reps = tuple(row for row in representations if row.sector == sector)
        family = _adapter_family(sector, representations, adapters)
        arrangement = _arrangement_transport(sector, representations, adapters)
        interface_ids = tuple(tuple(point.identifier for point in row.interface_points)
                              for row in reps)
        literal = (
            len(reps) == 3 and all(row.total_function and row.bijective for row in reps)
            and len(set(interface_ids)) == 1
            and arrangement.every_relation_defined_on_common_interface
        )
        rows.append(_seal(CrossSectorInstance(
            f"work155/instance/{sector.value}", sector, len(reps),
            reps[0].interface_count, all(row.total_function for row in reps),
            all(row.bijective for row in reps), len(set(interface_ids)) == 1,
            all(row.domain and row.branch_or_label_policy for row in reps),
            arrangement.every_relation_defined_on_common_interface, literal,
            family, arrangement, False, "",
        )))
    return tuple(rows)


def _controls(
    p4: w149.Work149ColoredP4TowerReport,
    root_reps: tuple[FaithfulRepresentation, ...],
    factor: w151.Work151FactorGraphAdapterReport,
    coefficient: w152.Work152CoefficientMicroAdapterReport,
    branching: w153.Work153BranchingReconstructionReport,
) -> tuple[HypothesisControl, ...]:
    degree_one = p4.fine_to_coarse.degree_maps[1]
    root_targets_erased = []
    for point in root_reps[0].interface_points:
        root_targets_erased.append(point.coordinates[1:])
    root_unique = len(set(root_targets_erased))
    sinks = tuple(row.source_path[-1]
                  for row in branching.work137_adapter.endpoint_records)
    return tuple(_seal(row) for row in (
        HypothesisControl(
            "work155/control/P4-fine-coarse", "colored P4",
            "degree-one fine-to-coarse forgetting", degree_one.source_rank,
            degree_one.target_rank, degree_one.matrix_rank,
            degree_one.source_rank - degree_one.matrix_rank,
            degree_one.injective, degree_one.surjective,
            degree_one.injective and degree_one.surjective,
            "interface map bijective", False,
            "surjective forgetting has a rank-ten kernel, so the interface does not reconstruct the fine representative",
            p4.fine_to_coarse.digest, "",
        ),
        HypothesisControl(
            "work155/control/root-erased-patch-label", "root local branches",
            "erase U_minus/U_plus chart labels", len(root_targets_erased),
            root_unique, root_unique, len(root_targets_erased) - root_unique,
            root_unique == len(root_targets_erased), True,
            root_unique == len(root_targets_erased),
            "domains and branch labels retained", False,
            "four overlap records collide when the chart label is erased",
            root_reps[0].digest, "",
        ),
        HypothesisControl(
            "work155/control/factor-raw-fresh", "factor graph",
            "raw fresh occurrences to four-port named-variable boundary",
            factor.fresh_fiber.raw_fresh_rank,
            factor.fresh_fiber.diagonal_rank,
            factor.fresh_fiber.diagonal_rank,
            factor.fresh_fiber.diagonal_inclusion_cokernel_rank,
            False, True, False, "interface map bijective", False,
            "the raw 81 assignments collapse to 27 named-variable traces; the exact faithful fiber is the diagonal",
            factor.fresh_fiber.digest, "",
        ),
        HypothesisControl(
            "work155/control/work2-projection", "Work2 coefficients",
            coefficient.work2_homomorphism.formula,
            coefficient.work2_homomorphism.finite_source_panel_size,
            coefficient.work2_homomorphism.residue_image_size,
            coefficient.work2_homomorphism.residue_image_size,
            coefficient.work2_homomorphism.residue_kernel_size,
            False, True, False, "interface map bijective", False,
            "the useful nonzero projection deliberately forgets seven other elements in each residue fiber census",
            coefficient.work2_homomorphism.digest, "",
        ),
        HypothesisControl(
            "work155/control/current-projection", "current coefficients",
            coefficient.current_homomorphism.formula, 8,
            coefficient.current_homomorphism.residue_image_size,
            coefficient.current_homomorphism.residue_image_size,
            coefficient.current_homomorphism.residue_kernel_size,
            False, True, False, "interface map bijective", False,
            "the parity projection is structurally compatible but not faithful",
            coefficient.current_homomorphism.digest, "",
        ),
        HypothesisControl(
            "work155/control/branch-sink-only", "tree path",
            "retain only the terminal/global-sink vertex", len(sinks),
            len(set(sinks)), len(set(sinks)), len(sinks) - len(set(sinks)),
            len(set(sinks)) == len(sinks), True, len(set(sinks)) == len(sinks),
            "interface map bijective", False,
            "different path words share their final vertex; complete endpoint signatures are required",
            branching.work137_adapter.digest, "",
        ),
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work155FaithfulInterfaceReconstructionReport:
    p4 = w149.build_work149_colored_p4_tower_report()
    root = w150.build_work150_root_eml_branch_cover_report()
    factor = w151.build_work151_factor_graph_adapter_report()
    coefficient = w152.build_work152_coefficient_micro_adapter_report()
    branching = w153.build_work153_branching_reconstruction_report()
    atlas = w154.build_work154_composed_adapter_atlas_report()
    if not atlas.finite_typed_atlas_constructed:
        raise AssertionError("Work154 atlas prerequisite missing")
    root_reps = _root_representations(root)
    representations = root_reps + _factor_representations(factor) \
        + _branch_representations(branching)
    adapters = _canonical_adapters(representations)
    instances = _instances(representations, adapters)
    controls = _controls(p4, root_reps, factor, coefficient, branching)
    return _seal(Work155FaithfulInterfaceReconstructionReport(
        WORK155_IDENTIFIER, SOURCE_PINS,
        "Faithful common-interface reconstruction and arrangement-transport theorem",
        (
            "representations A and B carry total maps q_A:A->S and q_B:B->S to the same retained interface S",
            "both interface maps are bijections on the declared released fiber",
            "domain, branch, and representation labels needed to state the maps are retained",
            "the arrangement relation under consideration is defined on S and pulled back along the interface maps",
        ),
        (
            "there is a unique adapter f:A->B satisfying q_B o f = q_A",
            "the adapter is bijective and its inverse is the canonical adapter B->A",
            "canonical adapters through any third faithful representation compose exactly and associatively",
            "every interface-defined arrangement relation is preserved and reflected",
        ),
        representations, adapters, instances, controls, len(instances),
        len(representations), sum(row.interface_count for row in instances),
        len(adapters), sum(row.adapter_family.composition_triple_count for row in instances),
        sum(row.adapter_family.composition_point_checks for row in instances),
        sum(row.adapter_family.composition_failures for row in instances),
        sum(row.arrangement_transport.relation_count for row in instances),
        sum(row.arrangement_transport.preservation_reflection_checks for row in instances),
        sum(row.arrangement_transport.preservation_reflection_failures for row in instances),
        len(controls), len(instances) >= 2
            and all(row.same_literal_hypotheses_satisfied for row in instances),
        len(instances) >= 2
            and all(row.same_literal_hypotheses_satisfied for row in instances),
        False, False,
        (
            "EnvLean.FaithfulInterfaceReconstruction.canonicalAdapter_commutes",
            "EnvLean.FaithfulInterfaceReconstruction.canonicalAdapter_unique",
            "EnvLean.FaithfulInterfaceReconstruction.canonicalAdapter_bijective",
            "EnvLean.FaithfulInterfaceReconstruction.canonicalAdapter_comp",
            "EnvLean.FaithfulInterfaceReconstruction.interfaceRelation_preserved_reflected",
        ),
        (
            "bijective maps to a retained common interface determine a unique bijective interface-commuting adapter",
            "canonical adapters between any three faithful representations compose exactly on the released fiber",
            "every relation defined on the common interface is preserved and reflected by the canonical adapter",
            "the same literal hypotheses hold in analytic root charts, finite factor graphs, and tree-path reconstruction",
            "the three positive finite instances contain 27 canonical adapters, 81 exact composition triples, and 46773 arrangement checks",
        ),
        (
            "no arrow, equality, or ontology is constructed between the three positive sectors",
            "the theorem applies only on the released fibers and with the stated domains, branches, and labels retained",
            "a surjective but noninjective forgetting or projection map does not satisfy the theorem",
            "colored-P4 forgetting remains useful for connecting obstructions despite failing faithful reconstruction",
            "the Work2/current coefficient cospan remains useful despite both projections failing injectivity",
            "raw fresh factor assignments require diagonal restriction before faithful common-interface reconstruction",
            "sink-only tree summaries and root charts with erased labels remain nonfaithful",
            "canonical equality of maps supplies no semantic higher cell or global representation groupoid",
        ), "",
    ))


def build_work155_faithful_interface_reconstruction_report(
) -> Work155FaithfulInterfaceReconstructionReport:
    report = _assemble()
    if not verify_work155_faithful_interface_reconstruction_report(
        report, replay_sources=False, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work155 faithful-interface report")
    return report


def verify_work155_faithful_interface_reconstruction_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work155FaithfulInterfaceReconstructionReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK155_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not _pins_valid(report.source_pins):
            return False
        if not (
            len(report.theorem_hypotheses) == 4
            and len(report.theorem_conclusions) == 4
            and report.positive_sector_count == 3
            and report.representation_count == len(report.representations) == 9
            and report.interface_point_count == 18 + 27 + 8 == 53
            and Counter(row.sector for row in report.representations) == {
                PositiveSector.ROOT: 3, PositiveSector.FACTOR: 3,
                PositiveSector.BRANCHING: 3,
            }
            and all(row.total_function and row.injective and row.surjective
                    and row.bijective and row.source_count == row.interface_count
                    and row.image_count == row.interface_count
                    and row.fiber_census == ((1, row.interface_count),)
                    and not row.global_unrestricted_scope_claimed
                    for row in report.representations
                    if row.sector != PositiveSector.FACTOR)
            and all(row.total_function and row.bijective
                    for row in report.representations
                    if row.sector == PositiveSector.FACTOR)
        ):
            return False
        if not (
            report.canonical_adapter_count == len(report.adapters) == 27
            and Counter(row.sector for row in report.adapters) == {
                PositiveSector.ROOT: 9, PositiveSector.FACTOR: 9,
                PositiveSector.BRANCHING: 9,
            }
            and all(row.interface_commutation_failures == 0
                    and row.unique_interface_commuting_map
                    and row.alternative_choice_count == 0
                    and row.injective and row.surjective and row.bijective
                    and row.exact_on_released_fiber
                    and not row.global_representation_equivalence_claimed
                    for row in report.adapters)
            and sum(row.identity_adapter for row in report.adapters) == 9
        ):
            return False
        if not (
            len(report.instances) == 3
            and {row.sector for row in report.instances} == set(PositiveSector)
            and all(row.representation_count == 3 and row.every_map_total
                    and row.every_map_bijective and row.common_interface_literal
                    and row.domains_and_labels_retained
                    and row.arrangements_factor_through_interface
                    and row.same_literal_hypotheses_satisfied
                    and not row.global_sector_identification_claimed
                    for row in report.instances)
            and all(row.adapter_family.canonical_adapter_count == 9
                    and row.adapter_family.identity_adapter_count == 3
                    and row.adapter_family.identity_failures == 0
                    and row.adapter_family.inverse_pair_checks == 9
                    and row.adapter_family.inverse_failures == 0
                    and row.adapter_family.composition_triple_count == 27
                    and row.adapter_family.composition_failures == 0
                    and row.adapter_family.all_adapters_unique
                    and row.adapter_family.all_adapters_bijective
                    and row.adapter_family.canonical_thin_groupoid_on_released_fiber
                    and not row.adapter_family.global_groupoid_claimed
                    for row in report.instances)
        ):
            return False
        if not (
            tuple(row.adapter_family.composition_point_checks for row in report.instances)
                == (486, 729, 216)
            and report.composition_triple_count == 81
            and report.composition_point_checks == 1431
            and report.composition_failures == 0
            and tuple(row.arrangement_transport.relation_count for row in report.instances)
                == (4, 5, 4)
            and tuple(row.arrangement_transport.preservation_reflection_checks
                      for row in report.instances) == (11664, 32805, 2304)
            and report.arrangement_relation_count == 13
            and report.arrangement_transport_checks == 46773
            and report.arrangement_transport_failures == 0
            and all(row.arrangement_transport.every_relation_defined_on_common_interface
                    and row.arrangement_transport.every_relation_preserved
                    and row.arrangement_transport.every_relation_reflected
                    and not row.arrangement_transport.relation_ontology_shared_across_sectors
                    for row in report.instances)
        ):
            return False
        if not (
            report.control_count == len(report.controls) == 6
            and all(not row.injective and row.surjective and not row.bijective
                    and row.failed_literal_hypothesis
                    and not row.theorem_admitted for row in report.controls)
            and tuple(row.kernel_size_or_rank for row in report.controls)
                == (10, 4, 54, 8, 4, 4)
            and report.same_literal_theorem_hypotheses_in_distinct_sectors
            and report.arrangement_plus_adapter_theorem_promoted
            and not report.cross_sector_arrow_constructed
            and not report.global_ontology_claimed
            and len(report.formal_theorem_names) == 5
            and len(report.promoted_claims) == 5
            and len(report.retained_nonclaims) == 8
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work155FaithfulInterfaceReconstructionReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work155_faithful_interface_reconstruction_report()
    candidates = (
        ("erase positive sector", _seal(replace(
            report, positive_sector_count=2, digest=""))),
        ("break faithful representation", _seal(replace(
            report, representations=(_seal(replace(
                report.representations[0], injective=False, bijective=False,
                digest="")),) + report.representations[1:], digest=""))),
        ("invent alternative adapter", _seal(replace(
            report, adapters=(_seal(replace(
                report.adapters[0], alternative_choice_count=1,
                unique_interface_commuting_map=False, digest="")),)
                + report.adapters[1:], digest=""))),
        ("break composition", _seal(replace(
            report, composition_failures=1, digest=""))),
        ("hide arrangement failure", _seal(replace(
            report, arrangement_transport_failures=1, digest=""))),
        ("erase root branch labels", _seal(replace(
            report, instances=(_seal(replace(
                report.instances[0], domains_and_labels_retained=False,
                same_literal_hypotheses_satisfied=False, digest="")),)
                + report.instances[1:], digest=""))),
        ("admit P4 control", _seal(replace(
            report, controls=(_seal(replace(
                report.controls[0], theorem_admitted=True, digest="")),)
                + report.controls[1:], digest=""))),
        ("make coefficient map faithful", _seal(replace(
            report, controls=report.controls[:3] + (_seal(replace(
                report.controls[3], injective=True, bijective=True,
                kernel_size_or_rank=0, digest="")),) + report.controls[4:],
            digest=""))),
        ("construct cross-sector arrow", _seal(replace(
            report, cross_sector_arrow_constructed=True, digest=""))),
        ("merge ontology", _seal(replace(
            report, global_ontology_claimed=True, digest=""))),
        ("promote without repeated hypotheses", _seal(replace(
            report, same_literal_theorem_hypotheses_in_distinct_sectors=False,
            arrangement_plus_adapter_theorem_promoted=True, digest=""))),
        ("invent global representation groupoid", _seal(replace(
            report, instances=report.instances[:1] + (_seal(replace(
                report.instances[1], adapter_family=_seal(replace(
                    report.instances[1].adapter_family,
                    global_groupoid_claimed=True, digest="")), digest="")),)
                + report.instances[2:], digest=""))),
    )
    return tuple((label, not verify_work155_faithful_interface_reconstruction_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(
    *, replay_sources: bool = True,
) -> Work155FaithfulInterfaceReconstructionReport:
    report = build_work155_faithful_interface_reconstruction_report()
    if not verify_work155_faithful_interface_reconstruction_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work155 report verification failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work155 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("positive-sectors", built.positive_sector_count)
    print("canonical-adapters", built.canonical_adapter_count)
    print("composition-checks", built.composition_point_checks)
    print("arrangement-checks", built.arrangement_transport_checks)
    print("focused-attacks", len(focused_attacks(built)))
