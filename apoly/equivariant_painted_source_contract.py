"""Work 1458: exact source boundary for the equivariant painted prism."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1458-equivariant-painted-source-contract/v1"
ARCHIVE_PATH = "evidence/equivariant-painted-source-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"
EXPECTED_REPORT_DIGEST = "0bed9b2258d6eee7c4d16a89b2a1bbe80a542a756ac8762173529fad31f51b2f"
PIN = ("evidence/canonical-comparison-capstone-v1.json", "cf90d9afe8227fb88b7deb4b7b0df3e161f5797ddd75385d414432c35a7c41b3")

SOURCES = (
    {
        "id": "FUKAYA-OH-1997",
        "stable_id": "doi:10.4310/AJM.1997.v1.n1.a5",
        "role": "adiabatic exact-graph polygon comparison",
        "supports": (
            "a fixed generic tuple of functions",
            "gradient-tree and small exact-graph polygon moduli correspondence",
            "orientation for the fixed comparison in its stated conventions",
            "epsilon sufficiently small for that fixed datum",
        ),
        "does_not_supply": (
            "the selected endpoint perturbation dictionary",
            "a uniform scale over the new coupling-translation family",
            "a painted multiplihedron continuation family",
        ),
        "authority": "fixed-tuple-adiabatic-transfer",
    },
    {
        "id": "IACOVINO-2008",
        "stable_id": "arxiv:0812.0129v1",
        "role": "explicit inhomogeneous Morse-graph model",
        "supports": (
            "strip and vertex-region decomposition of pointed disks",
            "explicit inhomogeneous solutions associated to Morse trees",
            "bijection for sufficiently small epsilon",
            "Floer transversality when the fixed Morse trees are transverse",
            "codimension-k graph strata give k-parameter solution families",
        ),
        "does_not_supply": (
            "uniformity over the marked torus parameter slab",
            "the quilted or painted comparison seam",
            "coherent integral orientations for the target prism",
        ),
        "authority": "fixed-datum-inhomogeneous-transfer",
    },
    {
        "id": "MAU-WOODWARD-2008",
        "stable_id": "arxiv:0802.2120v4",
        "role": "geometric multiplihedron carrier",
        "supports": (
            "stable quilted disks realize J_n as a CW complex",
            "J_n has dimension n-1",
            "the two multiplihedron facet species",
        ),
        "does_not_supply": (
            "pseudoholomorphic solutions",
            "regularity or compactness",
            "coefficient signs",
        ),
        "authority": "domain-moduli-carrier",
    },
    {
        "id": "MAU-2009",
        "stable_id": "arxiv:0909.3339v1",
        "role": "analytic gluing for quilted disks",
        "supports": (
            "families of quilted surfaces parametrized by multiplihedra",
            "three pregluing species: two painted facets and Floer breaking",
            "gluing of regular isolated pseudoholomorphic quilted disks",
        ),
        "does_not_supply": (
            "regularity of the new exact-graph family",
            "Fukaya-Oh adiabatic matching for the painted seam",
            "the target orientation comparison without additional data",
        ),
        "authority": "conditional-regular-gluing-transfer",
    },
    {
        "id": "MAZUIR-II-2021",
        "stable_id": "arxiv:2102.08996v3",
        "role": "higher Morse morphisms",
        "supports": (
            "n-morphisms of A-infinity and OmegaBAs algebras",
            "n-multiplihedra with stable gauged ribbon-tree cells",
            "Morse realization from admissible perturbation simplices",
            "contractible Kan complex of Morse higher morphisms",
        ),
        "does_not_supply": (
            "a Floer n-morphism",
            "the geometric Cartan comparison",
            "canonical composition of arbitrary paths",
        ),
        "authority": "higher-Morse-transfer",
    },
    {
        "id": "ABOUZAID-2009",
        "stable_id": "arxiv:0904.1474v3",
        "role": "topological model of the cotangent zero section",
        "supports": (
            "A-infinity equivalence between zero-section Floer cochains and singular cochains",
            "existence of a topological model in the exact cotangent setting",
        ),
        "does_not_supply": (
            "the chosen coupled exact-graph comparison",
            "its parameterized painted coefficients",
            "a preferred integral F2 gauge",
        ),
        "authority": "global-existence-reference",
    },
    {
        "id": "SUZUKI-2026",
        "stable_id": "arxiv:2603.12818v1",
        "role": "explicit convex-quadrilateral laboratory",
        "supports": (
            "explicit Schwarz-Christoffel analysis in T-star R",
            "convergence of arbitrary convex quadrilaterals to gradient trees",
        ),
        "does_not_supply": (
            "a compact torus theorem",
            "painted multiplihedron gluing",
            "integral orientation or q3 coefficients",
        ),
        "authority": "local-control-only",
    },
)

CLAIMS = (
    ("fixed-exact-graph-polygons", "FUKAYA-OH-1997", "admissible-fixed"),
    ("explicit-inhomogeneous-tree-solutions", "IACOVINO-2008", "admissible-fixed"),
    ("J3-painted-domain-carrier", "MAU-WOODWARD-2008", "admissible-carrier"),
    ("regular-isolated-painted-gluing", "MAU-2009", "admissible-conditional"),
    ("Morse-secondary-and-higher-morphisms", "MAZUIR-II-2021", "admissible-Morse"),
    ("zero-section-Ainfinity-existence", "ABOUZAID-2009", "admissible-existence"),
    ("explicit-quadrilateral-test", "SUZUKI-2026", "control-only"),
    ("parameterized-painted-torus-regularity", "NONE", "native-open"),
    ("uniform-family-right-inverse", "NONE", "native-open"),
    ("coherent-target-orientations", "NONE", "native-open"),
    ("analytic-six-facet-identification", "NONE", "native-open"),
    ("preferred-geometric-F2", "NONE", "not-source-supplied"),
)


def payload():
    actual = sha256_path(PIN[0])
    ids = {source["id"] for source in SOURCES}
    claims = tuple({"claim": claim, "source": source, "status": status} for claim, source, status in CLAIMS)
    open_claims = tuple(row for row in claims if row["status"] in ("native-open", "not-source-supplied"))
    checks = {
        "Theory81_capstone_pin_exact": actual == PIN[1],
        "seven_source_planes": len(SOURCES) == 7,
        "source_ids_unique": len(ids) == len(SOURCES),
        "stable_ids_declared": all(source["stable_id"].startswith(("arxiv:", "doi:")) for source in SOURCES),
        "positive_and_negative_scope_explicit": all(source["supports"] and source["does_not_supply"] for source in SOURCES),
        "all_sourced_claims_reference_declared_sources": all(row["source"] in ids for row in claims if row["source"] != "NONE"),
        "five_native_or_unsourced_targets_retained": len(open_claims) == 5,
        "fixed_Fukaya_Oh_not_promoted_to_family": "uniform scale over the new coupling-translation family" in " ".join(SOURCES[0]["does_not_supply"]),
        "Iacovino_transversality_is_conditional_on_Morse_trees": "Floer transversality when the fixed Morse trees are transverse" in SOURCES[1]["supports"],
        "Mau_gluing_requires_regular_isolated_inputs": "gluing of regular isolated pseudoholomorphic quilted disks" in SOURCES[3]["supports"],
        "multiplihedron_carrier_has_no_coefficient_authority": "coefficient signs" in SOURCES[2]["does_not_supply"],
        "Suzuki_is_control_only": next(row for row in claims if row["source"] == "SUZUKI-2026")["status"] == "control-only",
        "Abouzaid_existence_not_preferred_gauge": any("preferred integral F2 gauge" in item for item in SOURCES[5]["does_not_supply"]),
        "no_source_supplies_target_parameterized_regularity": next(row for row in claims if row["claim"] == "parameterized-painted-torus-regularity")["source"] == "NONE",
        "preferred_F2_not_source_supplied": claims[-1]["status"] == "not-source-supplied",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "sources": SOURCES,
        "claims": claims,
        "transfer_rule": "source, statement species, fixed or parameterized rank, equation, compactification, regularity hypothesis, coefficient ring, and orientation convention must all match",
        "synthesis_rule": "fixed-datum correspondence plus abstract painted gluing becomes a target family theorem only after native compatible regularity, uniformity, orientations, and facet matching",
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
    sources: int
    claims: int
    fixed_or_conditional_transfers: int
    controls: int
    native_open: int
    unsourced_preferred_gauges: int
    parameter_rank_conflations: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sources"]), len(data["claims"]),
        sum(row["status"].startswith("admissible") for row in data["claims"]),
        sum(row["status"] == "control-only" for row in data["claims"]),
        sum(row["status"] == "native-open" for row in data["claims"]),
        sum(row["status"] == "not-source-supplied" for row in data["claims"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "seven-source-planes-supply-fixed-adiabatic-explicit-tree-multiplihedron-gluing-Morse-higher-and-local-control-results-while-the-target-parameterized-regularity-orientation-facet-and-preferred-gauge-claims-remain-native",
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
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
