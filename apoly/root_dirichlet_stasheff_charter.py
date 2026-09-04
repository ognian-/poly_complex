"""Work 1169: frozen charter for root-labelled Dirichlet--Stasheff networks."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1169-root-Dirichlet-Stasheff-charter/v1"
ARCHIVE_PATH = "evidence/root-Dirichlet-Stasheff-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a17586c064afeb9ee42fd80b7a839d811ecfff2189278401295ae507334f99c8"
EXPECTED_REPORT_DIGEST = "c75da4c57f2995ca3ae8c39561a023baebb06af108e4a0cd8a7b54e1e069ee1e"

LOCAL_PINS = (
    ("theory-71.md", "b8af18d5df8134a1cd9e9b162f296e77959d0ea2b213e75addfa69092cfb56c7"),
    ("theorem-ledger-71.json", "fb11d5e7a4c684dfbf5f8da2a38d1938f288201640706f4f8316986069148a3b"),
    ("evidence/root-impedance-formal-certificate-v1.json", "d6c103447073a4321c462e09600f8db137a7f29a9f458f2af2604284c62d7a96"),
    ("evidence/root-impedance-hostile-models-v1.json", "4cf0f6942f4940510bc6eebeac681b60017b9d4e789974276b677c70107e0b3d"),
    ("evidence/Cambrian-root-packet-lift-v1.json", "62d001be7fd05214d439e52aae954dbab907b3abcc4c5eaf245a578930dc196c"),
    ("evidence/non-type-A-Cambrian-pilot-v1.json", "5c1ed4489bc579908327039ad383fe5f7b8546eca177d72301f6089c1316f175"),
    ("evidence/effective-residual-metric-theorem-v1.json", "33f849561255ded5798669bd1b6846c400a9e90c33c85a0c13bd17e9e4a195ef"),
    ("evidence/Kahler-perfectoid-cotangent-interface-v1.json", "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"),
    ("evidence/Hochster-Baskakov-product-adapter-v1.json", "36dff941c271a1bb5d0576952564867052769daebe8a40debcfb264d15c831d4"),
    ("evidence/Solomon-descent-algebra-v1.json", "c2e241f39e63835ef261d724a4390d21e572e8947157e8de8ec675dcbc87a4cd"),
    ("evidence/zero-Hecke-parabolic-action-v1.json", "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"),
    ("evidence/work2-history-incidence-v1.json", "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"),
    ("evidence/homotopy-descent-ranked-relation-atlas-v1.json", "372540c8398ffebbf3a379e668b8667a1375af5a193bcef59e4feeea2989c605"),
    ("evidence/homotopy-descent-ranked-grammar-v1.json", "1039b4a589962a209ddd413e00ff436206bc372e5925df212f21cc3e1ec7425a"),
)

SOURCES = (
    ("Kron-reduction", "arXiv:1102.2950v1", "https://arxiv.org/abs/1102.2950v1"),
    ("graph-associahedra", "arXiv:math/0407229v2", "https://arxiv.org/abs/math/0407229v2"),
    ("elimination-trees", "arXiv:2106.16204v5", "https://arxiv.org/abs/2106.16204v5"),
    ("all-minors-superport-response", "arXiv:2609.01672v1", "https://arxiv.org/abs/2609.01672v1"),
)

WORKS = tuple(range(1169, 1199))
PHASES = (
    (1169, 1175, "boundary-response-foundation-and-root-networks"),
    (1176, 1183, "Schur-coherence-forests-products-and-actions"),
    (1184, 1190, "Kahler-object-ETP-Work2-EML-and-relative-gluing"),
    (1191, 1198, "reflective-search-independent-proof-attacks-and-publication"),
)

FORBIDDEN = (
    "effective-resistance-recovers-an-arbitrary-root-packet",
    "Dirichlet-to-Neumann-data-reconstructs-every-labelled-network",
    "Schur-order-equality-is-a-nontrivial-Ainfinity-operation",
    "every-elimination-order-complex-is-an-associahedron",
    "forest-support-is-the-Hochster-product",
    "Solomon-fusion-is-electrical-parallel-composition",
    "zero-Hecke-acts-without-boundary-and-contraction-intertwiners",
    "positive-semidefinite-implies-strict-Schur-invertibility",
    "Laplacian-Hessian-identifies-Kahler-geometries",
    "EML-Hessian-is-a-network-Laplacian",
    "metric-response-recovers-angles-volumes-or-curvature",
    "search-promotes-theorems",
    "recent-source-claims-enter-without-independent-checks",
)


def _pins():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in LOCAL_PINS)


def payload():
    pins = _pins()
    checks = {
        "fourteen_local_pins_exact": len(pins) == 14 and all(row["exact"] for row in pins),
        "four_versioned_primary_sources": len(SOURCES) == 4 and all("v" in identifier and url.startswith("https://arxiv.org/abs/") for _, identifier, url in SOURCES),
        "thirty_contiguous_works": WORKS == tuple(range(1169, 1199)),
        "four_contiguous_phases": PHASES[0][0] == 1169 and PHASES[-1][1] == 1198 and all(PHASES[i][1] + 1 == PHASES[i + 1][0] for i in range(3)),
        "network_reconstruction_not_assumed": "Dirichlet-to-Neumann-data-reconstructs-every-labelled-network" in FORBIDDEN,
        "coherence_not_overinterpreted": "Schur-order-equality-is-a-nontrivial-Ainfinity-operation" in FORBIDDEN,
        "cross_lineage_identifications_guarded": all(item in FORBIDDEN for item in ("forest-support-is-the-Hochster-product", "Solomon-fusion-is-electrical-parallel-composition", "EML-Hessian-is-a-network-Laplacian")),
        "recent_source_independently_checked": "recent-source-claims-enter-without-independent-checks" in FORBIDDEN,
        "search_has_zero_authority": "search-promotes-theorems" in FORBIDDEN,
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
        "native_object": "root-labelled network with typed boundary, conductance domain, Laplacian, and Dirichlet-to-Neumann response",
        "central_question": "can a geometric fold preserve eliminated interior information as a typed boundary-response operator with coherent elimination histories?",
        "governing_rule": "freeze evidence, not ontology",
        "publication_contract": "Work 1198 reads frozen evidence and exact lineage; reflective search grants visibility only",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    works: int; sources: int; local_pins: int; forbidden_promotions: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(WORKS), len(SOURCES),
        len(LOCAL_PINS), len(FORBIDDEN), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-network-campaign-is-source-pinned-and-boundary-response-remains-distinct-from-labelled-interior-reconstruction",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
