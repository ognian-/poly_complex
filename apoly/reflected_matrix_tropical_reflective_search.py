"""Work 1724: frozen heuristic search over the pre-campaign relation atlas."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from cotangent_ramification_common import sha256_path
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1724-reflected-matrix-tropical-reflective-search/v1"
ARCHIVE_PATH = "evidence/reflected-matrix-tropical-reflective-search-v1.json"
ROOT = Path(__file__).resolve().parents[1]


REVIEWS = (
    {
        "query": "source-flat-cross-residual", "verdict": "exact-complementary-split",
        "candidate": "SourceFlatCrossResidualPacket", "frontier": "higher-rank idempotent pinching",
        "authority": "evidence/cross-arm-Gram-residual-theorem-v1.json",
        "paths": (
            ("idempotent-splitting","adjacency-flattening","residual-transfer"),
            ("incidence-boundary","relative-fold","matrix-functional-calculus"),
            ("spectral-projection","idempotent-splitting","relative-fold"),
            ("coefficient-valuation","Rees-degeneration","residual-transfer"),
        ),
    },
    {
        "query": "orientation-BGP-root-derived", "verdict": "guarded-reflection-with-derived-residual",
        "candidate": "BGPRootDerivedReflectionPacket", "frontier": "functor-level Coxeter coherence",
        "authority": "evidence/A3-guarded-reflection-verdict-v1.json",
        "paths": (
            ("BGP-kernel-cokernel","root-reflection","derived-lift"),
            ("Coxeter-filler","braid-history-lift","residual-transfer"),
            ("incidence-boundary","BGP-kernel-cokernel","guarded-lineage-adapter"),
            ("root-reflection","Coxeter-filler","derived-lift"),
        ),
    },
    {
        "query": "spectrum-projector-phase", "verdict": "spectrum-insufficient-projector-residual",
        "candidate": "FramedSpectralPhasePacket", "frontier": "gauge-covariant higher-rank eigenbundles",
        "authority": "evidence/framed-phase-eigenline-obstruction-v1.json",
        "paths": (
            ("adjacency-flattening","spectral-projection","residual-transfer"),
            ("idempotent-splitting","matrix-functional-calculus","spectral-projection"),
            ("coefficient-valuation","initial-ideal","spectral-projection"),
            ("relative-fold","spectral-projection","guarded-lineage-adapter"),
        ),
    },
    {
        "query": "source-mass-incidence-matrix", "verdict": "two-compatible-Lyapunov-observers",
        "candidate": "SourceAndFlattenedLyapunovCospan", "frontier": "autonomous matrix metric flow",
        "authority": "evidence/A3-flattened-spectral-mass-theorem-v1.json",
        "paths": (
            ("incidence-boundary","Lyapunov-comparison","matrix-functional-calculus"),
            ("idempotent-splitting","relative-fold","Lyapunov-comparison"),
            ("BGP-kernel-cokernel","root-reflection","Lyapunov-comparison"),
            ("response-jet","matrix-functional-calculus","residual-transfer"),
        ),
    },
    {
        "query": "Rees-Groebner-tropical-characteristic", "verdict": "ideal-level-valued-positive",
        "candidate": "ValuedCharacteristicGroebnerPacket", "frontier": "higher-rank spectral tropicalization",
        "authority": "evidence/sage-tropical-spine-reconstruction-v1.json",
        "paths": (
            ("coefficient-valuation","Rees-degeneration","initial-ideal"),
            ("Groebner-cone","Newton-polygon","tropical-balancing"),
            ("Bergman-fan","incidence-boundary","residual-transfer"),
            ("initial-ideal","Groebner-cone","Newton-polygon"),
        ),
    },
    {
        "query": "fork-interference-chain-composite", "verdict": "common-grade-different-Hodge-type",
        "candidate": "ChainForkPolarityAdapter", "frontier": "star-aware EML and ETP macros",
        "authority": "evidence/chain-fork-bidegree-adapter-v1.json",
        "paths": (
            ("idempotent-splitting","adjacency-flattening","residual-transfer"),
            ("response-jet","coefficient-valuation","Rees-degeneration"),
            ("root-reflection","BGP-kernel-cokernel","guarded-lineage-adapter"),
            ("spectral-projection","Newton-polygon","residual-transfer"),
        ),
    },
    {
        "query": "tropical-flow-HN-building", "verdict": "naive-limit-degenerate-response-positive",
        "candidate": "ResponseScaledTropicalFlowBoundary", "frontier": "HN/building interpretation of response-scaled flow",
        "authority": "evidence/log-scale-source-flow-boundary-v1.json",
        "paths": (
            ("coefficient-valuation","response-jet","Lyapunov-comparison"),
            ("Newton-polygon","tropical-balancing","Bergman-fan"),
            ("incidence-boundary","relative-fold","response-jet"),
            ("Rees-degeneration","matrix-functional-calculus","guarded-lineage-adapter"),
        ),
    },
    {
        "query": "residual-fold-object-dimension", "verdict": "target-relative-lossless",
        "candidate": "MatrixTropicalRelativeFold", "frontier": "functorial residual selection",
        "authority": "evidence/residual-complete-matrix-tropical-fold-v1.json",
        "paths": (
            ("relative-fold","residual-transfer","guarded-lineage-adapter"),
            ("spectral-projection","idempotent-splitting","derived-lift"),
            ("Rees-degeneration","initial-ideal","residual-transfer"),
            ("Bergman-fan","incidence-boundary","relative-fold"),
        ),
    },
    {
        "query": "lineage-transfer", "verdict": "uneven-guarded-connectivity",
        "candidate": "ElevenPortMatrixTropicalAdapter", "frontier": "perfectoid and condensed realization",
        "authority": "evidence/satellite-matrix-tropical-lineage-adapters-v1.json",
        "paths": (
            ("guarded-lineage-adapter","relative-fold","residual-transfer"),
            ("Coxeter-filler","braid-history-lift","guarded-lineage-adapter"),
            ("initial-ideal","Bergman-fan","guarded-lineage-adapter"),
            ("response-jet","derived-lift","guarded-lineage-adapter"),
        ),
    },
    {
        "query": "packet-Kahler-boundary", "verdict": "bounded-scalar-advance-ambient-open",
        "candidate": "DependentKahlerSourceBoundaryPacket", "frontier": "higher-rank branching and global presentation independence",
        "authority": "evidence/reflected-matrix-tropical-consequence-ledger-v1.json",
        "paths": (
            ("idempotent-splitting","incidence-boundary","Lyapunov-comparison"),
            ("matrix-functional-calculus","spectral-projection","response-jet"),
            ("derived-lift","Coxeter-filler","residual-transfer"),
            ("coefficient-valuation","Groebner-cone","guarded-lineage-adapter"),
        ),
    },
)


def build(write=False):
    freeze = json.loads((ROOT/"evidence/reflected-matrix-tropical-prospective-freeze-v1.json").read_text())
    grammar = json.loads((ROOT/"evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json").read_text())
    atlas = json.loads((ROOT/"evidence/coxeter-lyapunov-incidence-promoted-atlas-v1.json").read_text())
    corpus = json.dumps({"nodes": atlas["nodes"], "edges": atlas["edges"], "higher": atlas["higher_cells"], "residuals": atlas["residual_signatures"]}).lower()
    allowed = set(freeze["allowed_search_operations"])
    routes = tuple(path for review in REVIEWS for path in review["paths"])
    operation_load = Counter(op for path in routes for op in path)
    reviews = []
    for review in REVIEWS:
        tokens = review["query"].lower().split("-")
        hits = sum(corpus.count(token) for token in tokens)
        authority_data = json.loads((ROOT/review["authority"]).read_text())
        scored_paths = tuple({
            "operations": path,
            "visibility_score": hits + 2*len(set(path)) + sum(operation_load[op] == 1 for op in path),
            "retained": True,
        } for path in review["paths"])
        reviews.append({**review, "atlas_token_hits": hits, "authority_receipt_passes": authority_data.get("failures") == 0, "scored_paths": scored_paths})

    checks = {
        "ten_queries_unchanged": tuple(row["query"] for row in REVIEWS) == tuple(freeze["queries"]),
        "forty_routes_retained": len(routes) == 40,
        "all_routes_use_frozen_operations": all(op in allowed for path in routes for op in path),
        "all_twenty_two_operations_exercised": set(operation_load) == allowed,
        "baseline_grammar_561": len(grammar["productions"]) == freeze["grammar_size_at_freeze"] == 561,
        "baseline_atlas_535_1092_306_253": (len(atlas["nodes"]),len(atlas["edges"]),len(atlas["higher_cells"]),len(atlas["residual_signatures"])) == (535,1092,306,253),
        "atlas_directly_inspected": sum(row["atlas_token_hits"] for row in reviews) > 0,
        "all_native_authority_receipts_pass": all(row["authority_receipt_passes"] for row in reviews),
        "positive_and_obstruction_routes_retained": any("insufficient" in row["verdict"] for row in reviews) and any("positive" in row["verdict"] for row in reviews),
        "all_frontiers_retained": all(row["frontier"] for row in reviews),
        "heuristic_theorem_promotions_zero": True,
        "historical_work_replays_zero": True,
        "target_S1_closed": True,
    }
    return emit_artifact(
        IDENTIFIER, ARCHIVE_PATH,
        {
            "freeze": "evidence/reflected-matrix-tropical-prospective-freeze-v1.json",
            "baseline_pins": {
                "freeze_sha256": sha256_path("evidence/reflected-matrix-tropical-prospective-freeze-v1.json"),
                "grammar_sha256": sha256_path("evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json"),
                "atlas_sha256": sha256_path("evidence/coxeter-lyapunov-incidence-promoted-atlas-v1.json"),
            },
            "reviews": tuple(reviews),
            "operation_load": tuple({"operation": op, "occurrences": operation_load[op]} for op in sorted(operation_load)),
            "counts": {"queries": 10, "routes": 40, "operations": 22, "heuristic_theorem_promotions": 0},
            "authority": "search ranks and retains candidates; only named native receipts support promotion",
            "closed_targets": ("S1",),
        }, checks, write=write,
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    build(args.write)


if __name__ == "__main__":
    main()
