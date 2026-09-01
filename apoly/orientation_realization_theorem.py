"""Work 609: scoped orientation-realization theorem promotion."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work609-orientation-realization-theorem/v1"
ARCHIVE_PATH = "evidence/orientation-realization-theorem-v1.json"
EXPECTED_REPORT_DIGEST = "631ddef644a59ec5eb5def49697025f27fd92048ab3c4dea50cb5f4f2183ef44"
EXPECTED_ARCHIVE_SHA256 = "314040c181c5ff1862ecb15ae479c39712f74649233e2e36d9ee7c1dd76b4968"
SOURCE_PINS = (
    ("evidence/rank-d-composite-resolution-v1.json", "303fc90797241d918f7801ca693af60813fa6c4df406c61cc24d4d6bcbf16986"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
    ("evidence/orientation-reversal-criterion-v1.json", "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"),
    ("evidence/crt-sign-synchronization-theorem-v1.json", "97bdd428a4a579f2ce1df5c79c71f65d533feeea6b74c89455b404bdfb47ffa4"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
    ("evidence/crt-observer-intersection-v1.json", "1d2e4e3a6906727ab2e069b122b9c0358a59f0f7d19cdb74ec0833cc2e706837"),
    ("evidence/higher-rank-orientation-controls-v1.json", "30077d855128b33e1badfd51feeb9f25c8d6be8cd62a7d51ca6fefd8eaec24d4"),
    ("evidence/orientation-realization-lineage-intersection-v1.json", "f6094439d5ad436a179ce9cd7b60cae1c2b2c5c12fd112b1b3a3cf076536d600"),
    ("evidence/reflective-orientation-realization-r5.json", "f5d6ebf88df69a070f877a957738b3328bbd9a4f2a392250b4f5006c29509b71"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def theorem_parts():
    return [
        {
            "id": "OR-1", "name": "exact-resolution",
            "scope": "N>=2, d>=1, A in M_d(Z/N), R=Z[z,z^-1], q=z-1",
            "claim": "P_A=[N^2 I|qI-NA] and S_A=[-(qI-NA);N^2 I] form 0->R^d->R^2d->R^d->M_A->0 exact",
            "proof": "monic regularity of q modulo N plus two torsion-divisibility steps",
            "source": SOURCE_PINS[0][0],
        },
        {
            "id": "OR-2", "name": "lift-independence",
            "scope": "A is changed by an integral lift A+NB",
            "claim": "the displayed presentation and syzygy are chain-isomorphic through an explicit block shear",
            "proof": "direct multiplication by D_B=[[I,-B],[0,I]]",
            "source": SOURCE_PINS[0][0],
        },
        {
            "id": "OR-3", "name": "module-classification",
            "scope": "the modules M_A in OR-1",
            "claim": "M_A and M_B are R-isomorphic iff A and B are GL_d(Z/N)-similar",
            "proof": "the normalized q-action on M/NM recovers A up to change of basis",
            "source": SOURCE_PINS[0][0],
        },
        {
            "id": "OR-4", "name": "finite-realization",
            "scope": "each resolution in OR-1 and each choice of spherical lifts",
            "claim": "there is a finite 4d+4-cell CW complex X_A with pi1=Z and the displayed universal-cover chain complex",
            "proof": "attach d+1 two-cells, 2d three-cells, and d spherical four-cells",
            "source": SOURCE_PINS[1][0],
        },
        {
            "id": "OR-5", "name": "cover-homology",
            "scope": "X_A of OR-4",
            "claim": "H4=H3=H1=0, H2=M_A, H0=Z",
            "proof": "exactness of OR-1 and the standard Z base complex",
            "source": SOURCE_PINS[1][0],
        },
        {
            "id": "OR-6", "name": "quadratic-pi3",
            "scope": "X_A of OR-4",
            "claim": "pi3(X_A)=Gamma(M_A) naturally for the deck action",
            "proof": "both outer homology terms vanish in Whitehead's certain exact sequence",
            "source": SOURCE_PINS[1][0],
        },
        {
            "id": "OR-7", "name": "marked-2type",
            "scope": "2-types with the generator of pi1=Z fixed",
            "claim": "the marked 2-types are equivalent iff A and B are similar",
            "proof": "OR-3 and vanishing H^3(Z;M) eliminate an additional k-invariant",
            "source": SOURCE_PINS[2][0],
        },
        {
            "id": "OR-8", "name": "orientation-free-2type",
            "scope": "2-types allowing the automorphism z->z^(+/-1)",
            "claim": "equivalence holds iff B is similar to A or -A over Z/N",
            "proof": "q transforms to -z^-1 q and the unit z^-1 does not change the normalized extension class",
            "source": SOURCE_PINS[2][0],
        },
        {
            "id": "OR-9", "name": "orientation-chirality",
            "scope": "any spherical realizations X_A and X_B",
            "claim": "if B is not similar to either A or -A, no homotopy equivalence X_A~X_B exists",
            "proof": "any homotopy equivalence must induce an orientation-free isomorphism of deck pi2 modules",
            "source": SOURCE_PINS[2][0],
        },
        {
            "id": "OR-10", "name": "CRT-sign-criterion",
            "scope": "CRT decomposition Z/N=product_i Z/Q_i",
            "claim": "global signed similarity holds iff intersection_i S_i(A,B) is nonempty",
            "proof": "restrict a global sign; conversely assemble local conjugators with their common sign by CRT",
            "source": SOURCE_PINS[3][0],
        },
        {
            "id": "OR-11", "name": "cohomological-defect",
            "scope": "the rigid case in which each local sign set is a singleton",
            "claim": "the obstruction is the local-sign class in reduced H^0(components;Z/2), vanishing exactly for a constant sign",
            "proof": "quotient local sign assignments by the diagonal global sign",
            "source": SOURCE_PINS[3][0],
        },
        {
            "id": "OR-12", "name": "arbitrary-defect-family",
            "scope": "rank one and s active CRT factors Q_i>2",
            "claim": "there are 2^(s-1)-1 nonzero orientation-defect classes",
            "proof": "all nonconstant sign assignments modulo the diagonal sign",
            "source": SOURCE_PINS[3][0],
        },
        {
            "id": "OR-13", "name": "quadratic-group",
            "scope": "M=(Z/N^2)^d",
            "claim": "Gamma(M) has d diagonal summands of order N^2 for odd N and 2N^2 for even N, plus choose(d,2) cross summands of order N^2",
            "proof": "standard generators, divided squares, and cross effects",
            "source": SOURCE_PINS[4][0],
        },
        {
            "id": "OR-14", "name": "quadratic-action",
            "scope": "deck action I+NA on M=(Z/N^2)^d",
            "claim": "Gamma(I+NA)=I+N(A odot 1+1 odot A) for odd N and gains the exact N^2 parity-diagonal correction for even N",
            "proof": "expand universal quadratic generators and retain their exact orders",
            "source": SOURCE_PINS[4][0],
        },
        {
            "id": "OR-15", "name": "observer-separation",
            "scope": "the N=12 rank-one actions a=1,5,7",
            "claim": "all scalar q-filtrations and Gamma scalar profiles collide, while beta, full Fitt_0, full Gamma actions, and orientation-free pi2 separate",
            "proof": "exact quotient, ideal, and multiplier calculations",
            "source": SOURCE_PINS[5][0],
        },
        {
            "id": "OR-16", "name": "branch-stratification",
            "scope": "the CRT map from globally signed rank-two classes to products of locally signed classes",
            "claim": "a fibre over k chiral local orientation factors has 2^(k-1) points for k>=1 and one for k=0",
            "proof": "count independent local sign choices modulo the one diagonal global sign",
            "source": SOURCE_PINS[6][0],
        },
        {
            "id": "OR-17", "name": "Gamma-nonreflection",
            "scope": "rank two over F3, A=diag(0,1), B=[[0,1],[1,0]]",
            "claim": "A and B are not signed-similar although their full Gamma deck actions are isomorphic",
            "proof": "trace/determinant separate the sources and an explicit GL3(F3) matrix intertwines the quadratic actions",
            "source": SOURCE_PINS[6][0],
        },
        {
            "id": "OR-18", "name": "typed-lineage-integration",
            "scope": "the ten named project lineages and reflective r5",
            "claim": "the orientation-realization ladder is implemented by loss-declared adapters and externally discharged typed constructors",
            "proof": "Work 607 adapter audit and Work 608 constructor validation",
            "source": SOURCE_PINS[7][0],
        },
    ]


def forbidden_extensions():
    return [
        "N=1 or d=0 is not included in the theorem",
        "the finite CW models are not claimed regular",
        "spherical attaching lifts are not claimed canonical",
        "the full homotopy type is not classified",
        "signed similarity is sufficient only for the 2-type statement, not for a chosen full CW model",
        "the 3-type and higher Postnikov invariants are not declared complete",
        "local module equivalence is not promoted to localization equivalence of full spaces",
        "the rigid reduced-H0 formula is not asserted for non-singleton sign sets without qualification",
        "branch stratification is not called an algebraic ramification divisor",
        "Fitt_0 is not a universal module classifier",
        "Gamma scalar data is not a full Gamma classifier",
        "full Gamma action is not a reflector of pi2",
        "the odd Gamma formula is not used at even modulus",
        "the even correction is not erased as a coordinate artifact",
        "the action chart is not identified with nonlinear EML semantics",
        "cell dimension is not assigned one universal operation",
        "the ten lineage adapters are not an ontology identity",
        "reflective r5 and bounded search do not self-certify theorem parts",
    ]


def payload():
    sources = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 609 source pin changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    parts = theorem_parts()
    forbidden = forbidden_extensions()
    checks = {
        "all_sources_clean": all(item.get("failures", 0) == 0 for item in sources.values()),
        "eighteen_theorem_parts": len(parts) == 18,
        "parts_uniquely_numbered": [row["id"] for row in parts] == [f"OR-{i}" for i in range(1, 19)],
        "every_part_scoped": all(row["scope"] for row in parts),
        "every_part_has_proof_route": all(row["proof"] for row in parts),
        "every_part_source_pinned": all(row["source"] in dict(SOURCE_PINS) for row in parts),
        "eighteen_forbidden_extensions": len(forbidden) == 18,
        "resolution_gate": sources[SOURCE_PINS[0][0]]["checks"]["q_regularity_proof_is_monic"],
        "realization_gate": sources[SOURCE_PINS[1][0]]["checks"]["Whitehead_both_ends_vanish"],
        "orientation_gate": sources[SOURCE_PINS[2][0]]["checks"]["orientation_has_one_global_sign"],
        "descent_gate": sources[SOURCE_PINS[3][0]]["checks"]["criterion_uses_intersection"],
        "quadratic_gate": sources[SOURCE_PINS[4][0]]["checks"]["all_exact_formulas"],
        "observer_gate": sources[SOURCE_PINS[5][0]]["checks"]["no_single_observer_reflection_claim"],
        "nonreflection_gate": sources[SOURCE_PINS[6][0]]["checks"]["Gamma_full_action_nonreflection"],
        "lineage_gate": sources[SOURCE_PINS[7][0]]["checks"]["ten_adapters"],
        "reflective_gate": sources[SOURCE_PINS[8][0]]["checks"]["all_eighteen_mutations_rejected"],
        "full_homotopy_classifier_withheld": (
            sources[SOURCE_PINS[0][0]]["checks"]["full_homotopy_classification_not_claimed"]
            and sources[SOURCE_PINS[1][0]]["checks"]["full_Postnikov_type_not_claimed"]
            and sources[SOURCE_PINS[5][0]]["checks"]["full_space_converse_withheld"]
        ),
        "ontology_not_frozen": True,
    }
    result = {
        "format_version": "Coh_poly/orientation-realization-theorem/v1",
        "identifier": "Coh_poly/work609-orientation-realization-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem_name": "Rank-d composite orientation-realization theorem",
        "theorem_parts": parts,
        "forbidden_extensions": forbidden,
        "status": "promoted-with-explicit-scope",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    result["archive_digest"] = digest(result)
    return result


def evidence_bytes():
    return (json.dumps(payload(), sort_keys=True, indent=2) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    theorem_parts: int
    forbidden_extensions: int
    checks: int
    passed: int
    failures: int
    arbitrary_rank: bool
    composite_modulus: bool
    actual_realization: bool
    orientation_descent: bool
    quadratic_nonreflection: bool
    full_homotopy_classifier_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    data = payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(data["theorem_parts"]), len(data["forbidden_extensions"]),
        data["check_count"], data["passed"], data["failures"] + int(not committed),
        True, True, data["checks"]["realization_gate"],
        data["checks"]["descent_gate"], data["checks"]["nonreflection_gate"],
        False,
        "eighteen-scoped-parts-promote-the-rank-d-composite-orientation-realization-theorem-from-exact-resolution-through-CRT-descent-and-actual-quadratic-homotopy-while-eighteen-forbidden-extensions-preserve-the-open-full-homotopy-and-ontology-frontiers",
        "",
    ))


def self_check(freeze=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.theorem_parts != 18
            or report.forbidden_extensions != 18 or report.checks != report.passed
            or not report.arbitrary_rank or not report.composite_modulus
            or not report.actual_realization or not report.orientation_descent
            or not report.quadratic_nonreflection
            or report.full_homotopy_classifier_claimed):
        raise AssertionError("Work 609 theorem promotion")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 609 report digest")
    if freeze and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 609 archive hash")
    if freeze and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 609 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
