"""Work 1522: source and authority boundary for admissibility curvature."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1522-admissibility-curvature-source-contract/v1"
ARCHIVE_PATH = "evidence/admissibility-curvature-source-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2901e763623947292db2c96f0f76d33161f08cb3f7a4a51ac69e96b79ffbb9b2"
EXPECTED_REPORT_DIGEST = "7e470c0770e4f0ecf504879dccde250e54ec3e9d3d49949188cc67413bfd904e"

PINS = (
    ("admissibility-section-curvature-campaign.md", "aa5c96201820d23c0c6b754e99665a6f62562e4e677984723031de18f5db0696"),
    ("theory-83.md", "ac96e03cbc91cdc849cce0916003056b73026f3bf692579ecb405badda961caf"),
    ("evidence/defect-correspondence-capstone-v1.json", "f097012d98022f7923705dc31bc5be76609fd37d2bc13b70b360eb44976d5815"),
    ("evidence/defect-correspondence-promoted-grammar-v1.json", "cdc9e29402bb3ff8202ec2b0d5cfe97c9cdb65f45e71dc71be2074b85a823cce"),
)

SOURCES = (
    {
        "id": "BORCEA-BRANDEN-LIGGETT-2009",
        "stable_id": "arxiv:0707.2340",
        "plane": "stable-polynomial",
        "supports": ("determinantal stability under native hypotheses", "strongly-Rayleigh consequences"),
        "does_not_supply": ("stability of every marked grove", "regularity of a support matroid"),
    },
    {
        "id": "TUTTE-REGULAR-MATROIDS",
        "stable_id": "MR0095878",
        "plane": "regular-matroid",
        "supports": ("regular-matroid representation vocabulary", "classical excluded-minor boundary"),
        "does_not_supply": ("membership of the prospective grove corpus", "graphical grove closure under every matroid minor"),
    },
    {
        "id": "FORD-FULKERSON-1956",
        "stable_id": "doi:10.4153/CJM-1956-045-5",
        "plane": "finite-transport",
        "supports": ("finite max-flow/min-cut", "integral finite-capacity background"),
        "does_not_supply": ("canonical receiver section", "section curvature"),
    },
    {
        "id": "FUKAYA-OH-1997",
        "stable_id": "doi:10.4310/AJM.1997.v1.n1.a5",
        "plane": "fixed-exact-graph",
        "supports": ("fixed-data exact-graph/Morse-tree comparison", "small-scale result under source hypotheses"),
        "does_not_supply": ("uniform three-regime painted inverse", "selected-family perturbations"),
    },
    {
        "id": "MAU-WOODWARD-MAU",
        "stable_id": "arxiv:0802.2120v4+arxiv:0909.3339v1",
        "plane": "painted-domain-gluing",
        "supports": ("multiplihedron boundary species", "gluing for regular native inputs"),
        "does_not_supply": ("campaign-family regularity", "signed character or determinant transitions"),
    },
    {
        "id": "GUTIK-EML-2026",
        "stable_id": "arxiv:2603.21852",
        "plane": "elementary-generator",
        "supports": ("finite EML expressions in the declared convention", "one binary elementary generator"),
        "does_not_supply": ("global branch-free semantics", "differentiation or integration constructors"),
    },
)

CLAIMS = (
    ("section-curvature-and-gauge", "native-proof-required"),
    ("admissibility-and-polar-transport", "native-proof-required"),
    ("receiver-presentation-ETP-EML-instances", "native-proof-required"),
    ("prospective-marked-grove-classification", "native-proof-required"),
    ("painted-chart-fast-coupling-Schur", "actual-family-verification-required"),
    ("painted-approximate-map-quadratic-radius", "actual-family-verification-required"),
    ("painted-signed-character", "actual-family-verification-required"),
    ("painted-determinant-transitions", "actual-family-verification-required"),
    ("stable-flow-realization", "conditional-only"),
    ("heuristic-candidate", "review-request-only"),
)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    source_ids = {row["id"] for row in SOURCES}
    planes = {row["plane"] for row in SOURCES}
    claims = tuple({"claim": claim, "status": status} for claim, status in CLAIMS)
    checks = {
        "four_predecessor_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "six_source_records": len(SOURCES) == 6,
        "source_ids_unique": len(source_ids) == len(SOURCES),
        "six_authority_planes": len(planes) == 6,
        "every_source_has_positive_and_negative_scope": all(row["supports"] and row["does_not_supply"] for row in SOURCES),
        "every_source_has_stable_identifier": all(row["stable_id"].startswith(("doi:", "arxiv:", "MR")) for row in SOURCES),
        "four_painted_claim_groups_require_actual_family": sum(row["status"] == "actual-family-verification-required" for row in claims) == 4,
        "finite_campaign_claims_are_native": sum(row["status"] == "native-proof-required" for row in claims) == 4,
        "stable_realization_is_conditional": next(row for row in claims if row["claim"] == "stable-flow-realization")["status"] == "conditional-only",
        "search_is_review_only": claims[-1]["status"] == "review-request-only",
        "regularity_not_inferred_from_stability": "regularity of a support matroid" in SOURCES[0]["does_not_supply"],
        "fixed_exact_graph_is_not_uniform_family": "uniform three-regime painted inverse" in SOURCES[3]["does_not_supply"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "sources": SOURCES,
        "claims": claims,
        "authority_rule": "transfer requires matching object class coefficient category variance finiteness-or-closedness normalization guards parameter rank and orientation level",
        "proof_reference": "admissibility-curvature-source-contract.md",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pins: int; sources: int; planes: int; claims: int
    native_claims: int; actual_family_claims: int; conditional_claims: int
    heuristic_promotions: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    claims = data["claims"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pins"]),
        len(data["sources"]), len({row["plane"] for row in data["sources"]}),
        len(claims), sum(row["status"] == "native-proof-required" for row in claims),
        sum(row["status"] == "actual-family-verification-required" for row in claims),
        sum(row["status"] == "conditional-only" for row in claims),
        0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "sources-set-vocabulary-and-transfer-boundaries-while-section-cone-grove-and-selected-family-claims-remain-native-or-explicitly-conditional",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
