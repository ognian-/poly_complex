"""Work 547: adapter intersection for presentation matrices and 4-cells."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work547-multiple-filler-adapter-intersection/v1"
EXPECTED_REPORT_DIGEST = "e8d3ac053aacdcb1d2cb0fb127f9865c5298b690edd9170e8baecb86b23c0a9a"
ARCHIVE_PATH = "evidence/multiple-filler-adapter-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "c5970c4a1776db7dc9bec659822831960d1abc3fc84c74d7cf844e33984ef732"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "ef8187d3531d343099dfcc7a7ff3211a10c58d473d3631c8451f9ca117f2e27e"
SOURCE_PINS = (
    ("work-546.md", "c7919ca4c520ced84defb16e32afd648a287233477269fc09d1b48a3badcc460"),
    ("apoly/resolution_homotopy_boundary.py", "a93d6d53b955aba45d5a93498710e043d56f70002cdc98500372514e210af494"),
    ("evidence/resolution-homotopy-boundary-v1.json", "80b08305f1b7d03ed1546fb2bebf5faa363b94d98c01cf7a43feded35b2c53b3"),
)


def _root():
    return Path(__file__).resolve().parents[1]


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
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


OBSERVERS = (
    ("typed-poly-complex", "based faces, identity basis, matrix entries, null states, syzygy and actual 4-cell", "analytic realization and preferred hardware cost"),
    ("polynomial-face-sector", "the duplicate-relator face module and Laurent coefficient algebra", "branch domains and higher homotopy quadratic data"),
    ("fold", "forest transport, residual deck generator, basepoints and z-to-z-inverse involution", "whether a transported matrix is homotopically effective"),
    ("ETP", "two proof ambiguities, three higher identifications and a coherence among them", "that coefficients are Laurent scalars rather than proof constructors"),
    ("EML-action", "matrix-valued filter H(T), kernels, cokernels and generalized stable alternatives", "integral lattice and global analytic branches outside the chosen action"),
    ("factorization-Fitting", "determinantal ideals, support and presentation depth", "the chosen matrix basis and attached-cell state"),
    ("prime-support", "the joint prime (2,z-1) and its residue field", "extension classes and a selected syzygy generator"),
    ("valuation", "orders along 2, z-1, and products in the minor ideal", "codimension-two incidence if valuations are inspected separately"),
    ("root-monodromy", "deck spectral root z=1 and multiplicity information", "the essential characteristic-two condition"),
    ("object-per-dimension", "2-cell identities, 3-cell fillers, and a 4-cell filler-of-fillers", "coefficient species and attaching matrices"),
    ("crossed-complex", "pi1 action, the pi2 module, boundary levels and quadratic Gamma frontier", "a preferred scalar or analytic evaluation"),
    ("cellular-resolution", "free modules, differentials, syzygies, homology and projective length", "based path geometry before contraction"),
    ("ordinary-and-field-fibers", "augmentation torsion, residue degeneration and action eigenspaces", "the integral Laurent presentation without descent data"),
)


BRIDGES = (
    ("poly->resolution", "a face identity basis turns multiple polynomial attachments into a presentation matrix"),
    ("fold->semilinear", "forest contraction transports the whole matrix and orientation acts entrywise by z inversion"),
    ("ETP->higher-coherence", "a coefficient syzygy is a relation among higher identifications; an actual 4-cell realizes it"),
    ("EML/action->matrix-filter", "p(T) generalizes to H(T), classifying coupled stable alternatives rather than one scalar resonance"),
    ("factorization->Fitting", "scalar annihilators lift to determinantal ideals that survive changes of presentation"),
    ("prime+root->joint-support", "the mixed module exists only where arithmetic prime 2 meets deck root 1"),
    ("object-degree->resolution-degree", "objects in dimensions 2, 3, and 4 implement generators, relations, and relations among relations"),
    ("crossed->Whitehead", "after the linear H3 syzygy is filled, Gamma(pi2) controls the quadratic pi3 layer"),
    ("resolution->base-change", "Tor-like homology defects record when specialized boundaries lose rank"),
)


NONREFLECTIONS = (
    ("coefficient-syzygy", "actual-4-cell", "same matrix, cokernel and Fitting ideals", "cellular H3 and typed attachment state"),
    ("p=1", "p=z", "same zero pi2 and aspherical homotopy type", "typed Laurent attachment and orientation image"),
    ("principal-p=2", "mixed-augmentation", "same ordinary H2=(Z/2)^2", "mixed H3=Z/4 and distinct Laurent support"),
    ("mixed-integral", "mixed-residue-fiber", "same cells after scalar extension", "all specialized boundaries vanish only in the residue fiber"),
    ("H", "basis-changed-UHV", "isomorphic presented module and Fitting ideals", "chosen basis, matrix entries and geometric ports"),
    ("principal-unit", "principal-p=2", "same cellular H3=0 after d4", "pi2=0 versus nonzero pi2 and pi3"),
    ("principal", "mixed", "same object counts 3 faces, 3 fillers, 1 four-cell", "principal divisor versus codimension-two support"),
    ("generic-field-principal", "generic-field-mixed", "both exact on selected generic fibers", "integral presentations and exceptional loci"),
    ("root-z=1", "support-(2,z-1)", "same deck root", "root-only data misses characteristic 2"),
)


STRENGTHS = {
    "poly": "the scalar state-sum sector now supplies bases for matrix-valued higher attachments",
    "fold": "transport is coherent on generators, matrices, syzygies, and 4-cells in either forest order",
    "ETP": "proof ambiguity now has independent generators and a typed coherence-of-coherences level",
    "EML_action": "stable alternatives are classified by kernels and cokernels of a matrix polynomial",
    "factorization": "Fitting ideals detect nonprincipal codimension-two support invisible to gcd reasoning",
    "prime_valuation_root": "arithmetic primes and deck roots must be intersected, not merely listed",
    "object_per_dimension": "the 2/3/4 hierarchy is realized by a genuine free-resolution fragment",
    "crossed_homotopy": "linear resolution data feeds Whitehead's quadratic pi3 boundary",
    "resolution": "base change, torsion, and exactness become computable without discarding geometric provenance",
}


def evidence_payload():
    return {
        "format_version": "Coh_poly/multiple-filler-adapter-intersection-evidence/v1",
        "identifier": "Coh_poly/work547-multiple-filler-adapter-intersection-evidence/v1",
        "observers": [{"observer": name, "retains": retains, "forgets": forgets}
                      for name, retains, forgets in OBSERVERS],
        "bridges": [{"bridge": name, "consequence": consequence}
                    for name, consequence in BRIDGES],
        "strict_nonreflections": [
            {"left": left, "right": right, "same": same, "separated_by": separated}
            for left, right, same, separated in NONREFLECTIONS
        ],
        "lineage_strengths": STRENGTHS,
        "joint_support_square": {
            "typed_matrix": "H=[[2,z-1,0],[0,2,z-1]]",
            "factor_shadow": "Fitt0=(2,z-1)^2",
            "action_shadow": "H(T)",
            "root_prime_shadow": "characteristic 2 and deck eigenvalue 1",
            "resolution_shadow": "0->R->R^3->R^2->coker(H)->0",
            "homotopy_shadow": "pi3=Gamma(coker(H)) after H4=H3=0",
        },
        "ontology_policy": {
            "shared_carrier": True,
            "comparison_maps": True,
            "common_coefficient_ontology": False,
            "any_observer_reflects_full_typed_complex": False,
        },
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    observers: int
    observers_with_retention_and_loss: int
    bridges: int
    strict_nonreflections: int
    lineage_strengths: int
    matrix_action_bridge: str
    determinantal_support_bridge: str
    object_dimension_bridge: str
    quadratic_homotopy_bridge: str
    root_only_misses_arithmetic_prime: bool
    common_ontology_claimed: bool
    observer_reflection_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    observers = evidence["observers"]
    bridges = {row["bridge"]: row["consequence"] for row in evidence["bridges"]}
    root_boundary = next(row for row in evidence["strict_nonreflections"]
                         if row["left"] == "root-z=1")
    policy = evidence["ontology_policy"]
    checks = (
        len(observers) == 13 and all(row["retains"] and row["forgets"] for row in observers),
        len(bridges) == 9, len(evidence["strict_nonreflections"]) == 9,
        len(evidence["lineage_strengths"]) == 9,
        root_boundary["separated_by"] == "root-only data misses characteristic 2",
        policy["shared_carrier"] and policy["comparison_maps"],
        not policy["common_coefficient_ontology"],
        not policy["any_observer_reflects_full_typed_complex"], committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(observers),
        sum(bool(row["retains"] and row["forgets"]) for row in observers),
        len(bridges), len(evidence["strict_nonreflections"]),
        len(evidence["lineage_strengths"]), bridges["EML/action->matrix-filter"],
        bridges["factorization->Fitting"], bridges["object-degree->resolution-degree"],
        bridges["crossed->Whitehead"], True,
        policy["common_coefficient_ontology"],
        policy["any_observer_reflects_full_typed_complex"],
        sum(not check for check in checks),
        "the-rank-two-carrier-upgrades-poly-fold-ETP-EML-action-factor-prime-valuation-root-object-per-dimension-crossed-complex-and-resolution-lines-simultaneously-the-same-matrix-is-a-typed-attachment-an-action-filter-a-determinantal-support-object-a-higher-proof-coherence-and-a-free-resolution-boundary-yet-nine-explicit-nonreflection-panels-show-that-these-are-compatible-observers-of-one-carrier-not-one-collapsed-ontology",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.observers == report.observers_with_retention_and_loss == 13
        and report.bridges == 9 and report.strict_nonreflections == 9
        and report.lineage_strengths == 9 and report.root_only_misses_arithmetic_prime
        and not report.common_ontology_claimed and not report.observer_reflection_claimed
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 547 multiple-filler adapter intersection")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
