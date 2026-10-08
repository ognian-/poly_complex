#!/usr/bin/env python3
"""Coherence-aware adaptive search over a persistent zero-copy atlas index.

Version three adds adaptive scale/receiver chart selection, horn-first chart
expansion, explicit relaxation strata, and a genuine commuting-cube gate for
three-axis repairs.  It remains a proposal engine and cannot promote records.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, fields, replace
import itertools
import json
from pathlib import Path

from atlas_search_driver_v2 import (
    AXES, HARD_AXES, AdapterRegistry, AdapterWitness, AdaptiveAtlasSearchDriver,
    AtlasSearchQueryV2, digest,
)
from persistent_federated_atlas import PersistentFederatedAtlas


ADAPTIVE_AXES = ("scale", "receiver", "stratum", "level", "metric")


class CoherentAdapterRegistry(AdapterRegistry):
    def __init__(self, adapters, commuting_squares=(), commuting_cubes=()):
        super().__init__(adapters, commuting_squares)
        self.cubes = {frozenset(x) for x in commuting_cubes}

    def independent(self, paths):
        names = [path[0].name for path in paths if path]
        if not super().independent(paths):
            return False
        if len(names) <= 2:
            return True
        return all(frozenset(triple) in self.cubes for triple in itertools.combinations(names, 3))

    def describe(self):
        out = super().describe()
        out["commuting_cubes"] = [sorted(x) for x in sorted(self.cubes, key=lambda x: sorted(x))]
        out["cube_digest"] = digest(out["commuting_cubes"])
        return out


@dataclass(frozen=True)
class AtlasSearchQueryV3(AtlasSearchQueryV2):
    adaptive_axes: tuple[str, ...] = ()
    max_relaxed_axes: int = 2
    horn_first: bool = True
    require_cube_for_three: bool = True
    chart_candidates: int = 2

    @staticmethod
    def from_dict(row):
        base = AtlasSearchQueryV2.from_dict(row)
        values = {f.name: getattr(base, f.name) for f in fields(AtlasSearchQueryV2)}
        return AtlasSearchQueryV3(
            **values,
            adaptive_axes=tuple(x for x in row.get("adaptive_axes", ()) if x in ADAPTIVE_AXES),
            max_relaxed_axes=min(3, int(row.get("max_relaxed_axes", 2))),
            horn_first=bool(row.get("horn_first", True)),
            require_cube_for_three=bool(row.get("require_cube_for_three", True)),
            chart_candidates=max(1, min(4, int(row.get("chart_candidates", 2)))),
        )


class CoherentAdaptiveAtlasSearchDriver(AdaptiveAtlasSearchDriver):
    def __init__(self, root: Path, manifest: str, overlay=(), adapters=(),
                 commuting_squares=(), commuting_cubes=(), cache_dir=None):
        atlas = PersistentFederatedAtlas(root, manifest, cache_dir=cache_dir)
        super().__init__(root, manifest, overlay, adapters, commuting_squares, atlas=atlas)
        self.registry = CoherentAdapterRegistry(adapters, commuting_squares, commuting_cubes)
        self._active_query = None

    def _coarse_universe(self, query):
        coarse = super()._coarse_universe(query)
        if not getattr(query, "horn_first", False):
            return coarse
        horn_rows = [row for row in coarse if row.collection == "higher_cells" and row.incidence]
        horn_rows.sort(key=lambda row: (-self._token_score(row, query), row.id))
        ids = {row.id for row in coarse}
        for horn in horn_rows[:query.chart_candidates]:
            ids.update(x for x in horn.incidence if self._exists(x))
        return [self.record(x) for x in sorted(ids) if self._exists(x)]

    def _repair(self, record, query):
        repair = super()._repair(record, query)
        axes = sorted({x["axis"] for x in repair["witnesses"]})
        if len(axes) > getattr(query, "max_relaxed_axes", 2):
            repair["forbidden"].append({
                "reason": "relaxed-axis-limit", "axes": axes,
                "count": len(axes), "limit": query.max_relaxed_axes,
            })
        if len(axes) >= 3 and getattr(query, "require_cube_for_three", True):
            paths = []
            for axis, target in dict(query.axes).items():
                source = record.axes.get(axis, "unspecified")
                if source != target and axis in query.relaxable_axes and axis not in HARD_AXES:
                    path = self.registry.path(axis, source, target, query.max_adapter_hops)
                    if path:
                        paths.append(path)
            if not self.registry.independent(paths) and not any(x.get("reason") == "missing-commuting-cube" for x in repair["forbidden"]):
                repair["forbidden"] = [x for x in repair["forbidden"] if x.get("reason") != "missing-commuting-square"]
                repair["forbidden"].append({"reason": "missing-commuting-cube", "axes": axes})
        repair["admissible"] = not repair["forbidden"]
        repair["strict"] = not repair["witnesses"] and repair["admissible"]
        return repair

    def _learn_chart(self, query):
        if not query.adaptive_axes:
            return {}, {}
        coarse = super()._coarse_universe(query)
        choices, histograms = {}, {}
        uninformative = {"unspecified", "*", "", "none", "none-recorded", "{}", "null"}
        for axis in query.adaptive_axes:
            counts = {}
            for record in coarse:
                value = record.axes.get(axis, "unspecified")
                if value.lower() in uninformative:
                    continue
                weight = max(1, self._token_score(record, query))
                best, count, total = counts.get(value, (0, 0, 0))
                counts[value] = (max(best, weight), count + 1, total + weight)
            ranked = sorted(counts.items(), key=lambda x: (-x[1][0], -x[1][2], -x[1][1], x[0]))[:query.chart_candidates]
            histograms[axis] = [{"value": value, "best_weight": stats[0], "records": stats[1], "total_weight": stats[2]} for value, stats in ranked]
            if ranked:
                choices[axis] = ranked[0][0]
        return choices, histograms

    @staticmethod
    def _relaxation_strata(result):
        rows = result["strict"] + result["adapter_relaxed"] + result["multi_input"] + result["rejected"]
        strata = {str(i): {"admissible": 0, "rejected": 0} for i in range(4)}
        for row in rows:
            axes = {x["axis"] for x in row.get("adapter_witnesses", [])}
            key = str(min(3, len(axes)))
            strata[key]["admissible" if row.get("admissible") else "rejected"] += 1
        return strata

    def run(self, query: AtlasSearchQueryV3):
        choices, histograms = self._learn_chart(query)
        axes = dict(query.axes)
        for axis, value in choices.items():
            if axes.get(axis, "*") == "*":
                axes[axis] = value
        chosen = replace(query, axes=tuple(sorted(axes.items())))
        self._active_query = chosen
        result = super().run(chosen)
        if query.horn_first:
            coarse = self._coarse_universe(chosen)
            requested = {x for channel in query.channels for x in channel}
            horn_rows = [row for row in coarse if row.collection == "higher_cells" and row.incidence]
            horn_rows.sort(key=lambda row: (row.id not in requested, -self._token_score(row, chosen), row.id))
            existence_horns = []
            for row in horn_rows[:query.beam_width]:
                present = [x for x in row.incidence if self._exists(x)]
                missing = [x for x in row.incidence if not self._exists(x)]
                if row.id in requested or self._token_score(row, chosen):
                    existence_horns.append({
                        "id": row.id, "incidence": list(row.incidence),
                        "matched_faces": present, "missing_faces": missing,
                        "complete": not missing, "status": "proposal",
                        "pointer": row.pointer, "schedule": "horn-first-existence",
                    })
            merged = {x["id"]: x for x in result["horns"]}
            merged.update({x["id"]: x for x in existence_horns})
            result["horns"] = sorted(merged.values(), key=lambda x: (len(x["missing_faces"]), -len(x["matched_faces"]), x["id"]))[:query.beam_width]
        result["query_requested"] = asdict(query)
        result["adaptive_chart"] = {
            "chosen": choices, "histograms": histograms,
            "training_records": result["stages"]["coarse_records"],
            "authority": "frequency-ranked proposal chart",
        }
        result["horn_first"] = {
            "enabled": query.horn_first,
            "horns_returned": len(result["horns"]),
            "complete": sum(x["complete"] for x in result["horns"]),
        }
        result["relaxation_strata"] = self._relaxation_strata(result)
        result["driver"] = "common-atlas-search/v3"
        result["digest"] = digest(result)
        return result

    def run_manifest(self, queries):
        rows = [self.run(q if isinstance(q, AtlasSearchQueryV3) else AtlasSearchQueryV3.from_dict(q)) for q in queries]
        return {
            "driver": "common-atlas-search/v3", "manifest": self.manifest,
            "atlas_root": self.atlas.root_digest, "axes": AXES, "adaptive_axes": ADAPTIVE_AXES,
            "hard_axes": HARD_AXES, "registry": self.registry.describe(),
            "cache": self.atlas.cache_report(), "queries": rows,
            "payloads_copied": self.payloads_copied,
            "promotion": "external-checker-only", "digest": digest(rows),
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--queries", required=True)
    parser.add_argument("--overlay")
    parser.add_argument("--adapters")
    parser.add_argument("--cache-dir")
    parser.add_argument("--out")
    args = parser.parse_args()
    root = Path(args.root)
    queries = json.loads(Path(args.queries).read_text())
    overlay = json.loads(Path(args.overlay).read_text()) if args.overlay else []
    registry = json.loads(Path(args.adapters).read_text()) if args.adapters else {}
    driver = CoherentAdaptiveAtlasSearchDriver(
        root, args.manifest, overlay, registry.get("adapters", ()),
        registry.get("commuting_squares", ()), registry.get("commuting_cubes", ()),
        cache_dir=args.cache_dir,
    )
    try:
        result = driver.run_manifest(queries)
    finally:
        driver.close()
    raw = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if args.out:
        Path(args.out).write_text(raw)
    print(raw, end="")


if __name__ == "__main__":
    main()


__all__ = [
    "ADAPTIVE_AXES", "CoherentAdapterRegistry", "AtlasSearchQueryV3",
    "CoherentAdaptiveAtlasSearchDriver",
]
