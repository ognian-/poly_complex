"""Work 257 discovery charter for tetrahedral coherence.

The charter is deliberately prior to construction.  It freezes the graded
Q/H/K equations, the quadruple-overlap and obstruction duties, five semantic
candidate paths, falsifiers, a 42-point tournament, and the exact campaign
order.  Predecessor evidence is identified by hashes and never replayed.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK257_IDENTIFIER = "Coh_poly/work257-tetrahedral-coherence-charter/v1"
EXPECTED_REPORT_DIGEST = "62df9b29916f72979ebaad92583869cee5eb1167ba71978bab3f901707451a62"
ROOT_COMMIT = "7e38d75925aa3107bd7e2c0cab9b64801dbe973c"

SOURCE_PINS = (
    ("apoly/intrinsic_cellular_higher_descent_theorem.py",
     "416dca1271c83d1861769b6debebccd1f492b1a24d007e142e958c45303a71c8"),
    ("apoly/intrinsic_cellular_higher_descent_review.py",
     "3b1a6d1fc3b418d0ddff0e931f98458832f1dd1f572a0b598e4af2c5b29a8710"),
    ("apoly/intrinsic_higher_descent_capstone.py",
     "4aa59260bcb1e3e414a012e9462463aa8c3133f1f14b9b7ee26abb4f2be07722"),
    ("work-256.md",
     "a06073db9ba83ebf3dfdda2fb3d2af77adead49891cc083b899a3acb60ab8a56"),
    ("apoly/factor_etp_conormal_adapter.py",
     "bd03a2ebcbe8fda6a356dfd58b2d99467950a6f0f0e4c180a0ec7dc24d033bcb"),
    ("apoly/native_etp_proof_lift.py",
     "9d774f24fdf58724b67996a4336e0754efa160397064200b3438d1e923eb3c2d"),
    ("apoly/indexed_eml_branch_coherence.py",
     "58b56bfe6bd36069de5d849437ab97c21e87d81d9c2b6c371124a255116a83cf"),
    ("apoly/hdag_joint_history_descent.py",
     "558ed876de4023a49d3c14dc2c807593a63688382cf0452af03333e7bdcbb7a0"),
)
IMMUTABLE_PINS = (
    ("theory-15.md",
     "1c0afa155f98203bd01aa663a7f69540e9f88c41b9b099090d33fe426db73847"),
    ("theorem-ledger-15.json",
     "5e7aeefb21294dcde104143ec782e75c051c1497caa87013866458bbd6b3636e"),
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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


@dataclass(frozen=True, slots=True)
class Law:
    degree: int
    datum: str
    equation: str
    geometric_boundary: str
    wrong_sign_attack: str


LAWS = (
    Law(1, "Q", "delta(Q)=dQ+Qd", "edge endpoints",
        "replace +Qd by -Qd in a source with nonzero differential"),
    Law(2, "H", "delta(H)=dH-Hd", "oriented triangle boundary",
        "hold orientation fixed and use H=+f instead of H=-f"),
    Law(3, "K", "delta(K)=dK+Kd", "oriented tetrahedron boundary",
        "hold face orientation fixed and reverse only K"),
)


@dataclass(frozen=True, slots=True)
class Boundary:
    identifier: str
    frozen_evidence: str
    forbidden_inference: str
    reopening_datum: str


BOUNDARIES = (
    Boundary("tertiary-cell",
             "Work 255 supplied a native face H but no relation among faces",
             "four compatible faces automatically bound a meaningful K",
             "an admitted 3-cell with the alternating tetrahedral boundary"),
    Boundary("quadruple-overlap",
             "one genuine triple panel is proved",
             "triple fillers imply generic fourfold descent",
             "six pair restrictions, four triple fillers, and one quadruple region"),
    Boundary("h2-obstruction",
             "H1 measured missing triangle fillers",
             "an H2 cycle is automatically a boundary",
             "compute ker(d2)/im(d3), attachment multiplicity, and sign"),
    Boundary("semantic-native",
             "cellular H is native; factor and EML H used auxiliary realizations",
             "a formal simplex acquires factor, proof, branch, or history meaning",
             "a separately admitted constructor and boundary map"),
    Boundary("coefficient-reflection",
             "rectangular maps preserve the H equation but may kill its obstruction",
             "K coherence is reflected by every coefficient map",
             "a faithful hypothesis or an explicit killed H2 class"),
    Boundary("higher-geometry",
             "one-skeleton metrics do not classify triangle filling",
             "volume, dihedral angle, or schedule geometry determines K semantics",
             "typed incidence controls and isometric/degenerate falsifiers"),
)


@dataclass(frozen=True, slots=True)
class Candidate:
    identifier: str
    native_source: str
    positive_target: str
    falsifier: str
    fallback: str


CANDIDATES = (
    Candidate("oriented-cellular-tetrahedron",
              "the supplied oriented 3-cell of a cellular tetrahedron",
              "its boundary is the alternating sum of four admitted face coherences",
              "remove the volume or reverse only its K coordinate",
              "retain the exact cellular H2 obstruction"),
    Candidate("taylor-factor-simplex",
              "the prime-weighted cells of a Taylor/Koszul factor resolution",
              "d3 is a native polynomial syzygy among four factor faces",
              "nonregular or incorrectly weighted labels leave d2*d3 nonzero",
              "record the valid bounded regular-sequence sector"),
    Candidate("native-etp-higher-proof",
              "an admitted proof constructor comparing face derivations",
              "the proof boundary maps to the tetrahedral face cycle",
              "endpoint equality or a synthetic tag without trace is rejected",
              "retain a typed adapter target and missing-constructor witness"),
    Candidate("eml-branch-homotopy",
              "a domain homotopy with lifted logarithm branches",
              "four branch faces bound through a supplied nullhomotopy avoiding zero",
              "nonzero winding or a disk crossing the branch locus obstructs the lift",
              "freeze monodromy as the precise reopening datum"),
    Candidate("hdag-joint-history-3-event",
              "one supplied record binding four joint-history faces",
              "its restrictions have the tetrahedral boundary",
              "the same formal cellular volume without source history is nonreflective",
              "retain the formal K and require provenance for history admission"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    identifier: str
    positive_target: str
    falsifier: str


PROBES = (
    Probe(258, "cellular-tetrahedron",
          "oriented C0-C3 chains, native K, and every boundary-square check",
          "missing volume and wrong K sign"),
    Probe(259, "quadruple-obstruction",
          "genuine four-chart panel and Z/m H2 calculus",
          "four triple faces without a quadruple filler"),
    Probe(260, "graded-qhk-coefficients",
          "generic Hom differential through degree three and rectangular preservation",
          "wrong parity and nonfaithful reflection"),
    Probe(261, "taylor-factor",
          "prime-weighted triangle/tetrahedron cells over a polynomial ring",
          "wrong lcm weight and unsafe specialization"),
    Probe(262, "etp-higher-proof",
          "admitted ETP proof boundary or precise missing interface",
          "semantic equality without a proof trace"),
    Probe(263, "eml-monodromy",
          "branch-homotopy filler on a nullhomotopic domain panel",
          "winding and branch-locus controls"),
    Probe(264, "hdag-3-event",
          "supplied joint-history volume and forgetful cellular map",
          "formal K does not reconstruct history"),
    Probe(265, "lazy-tetra-family",
          "closed N=10^12 indexed Q/H/K carrier without ambient iteration",
          "orientation conflict and materialization"),
    Probe(266, "dynamic-3d-geometry",
          "metric/volume/dual-incidence trajectory under shell, fill, and collapse",
          "isometric shells and orientation controls defeat classification"),
    Probe(267, "schedule-rewrite-extraction",
          "one affine family transformation, commuting rewrite cell, and typed extraction",
          "illegal dependence permutation and cheapest incoherent candidate"),
    Probe(268, "comparison-tournament",
          "typed recurrence table followed by frozen 42-point selection",
          "high score cannot override a fatal semantic or algebraic veto"),
    Probe(269, "promotion",
          "largest exact theorem plus bounded semantic corollaries",
          "no generic hyperdescent, automatic K, or carrier identification"),
    Probe(270, "independent-publication",
          "fresh reconstruction, Theory/Ledger 16, atlas, and no-replay capstone",
          "sign, obstruction, reflection, semantic, scale, and publication attacks"),
)


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int
    question: str


CRITERIA = (
    Criterion("graded-exactness", 6, "are delta signs and delta squared exact through K?"),
    Criterion("native-three-cell", 6, "does an admitted carrier 3-cell supply nonzero K?"),
    Criterion("quadruple-overlap", 5, "are all six edges, four faces, and one fourfold region present?"),
    Criterion("h2-obstruction", 5, "are absence, multiplicity, torsion, and sign separated?"),
    Criterion("cross-carrier-recurrence", 5, "does the law recur with origins kept distinct?"),
    Criterion("semantic-admission", 4, "are proof, branch, factor, and history meanings guarded?"),
    Criterion("coefficient-boundary", 4, "is preservation proved and reflection attacked?"),
    Criterion("lazy-scale", 3, "is the indexed carrier closed without ambient enumeration?"),
    Criterion("geometry-schedule-extraction", 4, "do typed geometry and realization add operational evidence?"),
)


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_builder_executed: bool
    predecessor_experiment_replayed: bool
    theorem_preclaimed: bool
    automatic_k_assumed: bool
    generic_hyperdescent_assumed: bool
    semantic_meaning_inferred: bool
    all_candidates_forced_to_succeed: bool
    coefficient_reflection_assumed: bool
    metric_classification_assumed: bool
    hardware_speed_claimed: bool
    failed_candidate_erased: bool
    operation_per_dimension_frozen: bool
    tournament_after_evidence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work257Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins: tuple[tuple[str, str], ...]
    immutable_pins_ok: bool
    laws: tuple[Law, ...]
    boundaries: tuple[Boundary, ...]
    candidates: tuple[Candidate, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    criterion_weight: int
    controls: Controls
    governing_rule: str
    conclusion: str
    digest: str


def build_work257_report() -> Work257Report:
    return _seal(Work257Report(
        WORK257_IDENTIFIER, ROOT_COMMIT, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        IMMUTABLE_PINS,
        all(_sha(path) == digest for path, digest in IMMUTABLE_PINS),
        LAWS, BOUNDARIES, CANDIDATES, PROBES, CRITERIA,
        sum(row.weight for row in CRITERIA),
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, False, False, False, True, "")),
        "freeze evidence, not ontology",
        "one-dimensional-higher coherence will be promoted only after algebraic, semantic, obstruction, scale, and realization attacks",
        "",
    ))


def verify_work257_report(report: Work257Report) -> bool:
    c = report.controls
    return (
        report.identifier == WORK257_IDENTIFIER and report.root_commit == ROOT_COMMIT
        and len(report.source_pins) == 8 and report.source_pins_ok
        and len(report.immutable_pins) == 2 and report.immutable_pins_ok
        and tuple(row.degree for row in report.laws) == (1, 2, 3)
        and tuple(row.datum for row in report.laws) == ("Q", "H", "K")
        and len(report.boundaries) == 6 and len(report.candidates) == 5
        and tuple(row.work for row in report.probes) == tuple(range(258, 271))
        and report.criterion_weight == 42 and len(report.criteria) == 9
        and not any((c.predecessor_builder_executed,
                     c.predecessor_experiment_replayed, c.theorem_preclaimed,
                     c.automatic_k_assumed, c.generic_hyperdescent_assumed,
                     c.semantic_meaning_inferred, c.all_candidates_forced_to_succeed,
                     c.coefficient_reflection_assumed, c.metric_classification_assumed,
                     c.hardware_speed_claimed, c.failed_candidate_erased,
                     c.operation_per_dimension_frozen))
        and c.tournament_after_evidence
        and report.governing_rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and report.digest == EXPECTED_REPORT_DIGEST
    )


def self_check() -> Work257Report:
    report = build_work257_report()
    if not verify_work257_report(report):
        raise AssertionError("Work-257 tetrahedral-coherence charter failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
