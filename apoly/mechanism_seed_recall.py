#!/usr/bin/env python3
"""Post-baseline V3 adapter retaining explicit, verified atlas seed pointers.

This fixes a visibility failure: seed IDs bypass the coarse token cap but can
still disappear behind the ranked strict beam. It never proposes a map.
"""
from __future__ import annotations

from pathlib import Path

from mechanism_discovery import digest
from mechanism_runtime import callback_adapter
from mechanism_services import atlas_v3_adapter
from persistent_federated_atlas import PersistentFederatedAtlas


def seed_retaining_v3_adapter(root: Path, manifest: str, query_spec: dict):
    seeds = sorted({rid for channel in query_spec.get("channels", ()) for rid in channel})
    base = atlas_v3_adapter(root, manifest, query_spec)

    def run(state):
        output = base.run(state)
        atlas = PersistentFederatedAtlas(root, manifest)
        pointers = []
        try:
            for rid in seeds:
                try:
                    pointer = atlas.handle(rid)
                except (KeyError, ValueError):
                    continue
                pointers.append({"id": digest((state["id"], "explicit-seed", rid))[:20],
                                 "family": "atlas-explicit-seed", "lineage": "atlas",
                                 "addresses": [rid], "payload_digest": pointer.payload_digest,
                                 "move": "inspect this explicitly supplied atlas seed and its native source",
                                 "cheapest_test": "resolve source carrier and typed guard",
                                 "authority": "retrieval-only; source-known seed, not first-origin"})
        finally:
            atlas.connection.close()
        existing = {tuple(row.get("addresses", ())) for row in output["candidates"]}
        output["candidates"].extend(row for row in pointers
                                    if tuple(row["addresses"]) not in existing)
        output.setdefault("visibility", {}).update({
            "explicit_seeds_requested": len(seeds),
            "explicit_seeds_resolved": len(pointers),
            "explicit_seeds_added_after_ranked_beam": sum(
                tuple(row["addresses"]) not in existing for row in pointers),
        })
        return output

    return callback_adapter("atlas-v3-seed-retaining", "atlas-retrieval",
                            digest({"base": base.source_digest, "seeds": seeds}),
                            base.dependencies, run)
