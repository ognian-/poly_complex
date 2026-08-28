"""Work 243 discovery charter for intrinsic higher descent.

The campaign asks whether a third, independently meaningful carrier supplies
its secondary correction from an actual oriented cell.  It compares three
cheap candidates before choosing one, then probes triple overlap, obstruction,
coefficients, laziness, transfer, geometry, and extraction.  This file records
identity hashes but imports and replays no predecessor campaign artifact.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK243_IDENTIFIER = "Coh_poly/work243-intrinsic-higher-descent-charter/v1"
EXPECTED_REPORT_DIGEST = "67b68de3410e728e5cc2614b0976f92d1df717a4842e9c490a7747552b332e21"
ROOT_COMMIT = "a3c794b36cdb5fde548d0ef305f2a2f1bd2363c2"

SOURCE_PINS = (
    ("apoly/coherent_fibered_descent_theorem.py",
     "d797151c1187c8edc9dcff8b8e94bd89f027b8fd25f59296c3c8f11eb0ad3347"),
    ("apoly/coherent_fibered_descent_review.py",
     "48a3698a5cdae52b5383575c22f00864482a8422213f7bc62748437e4e740763"),
    ("apoly/coherent_fiber_descent_capstone.py",
     "e6eba21179a5729126adb89ff87e79f92635bd7e64a29b13fb8bceb0dbf75fae"),
    ("work-242.md",
     "e602d80407cfc0ff17398e778e48c9f4695457bbb0b8a6f6a38b7fe1c3c06970"),
    ("apoly/nonconstant_native_patch.py",
     "1bde5e47f7833ebe3004f58dbd037fd1b74c4eedca1ae8094da9a27b35246c71"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/factor_graph_adapter.py",
     "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2"),
)
IMMUTABLE_PINS = (
    ("theory-14.md",
     "e37eafc0bee371c9e5a1511c1e0e7e3eec320c56078ba08f0474e1caaa2de50c"),
    ("theorem-ledger-14.json",
     "973eb52568fa115358e7817d206246239eb4432ab86c0e184456b0ab1d75e4ae"),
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
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


@dataclass(frozen=True, slots=True)
class Boundary:
    identifier: str
    frozen_evidence: str
    forbidden_inference: str
    reopening_datum: str


BOUNDARIES = (
    Boundary(
        "intrinsic-H",
        "factor H used a contractible thickening and EML H used a rank skip",
        "the recurrence law manufactures a meaningful secondary cell",
        "a supplied carrier 2-cell whose oriented boundary is Qdirect-Qpaste",
    ),
    Boundary(
        "triple-overlap",
        "Work 241 proved binary correction composition and an H comparison",
        "pairwise compatibility implies generic Cech or hyperdescent",
        "three admitted presentations, all edge Q data, and a literal face H",
    ),
    Boundary(
        "semantic-admission",
        "state, proof, branch, history, and Stokes cells have different meaning",
        "any degree-two chain is a semantic, proof, or historical witness",
        "a separately checked admission predicate for each interpretation",
    ),
    Boundary(
        "coefficient-reflection",
        "rectangular transport preserves coherent equations",
        "a nonfaithful coefficient map reflects vanishing obstructions",
        "faithful or split coefficient data, or an explicit killed class",
    ),
    Boundary(
        "dynamic-geometry",
        "static support metrics add observables but do not classify semantics",
        "distance, angle, curvature, or distortion determines coherence",
        "measure changes under paste, fill, contraction, and isometric controls",
    ),
)


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    intrinsic_source: str
    positive_fixture: str
    falsifier: str
    fallback: str


CANDIDATES = (
    Candidate(
        "oriented-cellular-stokes",
        "an admitted oriented 2-cell and its cellular boundary",
        "the triangle boundary compares a direct edge with two pasted edges",
        "reverse one incidence sign or omit the face",
        "retain the exact relative boundary statement without semantic inflation",
    ),
    Candidate(
        "tensor-contraction",
        "a genuine dg tensor associator or syzygy cell",
        "two contraction decompositions differ by the boundary of that cell",
        "strict scalar associativity leaves only H=0 and no intrinsic generator",
        "record tensor compositionality and reopen with a supplied dg associator",
    ),
    Candidate(
        "native-etp-proof",
        "a literal proof constructor with an oriented proof boundary",
        "direct and composed derivations are related by the supplied proof cell",
        "endpoint equality without a constructor supplies no proof H",
        "retain the proof-admission interface without calling it automatic",
    ),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    identifier: str
    question: str
    positive_target: str
    falsifier: str
    cheap_fallback: str


PROBES = (
    Probe(244, "candidate-screen", "which candidate supplies nonzero H intrinsically?",
          "three executable positive/control pairs and a reversible selection",
          "mere equality, declaration, or strict associativity is not intrinsic H",
          "select the strongest exact bounded fixture"),
    Probe(245, "third-carrier", "can the selected carrier support typed correction squares?",
          "oriented chain maps, edge Q, face H, and separate semantic admission",
          "wrong boundary sign or unadmitted face fails",
          "one integral triangle"),
    Probe(246, "triple-overlap", "does a genuine three-presentation panel cohere?",
          "all edge corrections and H filling direct minus pasted on the triple overlap",
          "pairwise edges without the face leave a visible obstruction",
          "one Cech triangle"),
    Probe(247, "obstruction", "what exactly obstructs filling and which signs are forced?",
          "cycle, boundary class, orientation reversal, and absent/nonzero distinction",
          "wrong sign has a literal residual",
          "integral chain quotient"),
    Probe(248, "coefficient-triple", "how does triple coherence change coefficients?",
          "rectangular preservation plus a nonfaithful killed obstruction control",
          "preservation is not called reflection",
          "small integer matrices"),
    Probe(249, "lazy-triangle-family", "can N=10^12 triangles remain closed and local?",
          "symbolic restriction, intersection, union, Q/H provenance, no enumeration",
          "conflicting overlap and ambient iteration are rejected",
          "three finite windows"),
    Probe(250, "three-carrier-recurrence", "what recurs across cellular, factor, and EML carriers?",
          "shared typed equations with carrier-specific origins and admissions",
          "recurrence is not ontology or semantic identity",
          "one bounded witness per carrier"),
    Probe(251, "hdag-transfer", "does intrinsic filling clarify Work2 history folds?",
          "a supplied history triangle separates routes with equal folded endpoints",
          "endpoint equality alone cannot invent history H",
          "three-route DAG panel"),
    Probe(252, "dynamic-geometry", "what changes geometrically under paste, fill, contraction?",
          "explicit length/angle/curvature/distortion trajectories and countercontrols",
          "isometric supports with different admission defeat classification",
          "small weighted triangle"),
    Probe(253, "triple-extraction", "does triple coherence alter admissible extraction?",
          "real lazy candidates filtered by H/provenance before hardware cost",
          "cheapest incoherent candidate is inadmissible and no winner is canonical",
          "four candidate schemas"),
    Probe(254, "tournament", "which exact intersection deserves promotion?",
          "frozen scoring after evidence and preserved losing paths",
          "narrative preference cannot change the rubric",
          "35-point bounded tournament"),
    Probe(255, "promotion", "what is the largest exact intrinsic higher-descent theorem?",
          "generic algebraic spine plus bounded carrier corollaries and failures",
          "no automatic fillers, generic semantics, or coefficient reflection",
          "finite free integral complexes"),
    Probe(256, "independent-review", "does clean reconstruction recover every boundary?",
          "review, Theory/Ledger 15, atlas, and no-replay capstone",
          "attacks on sign, absence, reflection, admission, and publication scope",
          "fresh integer implementation"),
)


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int
    question: str


CRITERIA = (
    Criterion("exact-boundary", 6, "is Qdirect-Qpaste=dH a literal typed identity?"),
    Criterion("intrinsic-origin", 5, "does H come from an admitted carrier cell?"),
    Criterion("triple-overlap", 5, "are all three presentations and overlaps present?"),
    Criterion("independent-carrier", 5, "is this genuinely distinct from factor and EML?"),
    Criterion("coefficient-interchange", 4, "does rectangular transport preserve the triangle?"),
    Criterion("obstruction-control", 5, "are absence, nonzero class, killed class, and sign separated?"),
    Criterion("topology-geometry", 3, "does topology or dynamic geometry add information?"),
    Criterion("bounded-lazy", 2, "is the claim local, indexed, auditable, and reopenable?"),
)


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_report_replayed: bool
    theorem_preclaimed: bool
    ontology_frozen: bool
    automatic_H_assumed: bool
    generic_descent_assumed: bool
    semantic_meaning_inferred: bool
    coefficient_reflection_assumed: bool
    metric_classification_assumed: bool
    failed_candidate_erased: bool
    tournament_after_evidence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work243Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    immutable_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins_ok: bool
    boundaries: tuple[Boundary, ...]
    candidates: tuple[Candidate, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    work_range: tuple[int, int]
    criterion_weight: int
    controls: Controls
    governing_rule: str
    conclusion: str
    digest: str


def build_work243_report() -> Work243Report:
    return _seal(Work243Report(
        WORK243_IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, IMMUTABLE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        BOUNDARIES, CANDIDATES, PROBES, CRITERIA, (243, 256),
        sum(row.weight for row in CRITERIA),
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, True, "")),
        "freeze evidence, not ontology",
        "screen intrinsic-H candidates before constructing triple descent",
        "",
    ))


def verify_work243_report(report: Work243Report) -> bool:
    controls = report.controls
    return (
        report.identifier == WORK243_IDENTIFIER
        and report.root_commit == ROOT_COMMIT
        and report.source_pins_ok and report.immutable_pins_ok
        and report.work_range == (243, 256)
        and tuple(row.work for row in report.probes) == tuple(range(244, 257))
        and len(report.candidates) == 3
        and len({row.identifier for row in report.probes}) == 13
        and report.criterion_weight == 35
        and not any((controls.predecessor_report_replayed,
                     controls.theorem_preclaimed, controls.ontology_frozen,
                     controls.automatic_H_assumed, controls.generic_descent_assumed,
                     controls.semantic_meaning_inferred,
                     controls.coefficient_reflection_assumed,
                     controls.metric_classification_assumed,
                     controls.failed_candidate_erased))
        and controls.tournament_after_evidence
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work243Report:
    report = build_work243_report()
    if not verify_work243_report(report):
        raise AssertionError("Work-243 charter verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
