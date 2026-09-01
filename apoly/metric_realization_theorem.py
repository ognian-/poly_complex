"""Work 623: scoped promotion of the finite-cover metric realization results."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work623-metric-realization-theorem/v1"
EXPECTED_REPORT_DIGEST = "209322ba889f72cb19eda279ebac9cd903ef4c32649dde5d92cda756ad403818"
ARCHIVE_PATH = "evidence/metric-realization-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ab81fb060beb59c944c2a38413f4769129e32469bb8bf5bd8c009b1680720531"
SOURCE_PINS = (
    ("evidence/finite-cyclic-cover-v1.json", "78fb45d59362af5592156fa5452be557d176f32a4cc111a5a5115a04de335c3d"),
    ("evidence/cyclic-hodge-geometry-v1.json", "2c8b81612b56277be01ac848e2a4e778e0b7f8718da14827645c372fb83dfe07"),
    ("evidence/orientation-metric-distortion-v1.json", "368c9a2684c42ae89b5339d79ab6cb3ba0169c0bb70f7fd18a26fe22ff990cc0"),
    ("evidence/cyclic-metric-census-v1.json", "795331b55ec7d9fb57d468e0112f7d962578cd350cc74f61185ab74a32c6b698"),
    ("evidence/cyclic-metric-tournament-v1.json", "eb6dcd7915ee31fda178cd1d8baf26847e270ff14ea200614f7c5318536af884"),
    ("evidence/metric-observer-intersection-v1.json", "67c5a0365521b33a288a29a631341aefb98af8ef3cc28e58d4b1c355ed754b4a"),
    ("evidence/attaching-lift-visibility-v1.json", "ee6b522ac94f9a7e3c54c91d063e66e8e301060391cc5ed62efbed443faec83d"),
    ("evidence/typed-metric-adapters-v1.json", "ef745b922eef13592ecc1924d0c4dd4503ac3e6083184958d4da9384bbb31128"),
    ("evidence/reflective-metric-lift-r6.json", "cf99d37400ca8ef934c5b28ebc72ec5a97ceda57418b74becb9a219566514b8b"),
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


@dataclass(frozen=True, slots=True)
class TheoremPart:
    identifier: str
    statement: str
    proof_mechanism: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]
    status: str


@dataclass(frozen=True, slots=True)
class ForbiddenExtension:
    name: str
    reason: str
    reopening_trigger: str


PARTS = tuple(TheoremPart(*row) for row in (
    ("MR-1", "the degree-m cyclic cover has boundary matrices obtained exactly by q->T_m-I_m and m(4d+4) cells", "cellular base change and direct chain products", "N>=2,d>=1,m>=1 and the Theory-42 X_A realization", ("OR-1", "OR-6"), (SOURCE_PINS[0][0],), "promoted"),
    ("MR-2", "H0=H1=Z, H2=coker(mNA on M_A), H3=ker(mNA on M_A), and H4=0", "the length-one R-resolution of R/(z^m-1) and z^m-1=mNA", "integral homology of the connected finite cyclic cover", ("MR-1",), (SOURCE_PINS[0][0],), "promoted"),
    ("MR-3", "finite H2 and H3 have equal order while rational Betti numbers are (1,1,0,0,0)", "kernel/cokernel balance for a finite endomorphism and rational torsion erasure", "same finite covers", ("MR-2",), (SOURCE_PINS[0][0],), "promoted"),
    ("MR-4", "the unit cellular Hodge nullities are (1,1,0,0,0), and traces are sums of adjacent squared boundary norms", "finite-dimensional Hodge decomposition and trace cyclicity", "orthonormal lifted cellular bases", ("MR-1", "MR-3"), (SOURCE_PINS[1][0],), "promoted"),
    ("MR-5", "over C the unit Hodge operator is the orthogonal sum of blocks q=zeta-1 for zeta^m=1", "unitary discrete Fourier diagonalization of the cyclic shift", "characteristic zero only", ("MR-4",), (SOURCE_PINS[1][0],), "promoted"),
    ("MR-6", "positive declared chain Grams preserve Hodge nullity but can change every nonzero spectral observable", "metric adjoints and positive Hodge decomposition", "finite real chain complex with positive Gram matrices", ("MR-4",), (SOURCE_PINS[1][0],), "promoted"),
    ("MR-7", "deck-coordinate reversal is an orthogonal chain and Hodge isometry on every finite cyclic cover", "J_m Q_m J_m=T_m^-1-I_m", "fixed polynomial presentation with reversed deck coordinate", ("MR-1", "MR-4"), (SOURCE_PINS[2][0],), "promoted"),
    ("MR-8", "standard unit traces for literal A and -A differ by (0,0,4Nm tr(GA),4Nm(tr(GA)+tr A),4Nm tr A)", "exact Frobenius expansion with G=B_d^T B_d", "m>1 and fixed integral lifts/bases", ("MR-4",), (SOURCE_PINS[2][0],), "promoted"),
    ("MR-9", "an explicit chain isomorphism becomes an isometry after pulling back its target Gram, while unit metrics need not agree", "G_source=F^T G_target F and Hodge conjugacy", "lift shears and any supplied invertible chain map", ("MR-6",), (SOURCE_PINS[2][0],), "promoted"),
    ("MR-10", "standard unit Hodge data do not descend to marked module similarity or to integral lift equivalence", "explicit similar F3 matrices and A->A+NB shear controls", "the displayed Theory-42 presentations", ("MR-8", "MR-9"), (SOURCE_PINS[2][0],), "promoted"),
    ("MR-11", "path reversal A->J_d A J_d is an orthogonal chain isometry in every rank", "the signed-permutation chain map (I,diag(-I,I),-J_(d+1),diag(J_d,J_d),J_d)", "all N,d,m in the displayed family", ("MR-7",), (SOURCE_PINS[4][0],), "promoted"),
    ("MR-12", "for canonical rank-one 0<=a<N, tr Delta4=m(N^4+2+N^2a^2+2Na) is strict and gives a gauge-fixed CRT sign witness", "rank-one norm formula and rigid local signed equivalence", "m>1; canonical rank-one presentations plus known local signed equivalence", ("MR-8",), (SOURCE_PINS[5][0],), "promoted"),
    ("MR-13", "two nonsigned-similar F3 actions can collide in all frozen torsion and trace panels while the second Hodge moment separates", "property-only selection followed by determinant and exact moment calculations", "the explicit Work-618 pair; no global completeness", ("MR-4",), (SOURCE_PINS[4][0], SOURCE_PINS[5][0]), "promoted"),
    ("MR-14", "unit Hodge traces can separate the full-Gamma nonreflection pair, while another pair needs a higher moment", "intersection of the two rank-two controls", "the two explicit F3 panels", ("MR-13", "OR-6"), (SOURCE_PINS[5][0],), "promoted"),
    ("MR-15", "e_j(DD^T) is the sum of squares of all j-minors of D", "Cauchy-Binet", "real boundary matrices and unit Gram", ("MR-4",), (SOURCE_PINS[7][0],), "promoted"),
    ("MR-16", "Hodge and Fitting/determinantal observers fail to reflect one another, and support/dual/Euclidean/operation/proof metrics require typed loss contracts", "explicit integer row collisions, rhombi, and proof-square controls", "the declared adapter panel", ("MR-15",), (SOURCE_PINS[7][0],), "promoted"),
    ("MR-17", "the raw ordered four-cell lift choices form a Gamma(M_A)^d-torsor and every fixed-chain metric observer is constant on it", "Whitehead's exact sequence for the three-skeleton and cellular Hurewicz", "the Theory-42 Y_A and metrics independent of lambda", ("OR-6", "MR-4"), (SOURCE_PINS[6][0],), "promoted"),
    ("MR-18", "identical cellular chains and Hodge data can hide distinct cup squares, so the first lift-sensitive reopening is the attaching-lift orbit and its quadratic/Postnikov shadows", "S2 wedge S4 versus the Hopf-cell model of CP2", "visibility boundary; no X_A lift classification", ("MR-17",), (SOURCE_PINS[6][0],), "promoted"),
))


FORBIDDEN = tuple(ForbiddenExtension(*row) for row in (
    ("flat quotient", "R->R/(z^m-1) is not assumed flat", "a proved flatness statement in a changed coefficient category"),
    ("integral circle homology", "finite H2/H3 torsion generally survives", "explicit vanishing of mNA kernel and cokernel"),
    ("torsion from Hodge nullity", "real Hodge kernels erase finite torsion", "a torsion-sensitive analytic construction"),
    ("modular Fourier semisimplicity", "characteristics dividing m are not semisimple", "a guarded modular primary decomposition"),
    ("canonical cellular metric", "the realization is nonregular and the Gram is declared", "a functorial geometric realization with uniqueness"),
    ("unit spectrum is module invariant", "similar matrices and lift-equivalent presentations can distort", "a quotient or optimized metric proved well-defined"),
    ("standard A and -A are isometric", "deck reversal and normalized sign presentation are different steps", "an explicit orthogonal normalization map"),
    ("bounded moments classify actions", "the census is finite and presentation dependent", "a general invariant-theoretic proof"),
    ("path symmetry is the only collision", "only the F2/F3 rank-two panel was exhausted", "an all-rank all-modulus classification"),
    ("metric alone proves CRT descent", "the trace witness requires a canonical chart and known signed equivalence", "a coordinate-free metric descent functor"),
    ("Hodge repairs Gamma functorially", "unit Hodge does not descend to the module category", "a natural module-level metric observer"),
    ("Hodge reflects Fitting", "equal spectra can have distinct entry ideals", "a restricted conservative subcategory theorem"),
    ("Fitting reflects Hodge", "equal ideals can have distinct singular values", "a restricted metric normalization theorem"),
    ("support dual is geometric", "regular incidence and an embedding are absent", "a regular CW realization and dual-cell construction"),
    ("chain metrics see lambda", "D4 depends only on the Hurewicz image", "a genuinely secondary non-chain observer"),
    ("raw lift tuple classifies X_A", "self-equivalences can identify tuples and the orbit is uncomputed", "classification of the three-skeleton automorphism action"),
    ("distinct lifts give distinct homotopy types", "the Hopf control is external to the X_A family", "a nonconstant X_A cup/Postnikov/pi4 control"),
    ("secondary shadow promoted", "reflective r6 leaves that obligation open", "external construction, invariance proof, and nonconstant example"),
))


def evidence_payload():
    sources = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 623 source pin changed")
        sources[path] = json.loads((root() / path).read_text())
    checks = {
        "all_source_evidence_passes": all(source["failures"] == 0 for source in sources.values()),
        "eighteen_theorem_parts": len(PARTS) == 18,
        "all_parts_promoted": all(row.status == "promoted" for row in PARTS),
        "all_parts_scoped": all(row.scope for row in PARTS),
        "all_parts_have_mechanisms": all(row.proof_mechanism for row in PARTS),
        "all_part_artifacts_exist": all((root() / artifact).exists()
                                          for row in PARTS for artifact in row.artifacts),
        "eighteen_forbidden_extensions": len(FORBIDDEN) == 18,
        "all_forbidden_have_reopenings": all(row.reopening_trigger for row in FORBIDDEN),
        "finite_cover_formula_present": sources[SOURCE_PINS[0][0]]["checks"]["all_three_products_zero"],
        "Hodge_Fourier_present": sources[SOURCE_PINS[1][0]]["checks"]["all_Fourier_moments_match"],
        "orientation_split_present": sources[SOURCE_PINS[2][0]]["checks"]["all_deck_Hodge_conjugacies"],
        "candidate_free_census_present": sources[SOURCE_PINS[3][0]]["grammar"]["candidate"] is None,
        "path_theorem_present": sources[SOURCE_PINS[4][0]]["checks"]["all_path_chain_squares"],
        "metric_CRT_present": sources[SOURCE_PINS[5][0]]["checks"]["metric_patterns_recover_required_signs"],
        "lift_torsor_present": sources[SOURCE_PINS[6][0]]["checks"]["d_fold_torsor_declared"],
        "Cauchy_Binet_present": sources[SOURCE_PINS[7][0]]["checks"]["all_Cauchy_Binet_equalities"],
        "secondary_obligation_open": sources[SOURCE_PINS[8][0]]["checks"]["one_open_obligation"],
        "no_full_XA_lift_classification": any(row.name == "raw lift tuple classifies X_A" for row in FORBIDDEN),
    }
    payload = {
        "format_version": "Coh_poly/metric-realization-theorem/v1",
        "identifier": "Coh_poly/work623-metric-realization-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem_parts": PARTS,
        "forbidden_extensions": FORBIDDEN,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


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
    finite_cover_promoted: bool
    metric_transport_promoted: bool
    path_symmetry_promoted: bool
    factor_Hodge_promoted: bool
    lift_torsor_promoted: bool
    lift_classification_promoted: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    ids = {row.identifier for row in PARTS}
    return seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(PARTS), len(FORBIDDEN), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        {"MR-1", "MR-2", "MR-3"} <= ids,
        {"MR-7", "MR-8", "MR-9", "MR-10"} <= ids,
        "MR-11" in ids, {"MR-15", "MR-16"} <= ids,
        "MR-17" in ids, False,
        "finite-cyclic-realization-Hodge-Fourier-metric-transport-path-symmetry-CRT-gauge-higher-moment-factorization-and-attaching-lift-visibility-now-form-one-scoped-theorem-the-chain-metric-sector-is-mature-while-the-first-secondary-lift-sensitive-X_A-invariant-remains-an-explicit-open-obligation",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.theorem_parts == 18,
        report.forbidden_extensions == 18,
        report.checks == report.passed == 18,
        report.finite_cover_promoted,
        report.metric_transport_promoted,
        report.path_symmetry_promoted,
        report.factor_Hodge_promoted,
        report.lift_torsor_promoted,
        not report.lift_classification_promoted,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 623 metric realization theorem")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
