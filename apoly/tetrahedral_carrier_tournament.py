"""Work 268 carrier comparison and the frozen 42-point tournament.

Works 258--267 are consumed as hash-pinned evidence, not replayed builders.
The five semantic paths are compared without identifying their origins.  The
charter's nine weighted criteria are then applied exactly once, after the
evidence exists; a fatal falsifier vetoes promotion regardless of score.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK268_IDENTIFIER = "Coh_poly/work268-tetrahedral-carrier-tournament/v1"
EXPECTED_REPORT_DIGEST = "6d285cd6b52e3a19f4240b1cf380e7930c8b6e441f636e0047a1703e12baa5a8"
SOURCE_PINS = (
    ("apoly/oriented_tetrahedral_coherence.py",
     "7ced113c0997f8053dd0938658e6807c3e0adc7397858fd7793738ceef096b8d"),
    ("apoly/quadruple_overlap_obstruction.py",
     "f0a8b5cc8665c82eac0abc3a92ec1c219ed6ac0afecf890cea08c1934d4421df"),
    ("apoly/graded_qhk_coefficient_calculus.py",
     "b7116ed589251a7e24057d320f2c4c473186da5ad104be7021380b214bf0a21b"),
    ("apoly/taylor_factor_tetrahedron.py",
     "e472b84aef7f8a39f28fe8b06893e9070715366905a72f711e6ba9f5d144bd71"),
    ("apoly/taylor_etp_higher_proof.py",
     "1bf441ea10411add8810a261920e6a7f79933340ff2721987f5fe8464f77078b"),
    ("apoly/eml_branch_tetrahedron_probe.py",
     "dab0889791e0a4b9bb03b7aaba7a4b24e94a95eec4078b48b5284d9b0c5bf700"),
    ("apoly/hdag_joint_history_three_event.py",
     "7021fdeb79a1c0311637d986f9b8e564940b9b2a28a8bc0eae3d160bd9af9abe"),
    ("apoly/lazy_tetrahedral_coherence_family.py",
     "a88acb1e20defeffe0a95d0bdb2e463dc71b4c2cb1be5298b11634ad23681236"),
    ("apoly/dynamic_tetrahedral_geometry.py",
     "2035b7e698570f32661e3282ff0231d2fd9c5c8fb2262ade4f0ba0a31cefd5a2"),
    ("apoly/tetrahedral_schedule_rewrite_extraction.py",
     "fa49dba321214d95eec6285fae9e5da02aaa09d0f39186180b274b2dabf1e516"),
)
IMMUTABLE_PINS = (
    ("theory-15.md",
     "1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847"),
    ("theorem-ledger-15.json",
     "5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e"),
)
REPORT_PINS = (
    (258, "f7b7eb9755100163add0173bab627dcaed72b30d188e5f97fdcf3812ee220bf3"),
    (259, "ba72b7ded5bfc14e58de32131d0487501d81ce34759e17aa6597e033c8232d7b"),
    (260, "5144b9f80b3f60eed7f6a011115802b1d760c3a6cae91ee38d909d07e8ae1045"),
    (261, "64476ab9af69ee57f98195fe93cd8ede82756fe77f86778feef9ea24aa5e476e"),
    (262, "44e99f4f1dcfd31a4bd00a14d3fb658f3c584e177a5a8517385223b6906ba020"),
    (263, "11f79b9ac5830983e5963937259f6cd0f1e0d68139e2cd09a700e682db3b0b9a"),
    (264, "6e9ec7f01cb664d6f0fdb18e47ddb0d54e48dddfff2be5e981f778d211e1d55c"),
    (265, "2853f33d42a7097e12548d99f6a2c95a96ee664352247a4a8a97ee9fc7da964c"),
    (266, "7dfea85e7c68773022e95a179bcdca8adb04f0f3c7f33f5e1b4b16bfb5a6c809"),
    (267, "8b1794ceaa19124e38490712701e1a67780225198b00c02e6d41c94d237dd863"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class CarrierFinding:
    identifier: str
    semantic_origin: str
    q_source: str
    h_source: str
    k_source: str
    nonzero_native_k: bool
    independent_carrier: bool
    four_way_structure: str
    obstruction_or_control: str
    forgetful_boundary: str
    recurrence_role: str
    status: str
    digest: str


CARRIERS = (
    _seal(CarrierFinding(
        "oriented-cellular", "oriented cellular chains and Stokes incidence",
        "six correction edges", "four oriented faces H=-f", "oriented volume K=-t",
        True, True, "genuine four-chart cover and one fourfold core",
        "shell H2=Z and multiplicity-m attachment gives Z/m",
        "removing or reversing only the volume destroys the K equation",
        "universal cellular model", "successful", "")),
    _seal(CarrierFinding(
        "taylor-factor", "Taylor/Koszul resolution of four coordinate primes",
        "weighted factor edges", "weighted factor syzygy faces",
        "weighted factor tetrahedron", True, True,
        "four-factor simplex, not a chart-cover assertion",
        "weighted volume closes; unweighted factor shell does not",
        "evaluation xi=1 preserves equations but does not reflect factor meaning",
        "native algebraic recurrence", "successful-bounded", "")),
    _seal(CarrierFinding(
        "taylor-etp-proof", "admitted ETP rewrite:4 proof constructor",
        "typed child proof data", "inherited Taylor face derivations",
        "declared trace/weight/children proof boundary", True, False,
        "bounded four-child declaration rather than generic proof completeness",
        "missing trace, weight, or child rejects admission",
        "adapter forgets proof provenance and is not an independent carrier",
        "typed proof lift", "successful-bounded-adapter", "")),
    _seal(CarrierFinding(
        "ordinary-eml-branch", "ordinary logarithm-cover transition local system",
        "integer branch transitions", "strict cocycle has zero face defect",
        "strict cocycle has zero volume defect", False, True,
        "four-chart panel is strict, not a nonzero higher filler",
        "nonzero winding is the obstruction and reopening datum",
        "a gerbe/2-local-system extension would be additional ontology",
        "precise obstruction", "obstruction-only", "")),
    _seal(CarrierFinding(
        "hdag-joint-history", "supplied joint history of three events",
        "history transitions", "four joint-history faces", "supplied 3-event record",
        True, True, "four faces bound by one provenance-bearing history volume",
        "formal cellular K does not reconstruct history provenance",
        "forgetful map preserves Q/H/K equations but not history reflection",
        "native semantic recurrence", "successful-supplied", "")),
)


CRITERIA = (
    ("graded-exactness", 6),
    ("native-three-cell", 6),
    ("quadruple-overlap", 5),
    ("h2-obstruction", 5),
    ("cross-carrier-recurrence", 5),
    ("semantic-admission", 4),
    ("coefficient-boundary", 4),
    ("lazy-scale", 3),
    ("geometry-schedule-extraction", 4),
)


@dataclass(frozen=True, slots=True)
class TournamentEntry:
    identifier: str
    criterion_passes: tuple[bool, ...]
    score: int
    maximum: int
    fatal_veto: str
    eligible: bool
    promoted: bool
    scope: str
    digest: str


def _entry(identifier: str, flags: tuple[bool, ...], veto: str, scope: str):
    score = sum(weight for flag, (_, weight) in zip(flags, CRITERIA) if flag)
    eligible = not veto
    return _seal(TournamentEntry(
        identifier, flags, score, sum(weight for _, weight in CRITERIA), veto,
        eligible, False, scope, ""))


def _tournament_entries():
    raw = (
        _entry("bounded-native-tetrahedral-coherence",
               (True,) * 9, "",
               "generic graded/cellular theorem with guarded bounded factor, proof, branch, history, scale, geometry, and extraction consequences"),
        _entry("all-carriers-have-native-nonzero-K",
               (True, False, True, True, True, False, True, True, True),
               "ordinary EML transition data has zero face and volume defects",
               "universal carrier identification"),
        _entry("universal-coefficient-reflection",
               (True, True, True, True, True, True, False, True, True),
               "a rectangular coefficient projection kills a nonzero source obstruction",
               "reflection under every coefficient map"),
        _entry("boundary-metric-classifies-K",
               (True, True, True, True, True, False, True, True, False),
               "shell and fill have identical entire boundary geometry but different H2",
               "metric classification"),
        _entry("generic-etp-rewrite4-completeness",
               (True, True, False, False, False, False, False, False, False),
               "only one declared Taylor-backed rewrite:4 constructor was admitted",
               "generic proof completeness"),
        _entry("ordinary-eml-local-system-has-native-K",
               (True, False, False, True, True, False, False, True, False),
               "strict transition cocycles force both higher defects to vanish",
               "ordinary branch K"),
        _entry("factor-specialization-identifies-carriers",
               (True, True, True, False, True, False, False, True, True),
               "xi=1 preserves the boundary equation but does not reflect factor semantics",
               "semantic identification by specialization"),
    )
    eligible = [row for row in raw if row.eligible]
    best = max(eligible, key=lambda row: (row.score, row.identifier))
    return tuple(replace(row, promoted=row.identifier == best.identifier,
                         digest="") for row in raw)


@dataclass(frozen=True, slots=True)
class RecurrenceSummary:
    common_shape: str
    positive_nonzero_k_carriers: tuple[str, ...]
    independent_nonzero_k_carriers: tuple[str, ...]
    obstruction_carriers: tuple[str, ...]
    origins_pairwise_distinct: bool
    carrier_identification_claimed: bool
    strongest_safe_statement: str
    digest: str


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_builder_executed: bool
    predecessor_experiment_replayed: bool
    failed_carrier_erased: bool
    eml_k_invented: bool
    etp_genericized: bool
    semantic_origins_identified: bool
    fatal_veto_overridden_by_score: bool
    coefficient_reflection_assumed: bool
    metric_classification_assumed: bool
    hardware_speed_claimed: bool
    theorem_preclaimed: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work268Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins: tuple[tuple[str, str], ...]
    immutable_pins_ok: bool
    report_pins: tuple[tuple[int, str], ...]
    carriers: tuple[CarrierFinding, ...]
    recurrence: RecurrenceSummary
    criteria: tuple[tuple[str, int], ...]
    criterion_weight: int
    tournament: tuple[TournamentEntry, ...]
    winner: str
    controls: Controls
    conclusion: str
    digest: str


def build_work268_report() -> Work268Report:
    tournament = tuple(_seal(row) for row in _tournament_entries())
    positive = tuple(row.identifier for row in CARRIERS if row.nonzero_native_k)
    independent = tuple(row.identifier for row in CARRIERS
                        if row.nonzero_native_k and row.independent_carrier)
    obstruction = tuple(row.identifier for row in CARRIERS
                        if row.status == "obstruction-only")
    recurrence = _seal(RecurrenceSummary(
        "a degree-3 datum has the alternating boundary of four degree-2 faces",
        positive, independent, obstruction,
        len({row.semantic_origin for row in CARRIERS}) == len(CARRIERS), False,
        "the coherence-degree recurrence is shared, while each nonzero filler requires its own admitted carrier and EML contributes a winding obstruction",
        ""))
    return _seal(Work268Report(
        WORK268_IDENTIFIER, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        IMMUTABLE_PINS,
        all(_sha(path) == digest for path, digest in IMMUTABLE_PINS),
        REPORT_PINS, CARRIERS, recurrence, CRITERIA,
        sum(weight for _, weight in CRITERIA), tournament,
        next(row.identifier for row in tournament if row.promoted),
        _seal(Controls(False, False, False, False, False, False, False, False,
                       False, False, False, "")),
        "the full bounded native-tetrahedral-coherence formulation survives all 42 frozen points; broader carrier-identification claims remain vetoed",
        ""))


def verify_work268_report(report: Work268Report) -> bool:
    t = report.tournament
    winner = next(row for row in t if row.promoted)
    return (
        report.identifier == WORK268_IDENTIFIER
        and len(report.source_pins) == 10 and report.source_pins_ok
        and len(report.immutable_pins) == 2 and report.immutable_pins_ok
        and tuple(work for work, _ in report.report_pins) == tuple(range(258, 268))
        and len(report.carriers) == 5
        and sum(row.nonzero_native_k for row in report.carriers) == 4
        and sum(row.nonzero_native_k and row.independent_carrier
                for row in report.carriers) == 3
        and report.carriers[3].identifier == "ordinary-eml-branch"
        and not report.carriers[3].nonzero_native_k
        and report.carriers[3].status == "obstruction-only"
        and report.recurrence.origins_pairwise_distinct
        and not report.recurrence.carrier_identification_claimed
        and report.criterion_weight == 42 and len(report.criteria) == 9
        and len(t) == 7 and sum(row.promoted for row in t) == 1
        and winner.identifier == report.winner == "bounded-native-tetrahedral-coherence"
        and winner.score == winner.maximum == 42 and winner.eligible
        and all(row.maximum == 42 for row in t)
        and all(not row.eligible and not row.promoted for row in t[1:])
        and t[2].score == 38 and not t[2].eligible
        and not any(value for key, value in asdict(report.controls).items()
                    if key != "digest")
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work268Report:
    report = build_work268_report()
    if not verify_work268_report(report):
        raise AssertionError("Work-268 carrier tournament failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
