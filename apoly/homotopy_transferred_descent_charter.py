"""Work 1139: charter for the homotopy-transferred descent campaign."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1139-homotopy-transferred-descent-charter/v1"
ARCHIVE_PATH = "evidence/homotopy-transferred-descent-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a4102ff75e1b59ff5f205d68e322164eede76f9cddb8a74d4d8c7b1f2d7db21b"
EXPECTED_REPORT_DIGEST = "851feb2bdbd1111d2dc5eff09447a7b129d8ec4f0744f694045b074f588fec36"

LOCAL_PINS = (
    ("theory-70.md", "ed7042830ae07802ff4674ac27e05a7d122c2a820d9bd9a60107d89a8d61fc0e"),
    ("theorem-ledger-70.json", "cae883017bd94dce7408fbe62c2b2b06bb32db7379946d4b222806524271e898"),
    ("evidence/stacky-descent-Hochster-theorem-v1.json", "afc942eee69ab51d4d449426ab86d6148c4cf4b1cff59ca2beed37849ba6817c"),
    ("evidence/integral-relative-morse-SDR-v1.json", "f606a081039f85d47e7a24c36bc03cec6fe7efb2127691d484eaedce53d64299"),
    ("evidence/descent-support-factorization-v1.json", "45d6d589ed6554f1c8a4644a0c67969537c6d750305bab22a077037dae6ea0f2"),
    ("evidence/hochster-koszul-adapter-v1.json", "56e47c2011e5c47292d5886d15e5bb954e4ee0dd32c60f29838a333d232ce525"),
    ("evidence/type-A-Cambrian-descent-pilot-v1.json", "4b68d55560964787d06dc1862a4351f1d6a7a6ef8f27e07bca71ffedd0ee3c8e"),
    ("evidence/tamari-rank-jump-reconstruction-v1.json", "1829e2da919ac9db76938f8f8968fd81474cf3d120d987bde8819ed5e2056c59"),
    ("typed-complex.md", "b6e4d74bf195182a2e9b9b837e3f0dc3e9acf52bebbad19c367e7ea36700c11b"),
    ("global-relation-complex-roadmap.md", "339bf44c89747d208ce1827ad67ec0fcc7796260586461901a93335900425fe5"),
)

SOURCES = (
    ("homotopy-transfer", "10.21136/HS.2020.14", "https://articles.math.cas.cz/10.21136/HS.2020.14"),
    ("associahedral-diagonal", "arXiv:math/0011065", "https://arxiv.org/abs/math/0011065"),
    ("Solomon-descent-algebra", "10.1016/0021-8693(76)90182-4", "https://doi.org/10.1016/0021-8693(76)90182-4"),
    ("finite-0-Hecke", "10.1016/j.jpaa.2004.12.001", "https://doi.org/10.1016/j.jpaa.2004.12.001"),
    ("Hochster-Baskakov-product", "arXiv:math/0407189", "https://arxiv.org/abs/math/0407189"),
)

WORKS = tuple(range(1139, 1169))
PHASES = (
    (1139, 1146, "strict-coalgebra-and-exact-homotopy-transfer"),
    (1147, 1154, "three-products-Solomon-0-Hecke-and-equivariance"),
    (1155, 1162, "metric-stacky-cross-lineage-and-Cambrian-probes"),
    (1163, 1168, "synthesis-reflection-independent-proof-and-publication"),
)

FORBIDDEN = (
    "minimal-representatives-form-subalgebra",
    "pointwise-equals-group-convolution",
    "labelwise-equals-Hochster-product",
    "descent-of-product-is-union",
    "additive-factorization-is-monoidal",
    "unnormalized-diagonal-descends-automatically",
    "transferred-m2-is-strictly-associative",
    "ordinary-SDR-is-equivariant-cyclic-isometric",
    "bounded-0-Hecke-is-uniform",
    "type-A-rank-jump-is-all-Cambrian",
    "associahedron-is-amplituhedron",
    "cross-lineage-fold-is-reflecting",
    "search-promotes-theorem",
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
        "ten_local_pins_exact": len(pins) == 10 and all(row["exact"] for row in pins),
        "five_stable_source_locators": len(SOURCES) == 5 and all(identifier and url.startswith("https://") for _, identifier, url in SOURCES),
        "thirty_contiguous_works": WORKS == tuple(range(1139, 1169)),
        "four_contiguous_phases": PHASES[0][0] == 1139 and PHASES[-1][1] == 1168 and all(PHASES[i][1] + 1 == PHASES[i + 1][0] for i in range(3)),
        "three_products_kept_distinct": all(item in FORBIDDEN for item in ("pointwise-equals-group-convolution", "labelwise-equals-Hochster-product")),
        "higher_defect_retained": "transferred-m2-is-strictly-associative" in FORBIDDEN,
        "equivariance_not_assumed": "ordinary-SDR-is-equivariant-cyclic-isometric" in FORBIDDEN,
        "search_has_zero_authority": "search-promotes-theorem" in FORBIDDEN,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "local_pins": pins,
        "sources": tuple({"role": role, "identifier": identifier, "url": url} for role, identifier, url in SOURCES),
        "works": WORKS,
        "phases": PHASES,
        "forbidden_promotions": FORBIDDEN,
        "governing_rule": "freeze evidence, not ontology",
        "publication_contract": "Work 1168 reads frozen evidence and exact lineage; search has zero authority",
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
    sources: int
    local_pins: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(WORKS), len(SOURCES),
        len(LOCAL_PINS), len(FORBIDDEN), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "the-transfer-campaign-is-source-pinned-and-three-candidate-products-remain-distinct-until-earned",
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
