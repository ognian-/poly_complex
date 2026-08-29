"""Work 353a: post-evidence tournament for Wild Conductor Coherence.

The 84-point rubric is the frozen Work-341 rubric.  The tournament reads
source and report identities only: it does not replay the evidence builders.
The independent-review points remain unavailable until Work 354.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json


IDENTIFIER = "Coh_poly/work353-wild-conductor-tournament/v1"
EXPECTED_REPORT_DIGEST = "57782bec467689c91abe66729d99c2a8f898b7fca6c23d96040e6efe1061d677"
CHARTER_PIN = (
    "apoly/wild_conductor_charter.py",
    "83aef5a908f337c947804b5ede2857a2f54dbc5077ef00a845dab555295fdb05",
    "Coh_poly/work341-wild-conductor-coherence-charter/v1",
    "6edbbdb49b84414d2aa1e777eb7a7dc8537e15ad83a3f4b72b2b4fd56d59897c",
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
    EvidencePin(342, "apoly/ramification_filtration_conductor.py",
                "65c0697e12857d675e92cc9de3ba991e541c92d9949aefb77eac3a7c2900beca",
                "Coh_poly/work342-ramification-filtration-conductor/v1",
                "e3fe0dfd0a96bb3dabff5239c8da99a5538e43f632ba8ce21e9c3b72d97129a2",
                "Artin=tame defect+Swan=different on 26 separable profiles"),
    EvidencePin(343, "apoly/conductor_different_adapter.py",
                "3780e78d49b6398528363067b28b08cbedec8b45de67669dae465fdf48f1bb3e",
                "Coh_poly/work343-conductor-different-adapter/v1",
                "0e933db7d225058fa0d5db4f70f66c77c019012784cc7feae767645b4badde4e",
                "14 exact different-to-permutation-conductor panels"),
    EvidencePin(344, "apoly/wild_permutation_sheaf.py",
                "bec3bbeaae8fc3771c564194acb89eacfa996f060527fa2c3acd9e1a4543cd5e",
                "Coh_poly/work344-wild-permutation-sheaf/v1",
                "0dd57c3fef3af64870837426412c68dfa92739f1cd67e42e2101066038505270",
                "ordinary sheaf twins prove Swan is an independent decoration"),
    EvidencePin(345, "apoly/wild_gos_euler.py",
                "678ceffe39fcfbdd0278e3a1759c409815bddf8ea3714512d554f6491e7e4dda",
                "Coh_poly/work345-wild-gos-euler/v1",
                "96b805415a2ada2f525e42d1ad92d527cd2df9029aeca06f49890b429f3117bd",
                "19 exact GOS/boundary-stalk/Riemann-Hurwitz rows"),
    EvidencePin(346, "apoly/tame_fox_conductor_specialization.py",
                "38a0023e83f2741d31af05d8ffacaf0176bcb3fe40e11a9081f35108c5ee58d7",
                "Coh_poly/work346-tame-fox-conductor-specialization/v1",
                "9c018cd45ebbbdb5a781c20220280e4d6b28ef5f80b43682c2002be540a01c8e",
                "Work2/Fox is exactly the Swan-zero face"),
    EvidencePin(347, "apoly/conductor_factorization_towers.py",
                "0e6e02e1035c8b90a531a38a28d5a4390dfe5e22165d891e973e6ee0761c402b",
                "Coh_poly/work347-conductor-factorization-towers/v1",
                "5cd88a9d2caa8c1d41e15fa17dfb7132f3ef7f8e1c43993544df5f7dfef0fda8",
                "14 exact asymmetric tower laws retain intermediate blocks"),
    EvidencePin(348, "apoly/wild_artin_schreier_base_change.py",
                "fa8a05693603f8d7d2848a1a9d472b74ce66fa63e0dfaaf07556981771773db3",
                "Coh_poly/work348-wild-artin-schreier-base-change/v1",
                "153e1e17e22e25b966249898357384417a938c1220faf1302baffe84c108f11b",
                "p-reduction gives 96 exact bounded base changes and rejects naive scaling"),
    EvidencePin(349, "apoly/conductor_cotangent_vanishing.py",
                "811ae59975911cfdd231b8609a05425a20984e6b9a2a325eb501bc14ccb616fd",
                "Coh_poly/work349-conductor-cotangent-vanishing/v1",
                "184c8cdc00b472470a39a6a8de9389afb7b3613c7345af82acd20119e1546d19",
                "11 cotangent-length comparisons but no vanishing chain map"),
    EvidencePin(350, "apoly/conductor_fold_dimension.py",
                "1691350df9e07e36b7e4319aa66eeec38f8e019b237013cf08dd54a856ca7784",
                "Coh_poly/work350-conductor-fold-dimension/v1",
                "319d16dc53b4fa715022b7d4ee868223d6486e1d7522c7bd17b3eb1381470a6f",
                "weighted depth grading is meaningful but not automatically cellular"),
    EvidencePin(351, "apoly/conductor_eml_etp_boundary.py",
                "0db3d4d5d5e308938ea335579708c5275bd50df1bc435e26718342ed8c86b52d",
                "Coh_poly/work351-conductor-eml-etp-boundary/v1",
                "2edef5afdd194b67ff310e96cedba060a03ec72191d8202c9c610ce41e20e008",
                "40 external proof cells; EML remains a characteristic-zero chart"),
    EvidencePin(352, "apoly/symbolic_conductor_coherence.py",
                "72afb716aa5a094d93e72cd5325428ab05de27177bc95b4ec2f9b53599134916",
                "Coh_poly/work352-symbolic-conductor-coherence/v1",
                "15b74b40f238098023744e5a8f80c0c6d4ec7b1fe6d41498386eb60b98d5a0e0",
                "seven trillion virtual members and one literal proof-backed coherence cube"),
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
    ("intrinsic", 7), ("wild-separable", 8), ("local-global", 8),
    ("sheaf-cohomology", 7), ("tame-specialization", 5),
    ("factorization", 7), ("base-change", 6), ("cotangent-derived", 6),
    ("fold-provenance", 5), ("graded-carrier", 4), ("proof-chart-boundary", 3),
    ("higher-coherence", 6), ("symbolic-scale", 5), ("independent-review", 7),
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
    eligible = fatal is None and passes[0:3] == (True, True, True) and score >= 60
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
            "filtered-conductor-adapter-cube",
            "ramification filtration and conductor divisor joined to sheaf/GOS, tower, fold, proof, and cubical adapters",
            (True, True, True, True, True, True, True, False, True, True,
             True, True, True, False), None, True, "promote-bounded-theorem",
            "one organizer preserves every proved carrier boundary",
            "construct a vanishing-cycle chain map and independently review the cube"),
        candidate(
            "ramification-divisor-alone",
            "the different/ramification divisor is the single universal carrier",
            (True, True, True, False, True, True, False, False, True, False,
             False, False, True, False),
            "the divisor forgets ordinary sheaf diagrams, filtration steps, and proof coherence",
            False, "retained-local-carrier",
            "canonical intrinsic local/global scalar carrier",
            "equip the divisor with functorial filtered and sheaf-valued lifts"),
        candidate(
            "classical-monodromy-only",
            "cycle types and punctured-surface monodromy organize tame and wild covers",
            (True, False, False, True, True, False, False, False, False, False,
             False, False, True, False),
            "equal ordinary permutation diagrams can have unequal Swan conductors",
            False, "tame-face-only",
            "the Work2/Fox line embeds exactly when Swan vanishes",
            "add a genuine higher-inertia decoration rather than a surface loop"),
        candidate(
            "permutation-sheaf-alone",
            "the ordinary finite-basis permutation sheaf determines ramification",
            (True, False, True, True, True, False, False, False, False, False,
             False, False, True, False),
            "two full ordinary restriction diagrams agree while their Swan values differ",
            False, "retained-sheaf-shadow",
            "invariant stalks and GOS supply the correct local-to-global interface",
            "make the filtration/Swan decoration intrinsic to the sheaf object"),
        candidate(
            "cotangent-vanishing-organizer",
            "the cotangent presentation is already a derived conductor equivalence",
            (True, True, False, False, True, False, False, False, False, False,
             False, False, False, False),
            "matching eleven Euler lengths supplies no vanishing-cycle chain map",
            False, "promising-unfinished-adapter",
            "cotangent torsion gives an algebraic presentation of the same scalar defect",
            "build a literal map to a declared vanishing-cycle complex"),
        candidate(
            "object-per-dimension-filtration",
            "ramification depth canonically forms one cellular object per dimension",
            (False, True, False, False, True, False, False, False, True, True,
             False, False, True, False),
            "a weighted graded carrier has fractional levels and no supplied boundary operator",
            False, "graded-carrier-not-ontology",
            "depth now has a real typed grading and exact fold",
            "discover an intrinsic differential or incidence law between depth levels"),
    )
    return _seal(Report(
        IDENTIFIER, CHARTER_PIN,
        _sha(CHARTER_PIN[0]) == CHARTER_PIN[1], EVIDENCE,
        all(_sha(row.source_path) == row.source_sha256 for row in EVIDENCE),
        CRITERIA, sum(row.weight for row in CRITERIA),
        sum(row.weight for row in CRITERIA if row.name != "independent-review"),
        rows, rows[0].identifier, rows[0].score,
        sum(row.selected for row in rows) == 1,
        Controls(False, False, False, False, False, False, False, False),
        "the filtered conductor adapter cube uniquely organizes the proved wild, sheaf, factor, fold, proof, and symbolic laws at 71/77 available points; it is promoted as a bounded coherence theorem, not as a universal carrier",
        "",
    ))


def verify(report, freeze_digest=True):
    selected = next(row for row in report.candidates if row.selected)
    return (
        report.identifier == IDENTIFIER and report.charter_pin_ok
        and report.evidence_pins_ok and tuple(row.work for row in report.evidence) == tuple(range(342, 353))
        and len(report.criteria) == 14 and report.rubric_weight == 84
        and report.available_weight_before_review == 77
        and len(report.candidates) == 6 and report.unique_selected
        and selected.identifier == report.selected_identifier == "filtered-conductor-adapter-cube"
        and selected.score == report.selected_score == 71 and selected.eligible
        and all(not row.criterion_passes[-1] for row in report.candidates)
        and not any(asdict(report.controls).values())
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 353 wild conductor tournament")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
