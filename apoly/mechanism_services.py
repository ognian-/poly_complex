#!/usr/bin/env python3
"""Live bounded service adapters for the common mechanism investigation state.

Only a service whose receiver contract is present runs. An unavailable Sketch
or spectral receiver is recorded as absence, not a fabricated generic rule.
"""
from __future__ import annotations

from pathlib import Path

from mechanism_discovery import digest
from mechanism_runtime import callback_adapter, suggest_macro_rules


def atlas_v3_adapter(root: Path, manifest: str, query_spec: dict):
    """Run current V3 retrieval on a pinned atlas; return pointers, not maps."""
    source_digest = digest({"manifest": manifest, "query": query_spec})

    def run(state: dict) -> dict:
        from atlas_search_driver_v3 import (
            AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver,
        )
        driver = CoherentAdaptiveAtlasSearchDriver(root, manifest)
        try:
            result = driver.run(AtlasSearchQueryV3.from_dict(query_spec))
        finally:
            driver.close()
        candidates = []
        for lane in ("strict", "adapter_relaxed", "multi_input"):
            for row in result[lane]:
                candidates.append({"id": digest((state["id"], lane, row["ids"]))[:20],
                                   "family": "atlas-retrieval", "lineage": "atlas",
                                   "addresses": row["ids"], "lane": lane,
                                   "move": "inspect retrieved atlas addresses and their native sources",
                                   "cheapest_test": "read one source and check typed applicability",
                                   "authority": "retrieval-only"})
        coarse = result["stages"]["coarse_selection"]
        return {"candidates": candidates,
                "partials": [{"id": row["id"], "kind": "horn"}
                             for row in result.get("horns", ())],
                "rejections": result.get("rejected", ()),
                "spent": {"queries": 1, "coarse_slices": len(coarse["slices"]),
                          "truncated_slices": coarse["truncated_slices"],
                          "omitted_slice_matches_not_unique_records":
                          coarse["omitted_matching_rows_across_slices"]},
                "visibility": {"lexical_address_candidates": len(candidates),
                               "retrieval_cap_loss": coarse["omitted_matching_rows_across_slices"]},
                "authority": "retrieval-only"}

    return callback_adapter("atlas-v3", "atlas-retrieval", source_digest,
                            {"question", "objects", "relations", "source_versions"}, run)


def sketch_adapter(source_digest: str, solve, *, name: str = "construction-sketch"):
    """Connect one existing receiver-local Sketch solver by callback."""
    def run(state: dict) -> dict:
        result = solve(state)
        if not isinstance(result, dict):
            raise ValueError("Sketch callback must return a typed result dict")
        return {"candidates": result.get("candidates", []),
                "partials": result.get("partials", []),
                "rejections": result.get("rejections", []),
                "spent": result.get("spent", {}),
                "visibility": result.get("visibility", {}),
                "authority": "proposal-only"}
    return callback_adapter(name, "construction-sketch", source_digest,
                            {"objects", "relations", "guards", "maps"}, run)


def spectral_finite_adapter(source_digest: str):
    """Exact first-moment refinement only for supplied finite atomic spectra."""
    def run(state: dict) -> dict:
        from fractions import Fraction
        packets = [(oid, obj) for oid, obj in state["objects"].items()
                   if obj.get("sort") == "FiniteTraceSpectrum" and
                   "atoms" in obj.get("data", {})]
        if len(packets) < 2:
            return {"candidates": [], "partials": [],
                    "rejections": [{"reason": "no-finite-spectral-pair"}],
                    "spent": {"finite_checker_calls": 0},
                    "authority": "proposal-only"}
        a, b = packets[:2]
        def profile(obj):
            atoms = [(Fraction(w), Fraction(x)) for w, x in obj["data"]["atoms"]]
            if any(w < 0 or x < 0 for w, x in atoms):
                raise ValueError("negative finite trace atom")
            return (sum((w for w, x in atoms if x == 0), Fraction()),
                    sum((w for w, x in atoms if x > 0), Fraction()),
                    sum((w*x for w, x in atoms if x > 0), Fraction()))
        pa, pb = profile(a[1]), profile(b[1])
        return {"candidates": [{"family": "finite-spectral-refinement",
                                "lineage": "spectral", "packet_ids": [a[0], b[0]],
                                "coarse_equal": pa[:2] == pb[:2],
                                "first_moment_separates": pa[2] != pb[2],
                                "move": "compare first positive moment after coarse masses",
                                "cheapest_test": "finite exact weighted first moment",
                                "authority": "bounded finite check only"}],
                "partials": [], "rejections": [],
                "spent": {"finite_checker_calls": 1},
                "authority": "bounded-finite-check"}
    return callback_adapter("finite-spectral", "spectral-refinement", source_digest,
                            {"objects", "relations"}, run)


def meta_grammar_adapter(source_digest: str):
    """Propose literal repeated action macros; never assert generalized law."""
    def run(state: dict) -> dict:
        macros = suggest_macro_rules(state.get("derivations", []))
        return {"candidates": [{"family": "meta-grammar-macro",
                                "lineage": "meta-grammar", "move": row,
                                "cheapest_test": "check each source expansion and hostile context",
                                "authority": row["authority"]}
                               for row in macros],
                "partials": [], "rejections": [],
                "spent": {"derivations_inspected": len(state.get("derivations", []))},
                "authority": "proposal-only"}
    return callback_adapter("meta-grammar", "meta-grammar", source_digest,
                            {"derivations"}, run)
