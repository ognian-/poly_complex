"""Work 230: discovery charter for coherent fibered descent.

The charter starts from two negative results, not from a chosen ontology:
corrected cone transport does not restrict literally to kernels, and the
previous extraction query had no lazy indexed candidate carrying Q and H.
It freezes the questions, controls, and tournament order for Works 231--242.
No predecessor report is replayed and no theorem is preclaimed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK230_IDENTIFIER = "Coh_poly/work230-coherent-fiber-descent-charter/v1"
EXPECTED_REPORT_DIGEST = "b891ff780117af46f16484c7ae3f4a260c9f7ac5cca4428ad9debee0716acbd2"
ROOT_COMMIT = "380d8525ee576f4823f5011a59e6be167580a71c"
SOURCE_PINS = (
    ("apoly/coherent_decorated_base_change_theorem.py",
     "e589fd125ebbadba55c258b5733c2a4c5b3185564da7006efae4643ac1a64f95"),
    ("apoly/coherent_decorated_base_change_review.py",
     "bed4485304e4ebe9816d1e105684cdde83eed62a9a06ac0c63e55e1f75f20f1d"),
    ("apoly/coherent_base_change_capstone.py",
     "539a4c1abce7c1beffb14e140d5667f1830ec8b7b87262b38aea3675cfa0e884"),
    ("work-229.md",
     "e1800d06b2c08f7a4503eaaca8246b74ecf237edba964f051e028b6056774ec3"),
)
IMMUTABLE_PINS = (
    ("theory-13.md",
     "1d4f56cae292964f465ea517ff5f2b6dd9e5a2fe03e26b8dfd3b26712c51b024"),
    ("theorem-ledger-13.json",
     "05308287bee7a05f3aed2c32e813d3177cd66069c8a1813f0112a865cf248759"),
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


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


@dataclass(frozen=True, slots=True)
class Boundary:
    identifier: str
    frozen_evidence: str
    forbidden_inference: str
    reopening_datum: str


BOUNDARIES = (
    Boundary("kernel", "R need not carry ker(F) to ker(G) when GR-SF=dQ+Qd",
             "Q proves literal kernel naturality",
             "replace the strict kernel by a derived or homotopy fiber"),
    Boundary("indexed-interface", "the Work-226 full-correction query had no candidate",
             "generic sparse descent already supplies H/provenance",
             "construct an actual lazy candidate carrying Q and H"),
    Boundary("meaning", "branch, proof, factor, and history data require admission",
             "a bare chain correction infers semantic meaning",
             "exhibit an independent carrier with its own guards"),
    Boundary("geometry", "metric probes previously separated several carriers",
             "metric correlation is semantic equivalence",
             "test correction supports with explicit countercontrols"),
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
    Probe(231, "homotopy-fiber", "does Q induce a map of homotopy fibers?",
          "derive the forced -Q block and recover a lost kernel cycle",
          "missing and opposite signs leave a chain residual",
          "two-term contractible fixture"),
    Probe(232, "interchange", "does rectangular coefficient change commute with restriction and gluing?",
          "literal Kronecker/restriction square and unique compatible union",
          "wrong tensor order or conflicting overlap is rejected",
          "two overlapping sparse blocks"),
    Probe(233, "factor-indexed-H", "can a trillion-scale factor schema carry nonzero Q and H lazily?",
          "closed observations with direct/pasted Q and a genuine degree-two filler",
          "erasing the coherence thickening destroys H",
          "three adjacent blocks"),
    Probe(234, "eml-branch-indexed", "does the mechanism recur in an interacting analytic carrier?",
          "EML occurrence diamonds with branch local-system coefficients and overlaps",
          "crossing the discriminant or dropping the halo fails admission",
          "two-sheet finite local panel"),
    Probe(235, "hdag-transition-fiber", "what does a transition resolution leave in the fiber?",
          "identify transition/history classes or an exact obstruction",
          "equal fold endpoints are not called chain equivalence",
          "small P4 transition fixture"),
    Probe(236, "factor-etp-conormal", "can factor correction carry an ETP proof across COPY?",
          "explicit proof adapter transported by the diagonal coefficient map",
          "the anti-diagonal conormal has no symmetric integral collapse",
          "rank-one proof cell"),
    Probe(237, "support-geometry", "do lengths, angles, curvature, or distortion detect coherence?",
          "cross-carrier measurements with a useful discriminator",
          "isometric or permuted controls break semantic overclaim",
          "small support graphs"),
    Probe(238, "typed-extraction", "does a real lazy correction interface change extraction?",
          "admissible Q-only and Q/H candidates with two target winners",
          "type filtering precedes costing and no canonical winner",
          "four finite schemas"),
    Probe(239, "cross-carrier-descent", "what exact law survives factor and EML gluing?",
          "a coefficient-aware fiber/restriction/Fubini intersection",
          "a noncommuting guard or overlap remains visible",
          "one overlap square per carrier"),
    Probe(240, "tournament", "which intersection deserves promotion?",
          "score only preregistered evidence and preserve losers",
          "no theorem selected by narrative preference",
          "bounded weighted rubric"),
    Probe(241, "promotion", "what is the largest exact surviving theorem?",
          "generic algebraic spine plus explicitly bounded carrier corollaries",
          "failed literal-kernel and generic-semantic formulations remain",
          "finite free integral complexes"),
    Probe(242, "independent-review", "does clean reconstruction recover every sign and boundary?",
          "review, successor theory/ledger, and no-replay capstone",
          "attacks on signs, types, branches, and strength",
          "read-only publication audit"),
)


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int
    question: str


CRITERIA = (
    Criterion("exact-chain-law", 6, "is the map typed and its differential identity literal?"),
    Criterion("falsifier", 5, "does a nearby wrong sign/map/guard fail?"),
    Criterion("independent-carrier", 5, "does it recur in factor and EML/branch data?"),
    Criterion("lazy-coherence", 5, "does N=10^12 data retain Q, H, and provenance locally?"),
    Criterion("interchange", 4, "do coefficients and restrictions commute exactly?"),
    Criterion("topological-contact", 3, "does HDAG/Work2 or conormal data sharpen it?"),
    Criterion("geometric-content", 2, "does geometry discriminate without overclaim?"),
    Criterion("bounded-next-step", 2, "is the surviving claim auditable and reopenable?"),
)


@dataclass(frozen=True, slots=True)
class CharterControls:
    predecessor_report_replayed: bool
    theorem_preclaimed: bool
    ontology_frozen: bool
    literal_kernel_naturality_assumed: bool
    generic_descent_assumed: bool
    branch_semantics_inferred: bool
    metric_semantics_inferred: bool
    cost_order_canonicalized: bool
    failed_results_erased: bool
    tournament_after_evidence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work230Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    immutable_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins_ok: bool
    boundaries: tuple[Boundary, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    work_range: tuple[int, int]
    criterion_weight: int
    controls: CharterControls
    governing_rule: str
    conclusion: str
    digest: str


def build_work230_report() -> Work230Report:
    return _seal(Work230Report(
        WORK230_IDENTIFIER, ROOT_COMMIT, SOURCE_PINS, IMMUTABLE_PINS,
        all(_sha(path) == expected for path, expected in SOURCE_PINS),
        all(_sha(path) == expected for path, expected in IMMUTABLE_PINS),
        BOUNDARIES, PROBES, CRITERIA, (230, 242),
        sum(row.weight for row in CRITERIA),
        _seal(CharterControls(False, False, False, False, False, False,
                              False, False, False, True, "")),
        "freeze evidence, not ontology",
        "attack the homotopy-fiber and lazy-coherence gap before promotion",
        "",
    ))


def verify_work230_report(report: Work230Report) -> bool:
    return (
        report.identifier == WORK230_IDENTIFIER
        and report.root_commit == ROOT_COMMIT
        and report.source_pins_ok and report.immutable_pins_ok
        and report.work_range == (230, 242)
        and tuple(row.work for row in report.probes) == tuple(range(231, 243))
        and len({row.identifier for row in report.probes}) == 12
        and report.criterion_weight == 32
        and not any((report.controls.predecessor_report_replayed,
                     report.controls.theorem_preclaimed,
                     report.controls.ontology_frozen,
                     report.controls.literal_kernel_naturality_assumed,
                     report.controls.generic_descent_assumed,
                     report.controls.branch_semantics_inferred,
                     report.controls.metric_semantics_inferred,
                     report.controls.cost_order_canonicalized,
                     report.controls.failed_results_erased))
        and report.controls.tournament_after_evidence
        and report.digest == _digest(replace(report, digest=""))
    )


def self_check() -> Work230Report:
    report = build_work230_report()
    if not verify_work230_report(report):
        raise AssertionError("Work-230 charter verification failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
