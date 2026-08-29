"""Work 368a: post-evidence Jacobian--Trace--Vanishing tournament.

The 97-point rubric is the frozen Work-355 rubric.  This module reads only
sealed source/report identities: it neither imports nor replays the evidence
builders.  Independent-review points remain unavailable until Work 369.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work368-jtv-mediator-tournament/v1"
EXPECTED_REPORT_DIGEST = "0422e9c8e47f62f0ab52d68377be9b59e0c92370c2cfe6fa158df7c86c7b7637"
CHARTER_PIN = (
    "apoly/jacobian_trace_vanishing_charter.py",
    "86489027d3c0bc6b64d5b5c5c4f46407a5624437738a872c351f7354b0036021",
    "Coh_poly/work355-jacobian-trace-vanishing-charter/v1",
    "cf2fa6cec5fb3d8c4848a69c805d0ebd7073b9fcbc7743e2acad3ea3fe6e0ec7",
)


@dataclass(frozen=True, slots=True)
class EvidencePin:
    work: int
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    load_bearing_fact: str


EVIDENCE = (
    EvidencePin(356, "apoly/monogenic_trace_different.py",
                "e3157e362722d26b9808db021c55d90403e1b16485e7087f8e03f18c5d4a686f",
                "Coh_poly/work356-monogenic-trace-different/v1",
                "efa8aed8db917b2ec228edb6968a369df287a6be430a526920ce863d579f8201",
                "eight perfect trace pairings and nineteen separable different panels"),
    EvidencePin(357, "apoly/finite_system_koszul_carrier.py",
                "69680dae086ea6824bdbe0f569dc1b0e0d67e08e7d5ee615d7f5452e6ab50886",
                "Coh_poly/work357-finite-system-koszul-carrier/v1",
                "e70aa4e78438e9264fd7233e49b407331961def544a333b026d8d52b6ce4a290",
                "six regular Koszul systems and three nonregular countercontrols"),
    EvidencePin(358, "apoly/trace_residue_integration.py",
                "ef8c47b485a78e0c15d02baefb02682f21dfde88e0a4f2bfd0d3f98c08aee9f2",
                "Coh_poly/work358-trace-residue-integration/v1",
                "0c5615fb0a1d5ff568ecb7e3601dde8c8fb91952dfffdd2b0b67bd5d6212abd3",
                "trace equals residue integration and Hessian residue equals Milnor length"),
    EvidencePin(359, "apoly/jacobian_milnor_vanishing.py",
                "cc7b1d9971c02d9718cbecb2b4eaccd0c16ba88b8cc6837533a8120594fc2978",
                "Coh_poly/work359-jacobian-milnor-vanishing/v1",
                "3ac1d4d69e7958386dff9cf0a42ed74bb1581dbe6b938f030a983a6a2a7a5b05",
                "eight rank models but zero natural geometric vanishing maps"),
    EvidencePin(360, "apoly/critical_map_fox_wild.py",
                "de2d3c28cf735f625df950b4c840cd9ed981c635b9fde8738f5c9481009307fb",
                "Coh_poly/work360-critical-map-fox-wild/v1",
                "c34846ba8fea6d58108de1350fa40c8a53062f6cf63b522e2dd4e405ff565ac2",
                "eight exact tame Fox bridges and ordinary-plus-Swan wild twins"),
    EvidencePin(361, "apoly/filtered_vanishing_shadow.py",
                "23ae1500bebf0b69daa71595114f9c333a7426d47b99cf40b86a5950ff0fb23d",
                "Coh_poly/work361-filtered-vanishing-shadow/v1",
                "a6b3faedba5d26f2e8463c74638fa09c84e885f98d9774b5b887de2f61532de9",
                "twenty-six literal filtered shadows but zero actual nearby-cycle complexes"),
    EvidencePin(362, "apoly/jacobian_trace_naturality.py",
                "efab642be08cc034f2dacf74731f028d432a4c6b644c7b26190f4c0f89a27234",
                "Coh_poly/work362-jacobian-trace-naturality/v1",
                "f1d24c8fd0433da69ef120b1fc0d4bc187ae520f623f36e853c347a311bb9164",
                "thirty-six exact tower sequences and bounded wild shadow transport"),
    EvidencePin(363, "apoly/cotangent_depth_bigrading.py",
                "b5b31b2ec32fb7ab3449101ed1b706302d2e688b740cd707f1a63bd6be735e5e",
                "Coh_poly/work363-cotangent-depth-bigrading/v1",
                "b10e9203c893c40449d73dc45dfc07c862a3d04241eb6ba3d5e7e560f1773dba",
                "twenty-six exact bigraded K0 folds and no intrinsic vertical differential"),
    EvidencePin(364, "apoly/jacobian_occurrence_fold.py",
                "38808e2d6cb62542aa9dcdd5d3b20fce8275be0d46d7c1df61530fb5d8573203",
                "Coh_poly/work364-jacobian-occurrence-fold/v1",
                "4a7617d145b09bf4947adc9dfdb141174c6d282463bbb3324c0e87dae75f9455",
                "signed determinant occurrence folds retain cancellation and factorization"),
    EvidencePin(365, "apoly/jacobian_eml_etp_jets.py",
                "422391d2798bacc357e6e067780bb849651271a0b00b25f732d1aeca8973f417",
                "Coh_poly/work365-jacobian-eml-etp-jets/v1",
                "7bb767dceaf68cb553125a0c90a3d89a178715a2d423f4ee96f41370888d9100",
                "twelve exact EML jets and seventy external proof cells"),
    EvidencePin(366, "apoly/adjacent_jtv_coherence_cubes.py",
                "55131277b2f8994ef0690bc412a0c572582b4f75e945deafcc1339aef21421a0",
                "Coh_poly/work366-adjacent-jtv-coherence-cubes/v1",
                "f79e10c7dd6bd45cb709ec917ad6c4ef43f614d07ac0b360960118a32420223a",
                "two literal cubes glue with one cancelling face and expose six missing four-faces"),
    EvidencePin(367, "apoly/symbolic_jtv_families.py",
                "8ffdff02d5c100203e56edac5245bec68ae433fd90ffc2c004b402910c696070",
                "Coh_poly/work367-symbolic-jtv-families/v1",
                "f9135968d18d29e72d4d1cd1432a08444d3689f52317317d8e101bcb2c0ff022",
                "thirteen trillion virtual systems preserve all proved boundaries"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Criterion:
    name: str
    weight: int


CRITERIA = tuple(Criterion(*row) for row in (
    ("intrinsic-relation", 7), ("trace-duality", 8), ("systems-ci", 7),
    ("integration-residue", 7), ("vanishing-map", 8), ("tame-topology", 6),
    ("wild-arithmetic", 7), ("factorization-tower", 7), ("base-change", 6),
    ("double-grading", 6), ("fold-provenance", 5), ("proof-chart", 4),
    ("higher-coherence", 7), ("symbolic-scale", 5), ("independent-review", 7),
))


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    formulation: str
    criterion_passes: tuple[bool, ...]
    criterion_points: tuple[int, ...]
    score: int
    fatal_falsifier: str | None
    eligible: bool
    selected: bool
    status: str
    retained_strength: str
    reopening_datum: str


def candidate(identifier, formulation, passes, fatal, selected, status,
              retained, reopening):
    points = tuple(criterion.weight if passed else 0
                   for criterion, passed in zip(CRITERIA, passes, strict=True))
    score = sum(points)
    eligible = fatal is None and passes[:4] == (True, True, True, True) and score >= 75
    return Candidate(identifier, formulation, passes, points, score, fatal,
                     eligible, selected, status, retained, reopening)


@dataclass(frozen=True, slots=True)
class Controls:
    evidence_builders_imported: bool
    evidence_reports_replayed: bool
    rubric_changed: bool
    review_points_awarded_early: bool
    fatal_falsifier_ignored: bool
    losing_paths_erased: bool
    universal_carrier_claimed: bool
    ontology_frozen: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    charter_pin: tuple[str, str, str, str]
    charter_pin_ok: bool
    evidence: tuple[EvidencePin, ...]
    evidence_pins_ok: bool
    criteria: tuple[Criterion, ...]
    rubric_weight: int
    available_weight_before_review: int
    candidates: tuple[Candidate, ...]
    selected_identifier: str
    selected_score: int
    unique_selected: bool
    controls: Controls
    conclusion: str
    digest: str


def build_report():
    rows = (
        candidate(
            "trace-dual-residue",
            "perfect trace/residue pairings organized with Jacobian, cotangent, filtered, fold, and cubical adapters",
            (True, True, True, True, False, True, True, True, True, True,
             True, True, True, True, False), None, True,
            "promote-bounded-adapter-theorem",
            "the only candidate retaining perfect integration and every proved typed transport",
            "construct a natural geometric vanishing map and independently review the synthesis"),
        candidate(
            "direct-cotangent-vanishing",
            "a natural quasi-isomorphism directly identifies the Koszul and vanishing complexes",
            (True, False, True, False, False, True, False, True, False, True,
             False, True, False, True, False),
            "eight declared rank isomorphisms provide zero natural geometric chain maps",
            False, "promising-unfinished-adapter",
            "Jacobian length and bounded vanishing rank agree exactly",
            "supply a functorial chain map compatible with coordinate change and towers"),
        candidate(
            "jacobian-determinant",
            "the signed Jacobian determinant is the universal mediator",
            (True, False, True, True, False, True, True, True, True, False,
             True, True, True, True, False),
            "the determinant loses the perfect trace form, full Koszul complex, and depth grading",
            False, "retained-poly-system-carrier",
            "coordinate-natural signed occurrence folds expose genuine cancellation and factorization",
            "enrich the determinant line with a functorial perfect pairing and filtered complex"),
        candidate(
            "depth-rees-grading",
            "ramification depth is intrinsically the second cellular dimension",
            (False, False, False, False, False, False, True, True, True, True,
             False, True, True, True, False),
            "twenty-six graded carriers have no canonical nonzero vertical differential",
            False, "graded-k0-carrier",
            "depth supplies a real independent grading and exact conductor Euler fold",
            "discover a geometric incidence law or convergent filtered comparison"),
        candidate(
            "determinant-k-theory",
            "a determinant line or K0 class alone organizes the unified defect",
            (True, False, True, False, False, True, True, True, True, True,
             True, True, True, True, False),
            "the class records the scalar and signs but forgets the perfect pairing and natural vanishing map",
            False, "stable-decategorified-shadow",
            "additivity, tower multiplication, grading, and cubical transport survive decategorification",
            "lift the class to a paired perfect complex with actual comparison morphisms"),
    )
    return _seal(Report(
        IDENTIFIER, CHARTER_PIN, _sha(CHARTER_PIN[0]) == CHARTER_PIN[1],
        EVIDENCE, all(_sha(row.source_path) == row.source_sha256 for row in EVIDENCE),
        CRITERIA, sum(row.weight for row in CRITERIA),
        sum(row.weight for row in CRITERIA if row.name != "independent-review"),
        rows, rows[0].identifier, rows[0].score,
        sum(row.selected for row in rows) == 1,
        Controls(False, False, False, False, False, False, False, False),
        "the trace-dual/residue mediator wins 82 of 90 available points only as the pairing core of a typed adapter complex; the absent natural vanishing map remains an explicit eight-point obstruction",
        "",
    ))


def verify(report, freeze_digest=True):
    selected = next(row for row in report.candidates if row.selected)
    return (
        report.identifier == IDENTIFIER and report.charter_pin_ok
        and report.evidence_pins_ok
        and tuple(row.work for row in report.evidence) == tuple(range(356, 368))
        and len(report.criteria) == 15 and report.rubric_weight == 97
        and report.available_weight_before_review == 90
        and len(report.candidates) == 5 and report.unique_selected
        and selected.identifier == report.selected_identifier == "trace-dual-residue"
        and selected.score == report.selected_score == 82 and selected.eligible
        and not selected.criterion_passes[4] and not selected.criterion_passes[-1]
        and all(not row.criterion_passes[-1] for row in report.candidates)
        and not any(asdict(report.controls).values())
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 368 JTV mediator tournament")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
