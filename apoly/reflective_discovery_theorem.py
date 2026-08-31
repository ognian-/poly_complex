"""Work 562: scoped theorem family for the reflective discovery campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work562-reflective-discovery-theorem/v1"
EXPECTED_REPORT_DIGEST = "555efa9512c06f828d333cfccaf3a10d521c0fd5274438a7b0b6adb771847e16"
ARCHIVE_PATH = "evidence/reflective-discovery-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "89b1800fae7f6d99d7c79937fbaceeaef6c376dd83d6250aa9afbf4c9735edf0"
SOURCE_PINS = (
    ("apoly/reflective_typed_complex_charter.py", "ccf02ede9ca78ca67534e017271b3d0516a974d72051b47b4f512ae190e8f897"),
    ("apoly/reflective_complex_format.py", "94b00740d5457eaeaed38467bc41846b1d080326c5840c4a4a9bd25152cc3956"),
    ("evidence/reflective-forest-proof-complex-r1.json", "2193019940e5b38311f6b51dbacc1c1ed4836f4286ed832699e1543950ea2c36"),
    ("evidence/reflective-resolution-proof-complex-r1.json", "fe944aac45ec8242145ae0e80e5bd9c83d77f650573fba5ba6a1e7177c02cd25"),
    ("evidence/bounded-laurent-matrix-census-v1.json", "e5718eef9645c81de4ecace9c6d46858dc7bfbebedaaaf30466eda8e75cfb540"),
    ("evidence/laurent-collision-tournament-v1.json", "150f9dc02974693176510f4534e1ba324a9b04367c57ef3b9d9b76013c15df47"),
    ("evidence/prime-switched-tangent-theorem-v1.json", "44173e5bd198be22217d8c5672b69cb6031301637dc6a170099998d5105d7266"),
    ("evidence/infinitesimal-lineage-adapter-v1.json", "15fab4fd7c1c3dcefb82c240f59b2d030d47baf0771807e3542ce7351ce2b2f8"),
    ("evidence/reflective-discovery-feedback-r2.json", "ef767dad283bd04e0347c69c65da44d68aa8f088ff98ffa696f68d044dbfdff4"),
    ("evidence/reflective-lineage-intersection-v1.json", "2aa075267868a6f94925bb2e2efc852392b19b67d81299f794fc12dc17ab5621"),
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


@dataclass(frozen=True, slots=True)
class TheoremPart:
    id: str
    kind: str
    statement: str
    hypotheses: tuple[str, ...]
    evidence: tuple[str, ...]
    dependencies: tuple[str, ...]
    forbidden_extensions: tuple[str, ...]


PARTS = (
    TheoremPart("RTC-1", "typed-reflective-boundary",
        "Reflective r1 separates subjects, assertions, derivations, comparison cells, observers, obligations, and external certificates; additive r2 additionally binds result digests and trusted roots.",
        ("finite serialized proof complexes", "external issuer remains trusted outside the represented object"),
        (SOURCE_PINS[1][0], SOURCE_PINS[8][0]), (),
        ("validation proves mathematical truth", "r2 authenticates an issuer without an external trust root", "r1 was retroactively changed")),
    TheoremPart("RTC-2", "proof-reification",
        "The three legal Work 542 contraction routes form parallel typed derivation paths bounded by two comparison cells retaining the complete rooted resolution payload.",
        ("the frozen rank-two forest fixture", "the Work 542 source pin"),
        (SOURCE_PINS[2][0],), ("RTC-1",),
        ("arbitrary forest coherence", "equality after discarding whiskers", "path-letter commutation")),
    TheoremPart("RTC-3", "resolution-reification",
        "Principal and mixed syzygy and cellular-chain routes form proof complexes whose zero products and signed minors are externally checked without identifying a syzygy with an actual 4-cell.",
        ("the Work 543 and 544 presentation fixtures",),
        (SOURCE_PINS[3][0],), ("RTC-1",),
        ("every syzygy is topologically realized", "Fitting ideals reflect the full module")),
    TheoremPart("RTC-4", "bounded-census",
        "The declared connected generically rank-two sparse 2x3 grammar has 3072 admissible matrices and 296 row/column-permutation classes, each carrying exact minor, q=0 Smith, and bounded field-rank fingerprints.",
        ("palette 0,1,2,3,q", "exactly four nonzero entries", "the declared row/column quotient only"),
        (SOURCE_PINS[4][0],), ("RTC-3",),
        ("classification under GL", "all Laurent matrices", "orientation or signs were quotiented")),
    TheoremPart("RTC-5", "unseeded-discovery",
        "A property-only tournament on the frozen census selects an input-absent pair with equal coarse fingerprints and reciprocal dual-number separation.",
        ("novelty means absent from the frozen source pins", "the declared score and deterministic tie break"),
        (SOURCE_PINS[5][0],), ("RTC-4",),
        ("historical novelty outside this repository", "unbounded search completeness", "the selected identity was encoded in the score")),
    TheoremPart("RTC-6", "prime-switched-pair",
        "H_2,3 and H_3,2 have exact rank-one kernels, equal ordinary post-d4 homology, common reduced support, and identical residue-field cokernel dimensions, but incomparable Fitt0 ideals and nonisomorphic Laurent cokernels with tangent lengths exchanged at primes 2 and 3.",
        ("R=Z[z,z^-1]", "q=z-1", "the displayed actual d4 generators"),
        (SOURCE_PINS[6][0],), ("RTC-5",),
        ("their Gamma modules are equal or unequal", "same Fitting ideal implies same module", "cellular H3 computes pi3")),
    TheoremPart("RTC-7", "prime-switched-family",
        "For every pair of distinct primes r,s, H_r,s and H_s,r have the same ordinary homology, reduced support, and residue-dimension function but nonisomorphic cokernels; D_r and D_s exchange free length-two and reduced length-one first jets.",
        ("r and s are distinct primes", "R=Z[z,z^-1]", "q=z-1"),
        (SOURCE_PINS[7][0],), ("RTC-6",),
        ("composite or repeated parameters without a new proof", "all higher formal neighborhoods coincide", "Gamma was computed")),
    TheoremPart("RTC-8", "observer-relative-coherence",
        "Comparison cells can be valid relative to ordinary and residue observers while failing to lift through a prime-indexed jet observer; the jet difference is a typed lifting obstruction.",
        ("the prime-switched presentation pair", "observers carry explicit loss contracts"),
        (SOURCE_PINS[8][0], SOURCE_PINS[9][0]), ("RTC-1", "RTC-6"),
        ("coarse comparison implies object equality", "all higher cells are observer independent")),
    TheoremPart("RTC-9", "weak-reflective-feedback",
        "The framework can reify a discovered theorem and expose a seam in its own certificate format; additive r2 closes that seam while preserving r1 evidence.",
        ("bounded r1/r2 object and meta languages", "an external exact kernel remains authoritative"),
        (SOURCE_PINS[8][0],), ("RTC-1", "RTC-5", "RTC-6"),
        ("full self-hosting", "self-certification", "automated theoremhood")),
    TheoremPart("RTC-10", "lineage-intersection",
        "Eight lossy adapters meet at a bigraded relation between cell degree and coefficient order, and ten explicit nonreflections prevent poly, fold, Work2, ETP, EML, factorization, object-per-dimension, and constraint-system ontologies from collapsing.",
        ("the scoped adapters of Work 561",),
        (SOURCE_PINS[9][0],), ("RTC-7", "RTC-8"),
        ("a common coefficient ontology", "observer reflection", "EML analytic branch semantics have been implemented")),
)


def evidence_payload():
    loaded = {}
    for path, expected in SOURCE_PINS:
        full = _root() / path
        if hashlib.sha256(full.read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 562 source pin changed")
        if path.endswith(".json"):
            loaded[path] = json.loads(full.read_text())
    census = loaded[SOURCE_PINS[4][0]]
    tournament = loaded[SOURCE_PINS[5][0]]
    pair = loaded[SOURCE_PINS[6][0]]
    family = loaded[SOURCE_PINS[7][0]]
    feedback = loaded[SOURCE_PINS[8][0]]
    intersection = loaded[SOURCE_PINS[9][0]]
    checks = {
        "census_counts": census["raw_admissible_matrices"] == 3072 and census["quotient_classes"] == 296,
        "selection_unseeded": not tournament["selected_is_seeded"] and not tournament["selected_was_named_before_census"],
        "pair_separated": not pair["cokernel_modules_isomorphic"] and pair["prime_switched_thickness"],
        "family_scope": family["family_statement"]["proof_scope"] == "all distinct prime pairs",
        "r2_binding": feedback["certificate_binding_probe"]["r2_rejects_unbound_result"],
        "relative_coherence": intersection["observer_relative_coherence"]["coarse_paths_certified"] and not intersection["observer_relative_coherence"]["fine_outputs_equal"],
        "no_common_ontology": not intersection["common_ontology_claimed"],
        "Gamma_open": not intersection["Gamma_computed"],
    }
    ids = {part.id for part in PARTS}
    dependencies_resolved = all(set(part.dependencies) <= ids for part in PARTS)
    payload = {
        "format_version": "Coh_poly/reflective-discovery-theorem/v1",
        "identifier": "Coh_poly/work562-reflective-discovery-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem_parts": [_canonical(part) for part in PARTS],
        "theorem_part_count": len(PARTS),
        "dependencies_resolved": dependencies_resolved,
        "evidence_checks": checks,
        "promoted_part_ids": [part.id for part in PARTS],
        "self_hosting_claimed": False,
        "self_certification_claimed": False,
        "complete_rewrite_theory_claimed": False,
        "Gamma_computed": False,
        "component_v5_completed": False,
        "common_ontology_claimed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2, ensure_ascii=True)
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
    theorem_parts: int
    dependencies_resolved: bool
    evidence_checks: int
    evidence_checks_passed: int
    forbidden_extensions: int
    parts_without_boundaries: int
    self_hosting_claimed: bool
    self_certification_claimed: bool
    complete_rewrite_theory_claimed: bool
    Gamma_computed: bool
    component_v5_completed: bool
    common_ontology_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    checks = payload["evidence_checks"]
    committed = not check_committed or ((_root() / ARCHIVE_PATH).exists()
                and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    validation = (
        committed, payload["theorem_part_count"] == 10,
        payload["dependencies_resolved"], all(checks.values()),
        all(part.hypotheses and part.evidence and part.forbidden_extensions for part in PARTS),
        len({part.id for part in PARTS}) == len(PARTS),
        not payload["self_hosting_claimed"], not payload["self_certification_claimed"],
        not payload["complete_rewrite_theory_claimed"], not payload["Gamma_computed"],
        not payload["component_v5_completed"], not payload["common_ontology_claimed"],
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(PARTS), payload["dependencies_resolved"], len(checks), sum(checks.values()),
        sum(len(part.forbidden_extensions) for part in PARTS),
        sum(not (part.hypotheses and part.evidence and part.forbidden_extensions) for part in PARTS),
        payload["self_hosting_claimed"], payload["self_certification_claimed"],
        payload["complete_rewrite_theory_claimed"], payload["Gamma_computed"],
        payload["component_v5_completed"], payload["common_ontology_claimed"],
        sum(not check for check in validation),
        "ten-scoped-parts-promote-the-weak-reflective-boundary-two-proof-reifications-the-finite-census-the-unseeded-pair-the-prime-switched-family-observer-relative-coherence-reflective-format-feedback-and-eight-lineage-adapters-with-explicit-forbidden-extensions",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if report.failures or report.parts_without_boundaries or report.self_certification_claimed:
        raise AssertionError("Work 562 reflective discovery theorem")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 562 archive sha")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 562 report digest")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 562 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)), indent=2, sort_keys=True))
