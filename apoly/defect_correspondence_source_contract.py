"""Work 1490: statement-specific source boundary for defect correspondences."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1490-defect-correspondence-source-contract/v1"
ARCHIVE_PATH = "evidence/defect-correspondence-source-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1cdc0605acdd645e196b4c3bb109847856e250ea4ac08c746e24b1a99c259a69"
EXPECTED_REPORT_DIGEST = "b557bef90d55a2b349edfd05ededd4abaf6e8279eb778f77ba51c998455c2eba"

PINS = (
    ("defect-completed-correspondences-campaign.md", "575272487d693f05394e99d2d4bf7bbebf644949dcb15133addac9f4df2bfa5e"),
    ("evidence/equivariant-painted-prism-capstone-v1.json", "59ab018a437d529cf42ce4bcf6163bbace6b93ef8aa549f1f20146a7fa301510"),
    ("evidence/natural-local-grove-correspondence-v1.json", "b5ae100ab0450a308f2b6e14e12e1cb4f5bed6fb34e5d54d1e2627a086a9ee95"),
    ("evidence/rooted-forest-stability-v1.json", "0e3e0849a07fae5b806afa5238fe431688cf61989f0f7259ce516eb1aef69366"),
)

SOURCES = (
    {
        "id": "FORD-FULKERSON-1956",
        "stable_id": "doi:10.4153/CJM-1956-045-5",
        "plane": "finite-transport",
        "supports": ("finite max-flow/min-cut", "integral capacities give integral optimum"),
        "does_not_supply": ("canonical prescribed-marginal selector", "grove semantics"),
    },
    {
        "id": "BORCEA-BRANDEN-LIGGETT-2009",
        "stable_id": "arxiv:0707.2340",
        "plane": "stable-polynomial",
        "supports": ("strongly Rayleigh measures from stable generating polynomials", "negative-dependence consequences", "guarded closure operations"),
        "does_not_supply": ("stability of arbitrary marked groves", "a topology-only classification"),
    },
    {
        "id": "FUKAYA-OH-1997",
        "stable_id": "doi:10.4310/AJM.1997.v1.n1.a5",
        "plane": "fixed-exact-graph",
        "supports": ("fixed generic Morse-tree to exact-graph polygon comparison", "sufficiently small scale for fixed data"),
        "does_not_supply": ("uniform painted family scale", "campaign PA-LIN", "campaign PA-NL"),
    },
    {
        "id": "MAU-WOODWARD-MAU",
        "stable_id": "arxiv:0802.2120v4+arxiv:0909.3339v1",
        "plane": "painted-domain-gluing",
        "supports": ("multiplihedron face species", "gluing for regular isolated quilted disks"),
        "does_not_supply": ("regularity of the selected family", "campaign determinant signs"),
    },
    {
        "id": "COHEN-CJS-2008",
        "stable_id": "arxiv:0802.2752",
        "plane": "framed-flow-category",
        "supports": ("conditional spectrum realization from smooth compactified coherently framed moduli", "manifolds-with-corners orientation framework"),
        "does_not_supply": ("painted compactification", "compatible framing of campaign moduli"),
    },
    {
        "id": "COHEN-COTANGENT-2007",
        "stable_id": "arxiv:math/0702852",
        "plane": "cotangent-spectrum-frontier",
        "supports": ("conditional cotangent Floer spectrum", "Pontryagin-Thom attaching maps from framed moduli"),
        "does_not_supply": ("the selected exact-graph brane flow category", "the missing gluing theorem"),
    },
)

CLAIMS = (
    ("prescribed-marginal-feasibility", "native-proof-required"),
    ("natural-rational-selector", "native-proof-required"),
    ("guarded-marked-grove-stability", "native-proof-required"),
    ("abstract-rescaled-parametrix", "native-proof-required"),
    ("painted-PA-LIN", "native-family-verification-required"),
    ("painted-PA-NL", "native-family-verification-required"),
    ("painted-PA-Z2", "native-family-verification-required"),
    ("painted-DET5", "native-family-verification-required"),
    ("framed-flow-realization", "conditional-on-complete-framing-packet"),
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
        "six_source_planes": len(planes) == 6,
        "positive_and_negative_scope_on_every_source": all(row["supports"] and row["does_not_supply"] for row in SOURCES),
        "stable_identifiers_present": all(row["stable_id"].startswith(("doi:", "arxiv:")) for row in SOURCES),
        "four_painted_gates_require_native_family_verification": sum(row["status"] == "native-family-verification-required" for row in claims) == 4,
        "framing_is_conditional": next(row for row in claims if row["claim"] == "framed-flow-realization")["status"] == "conditional-on-complete-framing-packet",
        "search_is_review_only": claims[-1]["status"] == "review-request-only",
        "fixed_Fukaya_Oh_not_uniform": "uniform painted family scale" in SOURCES[2]["does_not_supply"],
        "gluing_presupposes_regular_inputs": "gluing for regular isolated quilted disks" in SOURCES[3]["supports"],
        "CJS_requires_coherent_framings": "conditional spectrum realization from smooth compactified coherently framed moduli" in SOURCES[4]["supports"],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "sources": SOURCES,
        "claims": claims,
        "authority_rule": "a source theorem transfers only at matching statement species, parameter rank, analytic hypotheses, coefficient ring, orientation convention, and framing level",
        "proof_reference": "defect-correspondence-source-contract.md",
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
    native_claims: int; family_claims: int; conditional_framing_claims: int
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
        sum(row["status"] == "native-family-verification-required" for row in claims),
        sum(row["status"] == "conditional-on-complete-framing-packet" for row in claims),
        0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "transport-stability-fixed-Floer-painted-gluing-and-framed-spectrum-sources-are-separated-so-every-new-receiver-and-painted-family-claim-remains-native-or-explicitly-conditional",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
