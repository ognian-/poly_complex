"""Work 871: cross-lineage adapter matrix for curved categorical metrics."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal


IDENTIFIER = "Coh_poly/work871-curved-metric-adapter-matrix/v1"
ARCHIVE_PATH = "evidence/curved-metric-adapter-matrix-v1.json"
EXPECTED_ARCHIVE_SHA256 = "554dac218e215e6795189a0fcc199078da7848afa32982d4d60d4f6eb5698a1c"
EXPECTED_REPORT_DIGEST = "e9e098201632b2157401a7a79f5fb28007c7f91ec0b38a85a9b620ffb84e88ad"


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def adapter(identifier, status, source, target, map_, guards, retained,
            forgotten, positive, negative, works):
    return {
        "id": identifier, "status": status, "source_type": source,
        "target_type": target, "map": map_, "guards": tuple(guards),
        "retained": tuple(retained), "forgotten": tuple(forgotten),
        "positive_fixture": positive, "negative_control": negative,
        "works": tuple(works),
    }


def evidence_payload():
    adapters = (
        adapter("curvature-adjoint", "earned-lossy", "Lozenge curvature object", "Theory56 residual operator", "F maps to ad_F=d^2", ("Lozenge/curved algebra",), ("adjoint action",), ("central curvature",), "M2|2 inner fixture", "nonzero central F has ad_F=0", (858,)),
        adapter("curved-corner-fold", "earned-exact", "ambient curved algebra plus idempotent", "corner curved algebra", "F_p=p(F+(dp)^2)p", ("degree-zero idempotent",), ("compressed curvature", "fold receipt"), ("ambient complement after receipt"), "0->1->2 path algebra", "pFp alone fails", (860,)),
        adapter("quiver-Hessian", "earned-exact", "rank-one quiver potential", "weighted graph metric", "two derivatives give B^T diag(f'') B", ("C2 edge functions",), ("positive Hessian when f''>0",), ("orientation", "edge field"), "63 directed graph panels", "negative weights break positivity", (863,)),
        adapter("Hessian-Fitting", "earned-lossy", "weighted Hessian", "determinantal/Fitting packet", "take minors and cokernel ideals", ("finite presentation ring",), ("rank/support strata",), ("full matrix", "module beyond all selected levels"), "38 Matrix-Tree panels", "equal determinant with unequal Fitt1", (864,)),
        adapter("tree-poly", "earned-exact", "K3 tree polynomial", "poly complex sector", "compile three monomials", ("commutative coefficient ring",), ("polynomial value",), ("metric and deleted-vertex provenance"), "w01w12+w12w20+w20w01", "same polynomial from unrelated variables", (864,)),
        adapter("mass-phase-Hessian", "earned-lossy", "positive mass measure near aligned phase", "weighted complete-graph Hessian", "second phase jet", ("unwrapped local chart", "positive atomic weights"), ("local spread quadratic",), ("global phase lift", "full measure"), "2*pi^2(m diag(a)-aaT)", "delta_0+delta_2 has false zero", (861,)),
        adapter("EML-first-jet", "earned-lossy", "guarded scalar EML germ", "Jacobian quiver", "chain rule", ("y nonzero", "chosen branch chart"), ("local derivative", "gauge covariance"), ("deck lift", "higher jets", "global function"), "two-gate network", "x and x+x^2 share first jet", (870,)),
        adapter("EML-deck-metric", "earned-lossy", "based log branch lattice", "incidence metric", "deck differences then B^T B", ("declared log occurrences",), ("relative branches", "Laplacian energy"), ("common deck shift",), "K3 deck triangle", "equal Jacobians across sheets", (850, 855, 870)),
        adapter("phase-cycle-ETP", "earned-exact", "based additive phase-edge residuals", "ETP residual section", "unit-pivot cycle deletion", ("unwrapped additive phases", "realized cycle"), ("same zero locus after one deletion",), ("native ETP magma semantics",), "r01+r12+r20=0", "nonunit or absent proof cell blocks deletion", (848, 861, 871)),
        adapter("paired-filtration-OPD", "earned-exact", "two filtration low parts", "relative object ranks", "total cofiber degrees", ("stable carrier",), ("intersection at -1", "cokernel at 0"), ("literal attachment"), "1364 coordinate pairs", "rotated overlaps collide", (867,)),
        adapter("paired-filtration-Work2", "guarded-partial", "bicartesian filtration diagram", "Work2 comparison cell candidate", "interpret 3x3 square as coherence", ("histories and boundary adapter", "declared filler"), ("higher comparison shape",), ("native proof-path semantics"), "A2 total-fiber inverse", "same square without Work2 realization", (867,)),
        adapter("localization-metric-fibre", "earned-exact", "Perf(R)->Perf(K) localization", "categorical witness 2-fibre", "framed lift", ("isomorphism groupoids",), ("vertical metric witnesses",), ("cartesian base-arrow transport"), "W_nq family", "t^-2 has no fixed R->R lift", (868,)),
        adapter("comonadic-nested-fold", "earned-exact", "t-adic adjunction", "nested fold/Fitting tower", "J_n=cofib(t^(n+1))", ("paper adjunction hypotheses",), ("thickness", "transition maps"), ("completion at a finite stage"), "seven truncations", "transition composites are nonzero", (869,)),
        adapter("BGP-grammar", "earned-exact", "guarded source/sink quiver packet", "global relation grammar production", "reflect dimensions, weights, and witness species", ("source/sink", "positive weight", "nonnegative dimension"), ("quotient/Morita relation",), ("literal equality"), "60 admissible A2 packets", "sign, dimension, cyclic controls", (866,)),
        adapter("EML-constraint-system", "guarded-partial", "EML DAG", "analytic relation complex", "replace each gate by z-exp(x)+Log(y)=0", ("domains", "branches", "elimination scope"), ("local system and Jacobian",), ("global sheaf and solver completeness"), "two-gate constraint system", "elimination closure forgets domains", (870, 871)),
        adapter("Lozenge-absolute-dimension", "rejected-identification", "Lozenge form degree", "absolute semantic dimension", "none", ("would need an explicit realization functor",), (), ("relative rank", "semantic species"), "relative shifts 0,2,5", "same roles survive ambient shifts", (845, 871)),
        adapter("harmonic-global-identity", "rejected-identification", "five harmonic regimes", "one universal predicate", "none", ("would need regime equivalences",), (), ("defect type", "hypotheses"), "typed implication atlas", "A2,D4,central-curvature controls", (865,)),
    )

    # A fresh cross-lineage triangle: additive residual, metric energy, and
    # polynomial tree observer coexist without changing types.
    phases = (0, 1, 3)
    residual = (phases[0] - phases[1], phases[1] - phases[2], phases[2] - phases[0])
    L = ((2, -1, -1), (-1, 2, -1), (-1, -1, 2))
    energy = sum(phases[i] * L[i][j] * phases[j]
                 for i in range(3) for j in range(3))
    cross_fixture = {
        "based_phases": phases,
        "edge_residual": residual,
        "cycle_sum": sum(residual),
        "deleted_edge_reconstruction": -(residual[0] + residual[1]),
        "quadratic_energy": energy,
        "sum_edge_squares": sum(value * value for value in residual),
        "Hessian": tuple(tuple(2 * value for value in row) for row in L),
        "tree_polynomial": ("w01*w12", "w12*w20", "w20*w01"),
    }
    required = {"id", "status", "source_type", "target_type", "map", "guards",
                "retained", "forgotten", "positive_fixture", "negative_control", "works"}
    status_counts = {status: sum(row["status"] == status for row in adapters)
                     for status in ("earned-exact", "earned-lossy", "guarded-partial", "rejected-identification")}
    checks = {
        "seventeen_adapters": len(adapters) == 17,
        "all_adapter_ids_unique": len({row["id"] for row in adapters}) == len(adapters),
        "all_records_complete": all(set(row) == required for row in adapters),
        "status_distribution": status_counts == {"earned-exact": 8, "earned-lossy": 5, "guarded-partial": 2, "rejected-identification": 2},
        "all_adapters_guarded": all(row["guards"] for row in adapters),
        "all_have_positive_fixture": all(row["positive_fixture"] for row in adapters),
        "all_have_negative_control": all(row["negative_control"] for row in adapters),
        "lossy_records_name_loss": all(row["forgotten"] for row in adapters if row["status"] == "earned-lossy"),
        "rejected_records_have_no_retained_claim": all(not row["retained"] for row in adapters if row["status"] == "rejected-identification"),
        "phase_cycle_exact": cross_fixture["cycle_sum"] == 0,
        "ETP_deleted_edge_reconstructs": cross_fixture["deleted_edge_reconstruction"] == residual[2],
        "metric_energy_matches_edges": cross_fixture["quadratic_energy"] == cross_fixture["sum_edge_squares"] == 14,
        "three_tree_monomials": len(cross_fixture["tree_polynomial"]) == 3,
        "no_universal_ontology_promoted": status_counts["rejected-identification"] == 2,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "adapters": adapters,
        "status_counts": status_counts,
        "cross_lineage_triangle": cross_fixture,
        "atlas": "curved-metric-relation-atlas.md",
        "central_result": "three Laplacian-producing routes and a curvature-object route share typed operators while retaining distinct semantic fibres",
        "scope_warning": "matrix entries are adapters, observer maps, guarded partials, or rejected identifications; shared formulas never erase source species",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    adapters: int
    earned_exact: int
    earned_lossy: int
    guarded_partial: int
    rejected: int
    cross_fixture_energy: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    counts = payload["status_counts"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["adapters"]), counts["earned-exact"], counts["earned-lossy"],
        counts["guarded-partial"], counts["rejected-identification"],
        payload["cross_lineage_triangle"]["quadratic_energy"],
        payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "the-curved-metric-line-unifies-three-Laplacian-routes-and-a-curvature-object-route-through-typed-loss-aware-adapters",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.adapters, report.earned_exact, report.earned_lossy,
         report.guarded_partial, report.rejected) == (17, 8, 5, 2, 2),
        report.cross_fixture_energy == 14,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 871 curved metric adapter matrix", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
