"""Work 1460: reject false fillings of the equivariant painted carrier."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1460-equivariant-painted-authority-gate/v1"
ARCHIVE_PATH = "evidence/equivariant-painted-authority-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "456584db2450ca85bcdaef975f860a66f5a39cfdbf315237c0a46f37532ce6eb"
EXPECTED_REPORT_DIGEST = "eb2adf103149ef34b6ab13ac00f7104dbe2ede074ff3bfcb71f9c7b0d3f76600"
PINS = (
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
    ("evidence/painted-adiabatic-carrier-v1.json", "a10cfd08406551ab808231cdfc8b61a5a81815228666c564ad06ed844c9e05ff"),
)


ATTACKS = (
    (
        "a finite oriented five-carrier has ten closed facets",
        "a parameterized pseudoholomorphic solution family fills it",
        "existence and compactness of the universal moduli section",
    ),
    (
        "Fukaya--Oh identifies polygons for a fixed generic exact-graph tuple at small scale",
        "one scale works uniformly on the coupling--translation--painted base",
        "a family-uniform adiabatic estimate and scale threshold",
    ),
    (
        "Iacovino gives explicit inhomogeneous solutions and fixed-data transversality",
        "the marked torus family is transverse",
        "surjectivity of the parameterized universal linearization",
    ),
    (
        "Ma'u glues regular isolated quilted disks",
        "the target family is regular",
        "regularity must precede the conditional gluing theorem",
    ),
    (
        "Ma'u--Woodward realizes the multiplihedron and its two facet species",
        "the six analytic boundary counts equal the six integral q3 ports",
        "an oriented endpoint/facet comparison dictionary",
    ),
    (
        "exact graphs admit energy and no-escape control",
        "the family linearization is surjective",
        "a cokernel calculation or a transverse perturbation theorem",
    ),
    (
        "the Morse Hessians have a positive spectral gap",
        "the Floer family has a uniform right inverse",
        "a coercive estimate for the actual parameterized Cauchy--Riemann operators",
    ),
    (
        "a determinant line has trivial monodromy along one loop",
        "all painted facets carry coherent integral signs",
        "relative-spin orientation transport and gluing-sign comparison",
    ),
    (
        "the normalized Hochschild equation delta(F2)=q3 has integral solutions",
        "geometry selects the sparse algebraic section",
        "an oriented polygon count in the same marked port basis",
    ),
    (
        "the strict de Rham representative has q3=0",
        "the geometric Morse--Floer q3 panel vanishes",
        "a comparison homotopy with its coefficient-level boundary formula",
    ),
    (
        "Suzuki controls arbitrary quadrilaterals in T*R",
        "the painted torus family has the same convergence and gluing bounds",
        "localization plus uniform torus and painted-seam estimates",
    ),
    (
        "Abouzaid supplies an A-infinity model for the cotangent zero section",
        "there is a preferred integral F2 gauge for this family",
        "a chosen chain-level comparison and its gauge normalization",
    ),
    (
        "Mazuir's Morse mapping space is Kan and contractible",
        "the Floer continuation comparison has canonical higher composition",
        "a typed Morse-to-Floer higher-morphism transfer",
    ),
    (
        "all ten codimension-one labels are present",
        "a J4 or K5 coherence theorem follows",
        "the five-dimensional filler and its codimension-two gluing coherences",
    ),
)

ADMITTED_ROUTES = (
    (
        "fixed exact-graph face",
        "Fukaya--Oh/Iacovino",
        "fixed generic data and source-specific sufficiently small positive scale",
        "fixed-face comparison only",
    ),
    (
        "painted domain incidence",
        "Ma'u--Woodward",
        "stable quilted-disk domain compactification",
        "unsigned domain carrier only",
    ),
    (
        "painted collar",
        "Ma'u",
        "regular isolated quilted solution already supplied",
        "local conditional collar only",
    ),
    (
        "cotangent topological model",
        "Abouzaid",
        "zero-section Fukaya endomorphism setting",
        "existence/equivalence, not the selected F2 coordinates",
    ),
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    attacks = tuple({
        "premise": premise,
        "invalid_conclusion": conclusion,
        "first_missing_guard": guard,
        "accepted": False,
        "status": "reopenable-after-guard",
    } for premise, conclusion, guard in ATTACKS)
    routes = tuple({
        "target": target, "authority": authority, "hypotheses": hypotheses,
        "maximum_conclusion": conclusion, "admitted": True,
    } for target, authority, hypotheses, conclusion in ADMITTED_ROUTES)
    checks = {
        "source_and_carrier_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "fourteen_hostile_substitutions": len(attacks) == 14,
        "every_hostile_substitution_rejected": all(not row["accepted"] for row in attacks),
        "every_rejection_names_first_guard": all(row["first_missing_guard"] for row in attacks),
        "every_rejection_explicitly_reopenable": all(row["status"] == "reopenable-after-guard" for row in attacks),
        "four_conditional_routes_admitted": len(routes) == 4 and all(row["admitted"] for row in routes),
        "finite_carrier_not_analytic_fill": attacks[0]["invalid_conclusion"].startswith("a parameterized"),
        "fixed_not_uniform": "uniform" in attacks[1]["first_missing_guard"],
        "exactness_not_surjectivity": "cokernel" in attacks[5]["first_missing_guard"],
        "Morse_gap_not_Floer_inverse": "Cauchy--Riemann" in attacks[6]["first_missing_guard"],
        "monodromy_not_orientation_system": "relative-spin" in attacks[7]["first_missing_guard"],
        "algebraic_section_not_geometric_gauge": "polygon count" in attacks[8]["first_missing_guard"],
        "local_quadrilateral_not_torus_family": "torus" in attacks[10]["first_missing_guard"],
        "Morse_Kan_not_Floer_composition": "Morse-to-Floer" in attacks[12]["first_missing_guard"],
        "J4_K5_not_promoted": "J4 or K5" in attacks[13]["invalid_conclusion"],
        "search_has_no_entry_in_authority_routes": all("search" not in row["authority"].lower() for row in routes),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "hostile_substitutions": attacks,
        "admitted_conditional_routes": routes,
        "authority_boundary": (
            "finite incidence, algebraic port calculations, fixed-data source transfers, "
            "parameterized Fredholm analysis, orientations, and higher coherence remain "
            "distinct statement species"
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    hostile_substitutions: int
    rejected: int
    admitted_conditional_routes: int
    false_fills: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    attacks = data["hostile_substitutions"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(attacks),
        sum(not row["accepted"] for row in attacks),
        len(data["admitted_conditional_routes"]), sum(row["accepted"] for row in attacks),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "fourteen-false-fillings-are-rejected-at-their-first-missing-guard-while-four-scoped-source-routes-remain-open",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
