"""Work 407: charter for the E6 rank-six intersection laboratory.

The campaign seeks one explicit loop through independently constructed
representation carriers.  Six equal dimensions are only an entry condition:
promotion requires maps, pairings, transport, and typed coherence.  A failed
single-object matrix-factorization trace is an intended fork toward the full
categorical/root-lattice carrier, not a reason to rename a shadow as a map.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json

from . import moser_fold_capstone as predecessor


IDENTIFIER = "Coh_poly/work407-e6-intersection-charter/v1"
EXPECTED_REPORT_DIGEST = "609188abeb0cfc70f58fbfe44f6b02238d8cff926469fc35694fc70eccf22a40"
SOURCE_PINS = ((
    "apoly/moser_fold_capstone.py",
    "56d53242ca7fb0fccfcdc0d1d95349c870f5cd6e8729639021bf27ab5b7312e7",
    predecessor.IDENTIFIER, predecessor.EXPECTED_REPORT_DIGEST,
),)
REFERENCE_PINS = (
    ("theory-26.md", "ba67c97d7e278d11ff3755fb27d74e8361fc18680a413a3d513bb3e24135d265"),
    ("moser-fold-adapter-atlas.md", "f895f60ac7c6b4f8fab2503f43dc3da2a4f4c9a61f68e0fc054228c76b26d7b5"),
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
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Carrier:
    identifier: str
    concrete_model: str
    expected_rank: int
    retained_structure: tuple[str, ...]
    admission_gate: str


CARRIERS = (
    Carrier("presentation", "polynomial/constraint/guarded-EML first jets", 6,
            ("occurrences", "domains", "branch", "deformation tangent"),
            "literal jet or quotient map"),
    Carrier("jacobian", "Q_t=O/(partial_x f_t,partial_y f_t)", 6,
            ("multiplication", "Grothendieck residue", "tangent classes"),
            "finite quotient basis and perfect pairing"),
    Carrier("mf", "MF(f_t), its endomorphisms and Hochschild/cyclic shadows", 6,
            ("Z/2 curvature", "intertwiners", "categorical trace"),
            "literal chain map or named theorem arrow, never rank alone"),
    Carrier("brieskorn", "folded relative twisted de Rham carrier H_t", 6,
            ("Gauss--Manin transport", "higher residue", "SDR witness"),
            "explicit inclusion/projection/homotopy"),
    Carrier("vanishing", "phase-decorated K_(3,4) cycles and Milnor H_1", 6,
            ("integral lattice", "Seifert/intersection form", "monodromy"),
            "literal join chains plus typed analytic comparison"),
    Carrier("proof-occurrence", "ETP certificates and HDAG occurrence displays", 6,
            ("proof boundaries", "forgotten-kernel witness", "coherence"),
            "separate proof/occurrence constructor"),
)


@dataclass(frozen=True, slots=True)
class Interface:
    identifier: str
    source: str
    target: str
    decisive_datum: str
    evidence_required: str
    fallback_if_absent: str


INTERFACES = (
    Interface("jet-jac", "presentation", "jacobian",
              "deformation and branch jets modulo the Jacobian ideal",
              "exact quotient residual", "typed tangent obstruction"),
    Interface("mf-jac", "mf", "jacobian",
              "boundary--bulk/Chern or explicit Hochschild comparison",
              "chain equation and rank/pairing", "single-object insufficiency witness"),
    Interface("mf-twisted", "mf", "brieskorn",
              "curved bar plus Connes-corrected HKR representative",
              "mixed-complex chain equation", "maximal verified truncation and residual"),
    Interface("jac-brieskorn", "jacobian", "brieskorn",
              "u=0 specialization and HPL section",
              "literal basis and retract equations", "filtration mismatch"),
    Interface("brieskorn-vanishing", "brieskorn", "vanishing",
              "period/character map with pairing and monodromy",
              "invertible matrix and equivariance", "phase or normalization defect"),
    Interface("moser-naturality", "mf", "vanishing",
              "same coordinate transport around the constructed route",
              "commuting square or homotopy", "typed naturality obstruction"),
    Interface("occurrence-chain", "proof-occurrence", "brieskorn",
              "occurrence coproduct map, section, and kernel contraction",
              "chain map and SDR laws", "missing reconstruction datum"),
    Interface("proof-cell", "proof-occurrence", "all",
              "oriented boundaries of earned semantic squares",
              "separate ETP-compatible certificates", "open horn"),
)


@dataclass(frozen=True, slots=True)
class Control:
    identifier: str
    forbidden_inference: str
    witness_required: str


CONTROLS = (
    Control("equal-rank", "six-dimensional carriers are identified", "explicit adapter"),
    Control("single-mf-object", "one Koszul object represents all HH classes",
            "boundary--bulk image rank"),
    Control("ordinary-hkr", "ordinary antisymmetrizers are curved periodic cycles",
            "curvature and Connes residual"),
    Control("pairing-scale", "nondegenerate pairings agree automatically",
            "entrywise normalization/congruence"),
    Control("phase-erasure", "the C3 x C4 basis is canonical unlabelled",
            "phase-torsor action"),
    Control("local-is-global", "local sector germs are complete rapid-decay thimbles",
            "global continuation"),
    Control("branch-erasure", "safe-real EML supplies complex continuation",
            "LogLift or explicit open boundary"),
    Control("fold-by-name", "homological and occurrence folds coincide",
            "literal occurrence chain map and kernel contraction"),
    Control("ontology-freeze", "one carrier becomes the universal object",
            "retain typed losses and nonclaims"),
)


WORK_PLAN = (
    (408, "rank-six-spine", "construct bases, quotient laws, pairings, and transport ports"),
    (409, "mf-boundary-bulk", "test single-object and categorical Hochschild routes"),
    (410, "periodic-hkr", "construct or sharply delimit the curved/Connes lift"),
    (411, "moser-mf-naturality", "compare the MF intertwiner with Jacobian transport"),
    (412, "fold-naturality", "compare Jacobian specialization, Brieskorn fold, and gauge"),
    (413, "vanishing-lattice", "construct integral E6 lattice, periods, and monodromy"),
    (414, "pairing-loop", "compare residue, higher, categorical, and topological forms"),
    (415, "presentation-jets", "attach polynomial, constraint, and EML jets"),
    (416, "occurrence-chain", "attempt the literal HDAG-to-chain fold"),
    (417, "earned-polyhedron", "attach verified cells and one coherence law"),
    (418, "independent-capstone", "clean reconstruction and additive publication"),
)


@dataclass(frozen=True, slots=True)
class PromotionGate:
    identifier: str
    requirement: str


GATES = (
    PromotionGate("common-loop", "one route crosses at least four carrier types"),
    PromotionGate("transport", "the route is natural for the Moser/Gauss--Manin action"),
    PromotionGate("pairing", "at least one nontrivial pairing comparison is entrywise exact"),
    PromotionGate("higher-cell", "one oriented naturality/coherence cell is independently checked"),
    PromotionGate("lineage-ports", "every major lineage has a literal arrow or a precise open port"),
    PromotionGate("independence", "a standard-library reconstruction does not import campaign builders"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    reference_pins_ok: bool
    carriers: tuple[Carrier, ...]
    interfaces: tuple[Interface, ...]
    controls: tuple[Control, ...]
    work_plan: tuple[tuple[int, str, str], ...]
    promotion_gates: tuple[PromotionGate, ...]
    intended_common_rank: int
    ontology_selected: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    upstream = predecessor.self_check()
    source_ok = (all(_sha(path) == digest for path, digest, _, _ in SOURCE_PINS)
                 and upstream.identifier == SOURCE_PINS[0][2]
                 and upstream.digest == SOURCE_PINS[0][3])
    reference_ok = all(_sha(path) == digest for path, digest in REFERENCE_PINS)
    checks = (
        source_ok, reference_ok, len(CARRIERS) == 6,
        all(row.expected_rank == 6 for row in CARRIERS),
        len(INTERFACES) == 8, len(CONTROLS) == 9,
        tuple(row[0] for row in WORK_PLAN) == tuple(range(408, 419)),
        len(GATES) == 6,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, source_ok, reference_ok, CARRIERS, INTERFACES,
        CONTROLS, WORK_PLAN, GATES, 6, False, sum(not check for check in checks),
        "rank-six-intersection-laboratory-chartered-with-explicit-falsifiers-and-no-selected-ontology",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.reference_pins_ok and len(report.carriers) == 6
        and len(report.interfaces) == 8 and len(report.controls) == 9
        and len(report.work_plan) == 11 and len(report.promotion_gates) == 6
        and report.intended_common_rank == 6 and not report.ontology_selected
        and report.failures == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 407 E6 intersection charter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
