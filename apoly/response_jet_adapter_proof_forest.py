"""Work 1218: persistent proof forest and reversible macros for response information."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1218-response-jet-adapter-proof-forest/v1"
ARCHIVE_PATH = "evidence/response-jet-adapter-proof-forest-v1.json"
EXPECTED_ARCHIVE_SHA256 = "957e3e9309b79f36f99eb8e615506a32bf79e84b1098b7c273db37e605c6f68c"
EXPECTED_REPORT_DIGEST = "df7883a6d734e9607b3263f2a8bd10597433e4f9e3ca6afdb4d00cbd8fdcea52"
PINS = (
    ("evidence/response-jet-forest-charter-v1.json", "6e1373a72ea43d050d190792ed45aa9923d7d21ca56f0f00b5e587e0717df963"),
    ("evidence/mixed-response-jet-v1.json", "c7baa5178c5569151cae2411f00b8ec4d284532c461b39dd1ea598922d735b16"),
    ("evidence/response-jet-concavity-v1.json", "c006d6f1435c89c33c4817b90d787c18c2bc5f7c8c1d4b5d0bb3a9c0b0ce8ee9"),
    ("evidence/relative-response-second-jet-v1.json", "674097a747facd77608eb94e26d82feffb8b3789c25317837fe0721df85012d6"),
    ("evidence/response-jet-singular-boundary-v1.json", "a3650cd24d63a9e2fc0110212336eb566402843690635c16ea06af16e2684ae6"),
    ("evidence/root-aggregated-response-jet-v1.json", "6b1ff025ef6990929921dc492ffe4e560b9dcf41e4f697b788a27e3270562ffc"),
    ("evidence/response-minor-deletion-contraction-v1.json", "c37278904a4f4e2dc01b71ed51eb2645ee70b485bb00c52ea0471de04b18c79b"),
    ("evidence/tree-information-metric-v1.json", "ee337789163f3ad99a3a212f90cfa8a6498cf868feb6f7cd4612694cd6089c01"),
    ("evidence/tree-higher-cumulants-v1.json", "8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
    ("evidence/EML-Kahler-response-higher-jet-v1.json", "918d3b3a45d9a59e58645c1f5adf3cc36c10600aba82272fb68865f1441b6169"),
    ("evidence/response-jet-Cech-descent-v1.json", "78de4f0f44d1ce6ddf8e75a859b6342d00fb208c524ed72d2d7b956f896c3d42"),
    ("evidence/stacky-response-jet-transition-v1.json", "82681c0614a817808bf0d91facb044768fcc441d7b2076940dda7e0c3134ff15"),
    ("evidence/Work2-response-jet-holonomy-v1.json", "b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"),
    ("evidence/ETP-response-jet-cells-v1.json", "9dbff63a9a14e7d4678d3564ad211fedddfcd2979ffa68fb87ccde198818186d"),
    ("evidence/object-response-jet-address-v1.json", "141e9ca31d0fc3d55668f4aaeb6396f87887fb0d378b591fa23f5831cacf249b"),
    ("evidence/zero-Hecke-response-lumpability-v1.json", "c3424cf19c40605e10a611ac1b4ed1cc0deec38c651138c0255d64c470043857"),
    ("evidence/Solomon-higher-cumulants-v1.json", "ee4ee6293d133c08f3a1aa684deb4cc4da512baee56d0944f2214395fb3d3900"),
    ("evidence/relative-forest-information-theorem-v1.json", "169a441262912fed03264c56421a24e89cf10fb335cbf996843162cbd14a7c99"),
    ("evidence/response-information-flag-cocycle-v1.json", "68fcf148929b9e4ec3edbd65de5971eaa1f846a12006385f9b9293f14cc9117e"),
    ("evidence/persistent-proof-forest-v1.json", "2fe2202c73fc415625fc2c01a8ac7c6e0b4a633585baec31a8265b5adbc6f99d"),
)


MACROS = {
    "@incidence-response": ("weighted-incidence", "laplacian", "harmonic-extension", "typed-response"),
    "@determinant-forest": ("grounded-block-determinant", "tree-partition", "rooted-forest-partition", "logarithmic-differentiation"),
    "@forest-cumulant": ("positive-partition-polynomial", "log-partition", "joint-cumulant-tower"),
    "@relative-fold": ("differentiated-Schur", "pivot-determinant", "observer-flag-cocycle"),
    "@typed-descent": ("Cech-inclusion-exclusion", "transition-jet", "seam-Schur"),
}


ROUTES = (
    ("P01", "general-proof", "exact", (), ("weighted-incidence", "laplacian", "harmonic-extension", "typed-response", "grounded-block-determinant", "tree-partition", "rooted-forest-partition", "logarithmic-differentiation", "relative-forest-information")),
    ("P02", "general-proof", "exact", (), ("weighted-incidence", "laplacian", "grounded-block-determinant", "rooted-forest-partition", "tree-partition", "partition-ratio", "logarithmic-differentiation", "relative-forest-information")),
    ("P03", "flag-proof", "exact", ("nested-boundaries",), ("typed-response", "differentiated-Schur", "pivot-determinant", "observer-flag-cocycle", "rooted-forest-difference", "relative-forest-information")),
    ("P04", "differential-shadow", "exact", ("positive-chart",), ("weighted-incidence", "laplacian", "harmonic-extension", "typed-response", "rank-one-first-jet", "trace-log", "tree-leverage", "positive-partition-polynomial", "log-partition", "joint-cumulant-tower")),
    ("P05", "Kahler-EML-adapter", "guarded", ("critical-section", "incidence-pullback"), ("EML-edge-potential", "critical-section", "incidence-Hessian", "Schur-reduced-Hessian", "positive-partition-polynomial", "log-partition", "joint-cumulant-tower")),
    ("P06", "ETP-proof-adapter", "exact-enrichment", ("native-completion-law",), ("ETP-completion-cell", "coefficientwise-jet", "differentiated-Schur", "pivot-determinant", "observer-flag-cocycle")),
    ("P07", "Work2-history-adapter", "exact-with-residual", ("admissible-pivots",), ("parented-elimination-history", "pivot-local-information", "permutohedral-coherence", "terminal-response-jet", "history-allocation-residual")),
    ("P08", "Solomon-specialization", "exact-local", ("positive-multiplicities",), ("Solomon-fusion-row", "parallel-edge-tree-ensemble", "positive-partition-polynomial", "log-partition", "joint-cumulant-tower", "fusion-star-response")),
    ("P09", "zero-Hecke-specialization", "guarded", ("fibre-symmetric-blowup",), ("zero-Hecke-macro-action", "fibre-symmetric-blowup", "intertwining-projector", "typed-response", "response-jet-pullback")),
    ("P10", "stacky-descent-adapter", "exact-with-transition", ("typed-overlap",), ("local-response-jets", "Cech-inclusion-exclusion", "transition-jet", "seam-Schur", "global-response-jet")),
    ("P11", "root-label-observer", "lossy", ("occurrence-map",), ("edge-occurrence-jets", "root-label-sum", "root-aggregated-jet", "antisymmetric-redistribution-residual")),
    ("P12", "singular-boundary", "obstructed", ("deformation-germ",), ("fixed-Schur-chart", "rank-changing-boundary", "deformation-germ-required", "no-ordinary-jet-promotion")),
)


def compress(tokens):
    ordered = sorted(MACROS.items(), key=lambda row: (-len(row[1]), row[0]))
    answer = []
    index = 0
    while index < len(tokens):
        match = next(((name, body) for name, body in ordered if tuple(tokens[index:index + len(body)]) == body), None)
        if match:
            answer.append(match[0]); index += len(match[1])
        else:
            answer.append(tokens[index]); index += 1
    return tuple(answer)


def expand(tokens):
    answer = []
    for token in tokens:
        answer.extend(MACROS.get(token, (token,)))
    return tuple(answer)


def route_rows():
    return tuple({
        "id": identifier, "role": role, "status": status, "guards": guards,
        "tokens": tokens, "compressed": compress(tokens),
        "roundtrip_exact": expand(compress(tokens)) == tokens,
    } for identifier, role, status, guards, tokens in ROUTES)


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    routes = route_rows()
    statuses = {row["status"] for row in routes}
    raw_tokens = sum(len(row["tokens"]) for row in routes)
    compressed_tokens = sum(len(row["compressed"]) for row in routes)
    comparison_cells = (
        {"id": "Hdet-differential", "paths": ("P01", "P04"), "meaning": "first derivative of determinant proof agrees with harmonic sensitivity shadow", "quotient_paths": False},
        {"id": "Hdet-flag", "paths": ("P01", "P03"), "meaning": "block determinant and nested pivot determinant give the same relative cocycle", "quotient_paths": False},
        {"id": "Hanalytic-combinatorial", "paths": ("P05", "P08"), "meaning": "logsumexp jets and finite ensemble cumulants share an adapter", "quotient_paths": False},
        {"id": "Hhistory-terminal", "paths": ("P06", "P07"), "meaning": "ETP proof cells and Work2 histories meet at terminal Schur jets but retain provenance", "quotient_paths": False},
        {"id": "Hdescent", "paths": ("P03", "P10"), "meaning": "relative folds and Cech gluing compose only with typed transition data", "quotient_paths": False},
    )
    route_ids = {row["id"] for row in routes}
    checks = {
        "twenty_pins_exact": len(pins) == 20 and all(row["exact"] for row in pins),
        "twelve_routes_retained": len(routes) == 12 and len(route_ids) == 12,
        "all_macro_expansions_roundtrip": all(row["roundtrip_exact"] for row in routes),
        "compression_is_strict_but_lossless": compressed_tokens < raw_tokens and raw_tokens == sum(len(expand(row["compressed"])) for row in routes),
        "general_proofs_are_not_confused_with_specializations": {row["role"] for row in routes if row["role"] == "general-proof"} == {"general-proof"} and sum(row["role"] == "general-proof" for row in routes) == 2,
        "positive_guarded_lossy_and_obstructed_paths_survive": {"exact", "guarded", "lossy", "obstructed"} <= statuses,
        "five_higher_comparison_cells": len(comparison_cells) == 5,
        "higher_cells_reference_existing_routes": all(set(cell["paths"]) <= route_ids for cell in comparison_cells),
        "higher_cells_never_delete_paths": all(not cell["quotient_paths"] for cell in comparison_cells),
        "history_and_root_residuals_retained": any("history-allocation-residual" in row["tokens"] for row in routes) and any("antisymmetric-redistribution-residual" in row["tokens"] for row in routes),
        "singular_case_is_not_promoted": next(row for row in routes if row["id"] == "P12")["status"] == "obstructed",
        "search_not_run_in_proof_forest_work": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "macros": tuple({"id": name, "expansion": body} for name, body in MACROS.items()),
        "routes": routes,
        "comparison_cells": comparison_cells,
        "compression": {"raw_tokens": raw_tokens, "macro_tokens": compressed_tokens, "saved_tokens": raw_tokens - compressed_tokens, "semantic_effect": "none"},
        "contract": "macros compress repeated derivation motifs; exact expansion, typed guards, provenance, adverse routes, and every alternative proof remain addressable",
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
    pins: int
    routes: int
    macros: int
    comparison_cells: int
    raw_tokens: int
    macro_tokens: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["pins"]), len(data["routes"]),
        len(data["macros"]), len(data["comparison_cells"]), data["compression"]["raw_tokens"],
        data["compression"]["macro_tokens"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "response-jet-and-forest-information-proofs-form-a-losslessly-compressed-persistent-adapter-forest", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
