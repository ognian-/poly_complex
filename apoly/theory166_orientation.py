#!/usr/bin/env python3
"""Native semantic audit of the 38 Theory 165 endpoint-cycle sidecars.

The endpoint matrix canonically determines a rank-one *line*.  A displayed
primitive vector is only a machine representative: its negative represents
the same line.  Semantic promotion is controlled by the source record and
its incident edge authorities, never by cancellation alone.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as Q

from persistent_federated_atlas import PersistentFederatedAtlas
from theory166_common import ROOT, digest, load


MANIFEST = "atlas-deltas/theory164/atlas/manifest.json"


def _category(status: str, strengths: tuple[str, ...]) -> tuple[str, bool]:
    words = " ".join((status, *strengths)).lower()
    if "separator" in words or "differs" in words:
        return "separator-not-promoted", False
    if "frontier" in words or "open" in words:
        return "frontier-not-promoted", False
    if any(token in words for token in ("guard", "residual", "source-bounded")):
        return "guarded-orientation-line", True
    return "exact-orientation-line", True


def _negate(coefficients):
    return {key: -Q(value) for key, value in coefficients.items()}


def audit(root=ROOT, manifest=MANIFEST):
    previous = load("theory165-signed-arithmetic-panel.json")["signed_atlas"]
    accepted = previous["accepted_ids"]
    representative = previous["sidecar"]["entries"]
    atlas = PersistentFederatedAtlas(root, manifest)
    rows = []
    try:
        for identifier in accepted:
            pointer = atlas.handle(identifier)
            cell = atlas.load(pointer)
            edge_ids = tuple(cell.get("incidence", ()))
            edges = [atlas.load(atlas.handle(edge_id)) for edge_id in edge_ids]
            strengths = tuple(str(edge.get("strength") or edge.get("status") or "unspecified")
                              for edge in edges)
            evidence = tuple(bool(edge.get("evidence") or edge.get("proof") or edge.get("source"))
                             for edge in edges)
            category, promoted = _category(str(cell.get("status", "")), strengths)
            coefficients = {key: Q(value) for key, value in representative[identifier]["boundary"].items()}
            negated = _negate(coefficients)
            rows.append({
                "id": identifier,
                "name": cell.get("name"),
                "rank": cell.get("rank"),
                "status": cell.get("status"),
                "source": pointer.source,
                "edge_ids": edge_ids,
                "edge_strengths": strengths,
                "all_edges_evidenced": all(evidence),
                "category": category,
                "semantic_line_promoted": promoted,
                "promotion_authority": (
                    "native-source-exact" if category == "exact-orientation-line" else
                    "native-source-guarded" if category == "guarded-orientation-line" else
                    "none"
                ),
                "line": {
                    "dimension": 1,
                    "representative": coefficients,
                    "opposite_representative": negated,
                    "global_sign_identified": True,
                    "canonical_generator": False,
                    "claimed_source_boundary": False,
                },
            })
    finally:
        atlas.connection.close()
    counts = Counter(row["category"] for row in rows)
    sources = Counter(row["source"] for row in rows)
    promoted = [row for row in rows if row["semantic_line_promoted"]]
    withheld = [row for row in rows if not row["semantic_line_promoted"]]
    panel = {
        "scope": {"manifest": manifest, "accepted_cycle_count": len(accepted)},
        "classification": {"counts": dict(sorted(counts.items())), "rows": rows},
        "source_counts": dict(sorted(sources.items())),
        "semantic_sidecar": {
            "entries": {
                row["id"]: {
                    "orientation_line": row["line"]["representative"],
                    "modulo_global_sign": True,
                    "canonical_generator": False,
                    "source_status": row["status"],
                    "authority": row["promotion_authority"],
                    "guarded": row["category"] == "guarded-orientation-line",
                }
                for row in promoted
            },
            "promoted_count": len(promoted),
            "withheld_count": len(withheld),
        },
        "theorems": {
            "endpoint_line": "a unique primitive full-support endpoint kernel defines a rank-one orientation line",
            "sign_torsor": "the two primitive generators v and -v represent the same line; no endpoint ordering selects one semantically",
            "semantic_filter": "exact and guarded source coherences license exact and guarded lines respectively; frontier and separator records do not",
        },
        "negatives": {
            "canonical_sign": False,
            "source_boundary_reconstructed": False,
            "frontier_promoted": False,
            "separator_promoted": False,
            "payloads_inferred_from_endpoints": 0,
        },
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    panel["digest"] = digest(panel)
    return panel


__all__ = ["MANIFEST", "audit"]
