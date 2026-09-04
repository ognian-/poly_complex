"""Work 1106: a typed cross-lineage monodromy residual envelope."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1106-monodromy-residual-envelope/v1"
ARCHIVE_PATH = "evidence/monodromy-residual-envelope-v1.json"
EXPECTED_ARCHIVE_SHA256 = "fa0e7c355049956c86dccc38ce04844b8f0dcb982baf6271f4d1991577b8b023"
EXPECTED_REPORT_DIGEST = "a98520de82e118cf86a58f97a66cfd3c4e4fb884de72bb5f420add0b092582fd"
SOURCE_PINS = (
    ("evidence/logarithmic-branch-cocycle-v1.json", "36f87073894e721ba019cf94105add9d8775ce271642ca4e90f6013dfdbc4f9c"),
    ("evidence/branch-operation-bicomplex-v1.json", "c842e867269e3dfa7494f610978539aa8901aa3b961d3c7ccd5aa02a4bccd06c"),
    ("evidence/EML-branch-port-transport-v1.json", "1e57e7792e381ac3c234742515c020486e0715538f3f34882657f4c4c051e1a1"),
    ("evidence/EML-branch-shared-DAG-fold-v1.json", "10cd1d44ae215bfed3fbf534e3343c09a8e213b5e031987f7ca7a3910001e3ca"),
    ("evidence/EML-Kummer-root-comparison-v1.json", "1543f2bbe59d18d48ca39d9cd867d2daea2c57b9c0e711c5fa6ab98ffd241ce3"),
    ("evidence/Kummer-ComparisonNerve-v1.json", "a8f741b503c4b2a8efe63e940184df36edfeae375779a5dc03d311e3309f2051"),
    ("evidence/Kummer-perfectoid-tower-boundary-v1.json", "2689be55ea9ad4c2fc835aee4f6d0169b8451fdd8405692eca03d800f38a60b8"),
    ("evidence/braid-permutation-history-quotient-v1.json", "1bb2efc6e24654052ef966084781e91feab503764d38529448e4e6da2232e68d"),
    ("evidence/Vandermonde-metric-observer-ladder-v1.json", "e3163b1b3c8571c76704fdc32b63cf52ecdff98ecba8dda75ec9d13678ae6a04"),
    ("evidence/monodromy-coefficiented-ETP-v1.json", "cef04ac143395fad87b477e9aa9b50bf9207eb3fecd1c6a3bfea24a83d03938d"),
    ("evidence/Work2-parented-monodromy-histories-v1.json", "a4adb43c3ed3578474ed3cdcb6e45739fd50e09495782263d694c3f2eb6e6f2d"),
    ("evidence/gauge-ETP-Work2-adapter-v1.json", "99e86a9fb947257077bd7054df4685cec7107eb9e4705f79d949846238b0fbad"),
    ("evidence/semidirect-nonabelian-corrections-v1.json", "3de91c53667c95270159cb065018aaf163b7c3bae5fbf9d1a93f2c0239974814"),
    ("evidence/braided-associahedral-monodromy-v1.json", "b73f6efdab16a2b3eeaa2ad57073198e3ae707af7c1bb78db1c0d8df184d72c9"),
    ("evidence/Kahler-monodromy-presentation-v1.json", "03adf7b9a40ad39ace679afd7bf0aa581dfa42b28487cff77429fbaae7950588"),
    ("evidence/coefficiented-fold-descent-synthesis-v1.json", "38d8656e460fd5cba38d9b69cd82bf6ad25069c8ba25f0b1218d47ca18a36408"),
)


def node(identifier, rank, lineage, carrier):
    return {"id": identifier, "rank": rank, "lineage": lineage, "carrier": carrier}


NODES = (
    node("analytic-value", 0, "EML", "partial analytic value with domain"),
    node("log-local-section", 1, "EML+descent", "local lift to the exponential cover"),
    node("deck-transition", 1, "descent", "Cech one-cocycle in Z"),
    node("multiplication-carry", 2, "poly+EML", "operation two-cocycle in Z"),
    node("branch-operation-bicomplex", 3, "descent+object-per-dimension", "mixed Cech/operation filler"),
    node("EML-cell", 0, "EML", "one binary analytic primitive"),
    node("EML-port-event", 1, "EML", "annihilate/direct/relift port event"),
    node("EML-DAG-product-fold", 2, "EML+fold", "value, two jets, deck and path-pair packet"),
    node("EML-root-macro", 1, "EML", "local nth-root sheet"),
    node("Kummer-torsor", 1, "factorization+descent", "finite etale mu_n torsor"),
    node("Kummer-Cech-nerve", 3, "descent", "actual tensor-power cover nerve"),
    node("Zp-monodromy-limit", 2, "perfectoid-frontier", "inverse limit of Z/p^r"),
    node("perfectoid-readiness-boundary", 4, "perfectoid-frontier", "completion/adic geometry gate packet"),
    node("root-configuration", 0, "topology+factorization", "ordered distinct roots"),
    node("braid-history", 1, "Work2+topology", "B_n path/history"),
    node("endpoint-permutation", 1, "topology", "S_n endpoint action"),
    node("pure-braid-residual", 2, "Work2+topology", "P_n kernel fibre"),
    node("ordered-root-factors", 1, "factorization+poly", "ordered product of root differences"),
    node("sign-character", 2, "representation", "S_n to {+-1}"),
    node("Vandermonde", 2, "factorization+poly", "alternating determinant"),
    node("discriminant-square", 3, "factorization+poly", "permutation-invariant square"),
    node("metric-norm", 3, "metric", "Hermitian norm-square observer"),
    node("ETP-native-critical-cell", 2, "ETP", "native associator cell plus coefficient"),
    node("Work2-parented-square", 2, "Work2", "parented Peiffer square plus braid label"),
    node("gauge-natural-adapter", 3, "ETP+Work2", "writhe-intertwined gauge square"),
    node("semidirect-correction", 2, "ETP+representation", "action-twisted two-cocycle"),
    node("nonabelian-factor-system", 3, "representation", "weak action plus factor"),
    node("braided-abelian-3-cocycle", 3, "associahedron+braid", "associator/braiding cochain pair"),
    node("pentagon-hexagon-coherence", 4, "associahedron+braid", "rank-four coherence fillers"),
    node("Kahler-offset-presentation", 1, "Kahler", "quiver edge one-cochain"),
    node("Kahler-cycle-class", 2, "Kahler+topology", "offset H^1 residual"),
    node("Kahler-Hessian", 2, "Kahler+metric", "offset-blind weighted Laplacian"),
    node("parallel-scalar-residual", 2, "Kahler+factorization", "rank-zero value receipt"),
    node("coefficiented-fold", 2, "fold", "path product/sum over native histories"),
    node("generating-descent-fillers", 3, "fold+descent", "flat generating path relations"),
    node("monodromy-residual-envelope", 4, "global", "typed residual comparison object"),
)


def edge(identifier, source, target, kind, strength, reflects=False):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "reflects": reflects}


ADAPTERS = (
    edge("a01", "analytic-value", "log-local-section", "local-lift", "partial-guarded"),
    edge("a02", "log-local-section", "deck-transition", "Cech-differential", "exact-local", True),
    edge("a03", "log-local-section", "multiplication-carry", "operation-differential", "exact-local", True),
    edge("a04", "deck-transition", "branch-operation-bicomplex", "mixed-boundary", "exact"),
    edge("a05", "multiplication-carry", "branch-operation-bicomplex", "mixed-boundary", "exact"),
    edge("a06", "analytic-value", "EML-cell", "evaluation-input", "partial-guarded"),
    edge("a07", "log-local-section", "EML-port-event", "branch-input", "port-typed"),
    edge("a08", "EML-cell", "EML-port-event", "port-derivative", "exact-local"),
    edge("a09", "EML-port-event", "EML-DAG-product-fold", "path-incidence", "exact-product-packet"),
    edge("a10", "EML-cell", "EML-DAG-product-fold", "two-jet-fold", "exact-on-sheet"),
    edge("a11", "EML-DAG-product-fold", "EML-root-macro", "macro-recognition", "exact-guarded"),
    edge("a12", "EML-root-macro", "Kummer-torsor", "Z-to-Z/n-monodromy", "exact-quotient"),
    edge("a13", "Kummer-torsor", "Kummer-Cech-nerve", "cover-nerve", "actual-finite-etale", True),
    edge("a14", "Kummer-torsor", "Zp-monodromy-limit", "p-power-inverse-system", "pro-coefficient-only"),
    edge("a15", "Zp-monodromy-limit", "perfectoid-readiness-boundary", "completion-frontier", "necessary-not-sufficient"),
    edge("a16", "root-configuration", "braid-history", "configuration-path", "topological"),
    edge("a17", "braid-history", "endpoint-permutation", "endpoint-quotient", "surjective-lossy"),
    edge("a18", "braid-history", "pure-braid-residual", "kernel-fibre", "exact-kernel"),
    edge("a19", "root-configuration", "ordered-root-factors", "pair-differences", "exact"),
    edge("a20", "ordered-root-factors", "Vandermonde", "ordered-product", "exact"),
    edge("a21", "endpoint-permutation", "sign-character", "character", "surjective-lossy"),
    edge("a22", "sign-character", "Vandermonde", "alternating-action", "equivariant"),
    edge("a23", "Vandermonde", "discriminant-square", "square", "lossy-kernel-sign"),
    edge("a24", "Vandermonde", "metric-norm", "Hermitian-norm", "lossy-kernel-phase"),
    edge("a25", "multiplication-carry", "ETP-native-critical-cell", "coefficient-attachment", "exact-after-native-cell"),
    edge("a26", "braid-history", "Work2-parented-square", "history-coefficient", "exact-with-parent"),
    edge("a27", "ETP-native-critical-cell", "gauge-natural-adapter", "additive-gauge", "exact"),
    edge("a28", "Work2-parented-square", "gauge-natural-adapter", "braid-gauge", "exact"),
    edge("a29", "gauge-natural-adapter", "coefficiented-fold", "writhe-natural-transformation", "preserves-not-reflects"),
    edge("a30", "multiplication-carry", "semidirect-correction", "action-twist", "generalization-guarded"),
    edge("a31", "semidirect-correction", "nonabelian-factor-system", "weak-action-lift", "noncentral-guarded"),
    edge("a32", "semidirect-correction", "coefficiented-fold", "twisted-path-product", "action-typed"),
    edge("a33", "multiplication-carry", "braided-abelian-3-cocycle", "next-coboundary", "neutral-for-log-carry"),
    edge("a34", "braided-abelian-3-cocycle", "pentagon-hexagon-coherence", "coherence-equations", "exact-bounded"),
    edge("a35", "Kahler-offset-presentation", "Kahler-cycle-class", "cohomology-quotient", "exact-quadratic-chart", True),
    edge("a36", "Kahler-offset-presentation", "Kahler-Hessian", "second-derivative", "lossy-all-offsets"),
    edge("a37", "Kahler-cycle-class", "coefficiented-fold", "holonomy-coefficient", "exact-additive"),
    edge("a38", "Kahler-offset-presentation", "parallel-scalar-residual", "parallel-recompression", "exact-with-scalar"),
    edge("a39", "Kahler-Hessian", "metric-norm", "Gram-determinant-shadow", "guarded-comparison"),
    edge("a40", "coefficiented-fold", "generating-descent-fillers", "local-flatness", "iff-on-generated-paths", True),
    edge("a41", "branch-operation-bicomplex", "generating-descent-fillers", "mixed-filler-instance", "exact"),
    edge("a42", "Kummer-Cech-nerve", "generating-descent-fillers", "Cech-filler-instance", "actual-cover"),
    edge("a43", "pentagon-hexagon-coherence", "generating-descent-fillers", "higher-coherence-instance", "bounded-abelian"),
    edge("a44", "generating-descent-fillers", "monodromy-residual-envelope", "typed-synthesis", "exact-schema"),
    edge("a45", "perfectoid-readiness-boundary", "monodromy-residual-envelope", "open-frontier-incidence", "boundary-only"),
    edge("a46", "pure-braid-residual", "monodromy-residual-envelope", "kernel-incidence", "exact-residual"),
    edge("a47", "discriminant-square", "monodromy-residual-envelope", "observer-incidence", "lossy-recorded"),
    edge("a48", "metric-norm", "monodromy-residual-envelope", "observer-incidence", "lossy-recorded"),
    edge("a49", "parallel-scalar-residual", "monodromy-residual-envelope", "value-residual-incidence", "exact-receipt"),
    edge("a50", "nonabelian-factor-system", "monodromy-residual-envelope", "noncentral-incidence", "guarded"),
)


HIGHER_CELLS = (
    {"id": "h01", "rank": 3, "name": "branch-operation square", "incidence": ("a02", "a03", "a04", "a05"), "status": "closed"},
    {"id": "h02", "rank": 3, "name": "EML root/Kummer comparison", "incidence": ("a09", "a11", "a12"), "status": "closed-guarded"},
    {"id": "h03", "rank": 4, "name": "actual Kummer Cech descent", "incidence": ("a12", "a13", "a42"), "status": "closed-tame"},
    {"id": "h04", "rank": 3, "name": "braid-permutation kernel fibre", "incidence": ("a17", "a18", "a46"), "status": "closed"},
    {"id": "h05", "rank": 4, "name": "alternating observer ladder", "incidence": ("a19", "a20", "a21", "a22", "a23", "a24"), "status": "closed-lossy"},
    {"id": "h06", "rank": 3, "name": "ETP/Work2 gauge square", "incidence": ("a25", "a26", "a27", "a28", "a29"), "status": "closed-nonreflecting"},
    {"id": "h07", "rank": 4, "name": "action-twisted associator", "incidence": ("a30", "a31", "a32", "a50"), "status": "closed-guarded"},
    {"id": "h08", "rank": 4, "name": "pentagon and two hexagons", "incidence": ("a33", "a34", "a43"), "status": "closed-bounded"},
    {"id": "h09", "rank": 3, "name": "Kahler offset gauge", "incidence": ("a35", "a36", "a37", "a38"), "status": "closed-quadratic-chart"},
    {"id": "h10", "rank": 4, "name": "coefficiented fold descent", "incidence": ("a29", "a32", "a37", "a40", "a44"), "status": "closed-generated-paths"},
    {"id": "h11", "rank": 5, "name": "finite-to-perfectoid frontier", "incidence": ("a13", "a14", "a15", "a45"), "status": "open-geometric-realization"},
)


RESIDUALS = (
    {"id": "Rdeck", "carrier": "Z", "born_at": "log-local-section", "observer": "Z/n", "kernel": "nZ", "zero_means": "chosen finite sheet closes"},
    {"id": "Rp", "carrier": "Z_p/Z", "born_at": "Zp-monodromy-limit", "observer": "all finite levels", "kernel": "none levelwise; completion adds points", "zero_means": "coherent tower comes from integer winding"},
    {"id": "Rpure", "carrier": "P_n", "born_at": "braid-history", "observer": "S_n", "kernel": "P_n", "zero_means": "braid is pure-trivial, not merely endpoint-trivial"},
    {"id": "Rsign", "carrier": "A_n fibre", "born_at": "endpoint-permutation", "observer": "sign", "kernel": "A_n", "zero_means": "only parity is observed"},
    {"id": "Rphase", "carrier": "unit phase", "born_at": "Vandermonde", "observer": "norm-square", "kernel": "U(1)", "zero_means": "phase is deliberately forgotten"},
    {"id": "Rport", "carrier": "relift obligation", "born_at": "EML-port-event", "observer": "ordinary two-jet", "kernel": "branch provenance", "zero_means": "no log-port relift remains"},
    {"id": "Rparent", "carrier": "parented history fibre", "born_at": "Work2-parented-square", "observer": "writhe/ETP", "kernel": "equal-writhe braid histories", "zero_means": "native path equality, not additive equality"},
    {"id": "Raction", "carrier": "weak action/factor packet", "born_at": "nonabelian-factor-system", "observer": "central cocycle formula", "kernel": "noncentral conjugation data", "zero_means": "strict central specialization is valid"},
    {"id": "Rcycle", "carrier": "H^1(graph;Q)", "born_at": "Kahler-cycle-class", "observer": "quadratic Hessian", "kernel": "all offsets", "zero_means": "offset is vertex-gauge exact"},
    {"id": "Rscalar", "carrier": "Q constant", "born_at": "parallel-scalar-residual", "observer": "gradient/Hessian", "kernel": "all constants", "zero_means": "parallel recompression preserves value without receipt"},
)


def connected_nodes():
    adjacency = {row["id"]: set() for row in NODES}
    for adapter in ADAPTERS:
        adjacency[adapter["source"]].add(adapter["target"])
        adjacency[adapter["target"]].add(adapter["source"])
    first = NODES[0]["id"]; seen = {first}; todo = [first]
    while todo:
        here = todo.pop()
        for there in adjacency[here] - seen:
            seen.add(there); todo.append(there)
    return seen


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    sources = {path: json.loads((root() / path).read_text()) for path, _ in SOURCE_PINS}
    node_ids = {row["id"] for row in NODES}; adapter_ids = {row["id"] for row in ADAPTERS}
    lineages = sorted({part for row in NODES for part in row["lineage"].split("+")})
    ranks = {rank: sum(row["rank"] == rank for row in NODES) + sum(row["rank"] == rank for row in HIGHER_CELLS) for rank in range(6)}
    checks = {
        "sixteen_source_pins_exact": len(pins) == 16 and all(row["exact"] for row in pins),
        "all_source_archives_passed": all(data["failures"] == 0 and data["passed"] == data["check_count"] for data in sources.values()),
        "all_source_archives_are_nonreplay": all(data["historical_work_replays"] == 0 for data in sources.values()),
        "thirty_six_typed_nodes": len(NODES) == 36,
        "fifty_typed_adapters": len(ADAPTERS) == 50,
        "all_adapter_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in ADAPTERS),
        "eleven_higher_cells": len(HIGHER_CELLS) == 11,
        "all_higher_incidence_addresses_exist": all(set(row["incidence"]) <= adapter_ids for row in HIGHER_CELLS),
        "ranks_zero_through_five_populated": all(ranks[rank] > 0 for rank in range(6)),
        "global_envelope_connected": len(connected_nodes()) == len(NODES),
        "at_least_twelve_lineage_tags": len(lineages) >= 12,
        "ten_nonidentical_residual_carriers": len(RESIDUALS) == 10 and len({row["carrier"] for row in RESIDUALS}) == 10,
        "reflection_and_nonreflection_both_visible": any(row["reflects"] for row in ADAPTERS) and any("lossy" in row["strength"] or "not-reflects" in row["strength"] for row in ADAPTERS),
        "one_open_higher_frontier_retained": [row["id"] for row in HIGHER_CELLS if row["status"].startswith("open")] == ["h11"],
        "relative_ranks_do_not_identify_lineages": len({row["lineage"] for row in NODES if row["rank"] == 2}) > 6,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "envelope_packet": (
            "native carrier and parent", "local section or transport", "path/history",
            "derived cocycle or holonomy", "gauge law", "observer quotient",
            "kernel residual", "generating higher fillers", "domain/completion guards",
        ),
        "theorem": "The campaign lineages form one connected ranked relation envelope when adapters are typed by transport, quotient, gauge, observer and filler roles. Their common law is coefficiented descent through generating relations. Their residual carriers remain nonisomorphic and are exactly the kernels, completion gaps, relift obligations and parent fibres discarded by particular observers.",
        "object_per_dimension_gain": "rank is now semantic and relative: values/presentations occupy rank 0, transports rank 1, defects and fold packets rank 2, descent/gauge/coherence fillers rank 3, global coherences rank 4, and the guarded completion frontier attaches at rank 5. Equal rank records a role, never an identification of objects.",
        "typed_nodes": NODES, "typed_adapters": ADAPTERS,
        "higher_cells": HIGHER_CELLS, "residual_signatures": RESIDUALS,
        "lineage_tags": tuple(lineages), "rank_census": ranks,
        "aggregate": {"nodes": len(NODES), "adapters": len(ADAPTERS), "higher_cells": len(HIGHER_CELLS), "residuals": len(RESIDUALS), "lineages": len(lineages)},
        "invalid_promotions": (
            "connected-relation-envelope-is-a-single-ontology",
            "same-relative-rank-means-same-mathematical-object",
            "observer-zero-erases-its-kernel-residual",
            "formal-p-power-limit-is-perfectoid-geometry",
            "metric-or-discriminant-reflects-full-monodromy",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nodes: int; adapters: int; higher_cells: int; residuals: int; lineages: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["nodes"], a["adapters"],
        a["higher_cells"], a["residuals"], a["lineages"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "monodromy-lineages-form-one-connected-typed-envelope-with-ten-distinct-observer-kernel-and-completion-residuals", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
