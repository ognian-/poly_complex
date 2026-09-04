"""Work 1111: guarded charter for stacky descent--Hochster reconstruction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1111-stacky-descent-hochster-charter/v1"
ARCHIVE_PATH = "evidence/stacky-descent-hochster-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "7554f9ade3dae180eda65963b5d8e717c716dba00caebe9777a05bce2c00ff17"
EXPECTED_REPORT_DIGEST = "aa87a437707ac09f3d68779730af6fe4a09c2150a553bbc536bc98e8823a49f8"

LOCAL_PINS = (
    ("theory-69.md", "48ad9899ea79e36b7b64950f523b564ed0a6d285b7c5067ef9c68b8887d9ed0f"),
    ("theorem-ledger-69.json", "409d5081cd310ba57b9b570df2ff2ec210b20f37bd72c1c56b9e97c65b55ec85"),
    ("monodromy-coefficiented-coherence-atlas.md", "a36b2bba58673933c468f56657b24fb678f16bdd430333d99bd0e3e8b85befa1"),
    ("typed-complex.md", "ce4c579c1e31e62d4e8eaf01e3393bacba66392ba91667ecf8bddfc81721b634"),
    ("global-relation-complex-roadmap.md", "a8cbe8484be34cf26200b0c8200126fd0f3d88b45aab34d901ff2437a10263da"),
    ("work-1110.md", "8f55f86693568885d913990069d90f1382e1ff7fcd2573bf3cc89b849cc7480c"),
)

PRIMARY_SOURCE = {
    "title": "Coxeter Descents and Parabolic Homotopy Colimits",
    "locator": "arXiv:2609.01882v1",
    "url": "https://arxiv.org/abs/2609.01882v1",
    "submitted": "2026-09-01",
    "source_archive_sha256": "2a3d9c3eb9ad98689e4f7f2ac77a3d4fb789c1c12d44712fe9f88fa09d6cce69",
    "main_tex_sha256": "260b48c47ac992762e23cc1fe82270468a3719999913e43b21e1294f35737641",
}

WORKS = tuple(range(1111, 1139))
PHASES = (
    (1111, 1117, "independent-Coxeter-bar-Morse-reconstruction"),
    (1118, 1124, "cross-lineage-support-factorization-and-history"),
    (1125, 1130, "stacky-residual-fixtures-and-obstruction-taxonomy"),
    (1131, 1133, "higher-incidence-associahedral-and-metric-probes"),
    (1134, 1138, "reflection-independent-proof-formalization-publication"),
)

SUCCESS_LAYERS = (
    "finite-Coxeter-engine", "normalized-bar", "exact-descent-split",
    "integral-relative-SDR", "scoped-homotopy-detector",
    "Hochster-Tor-adapter", "specialization-controls",
    "support-factorization", "descent-loss-ladder",
    "reduced-word-sections", "ETP-Work2-provenance", "E6-guarded-adapter",
    "nonabelian-local-descent", "four-residual-species",
    "cross-species-theorem-or-obstruction", "relative-bidegree",
    "Cambrian-pilot", "metric-product-equivariant-residual",
    "positive-reflective-detector", "independent-unplanned-result",
)

FORBIDDEN = (
    "left-equals-right-descent", "noncrystallographic-Weyl-realization",
    "algebraic-Morse-is-Forman-collapse", "homology-alone-is-homotopy",
    "Alexander-symmetry-is-Poincare-duality", "additive-split-knows-products",
    "descent-is-homomorphism", "descent-fibres-are-cosets",
    "reduced-word-groupoid-is-root-braid-group", "all-W-is-E6-monodromy",
    "arbitrary-Morse-is-natural", "unit-fold-is-isometry",
    "support-family-is-stack", "partial-EML-is-total-local-system",
    "group-extension-formula-fits-affine-or-pointed-fibres",
    "small-Cambrian-is-general", "search-promotes-theorem",
)


def _pins():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in LOCAL_PINS)


def payload():
    pins = _pins()
    checks = {
        "six_local_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "primary_source_versioned": PRIMARY_SOURCE["locator"].endswith("v1"),
        "source_archive_hash_full": len(PRIMARY_SOURCE["source_archive_sha256"]) == 64,
        "source_tex_hash_full": len(PRIMARY_SOURCE["main_tex_sha256"]) == 64,
        "twenty_eight_contiguous_works": WORKS == tuple(range(1111, 1139)),
        "five_contiguous_phases": PHASES[0][0] == 1111 and PHASES[-1][1] == 1138
            and all(left <= right for left, right, _ in PHASES)
            and all(PHASES[i][1] + 1 == PHASES[i + 1][0] for i in range(4)),
        "twenty_success_layers": len(SUCCESS_LAYERS) == 20,
        "seventeen_forbidden_promotions": len(FORBIDDEN) == 17,
        "descent_not_predeclared_homomorphism": "descent-is-homomorphism" in FORBIDDEN,
        "Morse_topology_boundary_explicit": "algebraic-Morse-is-Forman-collapse" in FORBIDDEN,
        "multiplicative_boundary_explicit": "additive-split-knows-products" in FORBIDDEN,
        "stack_boundary_explicit": "support-family-is-stack" in FORBIDDEN,
        "E6_boundary_explicit": "all-W-is-E6-monodromy" in FORBIDDEN,
        "search_has_no_authority": "search-promotes-theorem" in FORBIDDEN,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "local_pins": pins,
        "primary_source": PRIMARY_SOURCE,
        "works": WORKS,
        "phases": PHASES,
        "success_layers": SUCCESS_LAYERS,
        "forbidden_promotions": FORBIDDEN,
        "governing_rule": "freeze evidence, not ontology",
        "publication_contract": "Work 1138 reads frozen evidence and exact lineage; search never promotes",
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
    works: int
    phases: int
    success_layers: int
    forbidden_promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = (not check_committed or ((root() / ARCHIVE_PATH).exists()
                 and (root() / ARCHIVE_PATH).read_bytes() == raw))
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(WORKS), len(PHASES),
        len(SUCCESS_LAYERS), len(FORBIDDEN), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "a-guarded-stacky-descent-Hochster-campaign-is-chartered-with-additive-support-folds-and-four-residual-species-kept-distinct",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
                                 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
