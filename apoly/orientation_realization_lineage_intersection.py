"""Work 607: orientation-realization intersection across the ten lineages."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work607-orientation-realization-lineage-intersection/v1"
ARCHIVE_PATH = "evidence/orientation-realization-lineage-intersection-v1.json"
EXPECTED_REPORT_DIGEST = "c58b7cca55ab6257ea2eba741d84039dcf5dcd2ee711d1c116f73a68b56f4447"
EXPECTED_ARCHIVE_SHA256 = "f6094439d5ad436a179ce9cd7b60cae1c2b2c5c12fd112b1b3a3cf076536d600"
SOURCE_PINS = (
    ("evidence/rank-d-composite-resolution-v1.json", "303fc90797241d918f7801ca693af60813fa6c4df406c61cc24d4d6bcbf16986"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
    ("evidence/orientation-reversal-criterion-v1.json", "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"),
    ("evidence/crt-sign-synchronization-theorem-v1.json", "97bdd428a4a579f2ce1df5c79c71f65d533feeea6b74c89455b404bdfb47ffa4"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
    ("evidence/crt-observer-intersection-v1.json", "1d2e4e3a6906727ab2e069b122b9c0358a59f0f7d19cdb74ec0833cc2e706837"),
    ("evidence/higher-rank-orientation-controls-v1.json", "30077d855128b33e1badfd51feeb9f25c8d6be8cd62a7d51ca6fefd8eaec24d4"),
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


def adapters():
    return [
        {
            "id": "poly-complex",
            "map": "A -> polynomial relation matrix P_A and syzygy matrix S_A",
            "gain": "one Laurent-polynomial schema presents d generators, 2d relations, and d complete syzygies for every rank",
            "loss": "the scalar face-sum does not classify the presented module or carrier",
        },
        {
            "id": "factorization",
            "map": "P_A -> Fitt_0(M_A), its radical, and determinant shadows",
            "gain": "full Fitting thickness can retain extension data erased by reduced support",
            "loss": "neither the radical nor a chosen scalar profile reflects signed similarity",
        },
        {
            "id": "fold",
            "map": "z -> z^-1 acts to first order by A -> -A and must use one global sign",
            "gain": "orientation is a descent problem whose CRT defect is a reduced H^0 class",
            "loss": "independently choosing local signs is not a global fold",
        },
        {
            "id": "ETP",
            "map": "columns of P_A are typed relations and columns of S_A are proofs among relations",
            "gain": "the proof grammar scales uniformly with rank and has literal 3- and 4-cell realizations",
            "loss": "the resolution does not choose canonical spherical attaching representatives",
        },
        {
            "id": "EML-action",
            "map": "T=I+NA -> first jet A -> quadratic jet L_A plus the even parity correction",
            "gain": "a uniform action cell has exact value, tangent, and quadratic transport layers",
            "loss": "this linear action chart is not the nonlinear exp-minus-log germ or its branch sheaf",
        },
        {
            "id": "systems-of-equations",
            "map": "P_A x=0 with S_A generating every equation dependency",
            "gain": "a parameterized constraint system carries a proved free resolution, not merely a rank count",
            "loss": "no numerical solver, conditioning statement, or nonlinear elimination is implied",
        },
        {
            "id": "object-per-dimension",
            "map": "2-cells generate, 3-cells relate, and 4-cells resolve",
            "gain": "the 4-cells kill linear H_3 while exposing the nonlinear residue pi_3=Gamma(pi_2)",
            "loss": "cell dimension does not prescribe a unique operation ontology",
        },
        {
            "id": "Work2-topology",
            "map": "(P_A,S_A) -> finite X_A with pi_1=Z, pi_2=M_A, pi_3=Gamma(M_A)",
            "gain": "orientation chirality and Gamma nonreflection occur in actual finite CW spaces",
            "loss": "the construction does not classify full homotopy types or higher Postnikov stages",
        },
        {
            "id": "Whitehead-Gamma",
            "map": "M_A -> Gamma(M_A) with odd Lie lift and even divided-square correction",
            "gain": "quadratic transport can amplify, preserve, or erase distinctions",
            "loss": "even the full deck-equivariant Gamma action need not reflect pi_2",
        },
        {
            "id": "reflective-discovery",
            "map": "candidate-free collision -> exact separator -> realization -> scoped obstruction",
            "gain": "search exposes candidates while algebra, topology, and independent checks authorize promotion",
            "loss": "search output and the reflective archive cannot self-certify a theorem",
        },
    ]


def payload():
    evidence = {}
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 607 source pin changed: {path}")
        evidence[path] = json.loads((root() / path).read_text())
    rows = adapters()
    ladder = [
        "extension coordinate A modulo N",
        "exact presentation and syzygy (P_A,S_A)",
        "deck module M_A",
        "signed similarity class under A -> +/- A",
        "CRT sign presheaf and reduced-H0 descent defect",
        "finite 4d+4-cell realization X_A",
        "quadratic deck module Gamma(M_A)=pi_3(X_A)",
    ]
    bridge_laws = [
        "P_A S_A=0, ker(P_A)=im(S_A), and S_A is injective",
        "M_A is classified by similarity of A over Z/N",
        "orientation-free 2-types are classified by signed similarity",
        "local signed similarities glue exactly when their sign sets have nonempty intersection",
        "the rigid CRT obstruction is the nonconstant class in reduced H^0(-;Z/2)",
        "the finite realization has H_4=H_3=0 and pi_3=Gamma(pi_2)",
        "Gamma uses the symmetric-square Lie action at odd N and a parity correction at even N",
        "full Fitting and full Gamma action are complementary, nonuniversal observers",
        "the fold quotient has fibre degree 2^(k-1) over k chiral local factors",
    ]
    nonreflections = [
        "scalar p/q profiles do not recover A",
        "the radical of Fitt_0 does not recover its thickness",
        "Fitt_0 is not promoted as a complete module classifier",
        "local orientation equivalence does not imply global orientation equivalence",
        "Gamma scalar profiles do not recover full Gamma actions",
        "full Gamma actions do not recover signed pi_2 types",
        "pi_2/pi_3 data is not declared a complete homotopy classifier",
        "algebraic syzygies do not canonically select attaching maps",
        "the branch stratification is not yet an algebraic ramification divisor",
        "the action jet is not a nonlinear EML branch model",
        "the common ladder does not identify the ten lineages",
        "the reflective object cannot certify itself",
    ]
    higher = evidence[SOURCE_PINS[-1][0]]
    cellular = evidence[SOURCE_PINS[1][0]]
    synchronization = evidence[SOURCE_PINS[3][0]]
    checks = {
        "all_source_archives_clean": all(item["failures"] == 0 for item in evidence.values()),
        "ten_adapters": len(rows) == 10,
        "every_adapter_declares_gain_and_loss": all(row["gain"] and row["loss"] for row in rows),
        "seven_stage_ladder": len(ladder) == 7,
        "nine_bridge_laws": len(bridge_laws) == 9,
        "twelve_nonreflections": len(nonreflections) == 12,
        "resolution_is_arbitrary_rank": evidence[SOURCE_PINS[0][0]]["checks"]["all_shapes_generalize"],
        "actual_finite_realization": cellular["checks"]["all_cell_counts_4d_plus_4"],
        "Whitehead_gate": cellular["checks"]["pi3_is_Gamma"],
        "one_global_sign": synchronization["checks"]["criterion_uses_intersection"],
        "cohomological_defect": synchronization["checks"]["reduced_H0_identification_scoped_to_rigid_case"],
        "even_Gamma_correction": evidence[SOURCE_PINS[4][0]]["checks"]["even_formula_has_D"],
        "Fitting_and_Gamma_complementary": evidence[SOURCE_PINS[5][0]]["checks"]["no_single_observer_reflection_claim"],
        "branch_strata_observed": higher["checks"]["N12_counts_exact"],
        "Gamma_nonreflection_observed": higher["checks"]["Gamma_full_action_nonreflection"],
        "common_ontology_withheld": True,
    }
    result = {
        "format_version": "Coh_poly/orientation-realization-lineage-intersection/v1",
        "identifier": "Coh_poly/work607-orientation-realization-lineage-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "common_orientation_realization_ladder": ladder,
        "bridge_laws": bridge_laws,
        "adapters": rows,
        "nonreflections": nonreflections,
        "common_ontology_claimed": False,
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
    checks: int
    passed: int
    failures: int
    adapters: int
    bridge_laws: int
    nonreflections: int
    orientation_descent: bool
    actual_pi3: bool
    Gamma_reflects: bool
    common_ontology_claimed: bool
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
        data["check_count"], data["passed"], data["failures"] + int(not committed),
        len(data["adapters"]), len(data["bridge_laws"]), len(data["nonreflections"]),
        data["checks"]["cohomological_defect"], data["checks"]["Whitehead_gate"],
        False, data["common_ontology_claimed"],
        "the-extension-coordinate-now-forms-an-orientation-realization-ladder-from-polynomial-resolution-through-global-sign-descent-to-actual-pi2-and-pi3-strengthening-all-ten-lineages-while-the-Fitting-and-Gamma-counterexamples-prove-that-the-ladder-must-retain-multiple-nonreflecting-observers",
        "",
    ))


def self_check(freeze=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.checks != 16 or report.passed != 16
            or report.adapters != 10 or report.bridge_laws != 9
            or report.nonreflections != 12 or not report.orientation_descent
            or not report.actual_pi3 or report.Gamma_reflects
            or report.common_ontology_claimed):
        raise AssertionError("Work 607 lineage intersection")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 607 report digest")
    if freeze and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 607 archive hash")
    if freeze and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 607 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
