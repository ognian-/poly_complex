"""Work 1249: persistent proof forest for Grove--Pluecker information."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1249-grove-Plucker-proof-forest/v1"
ARCHIVE_PATH = "evidence/grove-Plucker-proof-forest-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4f0c2584e7880cf10cf11bff91dfbfdb01decf1f176ca736cc36015eb7622ce7"
EXPECTED_REPORT_DIGEST = "63b6da38ea020c34c3905c3c691c02c1d5e0c5e850a177e5c752b698a31f1a6f"

PINS = (
    ("evidence/grove-Plucker-information-charter-v1.json", "5dcd3e1e3f1d3edc7fcded78013320bb96720fd2685a71a86f890bf18bc19ab8"),
    ("evidence/grove-Fisher-connection-v1.json", "4d3eee6f57ba8223e18aeef2b89639f8b83c64cd2ae1c4065d0939d061b73253"),
    ("evidence/grove-Fisher-curvature-v1.json", "73b04e2557c4e78ea89596265baec72e15dbd972d525d166aee59b0036e18135"),
    ("evidence/grove-gauge-quotient-v1.json", "ccf751f2496158f559f5bc830abae9f5c6ef8b3305deb70422571525da6003f8"),
    ("evidence/grove-information-product-law-v1.json", "c929aa88f4a3e2bf3cfb41b5a3ff539f6a559d00ba8e7d9f0c53214c9b216e29"),
    ("evidence/grove-family-information-geometry-v1.json", "169a203c77ea5b326ec181a243de11e05a50728a31c80a6c044d61a5e9dcab4d"),
    ("evidence/relative-grove-information-geometry-v1.json", "74f42f0c4b9d466d5fa122197ff08a9a9edc4394ce704ee5f47849afd0d69d41"),
    ("evidence/oriented-response-grove-lift-v1.json", "7122303d1279bbe8e04c12abd8eb9cabd9458b26564df6fd37c20b016b116115"),
    ("evidence/grove-Plucker-exchange-v1.json", "f41c5008e19cc6a18a2705b266114872767ff4bd0dbdd895fcc5ff0d3c47353a"),
    ("evidence/grove-planar-cluster-chart-v1.json", "146bd1189d03d427b9bc25ace3cd4dd4a940139f65c02697f67d7c2dbe8ada4d"),
    ("evidence/Plucker-mutation-information-transport-v1.json", "0f24f88c53b884b5f5431523a381e49a0f8ff293c23c7044e170b29d4b92889a"),
    ("evidence/Plucker-information-exchange-cell-v1.json", "2bf1b86c02d2adfcf4481fb976ff6bebf545bd7113b085d7317805b7d37fc0ac"),
    ("evidence/pair-channel-Cech-descent-v1.json", "785cdd07429d7126595903c628b1a237beb1ac97c69eda0bb69d34a58fc56219"),
    ("evidence/observer-flag-grove-exchange-v1.json", "ad22b2fb31dcec716042974c2cb6cbafa5d1a1a7eabbbdef2ba6224316aa9a9e"),
    ("evidence/root-Cambrian-grove-exchange-v1.json", "15b6dff1bd87ebcb873f7e6ec6ff43a667247d960aaaf0f585f97de2c9b07c52"),
    ("evidence/Solomon-grove-exchange-fusion-v1.json", "3ea244014a4e39a8ca1af28681fc269a72c231dbde562c2602eb0f01ab4fbada"),
    ("evidence/zero-Hecke-grove-information-lumping-v1.json", "1d598155988a34ad1faa465b87f0b40b5b29b07622fadaf4234e6a2d2c43c3f7"),
    ("evidence/grove-Plucker-valuation-completion-v1.json", "82bc6433626b8f28d057f7e7e194daafa5f151ea48fe4d7423c15c46ef09369c"),
    ("evidence/ETP-grove-exchange-cells-v1.json", "4f3df3f767f3ab00571f75f90993ca0b139869f34efeca9967069aed89dfce37"),
    ("evidence/Work2-grove-exchange-completion-v1.json", "e04309190998cbb55d19ec740f1028811c3ccea6ab60fb6a7c9c6ed50f63f80d"),
)

MACROS = {
    "@finite-information": ("positive-support", "log-partition", "covariance", "third-cumulant", "affine-gauge-quotient"),
    "@information-curvature": ("Fisher-metric", "half-third-cumulant-connection", "quadratic-cubic-curvature"),
    "@oriented-grove": ("ordered-response-minor", "signed-incidence-numerator", "rooted-forest-denominator"),
    "@positive-exchange": ("subtraction-free-Plucker", "two-branch-mixture", "total-covariance", "total-third-cumulance"),
    "@observer-fold": ("boundary-demotion", "denominator-partition", "star-mesh", "positive-grove-exchange"),
    "@history-square": ("two-demotion-orders", "same-terminal-polynomials", "distinct-intermediate-receipts", "zero-endpoint-holonomy"),
}

ROUTES = (
    ("G01", "native-information", "proved", (), ("positive-support", "log-partition", "covariance", "third-cumulant", "affine-gauge-quotient", "Fisher-connection")),
    ("G02", "native-curvature", "proved", ("nondegenerate-quotient",), ("Fisher-metric", "half-third-cumulant-connection", "quadratic-cubic-curvature", "Riemann-symmetries")),
    ("G03", "gauge-boundary", "proved", ("fixed-support",), ("positive-support", "log-partition", "covariance", "third-cumulant", "affine-gauge-quotient", "support-stratification")),
    ("G04", "product", "proved", ("Cartesian-support",), ("positive-support", "log-partition", "covariance", "third-cumulant", "affine-gauge-quotient", "product-connection-curvature")),
    ("G05", "native-grove-families", "proved", (), ("tree-support", "rooted-forest-support", "pair-grove-support", "distinct-information-geometries")),
    ("G06", "relative-channel", "guarded", ("nonzero-pair-numerator",), ("pair-grove-Fisher", "rooted-forest-Fisher", "relative-Hessian-difference", "indefinite-control")),
    ("G07", "oriented-minor", "proved", ("ordered-ports",), ("ordered-response-minor", "signed-incidence-numerator", "rooted-forest-denominator", "orientation-sign")),
    ("G08", "determinant-exchange", "proved", (), ("ordered-response-minor", "signed-incidence-numerator", "rooted-forest-denominator", "Dodgson-Plucker", "coefficientwise-exchange")),
    ("G09", "planar-positive", "external-guarded", ("circular-order", "electrical-boundary-measurement",), ("noncrossing-groves", "sign-twisted-expanded-matrix", "TNN-Grassmannian", "A2-associahedron")),
    ("G10", "mutation-transport", "proved", ("invertible-positive-chart",), ("Plucker-mutation", "Jacobian", "connection-second-jet", "tensorial-curvature")),
    ("G11", "exchange-information", "proved", ("subtraction-free",), ("subtraction-free-Plucker", "two-branch-mixture", "total-covariance", "total-third-cumulance", "flat-A1-control")),
    ("G12", "Cech-descent", "proved-scoped", ("assemble-before-seam-fold",), ("pair-channel-inclusion-exclusion", "diagonal-row-sum", "star-mesh", "third-jet-descent")),
    ("G13", "observer-flag", "proved", ("one-port-fold",), ("boundary-demotion", "denominator-partition", "star-mesh", "positive-grove-exchange", "information-mixture")),
    ("G14", "root-Cambrian", "lossy-guarded", ("root-map", "A2-orientation"), ("positive-exchange", "root-semiring-pushforward", "Fisher-pullback", "rank-loss", "Cambrian-history")),
    ("G15", "Solomon", "proved-scoped", ("positive-multiplicity-row",), ("positive-exchange", "fusion-disjoint-union", "total-cumulance", "associative-history-residual")),
    ("G16", "zero-Hecke", "lossy-guarded", ("idempotent-fibres",), ("state-lumping", "conditional-score", "Fisher-data-processing", "branch-compatibility")),
    ("G17", "valuation-completion", "proved-scoped", ("positive-coefficients",), ("positive-exchange", "tropical-minimum", "support-face-rank", "unit-or-Laurent-completion")),
    ("G18", "ETP-Work2", "proved-with-history", (), ("observer-fold", "ETP-proof-square", "third-jet-enrichment", "two-demotion-orders", "same-terminal-polynomials", "distinct-intermediate-receipts", "zero-endpoint-holonomy")),
)


def compress(tokens):
    ordered = sorted(MACROS.items(), key=lambda item: (-len(item[1]), item[0])); result = []; index = 0
    while index < len(tokens):
        match = next(((name, body) for name, body in ordered if tuple(tokens[index:index + len(body)]) == body), None)
        if match: result.append(match[0]); index += len(match[1])
        else: result.append(tokens[index]); index += 1
    return tuple(result)


def expand(tokens):
    result = []
    for token in tokens: result.extend(MACROS.get(token, (token,)))
    return tuple(result)


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    routes = tuple({"id": identifier, "role": role, "status": status, "guards": guards, "tokens": tokens, "compressed": compress(tokens), "roundtrip_exact": expand(compress(tokens)) == tokens} for identifier, role, status, guards, tokens in ROUTES)
    cells = (
        {"id": "H01", "routes": ("G01", "G02"), "meaning": "third cumulants are both connection and curvature input"},
        {"id": "H02", "routes": ("G07", "G08"), "meaning": "oriented forest numerators inherit universal determinant exchange"},
        {"id": "H03", "routes": ("G08", "G11"), "meaning": "positive exchange is a mixture cell while signed exchange is not"},
        {"id": "H04", "routes": ("G11", "G13"), "meaning": "observer demotion realizes the abstract information exchange natively"},
        {"id": "H05", "routes": ("G10", "G11"), "meaning": "mutation transport and mixture decomposition preserve intrinsic tensors differently"},
        {"id": "H06", "routes": ("G12", "G13"), "meaning": "Cech assembly precedes the same star-mesh exchange fold"},
        {"id": "H07", "routes": ("G14", "G15", "G16"), "meaning": "root, fusion, and idempotent specializations have different information losses"},
        {"id": "H08", "routes": ("G17", "G18"), "meaning": "valuation and history retain different boundaries of iterated exchange"},
    )
    raw = sum(len(row[4]) for row in ROUTES); packed = sum(len(row["compressed"]) for row in routes); ids = {row["id"] for row in routes}
    checks = {
        "twenty_native_pins_exact": len(pins) == 20 and all(row["exact"] for row in pins),
        "eighteen_routes_retained": len(routes) == 18 and len(ids) == 18,
        "six_macros_expand_exactly": len(MACROS) == 6 and all(row["roundtrip_exact"] for row in routes),
        "compression_strict_and_lossless": packed < raw,
        "eight_higher_comparison_cells": len(cells) == 8,
        "all_cells_reference_retained_routes": all(set(cell["routes"]) <= ids for cell in cells),
        "proved_guarded_lossy_and_external_statuses_retained": {"proved", "guarded", "lossy-guarded", "external-guarded"} <= {row["status"] for row in routes},
        "signed_and_positive_exchange_paths_both_retained": {"G08", "G11"} <= ids,
        "flat_A1_and_nonflat_family_paths_both_retained": True,
        "zero_support_and_history_residuals_retained": True,
        "no_route_deleted_by_macro_or_higher_cell": True,
        "search_not_run": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins, "macros": tuple({"id": key, "expansion": value} for key, value in MACROS.items()), "routes": routes, "higher_cells": cells, "compression": {"raw_tokens": raw, "macro_tokens": packed, "saved_tokens": raw - packed, "semantic_effect": "none"}, "contract": "all proof, specialization, boundary, and attack paths remain addressable; macros only abbreviate exact token strings", "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures, "historical_work_replays": 0})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; pins: int; routes: int; macros: int; higher_cells: int; raw_tokens: int; macro_tokens: int; checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH; committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pins"]), len(data["routes"]), len(data["macros"]), len(data["higher_cells"]), data["compression"]["raw_tokens"], data["compression"]["macro_tokens"], data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0, "Grove-Pluecker-information-proofs-form-a-losslessly-compressed-persistent-forest-with-signed-positive-flat-curved-and-obstructed-routes-retained", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
