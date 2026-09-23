#!/usr/bin/env python3
"""Adaptive, witnessed, zero-copy search over the global relation atlas.

Version two adds fourteen typed axes, directed adapter witnesses, bounded
four-input joins, adaptive coarse-to-fine charts, residual and horn search,
and masked-label evaluation.  It returns proposals only.  It has no method
that can mutate or promote an atlas record.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import re
from typing import Iterable

from federated_atlas import FederatedAtlas, pointer_dict


TOKEN = re.compile(r"[A-Za-z0-9]+")
AXES = (
    "carrier", "coefficient", "degree", "branch", "orientation",
    "locality", "authority", "quantifier", "scale", "receiver",
    "stratum", "level", "variance", "metric",
)
HARD_AXES = ("authority", "quantifier")
COARSE_SLICE_LIMIT = 192


def words(value) -> set[str]:
    if isinstance(value, (list, tuple, set)):
        return set().union(*(words(x) for x in value)) if value else set()
    if isinstance(value, dict):
        return set().union(*(words(k) | words(v) for k, v in value.items())) if value else set()
    return {x.lower() for x in TOKEN.findall(str(value)) if len(x) > 1}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


@dataclass(frozen=True)
class AdapterWitness:
    name: str
    axis: str
    source: str
    target: str
    guard: str
    cost: int
    residual: str
    authority: str = "native-scoped"

    @staticmethod
    def from_dict(row):
        return AdapterWitness(
            name=row["name"], axis=row["axis"], source=str(row["source"]),
            target=str(row["target"]), guard=row["guard"],
            cost=int(row.get("cost", 1)), residual=row["residual"],
            authority=row.get("authority", "native-scoped"),
        )


class AdapterRegistry:
    def __init__(self, adapters: Iterable[AdapterWitness | dict], commuting_squares=()):
        self.adapters = tuple(a if isinstance(a, AdapterWitness) else AdapterWitness.from_dict(a) for a in adapters)
        self.by_axis = {axis: [] for axis in AXES}
        for adapter in self.adapters:
            if adapter.axis not in self.by_axis:
                raise ValueError(f"unknown adapter axis {adapter.axis}")
            if adapter.axis in HARD_AXES:
                raise ValueError(f"hard axis adapter forbidden: {adapter.name}")
            self.by_axis[adapter.axis].append(adapter)
        self.squares = {frozenset(x) for x in commuting_squares}

    def path(self, axis, source, target, max_hops=2):
        if source == target or target == "*":
            return []
        frontier = [(source, ())]
        seen = {(source, 0)}
        for _ in range(max_hops):
            upcoming = []
            for value, path in frontier:
                for adapter in self.by_axis.get(axis, ()):
                    if adapter.source not in (value, "*"):
                        continue
                    nxt = adapter.target
                    extended = path + (adapter,)
                    if nxt == target:
                        return list(extended)
                    key = (nxt, len(extended))
                    if key not in seen:
                        seen.add(key)
                        upcoming.append((nxt, extended))
            frontier = upcoming
        return None

    def independent(self, paths):
        names = [path[0].name for path in paths if path]
        if len(names) < 2:
            return True
        return all(frozenset(pair) in self.squares for pair in itertools.combinations(names, 2))

    def describe(self):
        return {
            "adapters": [asdict(x) for x in self.adapters],
            "commuting_squares": [sorted(x) for x in sorted(self.squares, key=lambda x: sorted(x))],
            "digest": digest([asdict(x) for x in self.adapters]),
        }


@dataclass(frozen=True)
class AtlasSearchQueryV2:
    name: str
    channels: tuple[tuple[str, ...], ...]
    required_tokens: tuple[str, ...] = ()
    optional_tokens: tuple[str, ...] = ()
    axes: tuple[tuple[str, str], ...] = ()
    relaxable_axes: tuple[str, ...] = ()
    max_adapter_cost: int = 0
    max_adapter_hops: int = 2
    max_inputs: int = 4
    hops: int = 1
    beam_width: int = 32
    top_per_channel: int = 4
    external_checker: str = "unassigned"
    mask_labels: bool = False
    expected_targets: tuple[str, ...] = ()
    seek_horns: bool = True
    seek_residuals: bool = True

    @staticmethod
    def from_dict(row):
        axes = row.get("axes", row.get("hard_axes", {}))
        axis_items = axes.items() if isinstance(axes, dict) else axes
        return AtlasSearchQueryV2(
            name=row["name"], channels=tuple(tuple(x) for x in row.get("channels", ())),
            required_tokens=tuple(row.get("required_tokens", ())),
            optional_tokens=tuple(row.get("optional_tokens", ())),
            axes=tuple(sorted(tuple(x) for x in axis_items)),
            relaxable_axes=tuple(row.get("relaxable_axes", ())),
            max_adapter_cost=int(row.get("max_adapter_cost", row.get("max_axis_debt", 0))),
            max_adapter_hops=int(row.get("max_adapter_hops", 2)),
            max_inputs=min(4, int(row.get("max_inputs", 4))),
            hops=int(row.get("hops", 1)), beam_width=int(row.get("beam_width", 32)),
            top_per_channel=int(row.get("top_per_channel", 4)),
            external_checker=row.get("external_checker", "unassigned"),
            mask_labels=bool(row.get("mask_labels", False)),
            expected_targets=tuple(row.get("expected_targets", ())),
            seek_horns=bool(row.get("seek_horns", True)),
            seek_residuals=bool(row.get("seek_residuals", True)),
        )


@dataclass
class SearchRecordV2:
    id: str
    collection: str
    name: str
    lineage: str
    label_tokens: set[str]
    feature_tokens: set[str]
    route_tokens: set[str]
    guard_tokens: set[str]
    axes: dict[str, str]
    pointer: dict | None = None
    incidence: tuple[str, ...] = ()
    status: str = "unspecified"
    residual: str = ""

    def tokens(self, masked=False):
        retained = self.feature_tokens | self.route_tokens | self.guard_tokens
        return retained if masked else retained | self.label_tokens


class AdaptiveAtlasSearchDriver:
    def __init__(self, root: Path, manifest: str, overlay: Iterable[dict] = (),
                 adapters: Iterable[AdapterWitness | dict] = (), commuting_squares=(),
                 atlas=None):
        self.root = Path(root)
        self.manifest = manifest
        self.atlas = atlas if atlas is not None else FederatedAtlas(self.root, latest=manifest)
        self.registry = AdapterRegistry(adapters, commuting_squares)
        self.overlay = {row["id"]: self._overlay_record(row) for row in overlay}
        self._record_cache = {}
        self.payloads_copied = 0
        self._overlay_neighbors = self._build_overlay_neighbors()
        self._coarse_selection = {}

    def close(self):
        self.atlas.connection.close()

    def _overlay_record(self, row):
        fibre = row.get("fiber", row.get("fibre", {}))
        axes = {axis: str(fibre.get(axis, row.get(axis, "unspecified"))) for axis in AXES}
        label = words((row.get("name", ""), row.get("lineage", ""), row.get("carrier", "")))
        features = words((row.get("features", ()), row.get("observer", ""), row.get("kernel", "")))
        routes = words(row.get("route", ()))
        guards = words(row.get("guards", ()))
        return SearchRecordV2(
            id=row["id"], collection=row.get("collection", "nodes"),
            name=row.get("name", row["id"]), lineage=str(row.get("lineage", "overlay")),
            label_tokens=label, feature_tokens=features, route_tokens=routes,
            guard_tokens=guards, axes=axes, pointer=None,
            incidence=tuple(row.get("incidence", ())), status=str(row.get("status", "unspecified")),
            residual=str(row.get("residual", row.get("zero_means", ""))),
        )

    def _build_overlay_neighbors(self):
        neighbors = {rid: set() for rid in self.overlay}
        for rid, row in self.overlay.items():
            for other in row.incidence:
                neighbors.setdefault(rid, set()).add(other)
                neighbors.setdefault(other, set()).add(rid)
        return neighbors

    def record(self, rid):
        if rid in self.overlay:
            return self.overlay[rid]
        if rid in self._record_cache:
            return self._record_cache[rid]
        meta = self.atlas.record_meta(rid)
        con = self.atlas.connection
        label = words((meta.get("name", ""), meta.get("lineage", ""), meta.get("carrier", "")))
        features = set()
        for (value,) in con.execute("SELECT token FROM features WHERE record_id=?", (rid,)):
            features.update(words(value))
        routes = set()
        for (value,) in con.execute("SELECT token FROM route_steps WHERE record_id=?", (rid,)):
            routes.update(words(value))
        guards = set()
        for (value,) in con.execute("SELECT token FROM guards WHERE record_id=?", (rid,)):
            guards.update(words(value))
        incidence = tuple(x[0] for x in con.execute(
            "SELECT target_id FROM incidence WHERE record_id=? ORDER BY position", (rid,)))
        axes = {x: str(meta.get(x, "unspecified")) for x in AXES}
        row = SearchRecordV2(
            rid, meta["collection"], str(meta.get("name") or rid),
            str(meta.get("lineage") or ""), label, features, routes, guards,
            axes, pointer_dict(self.atlas.handle(rid)), incidence,
            str(meta.get("status") or ""), str(meta.get("residual") or meta.get("zero_means") or ""),
        )
        self._record_cache[rid] = row
        return row

    def _exists(self, rid):
        return rid in self.overlay or bool(self.atlas.connection.execute(
            "SELECT 1 FROM records WHERE id=?", (rid,)).fetchone())

    def _local_ids(self, ids, hops):
        out = set(ids)
        frontier = set(ids)
        for _ in range(hops):
            nxt = set()
            base_ids = [x for x in frontier if x not in self.overlay and self._exists(x)]
            if base_ids:
                nxt.update(self.atlas.local_chart(base_ids, hops=1))
            for rid in frontier:
                nxt.update(self._overlay_neighbors.get(rid, ()))
            nxt = {x for x in nxt if self._exists(x)} - out
            out.update(nxt)
            frontier = nxt
        return out

    def _coarse_match_ids(self, source, pattern):
        """Select one lineage representative at a time under the old slice cap.

        Each matching record is distinct within a source. ID order is stable
        within a lineage, and the lineage name breaks round ties. Empty lineage
        is one explicit ``unclassified`` family, not a wildcard. This is a
        retrieval diversity heuristic, not a typed or mathematical judgment.
        """
        if source == "labels":
            matches = """SELECT id, COALESCE(NULLIF(lineage, ''), 'unclassified') AS family
                         FROM records
                         WHERE lower(coalesce(name,'')) LIKE ?
                            OR lower(coalesce(lineage,'')) LIKE ?
                            OR lower(coalesce(carrier,'')) LIKE ?"""
            parameters = (pattern, pattern, pattern)
        elif source in {"features", "route_steps", "guards"}:
            matches = f"""SELECT DISTINCT records.id,
                                  COALESCE(NULLIF(records.lineage, ''), 'unclassified') AS family
                           FROM {source} JOIN records ON records.id = {source}.record_id
                           WHERE lower({source}.token) LIKE ?"""
            parameters = (pattern,)
        else:
            raise ValueError(f"unknown coarse retrieval source: {source}")
        rows = self.atlas.connection.execute(f"""
            WITH matches AS ({matches}),
            ranked AS (
                SELECT id, family,
                       ROW_NUMBER() OVER (PARTITION BY family ORDER BY id) AS family_rank,
                       COUNT(*) OVER () AS matched_records
                FROM matches
            )
            SELECT id, family, matched_records FROM ranked
            ORDER BY family_rank, family, id LIMIT {COARSE_SLICE_LIMIT}
        """, parameters).fetchall()
        total = rows[0][2] if rows else 0
        receipt = {
            "source": source, "matched_records": total,
            "selected_records": len(rows),
            "selected_lineages": len({row[1] for row in rows}),
            "omitted_by_slice_cap": total - len(rows),
        }
        return [row[0] for row in rows], receipt

    def _coarse_universe(self, query):
        # Expected targets are evaluation labels and never seed retrieval.
        # Overlay and explicit/local seeds bypass the per-token source cap.
        wanted = words(query.required_tokens + query.optional_tokens +
                       tuple(x for channel in query.channels for x in channel))
        ids = set(self.overlay)
        slices = []
        for token in sorted(wanted):
            pattern = "%" + token + "%"
            if not query.mask_labels:
                matched, receipt = self._coarse_match_ids("labels", pattern)
                ids.update(matched)
                slices.append({"token": token, **receipt})
            for source in ("features", "route_steps", "guards"):
                matched, receipt = self._coarse_match_ids(source, pattern)
                ids.update(matched)
                slices.append({"token": token, **receipt})
        seeds = {x for channel in query.channels for x in channel if self._exists(x)}
        ids.update(self._local_ids(seeds, query.hops))
        self._coarse_selection = {
            "method": "lineage-round-robin-then-id/v1",
            "slice_limit": COARSE_SLICE_LIMIT,
            "slices": slices,
            "truncated_slices": sum(row["omitted_by_slice_cap"] > 0 for row in slices),
            # The same record can match multiple slices; this is not a count
            # of unique records absent from the final union.
            "omitted_matching_rows_across_slices": sum(
                row["omitted_by_slice_cap"] for row in slices),
            "explicit_and_local_seed_ids_bypass_cap": True,
        }
        return [self.record(x) for x in sorted(ids) if self._exists(x)]

    def _repair(self, record, query):
        paths = []
        forbidden = []
        for axis, target in dict(query.axes).items():
            source = record.axes.get(axis, "unspecified")
            if source == target or target == "*":
                continue
            if axis in HARD_AXES or axis not in query.relaxable_axes:
                forbidden.append({"axis": axis, "source": source, "target": target, "reason": "hard-or-unlisted"})
                continue
            path = self.registry.path(axis, source, target, query.max_adapter_hops)
            if path is None:
                forbidden.append({"axis": axis, "source": source, "target": target, "reason": "no-directed-witness"})
            else:
                paths.append(path)
        cost = sum(adapter.cost for path in paths for adapter in path)
        if cost > query.max_adapter_cost:
            forbidden.append({"reason": "adapter-cost", "cost": cost, "limit": query.max_adapter_cost})
        if not self.registry.independent(paths):
            forbidden.append({"reason": "missing-commuting-square", "adapters": [p[0].name for p in paths if p]})
        witnesses = [asdict(adapter) for path in paths for adapter in path]
        return {
            "strict": not paths and not forbidden,
            "cost": cost,
            "witnesses": witnesses,
            "axis_debt": sorted({x["axis"] for x in witnesses}),
            "guard_debt": [x["guard"] for x in witnesses],
            "residuals": [x["residual"] for x in witnesses],
            "forbidden": forbidden,
            "admissible": not forbidden,
        }

    @staticmethod
    def _token_score(record, query, channel_tokens=()):
        tokens = record.tokens(query.mask_labels)
        required = words(query.required_tokens)
        optional = words(query.optional_tokens)
        channel = words(channel_tokens)
        return 7 * len(required & tokens) + 2 * len(channel & tokens) + len(optional & tokens)

    def _candidate(self, rows, query, seeded=False):
        tokens = set().union(*(row.tokens(query.mask_labels) for row in rows))
        required = words(query.required_tokens)
        repairs = [self._repair(row, query) for row in rows]
        forbidden = [f for repair in repairs for f in repair["forbidden"]]
        cost = sum(x["cost"] for x in repairs)
        lineages = sorted({x.lineage for x in rows})
        missing = sorted(required - tokens)
        score = 7 * len(required & tokens) + 2 * (len(lineages) - 1) - len(missing) - cost
        witnesses = [x for repair in repairs for x in repair["witnesses"]]
        residuals = [x for repair in repairs for x in repair["residuals"]]
        mode = "strict" if not witnesses and not forbidden else "adapter-relaxed"
        pointers = [x.pointer for x in rows if x.pointer]
        return {
            "ids": [x.id for x in rows], "arity": len(rows), "mode": mode,
            "seeded": seeded, "score": score, "matched": sorted(required & tokens),
            "missing": missing, "lineages": lineages, "adapter_cost": cost,
            "adapter_witnesses": witnesses, "residuals": residuals,
            "forbidden": forbidden, "admissible": not forbidden,
            "pointers": pointers,
        }

    def _rank_channels(self, universe, query):
        ranked = []
        for channel in query.channels:
            rows = []
            for record in universe:
                score = self._token_score(record, query, channel)
                if record.id in channel:
                    score += 20
                repair = self._repair(record, query)
                if score:
                    rows.append((not repair["admissible"], repair["cost"], -score, record.id))
            rows.sort()
            ranked.append([rid for _, _, _, rid in rows[:query.top_per_channel]])
        return ranked

    def _fine_universe(self, coarse, singles, query):
        anchors = {x for candidate in singles[:query.beam_width] for x in candidate["ids"]}
        ids = {x.id for x in coarse} | self._local_ids(anchors, 1)
        return [self.record(x) for x in sorted(ids) if self._exists(x)]

    def _joins(self, channel_rank, query):
        candidates = []
        maximum = min(query.max_inputs, len(channel_rank))
        for arity in range(2, maximum + 1):
            for selected in itertools.combinations(range(len(channel_rank)), arity):
                pools = [channel_rank[i] for i in selected]
                if any(not p for p in pools):
                    continue
                for ids in itertools.product(*pools):
                    if len(set(ids)) != len(ids):
                        continue
                    candidates.append(self._candidate([self.record(x) for x in ids], query, True))
        unique = {tuple(x["ids"]): x for x in candidates}
        rows = sorted(unique.values(), key=lambda x: (
            not x["admissible"], len(x["missing"]), x["adapter_cost"], -x["score"], x["ids"]))
        return rows[:query.beam_width]

    def _horns(self, universe, selected_ids, query):
        if not query.seek_horns:
            return []
        rows = []
        selected_ids = set(selected_ids)
        for record in universe:
            if record.collection != "higher_cells" or len(record.incidence) < 2:
                continue
            present = [x for x in record.incidence if x in selected_ids]
            missing = [x for x in record.incidence if x not in selected_ids]
            if present and len(missing) <= max(1, len(record.incidence) // 2):
                rows.append({
                    "id": record.id, "incidence": list(record.incidence),
                    "matched_faces": present, "missing_faces": missing,
                    "complete": not missing, "status": "proposal",
                    "pointer": record.pointer,
                })
        return sorted(rows, key=lambda x: (len(x["missing_faces"]), -len(x["matched_faces"]), x["id"]))[:query.beam_width]

    def _residuals(self, universe, selected_ids, query):
        if not query.seek_residuals:
            return []
        selected = set(selected_ids)
        rows = []
        for record in universe:
            if record.id not in selected and not set(record.incidence) & selected:
                continue
            if record.collection == "residual_signatures" or record.residual or any(
                    x in record.status.lower() for x in ("open", "reject", "residual", "partial")):
                rows.append({
                    "id": record.id, "status": record.status,
                    "residual": record.residual or "typed unresolved adjacency",
                    "incidence": list(record.incidence), "pointer": record.pointer,
                    "disposition": "retain-for-external-adjudication",
                })
        return sorted(rows, key=lambda x: x["id"])[:query.beam_width]

    def run(self, query: AtlasSearchQueryV2):
        coarse = self._coarse_universe(query)
        seed_ids = {x for channel in query.channels for x in channel}
        coarse_singles = [self._candidate([row], query, row.id in seed_ids) for row in coarse]
        coarse_singles.sort(key=lambda x: (
            not x["admissible"], len(x["missing"]), x["adapter_cost"], not x["seeded"], -x["score"], x["ids"]))
        fine = self._fine_universe(coarse, coarse_singles, query)
        singles = [self._candidate([row], query, row.id in seed_ids) for row in fine]
        singles.sort(key=lambda x: (
            not x["admissible"], len(x["missing"]), x["adapter_cost"], not x["seeded"], -x["score"], x["ids"]))
        channel_rank = self._rank_channels(fine, query)
        joins = self._joins(channel_rank, query)
        retained = [x for x in singles[:query.beam_width] + joins if x["admissible"]]
        selected_ids = {rid for row in retained for rid in row["ids"]}
        horns = self._horns(fine, selected_ids, query)
        residuals = self._residuals(fine, selected_ids, query)
        strict = [x for x in singles if x["admissible"] and x["mode"] == "strict"][:query.beam_width]
        relaxed = [x for x in singles if x["admissible"] and x["mode"] == "adapter-relaxed"][:query.beam_width]
        rejected = [x for x in singles + joins if not x["admissible"]][:query.beam_width]
        recovered = sorted(set(query.expected_targets) & selected_ids)
        result = {
            "query": asdict(query),
            "stages": {"coarse_records": len(coarse), "fine_records": len(fine),
                       "beam_width": query.beam_width,
                       "coarse_selection": self._coarse_selection},
            "strict": strict, "adapter_relaxed": relaxed,
            "multi_input": [x for x in joins if x["admissible"]],
            "horns": horns, "residual_followups": residuals, "rejected": rejected,
            "holdout": {"masked": query.mask_labels, "expected": list(query.expected_targets),
                        "recovered": recovered, "complete": set(query.expected_targets) <= selected_ids},
            "external_checker": query.external_checker,
            "promotion": "forbidden-to-driver", "atlas_root": self.atlas.root_digest,
            "payloads_copied": self.payloads_copied,
        }
        result["digest"] = digest(result)
        return result

    def run_manifest(self, queries):
        rows = [self.run(q if isinstance(q, AtlasSearchQueryV2) else AtlasSearchQueryV2.from_dict(q)) for q in queries]
        return {
            "driver": "common-atlas-search/v2", "manifest": self.manifest,
            "atlas_root": self.atlas.root_digest, "axes": AXES,
            "hard_axes": HARD_AXES, "registry": self.registry.describe(),
            "queries": rows, "payloads_copied": self.payloads_copied,
            "promotion": "external-checker-only", "digest": digest(rows),
        }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--manifest", required=True)
    parser.add_argument("--queries", required=True)
    parser.add_argument("--overlay")
    parser.add_argument("--adapters")
    parser.add_argument("--out")
    args = parser.parse_args()
    root = Path(args.root)
    queries = json.loads(Path(args.queries).read_text())
    overlay = json.loads(Path(args.overlay).read_text()) if args.overlay else []
    registry = json.loads(Path(args.adapters).read_text()) if args.adapters else {"adapters": [], "commuting_squares": []}
    driver = AdaptiveAtlasSearchDriver(root, args.manifest, overlay, registry.get("adapters", ()), registry.get("commuting_squares", ()))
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
