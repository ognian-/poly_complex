"""Work 169 executable charter for witnessed route / cell geometry.

The charter pins the exact evidence from which the new campaign starts.  It
does not enumerate route fibers, construct a staircase subdivision, or infer
state topology from a kernel-pair nerve.  The two primary sectors deliberately
start at different boundaries: occurrence/partition cells already exist,
whereas the factor-normalization cell is still a construction target.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path


__all__ = [
    "WORK169_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin",
    "EvidenceState", "Sector", "ControlKind", "ChainSnapshot",
    "RouteCellProbe", "ControlProbe", "Work169RouteCellCharterReport",
    "SOURCE_PINS", "PRIMARY_PROBES", "CONTROL_PROBES",
    "build_work169_route_cell_charter_report",
    "verify_work169_route_cell_charter_report", "focused_attacks",
    "self_check",
]


WORK169_IDENTIFIER = "Coh_poly/work169-route-cell-charter/v1"
EXPECTED_REPORT_DIGEST = "662a399b9ebd3da52c53a8a32778c42d8641f0a08d531cada230dbd08a6daa34"


@dataclass(frozen=True, slots=True)
class ArtifactPin:
    work: int
    path: str
    sha256: str
    report_identifier: str
    report_digest: str
    role: str


SOURCE_PINS = (
    ArtifactPin(
        136, "apoly/joint_display_work136.py",
        "1e818af7455353cdeae1a1dfc1058cdb22759308010622f0e90c1bab48236c15",
        "Coh_poly/work136-joint-display/v1",
        "8aae3b11a47c68a7397c8a87b540bad46f8385e719b06add16def2e24c63627c",
        "pairwise-versus-joint witness control",
    ),
    ArtifactPin(
        138, "apoly/occurrence_fiber_work138.py",
        "94b1f0b818090aec93b0ec0105d7acaa77c830a788c7eb25e9e87eaaa00a476c",
        "Coh_poly/work138-occurrence-partition-fiber/v1",
        "c439ba43876ebaadf276082b6ee63f6c2c8b2e7002b2c989a29379656089d1fd",
        "occurrence/partition state complexes",
    ),
    ArtifactPin(
        141, "apoly/unit_operation_geometry.py",
        "4f38302a70d6c3be8268cb8bfc7601210a93cc13995f141750398bf743bbfdf5",
        "Coh_poly/work141-unit-operation-geometry/v1",
        "912ae2e88f697697385c6d4c64fe5f0119a67f0586c6c25c57ffcd75c4639402",
        "noncubical, link, metric, and Hodge controls",
    ),
    ArtifactPin(
        144, "apoly/colored_factorization_fibers.py",
        "0500aa629c9d7825b04c8daed1c5f8c3440371e88b213e6070a7e323a7d61951",
        "Coh_poly/work144-colored-factorization-fibers/v1",
        "646848640044ec50d5dfdf2027ba061ce5ee6475e3198e71a4aaabaf7552a505",
        "independent Q4 calibration and coupled-color control",
    ),
    ArtifactPin(
        159, "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f",
        "corrected affine factor coordinate",
    ),
    ArtifactPin(
        160, "apoly/chain_split_obstructions.py",
        "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75",
        "Coh_poly/work160-chain-split-obstructions/v1",
        "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1",
        "colored-P4 chain split and obstruction control",
    ),
    ArtifactPin(
        165, "apoly/virtual_indexed_families.py",
        "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1",
        "Coh_poly/work165-virtual-indexed-families/v1",
        "7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7",
        "symbolic factor Map_N family",
    ),
    ArtifactPin(
        166, "apoly/hdag_typed_transfer.py",
        "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0",
        "Coh_poly/work166-hdag-typed-transfer/v1",
        "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3",
        "HDAG realization/state type boundary",
    ),
    ArtifactPin(
        168, "apoly/faithful_core_fiber_synthesis.py",
        "30b1ffa1f5c769ff5cab92f8393258b896e15ef4cf3b6c0cea0dbc982d276f77",
        "Coh_poly/work168-faithful-core-fiber-synthesis/v1",
        "178c46b4d3670402fdcbae8cbd2670833bb17b288169b2907c81ddde4cdf50b9",
        "immediate Theory-8 synthesis boundary",
    ),
)


class EvidenceState(str, Enum):
    PRESENT = "present-on-frozen-evidence"
    CALIBRATION_ONLY = "present-only-as-adjacent-calibration"
    UNBUILT = "unbuilt-in-work169"
    CONTROL = "negative-control-present"
    NOT_APPLICABLE = "not-applicable-at-declared-type"


class Sector(str, Enum):
    FACTOR = "indexed-affine-factor-normalization"
    OCCURRENCE = "occurrence-partition-forest"


class ControlKind(str, Enum):
    PAIRWISE_NOT_JOINT = "pairwise-witnesses-not-joint"
    NONCUBICAL_FLAG = "noncubical-and-flag-without-cube"
    COUPLED_AXES = "coupled-axes-not-boolean"
    CHAIN_OBSTRUCTION = "degreewise-split-not-chain-split"


@dataclass(frozen=True, slots=True)
class ChainSnapshot:
    identifier: str
    chain_ranks: tuple[int, ...]
    homology: tuple[str, ...]
    max_dimension: int
    literal_for_target_sector: bool
    source_work: int


FACTOR_Q4 = ChainSnapshot(
    "work144/independent-four-axis-q4", (16, 32, 24, 8, 1),
    ("Z", "0", "0", "0", "0"), 4, False, 144,
)

PARTITION_SNAPSHOTS = (
    ChainSnapshot("P1", (1,), ("Z",), 0, True, 138),
    ChainSnapshot("P2", (2, 1), ("Z", "0"), 1, True, 138),
    ChainSnapshot("P3", (5, 6, 3), ("Z", "0", "Z"), 2, True, 138),
    ChainSnapshot("P4", (15, 31, 33, 16), ("Z", "0", "Z/2", "0"),
                  3, True, 138),
)


@dataclass(frozen=True, slots=True)
class RouteCellProbe:
    identifier: str
    sector: Sector
    carrier_type: str
    semantic_release: str
    axis_type: str
    axis_count_bound: int
    chain_snapshots: tuple[ChainSnapshot, ...]
    state_cell_state: EvidenceState
    source_joint_witness_state: EvidenceState
    symbolic_index_state: EvidenceState
    route_occurrence_state: EvidenceState
    endpoint_release_state: EvidenceState
    permutation_route_state: EvidenceState
    formal_cech_state: EvidenceState
    witnessed_comparison_state: EvidenceState
    permutohedron_state: EvidenceState
    staircase_state: EvidenceState
    chain_bridge_state: EvidenceState
    metric_bridge_state: EvidenceState
    hdag_transfer_state: EvidenceState
    exact_existing_evidence: tuple[str, ...]
    missing_obligations: tuple[str, ...]
    next_works: tuple[int, ...]


PRIMARY_PROBES = (
    RouteCellProbe(
        "work169/factor-normalization-route-cell", Sector.FACTOR,
        "indexed families of corrected raw-fresh F3 records",
        "q_fresh^D_N:R_fresh^D_N -> S_named^D_N",
        "independent coordinatewise translations of affine defects to zero",
        4, (FACTOR_Q4,), EvidenceState.CALIBRATION_ONLY,
        EvidenceState.CALIBRATION_ONLY, EvidenceState.PRESENT,
        EvidenceState.UNBUILT, EvidenceState.UNBUILT, EvidenceState.UNBUILT,
        EvidenceState.UNBUILT, EvidenceState.UNBUILT, EvidenceState.UNBUILT,
        EvidenceState.UNBUILT, EvidenceState.UNBUILT, EvidenceState.UNBUILT,
        EvidenceState.NOT_APPLICABLE,
        (
            "R_fresh is affinely equivalent to S_named times F3",
            "the pointwise split is symbolic over every index domain D_N",
            "a separate four-axis source-lifted Q4 has ranks 16,32,24,8,1",
        ),
        (
            "construct rather than assume coordinate-normalization operations",
            "prove each operation preserves the released named trace",
            "enumerate tokenized route fibers and their state faces",
            "separate the Q4 calibration from the new factor carrier",
        ), (170, 172, 177),
    ),
    RouteCellProbe(
        "work169/occurrence-partition-route-cell", Sector.OCCURRENCE,
        "oriented occurrence cells and partition-forest determinant lines",
        "route endpoint/realization over the same typed occurrence cell",
        "pending independent binary occurrence identifications",
        3, PARTITION_SNAPSHOTS, EvidenceState.PRESENT,
        EvidenceState.PRESENT, EvidenceState.UNBUILT,
        EvidenceState.UNBUILT, EvidenceState.UNBUILT, EvidenceState.UNBUILT,
        EvidenceState.UNBUILT, EvidenceState.UNBUILT, EvidenceState.UNBUILT,
        EvidenceState.UNBUILT, EvidenceState.UNBUILT, EvidenceState.UNBUILT,
        EvidenceState.UNBUILT,
        (
            "occurrence and partition-forest chains are signed basis-isomorphic through m=4",
            "every admitted cell has a complete Boolean corner table",
            "P4 has chain ranks 15,31,33,16 and exact H2 equal to Z/2",
        ),
        (
            "construct route occurrences without quotienting equal vertex strings",
            "prove face-compatible axis deletion and orientation signs",
            "test whether staircase chains preserve the named order-two class",
            "supply any HDAG interpretation only through a literal typed map",
        ), (170, 172, 173, 178),
    ),
)


@dataclass(frozen=True, slots=True)
class ControlProbe:
    identifier: str
    kind: ControlKind
    source_work: int
    carrier_type: str
    exact_counts: tuple[tuple[str, int], ...]
    frozen_boundary: str
    attacked_in_works: tuple[int, ...]


CONTROL_PROBES = (
    ControlProbe(
        "work169/checkerboard-joint-control", ControlKind.PAIRWISE_NOT_JOINT,
        136, "two source-history ensembles over typed K_2,2,2",
        (("histories_per_ensemble", 4), ("quotient_classes", 6),
         ("pair_support", 12), ("triple_support_per_ensemble", 4)),
        "equal pair support and multiplicity do not determine triple support",
        (171, 174, 179),
    ),
    ControlProbe(
        "work169/work44-noncubical-control", ControlKind.NONCUBICAL_FLAG,
        141, "native Work44 operation-state cells and links",
        (("native_2_cells", 83), ("literal_squares", 35),
         ("noncubical_2_cells", 48), ("forward_three_flags_without_cube", 1)),
        "a topological 2-cell or pairwise flag is not automatically a Boolean cube",
        (171, 172, 176, 179),
    ),
    ControlProbe(
        "work169/coupled-color-control", ControlKind.COUPLED_AXES,
        144, "three coupled colored occurrence identifications",
        (("candidate_subsets", 8), ("distinct_outcomes", 5),
         ("admitted_3_cells", 0), ("H1_rank", 2)),
        "three named axes with colliding subset outcomes do not supply a 3-cell",
        (171, 172, 173, 179),
    ),
    ControlProbe(
        "work169/colored-p4-chain-control", ControlKind.CHAIN_OBSTRUCTION,
        160, "fine/coarse/neutral signed integral P4 tower",
        (("degreewise_split_arrows", 3), ("chain_split_arrows", 1),
         ("chain_obstructed_arrows", 2), ("obstruction_order", 2)),
        "degreewise route choices cannot be promoted to a chain section",
        (173, 175, 179),
    ),
)


@dataclass(frozen=True, slots=True)
class Work169RouteCellCharterReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    primary_probes: tuple[RouteCellProbe, ...]
    control_probes: tuple[ControlProbe, ...]
    priority_order: tuple[int, ...]
    source_pin_count: int
    primary_sector_count: int
    control_count: int
    literal_target_state_fixture_count: int
    adjacent_calibration_count: int
    known_p4_torsion_target_count: int
    completed_route_enumeration_count: int
    completed_endpoint_release_count: int
    supplied_route_comparison_cell_count: int
    completed_permutohedron_count: int
    completed_staircase_count: int
    completed_chain_bridge_count: int
    completed_metric_bridge_count: int
    completed_indexed_route_count: int
    completed_cross_lineage_adapter_count: int
    predecessor_full_replay_count: int
    token_policy: str
    candidate_corpus_complete: bool
    global_path_fibration_claimed: bool
    cech_state_identification_claimed: bool
    global_route_cell_ontology_claimed: bool
    governing_rule: str
    nonclaims: tuple[str, ...]
    digest: str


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


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _source_constants(path: str) -> tuple[str, str]:
    text = (_root() / path).read_text()
    identifier = next(
        line.split('"')[1] for line in text.splitlines()
        if line.startswith("WORK") and "_IDENTIFIER =" in line
    )
    digest = next(
        line.split('"')[1] for line in text.splitlines()
        if line.startswith("EXPECTED_REPORT_DIGEST =")
    )
    return identifier, digest


def _assemble() -> Work169RouteCellCharterReport:
    return _seal(Work169RouteCellCharterReport(
        WORK169_IDENTIFIER, SOURCE_PINS, PRIMARY_PROBES, CONTROL_PROBES,
        tuple(range(170, 181)), len(SOURCE_PINS), len(PRIMARY_PROBES),
        len(CONTROL_PROBES),
        sum(probe.state_cell_state is EvidenceState.PRESENT
            for probe in PRIMARY_PROBES),
        sum(probe.state_cell_state is EvidenceState.CALIBRATION_ONLY
            for probe in PRIMARY_PROBES),
        sum(any("Z/2" in group for group in snapshot.homology)
            for probe in PRIMARY_PROBES for snapshot in probe.chain_snapshots),
        0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
        "route, face, and simplex occurrences remain distinct when labels or vertex strings coincide",
        False, False, False, False, "freeze evidence, not ontology",
        (
            "a q-cell has not yet been proved to encode q! route occurrences",
            "the adjacent Q4 calibration is not the factor-normalization carrier",
            "equal endpoints do not supply a source joint witness",
            "the full kernel-pair Cech nerve is not the state complex",
            "pairwise square witnesses do not supply a higher cube",
            "a topological cell is not automatically cubical",
            "staircase subdivision is not yet globally glued or signed",
            "P4 torsion is not yet transported to a route complex",
            "no route metric, curvature, CAT, or Hodge theorem is claimed",
            "symbolic factorial counts and lazy route observation remain unbuilt",
            "no EML, ETP, factor, HDAG, or object-per-dimension carriers are identified",
            "no global path fibration, Cech/state equivalence, or route-cell ontology is claimed",
        ), "",
    ))


def build_work169_route_cell_charter_report(
    *, verify_source_pins: bool = True,
) -> Work169RouteCellCharterReport:
    report = _assemble()
    if not verify_work169_route_cell_charter_report(
        report, verify_source_pins=verify_source_pins,
        require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work169 route-cell charter")
    return report


def verify_work169_route_cell_charter_report(
    report: object, *, verify_source_pins: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work169RouteCellCharterReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK169_IDENTIFIER:
            return False
        if verify_source_pins and not all(
            _file_sha(row.path) == row.sha256
            and _source_constants(row.path)
                == (row.report_identifier, row.report_digest)
            for row in report.source_pins
        ):
            return False
        if not (
            report.source_pin_count == len(report.source_pins) == 9
            and tuple(row.work for row in report.source_pins)
                == (136, 138, 141, 144, 159, 160, 165, 166, 168)
            and report.primary_sector_count == len(report.primary_probes) == 2
            and {row.sector for row in report.primary_probes} == set(Sector)
            and report.control_count == len(report.control_probes) == 4
            and {row.kind for row in report.control_probes} == set(ControlKind)
            and report.priority_order == tuple(range(170, 181))
        ):
            return False
        factor = next(row for row in report.primary_probes
                      if row.sector is Sector.FACTOR)
        occurrence = next(row for row in report.primary_probes
                          if row.sector is Sector.OCCURRENCE)
        p4 = next(row for row in occurrence.chain_snapshots
                  if row.identifier == "P4")
        if not (
            report.literal_target_state_fixture_count == 1
            and report.adjacent_calibration_count == 1
            and report.known_p4_torsion_target_count == 1
            and factor.axis_count_bound == 4
            and factor.state_cell_state is EvidenceState.CALIBRATION_ONLY
            and factor.chain_snapshots == (FACTOR_Q4,)
            and not factor.chain_snapshots[0].literal_for_target_sector
            and occurrence.axis_count_bound == 3
            and occurrence.state_cell_state is EvidenceState.PRESENT
            and occurrence.chain_snapshots == PARTITION_SNAPSHOTS
            and p4.chain_ranks == (15, 31, 33, 16)
            and p4.homology == ("Z", "0", "Z/2", "0")
        ):
            return False
        future_states = (
            (probe.route_occurrence_state, probe.endpoint_release_state,
             probe.permutation_route_state, probe.formal_cech_state,
             probe.witnessed_comparison_state, probe.permutohedron_state,
             probe.staircase_state, probe.chain_bridge_state,
             probe.metric_bridge_state)
            for probe in report.primary_probes
        )
        if not all(state is EvidenceState.UNBUILT
                   for states in future_states for state in states):
            return False
        if not (
            report.completed_route_enumeration_count == 0
            and report.completed_endpoint_release_count == 0
            and report.supplied_route_comparison_cell_count == 0
            and report.completed_permutohedron_count == 0
            and report.completed_staircase_count == 0
            and report.completed_chain_bridge_count == 0
            and report.completed_metric_bridge_count == 0
            and report.completed_indexed_route_count == 0
            and report.completed_cross_lineage_adapter_count == 0
            and report.predecessor_full_replay_count == 0
        ):
            return False
        controls = {row.kind: row for row in report.control_probes}
        if not (
            dict(controls[ControlKind.PAIRWISE_NOT_JOINT].exact_counts)
                == {"histories_per_ensemble": 4, "quotient_classes": 6,
                    "pair_support": 12, "triple_support_per_ensemble": 4}
            and dict(controls[ControlKind.NONCUBICAL_FLAG].exact_counts)
                == {"native_2_cells": 83, "literal_squares": 35,
                    "noncubical_2_cells": 48,
                    "forward_three_flags_without_cube": 1}
            and dict(controls[ControlKind.COUPLED_AXES].exact_counts)
                == {"candidate_subsets": 8, "distinct_outcomes": 5,
                    "admitted_3_cells": 0, "H1_rank": 2}
            and dict(controls[ControlKind.CHAIN_OBSTRUCTION].exact_counts)
                == {"degreewise_split_arrows": 3, "chain_split_arrows": 1,
                    "chain_obstructed_arrows": 2, "obstruction_order": 2}
        ):
            return False
        if not (
            "remain distinct" in report.token_policy
            and not report.candidate_corpus_complete
            and not report.global_path_fibration_claimed
            and not report.cech_state_identification_claimed
            and not report.global_route_cell_ontology_claimed
            and report.governing_rule == "freeze evidence, not ontology"
            and len(report.nonclaims) == 12
            and all(probe.missing_obligations for probe in report.primary_probes)
        ):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, StopIteration, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work169RouteCellCharterReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work169_route_cell_charter_report()
    factor = report.primary_probes[0]
    candidates = (
        ("promote factor calibration to literal carrier", _seal(replace(
            report, primary_probes=(replace(
                factor, state_cell_state=EvidenceState.PRESENT),
                report.primary_probes[1]), digest=""))),
        ("invent route enumeration", _seal(replace(
            report, completed_route_enumeration_count=1, digest=""))),
        ("invent comparison cell", _seal(replace(
            report, supplied_route_comparison_cell_count=1, digest=""))),
        ("erase P4 torsion target", _seal(replace(
            report, known_p4_torsion_target_count=0, digest=""))),
        ("permit token collapse", _seal(replace(
            report, token_policy="equal vertices identify simplices", digest=""))),
        ("claim Cech equals state", _seal(replace(
            report, cech_state_identification_claimed=True, digest=""))),
        ("claim path fibration", _seal(replace(
            report, global_path_fibration_claimed=True, digest=""))),
        ("claim global ontology", _seal(replace(
            report, global_route_cell_ontology_claimed=True, digest=""))),
        ("claim corpus complete", _seal(replace(
            report, candidate_corpus_complete=True, digest=""))),
        ("claim predecessor replay", _seal(replace(
            report, predecessor_full_replay_count=1, digest=""))),
    )
    return tuple((label, not verify_work169_route_cell_charter_report(
        candidate, verify_source_pins=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> Work169RouteCellCharterReport:
    report = build_work169_route_cell_charter_report()
    if not verify_work169_route_cell_charter_report(report):
        raise AssertionError("Work169 frozen report verification failed")
    attacks = focused_attacks(report)
    if not attacks or not all(rejected for _, rejected in attacks):
        raise AssertionError("Work169 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("focused-attacks", len(focused_attacks(built)))
