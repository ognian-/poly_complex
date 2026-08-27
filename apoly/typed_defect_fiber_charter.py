"""Work 157 typed record for the faithful-core / defect-fiber campaign.

The record starts from literal lossy maps already frozen in Works 149--155.
It records their currently measured fibers or kernels and, separately, the
unbuilt section, product-splitting, descent, transport, metric, and higher-cell
questions.  It is a finite experiment registry, not a factorization system or
an ontology of defects.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from enum import Enum
import hashlib
import json
from pathlib import Path


__all__ = [
    "WORK157_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "ArtifactPin", "Lane",
    "EvidenceState", "DefectKind", "ReleaseLeg", "DefectFiberProbe",
    "Work157TypedDefectFiberCharterReport", "SOURCE_PINS", "PROBES",
    "build_work157_typed_defect_fiber_charter_report",
    "verify_work157_typed_defect_fiber_charter_report", "focused_attacks",
    "self_check",
]


WORK157_IDENTIFIER = "Coh_poly/work157-typed-defect-fiber-charter/v1"
EXPECTED_REPORT_DIGEST = "38553249f875f1b6dcb4eb9b01264adb7ee927985c35086fbaffe9d3b031aef2"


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
        155, "apoly/faithful_interface_reconstruction.py",
        "6b08d39fae5548146a30b7dbf8ab4e2700081d2e1ff5a0474cd3327fe3ec9de9",
        "Coh_poly/work155-faithful-interface-reconstruction/v1",
        "99cbdc33783fc227ce5c2b9812e0f82828ae8cc919559ebd2b7e96da82c7640a",
    ),
    ArtifactPin(
        156, "apoly/composable_adapter_synthesis.py",
        "ff26ed9d8fd2083dcd775ca4c1b45e37feba5547bf31c54e7404a3c661109fca",
        "Coh_poly/work156-composable-adapter-synthesis/v1",
        "99b05a536acd8d2dc874933fc8f2a65caea90a448eb6a57348114d815fec8dd3",
    ),
)


class Lane(str, Enum):
    ROOT = "root-chart-erasure"
    PATH = "path-to-sink"
    FACTOR = "raw-fresh-factorization"
    COEFFICIENT = "work2-current-coefficients"
    P4 = "colored-p4-tower"


class EvidenceState(str, Enum):
    PRESENT = "present"
    UNTESTED = "untested"
    ABSENT = "absent-on-frozen-evidence"
    NOT_APPLICABLE = "not-applicable-at-declared-type"


class DefectKind(str, Enum):
    FINITE_FIBER = "finite-dependent-fiber"
    ADDITIVE_KERNEL = "additive-kernel"
    CHAIN_KERNEL = "kernel-chain-complex"


@dataclass(frozen=True, slots=True)
class ReleaseLeg:
    identifier: str
    notation: str
    source_type: str
    target_type: str
    structure: str
    guard: str
    measure_scope: str
    source_measure: int
    target_measure: int
    image_measure: int
    surjective: bool
    injective: bool
    finite_set_map: bool
    fiber_profile: tuple[tuple[int, int], ...]
    kernel_measure: int
    evidence_digest: str


@dataclass(frozen=True, slots=True)
class DefectFiberProbe:
    identifier: str
    lane: Lane
    release_legs: tuple[ReleaseLeg, ...]
    defect_kind: DefectKind
    dependent_fiber_state: EvidenceState
    section_core_state: EvidenceState
    product_split_state: EvidenceState
    descent_state: EvidenceState
    transport_state: EvidenceState
    neighboring_square: str | None
    natural_metric_candidate: str | None
    metric_state: EvidenceState
    supplied_comparison_cell_count: int
    exact_existing_evidence: tuple[str, ...]
    missing_obligations: tuple[str, ...]
    next_work: int


def _leg(
    identifier: str, notation: str, source_type: str, target_type: str,
    structure: str, guard: str, measure_scope: str, source: int, target: int,
    image: int, finite: bool, fibers: tuple[tuple[int, int], ...], kernel: int,
    evidence: str,
) -> ReleaseLeg:
    return ReleaseLeg(
        identifier, notation, source_type, target_type, structure, guard,
        measure_scope, source, target, image, image == target,
        source == image and source == target, finite, fibers, kernel, evidence,
    )


PROBES = (
    DefectFiberProbe(
        "work157/root-erased-labels", Lane.ROOT,
        (_leg(
            "root-label-erasure", "q_root:R_chart→S_value",
            "18 labelled local root records", "14 unlabelled root records",
            "finite map with local analytic provenance",
            "two named Work150 patches; nonzero base samples",
            "finite records", 18, 14, 14, True, ((1, 10), (2, 4)), 4,
            "work155/control/root-erased-patch-label",
        ),), DefectKind.FINITE_FIBER, EvidenceState.PRESENT,
        EvidenceState.UNTESTED, EvidenceState.UNTESTED,
        EvidenceState.UNTESTED, EvidenceState.UNTESTED,
        "upper/lower patch transition squares",
        "unit adjacency on the bounded double-cover graph", EvidenceState.UNTESTED,
        0,
        ("ten singleton and four doubleton fibers",
         "retaining chart labels restores an 18-point faithful interface"),
        ("enumerate all sections", "test symmetry-invariant core",
         "construct local-to-global descent obstruction"), 158,
    ),
    DefectFiberProbe(
        "work157/path-sink-summary", Lane.PATH,
        (_leg(
            "path-to-sink", "q_sink:P_path→V_terminal",
            "8 Work137 path words", "4 terminal vertices",
            "finite map of labelled path records", "frozen Work137 path fixture",
            "finite paths", 8, 4, 4, True, ((1, 2), (2, 1), (4, 1)), 4,
            "work155/control/branch-sink-only",
        ),), DefectKind.FINITE_FIBER, EvidenceState.PRESENT,
        EvidenceState.UNTESTED, EvidenceState.UNTESTED,
        EvidenceState.NOT_APPLICABLE, EvidenceState.UNTESTED,
        "sink summary versus complete-terminal reconstruction",
        "unit edit/containment graph on path words", EvidenceState.UNTESTED, 0,
        ("two singleton, one doubleton, and one four-point fiber",
         "complete endpoints reconstruct while sinks do not"),
        ("enumerate all sections", "test path-arrangement loss",
         "locate minimal noncanonical core"), 158,
    ),
    DefectFiberProbe(
        "work157/raw-fresh-factor", Lane.FACTOR,
        (_leg(
            "raw-fresh-to-boundary", "q_fresh:R_fresh→S_boundary",
            "81 raw-fresh F3 assignments", "27 named four-port traces",
            "finite affine/factor-graph map", "Work151 distributivity fixture",
            "finite assignments", 81, 27, 27, True, ((3, 27),), 54,
            "work155/control/factor-raw-fresh",
        ),), DefectKind.FINITE_FIBER, EvidenceState.PRESENT,
        EvidenceState.UNTESTED, EvidenceState.UNTESTED,
        EvidenceState.NOT_APPLICABLE, EvidenceState.UNTESTED,
        "factored→shared→COPY→boundary composition",
        "Hamming adjacency on F3 assignment coordinates", EvidenceState.UNTESTED,
        0,
        ("twenty-seven uniform three-point fibers",
         "the diagonal/COPY image is a faithful 27-point subcarrier"),
        ("test the x_R-x_L defect coordinate", "classify affine sections",
         "verify operation compatibility"), 159,
    ),
    DefectFiberProbe(
        "work157/coefficient-cospan", Lane.COEFFICIENT,
        (
            _leg(
                "work2-parity-release", "α:F2^4→F2", "F2^4", "F2",
                "additive homomorphism", "selected nonzero Work2 defect",
                "finite additive group", 16, 2, 2, True, ((8, 2),), 8,
                "work155/control/work2-projection",
            ),
            _leg(
                "current-parity-release", "β:F2^3→F2", "F2^3", "F2",
                "additive homomorphism on the residue panel",
                "selected current operation columns", "finite additive group",
                8, 2, 2, True, ((4, 2),), 4,
                "work155/control/current-projection",
            ),
        ), DefectKind.ADDITIVE_KERNEL, EvidenceState.PRESENT,
        EvidenceState.UNTESTED, EvidenceState.UNTESTED,
        EvidenceState.NOT_APPLICABLE, EvidenceState.UNTESTED,
        "two legs of the nonzero F2 coefficient cospan",
        "Hamming/Cayley metrics within each coefficient carrier",
        EvidenceState.UNTESTED, 0,
        ("uniform kernel cosets of sizes eight and four",
         "both maps preserve addition and selected reverses"),
        ("choose compatible kernel coordinates", "classify linear sections",
         "do not identify the source coefficient types"), 159,
    ),
    DefectFiberProbe(
        "work157/p4-fine-coarse", Lane.P4,
        (_leg(
            "p4-degree-one-forgetting", "F_1:C1_fine→C1_coarse",
            "rank-70 free abelian degree-one group",
            "rank-60 free abelian degree-one group", "integral chain-map degree",
            "signed pending-axis convention", "free rank", 70, 60, 60,
            False, (), 10, "work155/control/P4-fine-coarse",
        ),), DefectKind.CHAIN_KERNEL, EvidenceState.PRESENT,
        EvidenceState.UNTESTED, EvidenceState.UNTESTED,
        EvidenceState.NOT_APPLICABLE, EvidenceState.UNTESTED,
        "fine→coarse→neutral kernel/connecting naturality square",
        "unit basis metric is available but not chain-invariant by declaration",
        EvidenceState.UNTESTED, 0,
        ("degree-one kernel rank ten",
         "nonzero order-two connecting representative transports naturally"),
        ("classify degreewise sections", "test chain-compatible section",
         "derive the connecting obstruction"), 160,
    ),
)


@dataclass(frozen=True, slots=True)
class Work157TypedDefectFiberCharterReport:
    identifier: str
    source_pins: tuple[ArtifactPin, ...]
    probes: tuple[DefectFiberProbe, ...]
    priority_order: tuple[Lane, ...]
    probe_count: int
    release_leg_count: int
    literal_surjective_leg_count: int
    noninjective_leg_count: int
    finite_fiber_profile_count: int
    measured_defect_count: int
    completed_section_census_count: int
    proved_product_split_count: int
    proved_nonsplit_count: int
    completed_descent_count: int
    completed_transport_count: int
    completed_metric_count: int
    supplied_comparison_cell_count: int
    candidate_corpus_complete: bool
    global_factorization_system_claimed: bool
    global_defect_ontology_claimed: bool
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
    identifier = next(line.split('"')[1] for line in text.splitlines()
                      if line.startswith("WORK") and "_IDENTIFIER =" in line)
    digest = next(line.split('"')[1] for line in text.splitlines()
                  if line.startswith("EXPECTED_REPORT_DIGEST ="))
    return identifier, digest


def _assemble() -> Work157TypedDefectFiberCharterReport:
    legs = tuple(leg for probe in PROBES for leg in probe.release_legs)
    return _seal(Work157TypedDefectFiberCharterReport(
        WORK157_IDENTIFIER, SOURCE_PINS, PROBES,
        (Lane.ROOT, Lane.PATH, Lane.FACTOR, Lane.COEFFICIENT, Lane.P4),
        len(PROBES), len(legs), sum(leg.surjective for leg in legs),
        sum(not leg.injective for leg in legs),
        sum(bool(leg.fiber_profile) for leg in legs),
        sum(leg.kernel_measure > 0 for leg in legs), 0, 0, 0, 0, 0, 0, 0,
        False, False, False, "freeze evidence, not ontology",
        (
            "dependent fibers are not yet promoted to a campaign theorem",
            "a surjection does not choose a section or faithful core",
            "a section does not by itself give a structured product split",
            "degreewise splitting does not imply chain splitting",
            "local root charts do not supply a global analytic section",
            "a commuting square does not imply a pullback square",
            "a commuting equation does not supply a comparison cell",
            "candidate metrics are not yet transported or compared",
            "the five-probe corpus is not complete",
            "no global factorization system or defect ontology is claimed",
        ), "",
    ))


def build_work157_typed_defect_fiber_charter_report(
    *, replay_sources: bool = True,
) -> Work157TypedDefectFiberCharterReport:
    report = _assemble()
    if not verify_work157_typed_defect_fiber_charter_report(
        report, replay_sources=replay_sources, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work157 typed defect-fiber charter")
    return report


def verify_work157_typed_defect_fiber_charter_report(
    report: object, *, replay_sources: bool = True,
    require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work157TypedDefectFiberCharterReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK157_IDENTIFIER or report.source_pins != SOURCE_PINS:
            return False
        if replay_sources and not all(
            _file_sha(row.path) == row.sha256
            and _source_constants(row.path)
                == (row.report_identifier, row.report_digest)
            for row in SOURCE_PINS
        ):
            return False
        legs = tuple(leg for probe in report.probes for leg in probe.release_legs)
        if not (
            report.probe_count == len(report.probes) == 5
            and report.release_leg_count == len(legs) == 6
            and report.literal_surjective_leg_count == 6
            and report.noninjective_leg_count == 6
            and report.finite_fiber_profile_count == 5
            and report.measured_defect_count == 6
            and {probe.lane for probe in report.probes} == set(Lane)
            and all(leg.surjective and not leg.injective for leg in legs)
            and all(probe.dependent_fiber_state is EvidenceState.PRESENT
                    for probe in report.probes)
        ):
            return False
        if not (
            report.completed_section_census_count == 0
            and report.proved_product_split_count == 0
            and report.proved_nonsplit_count == 0
            and report.completed_descent_count == 0
            and report.completed_transport_count == 0
            and report.completed_metric_count == 0
            and report.supplied_comparison_cell_count == 0
            and not report.candidate_corpus_complete
            and not report.global_factorization_system_claimed
            and not report.global_defect_ontology_claimed
            and report.governing_rule == "freeze evidence, not ontology"
            and len(report.nonclaims) == 10
        ):
            return False
        root = next(row for row in report.probes if row.lane is Lane.ROOT)
        path = next(row for row in report.probes if row.lane is Lane.PATH)
        factor = next(row for row in report.probes if row.lane is Lane.FACTOR)
        coefficient = next(row for row in report.probes
                           if row.lane is Lane.COEFFICIENT)
        p4 = next(row for row in report.probes if row.lane is Lane.P4)
        if not (
            root.release_legs[0].fiber_profile == ((1, 10), (2, 4))
            and path.release_legs[0].fiber_profile == ((1, 2), (2, 1), (4, 1))
            and factor.release_legs[0].fiber_profile == ((3, 27),)
            and tuple(leg.fiber_profile for leg in coefficient.release_legs)
                == (((8, 2),), ((4, 2),))
            and p4.release_legs[0].kernel_measure == 10
            and not p4.release_legs[0].finite_set_map
            and all(probe.supplied_comparison_cell_count == 0
                    for probe in report.probes)
        ):
            return False
        return True
    except (ArithmeticError, AssertionError, AttributeError, IndexError,
            KeyError, OSError, StopIteration, TypeError, ValueError):
        return False


def focused_attacks(
    report: Work157TypedDefectFiberCharterReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work157_typed_defect_fiber_charter_report()
    candidates = (
        ("invent completed section census", _seal(replace(
            report, completed_section_census_count=1, digest=""))),
        ("invent product split", _seal(replace(
            report, proved_product_split_count=1, digest=""))),
        ("invent nonsplitting theorem", _seal(replace(
            report, proved_nonsplit_count=1, digest=""))),
        ("invent descent", _seal(replace(
            report, completed_descent_count=1, digest=""))),
        ("invent transport", _seal(replace(
            report, completed_transport_count=1, digest=""))),
        ("invent metric result", _seal(replace(
            report, completed_metric_count=1, digest=""))),
        ("invent comparison cell", _seal(replace(
            report, supplied_comparison_cell_count=1, digest=""))),
        ("claim complete corpus", _seal(replace(
            report, candidate_corpus_complete=True, digest=""))),
        ("claim factorization system", _seal(replace(
            report, global_factorization_system_claimed=True, digest=""))),
        ("claim defect ontology", _seal(replace(
            report, global_defect_ontology_claimed=True, digest=""))),
    )
    return tuple((label, not verify_work157_typed_defect_fiber_charter_report(
        candidate, replay_sources=False, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check(
    *, replay_sources: bool = True,
) -> Work157TypedDefectFiberCharterReport:
    report = build_work157_typed_defect_fiber_charter_report(
        replay_sources=replay_sources,
    )
    if not verify_work157_typed_defect_fiber_charter_report(
        report, replay_sources=replay_sources, require_frozen_digest=True,
    ):
        raise AssertionError("Work157 report verification failed")
    if not all(passed for _label, passed in focused_attacks(report)):
        raise AssertionError("Work157 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("probes", built.probe_count)
    print("release-legs", built.release_leg_count)
    print("focused-attacks", len(focused_attacks(built)))
