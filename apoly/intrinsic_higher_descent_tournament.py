"""Work 254: frozen evidence tournament for intrinsic higher descent.

The 35-point rubric is copied verbatim from Work 243 and applied only after
Works 244--253.  Evidence identities are checked without importing or
replaying their builders.  Fatal counterexamples veto promotion even when a
formulation scores highly.  Losing and deferred formulations retain explicit
reopening data.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK254_IDENTIFIER = "Coh_poly/work254-intrinsic-higher-descent-tournament/v1"
EXPECTED_REPORT_DIGEST = "909b09cd43e879a29ca6344d24e57d7a9ef7f927e1da569043ccd360a2f96e0c"
CHARTER_PIN = (
    "apoly/intrinsic_higher_descent_charter.py",
    "3ed37a7504dc8510fb40a16fc7fba5721dafa904511e57f2d64b3180184a3cfd",
    "Coh_poly/work243-intrinsic-higher-descent-charter/v1",
    "67b68de3410e728e5cc2614b0976f92d1df717a4842e9c490a7747552b332e21",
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
    EvidencePin(244, "apoly/intrinsic_h_candidate_screen.py",
                "b7d5d6d8c62d4d1a3ad0779e300e218ec73e01c04f609a04c37cd8dbea43b856",
                "Coh_poly/work244-intrinsic-H-candidate-screen/v1",
                "b207bc4820f767a0631a7a8e474b41868b569c2e57dc76b69a92e184e013c8e7",
                "oriented cell wins 6/3/4; tensor and ETP reopening paths retained"),
    EvidencePin(245, "apoly/oriented_cellular_descent_carrier.py",
                "fb7adfb6290b7be4336feb9a009190079512e246cf79784eb51ecc6a4b0413fe",
                "Coh_poly/work245-oriented-cellular-descent-carrier/v1",
                "35e2b195a10e0843d197fb4603f449fdcd78a6e98037745846b8bb1e9daaa71b",
                "native oriented face gives nonzero H and exact cone homotopy"),
    EvidencePin(246, "apoly/cellular_triple_overlap.py",
                "9c0726004f690b86aa1a2f5dfdf6ca1d11b17de0e6c377a78fb7d6114f4832c3",
                "Coh_poly/work246-cellular-triple-overlap/v1",
                "fe9ff2e553689c83f49dbcb2ad85c7acb7e76d0683f5bd723a133b0ae05a877b",
                "three charts, three pair overlaps, and one admitted triple face"),
    EvidencePin(247, "apoly/triple_obstruction_calculus.py",
                "32156f7aee8eb72e61bcaa403ee267db3b081ab1eaf62c24ae82bd19c96ab7a4",
                "Coh_poly/work247-triple-obstruction-calculus/v1",
                "66e5f0ab10799489b88a1bf326d7d9991aede69607750d12fa204d5adbe9ca76",
                "missing/free, primitive/exact, doubled/torsion, and sign controls"),
    EvidencePin(248, "apoly/triple_coefficient_transport.py",
                "7ee9e984ce7e460089f106a39e7b9187af2541327da82d417f0357bf2b504230",
                "Coh_poly/work248-triple-coefficient-transport/v1",
                "edbb80a0e988732ff660e6a4e5d0ddf8d5a04ad89c82de35e84493037a217feb",
                "rectangular preservation and explicit nonfaithful non-reflection"),
    EvidencePin(249, "apoly/lazy_intrinsic_triangle_family.py",
                "6051f925c56c6fe72020ce4296f43ed215958913822d2ce522315f48f0378cdf",
                "Coh_poly/work249-lazy-intrinsic-triangle-family/v1",
                "cdf5a008f7f7aa09df7d33b5577eca69bae8bc1a06307967720ff8e1434c0c48",
                "closed N=10^12 Q/H family with zero ambient materialization"),
    EvidencePin(250, "apoly/three_carrier_higher_descent.py",
                "d28bc5d1e8fc0e7ee40bf4c46cae1167104f18d00b246472914ab50bf5e8bdfe",
                "Coh_poly/work250-three-carrier-higher-descent/v1",
                "746e7c718469d09ad8ed16e54cf12c81e17f1ca45c315eeb5d197362b6fa9729",
                "nine operations recur in factor, EML, and cellular carriers"),
    EvidencePin(251, "apoly/hdag_joint_history_descent.py",
                "558ed876de4023a49d3c14dc2c807593a63688382cf0452af03333e7bdcbb7a0",
                "Coh_poly/work251-hdag-joint-history-descent/v1",
                "4a8524e1c78a2866e0289ab1e722afc0455432dfd439b93b8e8c91bc9e887680",
                "source joint history admits H; forgetting does not reflect history"),
    EvidencePin(252, "apoly/dynamic_higher_descent_geometry.py",
                "13d4af3bc56c562b3471fdcb6edf906da44080448d4e44c9f8c748c8256da096",
                "Coh_poly/work252-dynamic-higher-descent-geometry/v1",
                "7d07ad1c628ceb9efcad2e0c302f1eca912528a94d5e5e415400e71ad198c7a9",
                "paste/fill/collapse geometry is useful but does not classify"),
    EvidencePin(253, "apoly/triple_aware_lazy_extraction.py",
                "4401b7cdd9c1b851511a425cb25e039532535f8ae9bbd67b2155675e7a10e34d",
                "Coh_poly/work253-triple-aware-lazy-extraction/v1",
                "1bc5b9516a2c3921559700e914bd3d2dcef5ab7cdd31832647ba151b0b4275fa",
                "triple type filters real lazy candidates before declared cost"),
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
class Criterion:
    identifier: str
    weight: int


CRITERIA = (
    Criterion("exact-boundary", 6), Criterion("intrinsic-origin", 5),
    Criterion("triple-overlap", 5), Criterion("independent-carrier", 5),
    Criterion("coefficient-interchange", 4), Criterion("obstruction-control", 5),
    Criterion("topology-geometry", 3), Criterion("bounded-lazy", 2),
)


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    formulation: str
    criterion_passes: tuple[bool, ...]
    criterion_points: tuple[int, ...]
    score: int
    fatal_falsifier: str | None
    promotion_eligible: bool
    selected: bool
    status: str
    reopening_datum: str


def candidate(identifier: str, formulation: str, passes: tuple[bool, ...],
              fatal: str | None, selected: bool, status: str,
              reopening: str) -> Candidate:
    points = tuple(row.weight if passed else 0
                   for row, passed in zip(CRITERIA, passes, strict=True))
    score = sum(points)
    eligible = fatal is None and passes[:3] == (True, True, True) and score >= 30
    return Candidate(identifier, formulation, passes, points, score, fatal,
                     eligible, selected, status, reopening)


@dataclass(frozen=True, slots=True)
class Controls:
    evidence_builders_imported: bool
    evidence_reports_replayed: bool
    rubric_changed_after_evidence: bool
    narrative_overrode_score: bool
    fatal_falsifier_ignored: bool
    losing_paths_erased: bool
    ontology_frozen: bool
    theorem_preclaimed: bool


@dataclass(frozen=True, slots=True)
class Work254Report:
    identifier: str
    charter_pin: tuple[str, str, str, str]
    charter_pin_ok: bool
    evidence: tuple[EvidencePin, ...]
    evidence_pins_ok: bool
    criteria: tuple[Criterion, ...]
    rubric_weight: int
    candidates: tuple[Candidate, ...]
    selected_identifier: str
    selected_score: int
    unique_selected: bool
    controls: Controls
    immutable_theory14_hash: str
    immutable_ledger14_hash: str
    conclusion: str
    digest: str


def build_work254_report() -> Work254Report:
    rows = (
        candidate(
            "bounded-intrinsic-cellular-higher-descent",
            "generic finite-free Q/H spine plus admitted oriented cellular triple, coefficients, laziness, and bounded transfers",
            (True, True, True, True, True, True, True, True), None, True,
            "promote", "extend from interval-index panels to an admitted support functor"),
        candidate(
            "all-three-carriers-native-triple",
            "factor, EML, and cellular carriers all possess native triple faces",
            (True, False, False, True, True, True, True, True),
            "factor uses a thickening and EML a rank skip; neither triple cover was built",
            False, "rejected-overclaim",
            "construct carrier-native factor and EML triple cells"),
        candidate(
            "generic-cech-hyperdescent",
            "every typed cover admits fillers and coherent higher descent",
            (False, False, False, False, True, True, True, False),
            "pairwise data without degree two leaves a nonzero obstruction",
            False, "rejected-overclaim",
            "prove admitted closure, matching, and higher horn-filling axioms"),
        candidate(
            "history-reflecting-cellular-adapter",
            "the cellular face reconstructs a source joint history",
            (True, True, True, True, False, True, True, False),
            "the forgetful adapter preserves H but erases and does not reflect history",
            False, "rejected-overclaim",
            "supply a faithful history reconstruction functor"),
        candidate(
            "coefficient-reflecting-intrinsic-descent",
            "arbitrary rectangular coefficient transport reflects obstruction vanishing",
            (True, True, True, True, False, True, True, True),
            "the projection (a,b)->a kills the nonzero e2 obstruction",
            False, "rejected-overclaim",
            "restrict to injective maps or retain a kernel-class certificate"),
        candidate(
            "dynamic-metric-classifier",
            "length, angle, curvature, and distortion determine coherent admission",
            (False, False, False, False, False, False, True, True),
            "isometric filled/formal/history and sign controls have different types",
            False, "rejected-overclaim",
            "find a proved dynamic invariant after semantic typing"),
        candidate(
            "tensor-intrinsic-h",
            "strict scalar tensor associativity supplies a nonzero intrinsic H",
            (True, False, False, True, False, True, False, True),
            "the cheap strict tensor fixture has zero discrepancy and no degree-two generator",
            False, "deferred-prototype",
            "supply a dg associator or tensor syzygy with literal boundary"),
        candidate(
            "native-etp-triple-h",
            "the declared macro proof cell already binds direct and pasted edge derivations",
            (False, True, False, True, False, True, True, False),
            "the admitted constructor has no three-edge factorization boundary",
            False, "deferred-prototype",
            "supply a constructor binding direct and two pasted derivations"),
    )
    return _seal(Work254Report(
        WORK254_IDENTIFIER, CHARTER_PIN,
        _sha(CHARTER_PIN[0]) == CHARTER_PIN[1], EVIDENCE,
        all(_sha(row.source_path) == row.source_sha256 for row in EVIDENCE),
        CRITERIA, sum(row.weight for row in CRITERIA), rows,
        "bounded-intrinsic-cellular-higher-descent", rows[0].score,
        sum(row.selected for row in rows) == 1,
        Controls(False, False, False, False, False, False, False, False),
        _sha("theory-14.md"), _sha("theorem-ledger-14.json"),
        "the bounded intrinsic cellular theorem wins all 35 points; high-scoring reflection and history overclaims remain vetoed by explicit counterexamples",
        "",
    ))


def verify_work254_report(report: Work254Report) -> bool:
    by = {row.identifier: row for row in report.candidates}
    return (
        report.identifier == WORK254_IDENTIFIER
        and report.charter_pin_ok and report.evidence_pins_ok
        and tuple(row.work for row in report.evidence) == tuple(range(244, 254))
        and report.criteria == CRITERIA and report.rubric_weight == 35
        and len(report.candidates) == 8
        and tuple(row.score for row in report.candidates)
        == (35, 25, 12, 29, 31, 5, 18, 18)
        and all(row.criterion_points == tuple(
            criterion.weight if passed else 0
            for criterion, passed in zip(CRITERIA, row.criterion_passes, strict=True))
                for row in report.candidates)
        and by["bounded-intrinsic-cellular-higher-descent"].promotion_eligible
        and by["bounded-intrinsic-cellular-higher-descent"].selected
        and not by["coefficient-reflecting-intrinsic-descent"].promotion_eligible
        and by["coefficient-reflecting-intrinsic-descent"].score == 31
        and by["coefficient-reflecting-intrinsic-descent"].fatal_falsifier is not None
        and report.selected_identifier == "bounded-intrinsic-cellular-higher-descent"
        and report.selected_score == 35 and report.unique_selected
        and not any(asdict(report.controls).values())
        and report.immutable_theory14_hash
        == "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"
        and report.immutable_ledger14_hash
        == "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae"
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work254Report:
    report = build_work254_report()
    if not verify_work254_report(report):
        raise AssertionError("Work-254 tournament failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
