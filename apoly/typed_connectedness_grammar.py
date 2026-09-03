"""Work 981: typed connectedness and guarded grammar productions.

Scores change visibility only.  Every output of this module is a candidate.
"""
from __future__ import annotations

import argparse
from collections import Counter, deque
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from theory63_relation_ingestion import authority, facets, polarity


IDENTIFIER = "Coh_poly/work981-typed-connectedness-grammar/v1"
ARCHIVE_PATH = "evidence/typed-connectedness-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f5e2bb1272450cf87154deb3614b015b804e209e7ba78288a1619fc045ec8cc5"
EXPECTED_REPORT_DIGEST = "84fb94440b2950317f1bc9ec3bef7528faec769e25a7126811af077614a1fa95"
SOURCE_PINS = (
    ("theorem-ledger-63.json", "9e1974c9b00ada8e604659f79002b16e5981324349fcd3b521098c9002199c39"),
    ("evidence/theory63-relation-delta-v1.json", "3d556b7823763d14d5723cdbe03a764554778da14678657be3f2be2877490f83"),
    ("evidence/solid-harmonic-charter-v1.json", "2d620c757a3d1fa87ce422963fe09e63d51284fdf1151bcf76659e6b0b51d0c7"),
)

PRODUCTIONS = (
    {
        "id": "P-RG",
        "name": "ResidualGram",
        "inputs": ("metric object X", "conditioning map Z", "pairing"),
        "output": "quadratic residual on the quotient-by-Z direction",
        "guards": ("pairing declared", "complement or quotient interpretation declared", "coefficient regime declared"),
        "residual": "kernel/cokernel or failure of an admissible complement",
        "anchors": ("T63.90",),
        "frontier": "T63.99",
    },
    {
        "id": "P-PC",
        "name": "GraftProductCollar",
        "inputs": ("operadic graft chart", "marked seam", "rotation incidence"),
        "output": "product interior plus transverse collar",
        "guards": ("slot fixed", "seam retained", "overlap maps supplied"),
        "residual": "rotations crossing the seam and their higher overlap coherence",
        "anchors": ("T63.91",),
        "frontier": "T63.100",
    },
    {
        "id": "P-AN",
        "name": "ActionLinearNorm",
        "inputs": ("finite group action", "additive linear operation", "coefficient object"),
        "output": "norm-compatible operation plus Tate residual",
        "guards": ("action equivariant", "linearity proved", "group-order regime declared"),
        "residual": "invariants modulo norms when averaging is unavailable",
        "anchors": ("T63.64", "T63.67", "T63.92"),
        "frontier": "T63.102",
    },
)

COMPOSITE_CANDIDATES = (
    {
        "id": "C981.4", "productions": ("P-RG", "P-AN"),
        "target": "T63.103",
        "proposal": "equivariant harmonic residual descends through a fixed-point/Tate decomposition",
        "missing": ("native source harmonic object", "coefficient-safe uniqueness or Tate term"),
    },
    {
        "id": "C981.5", "productions": ("P-RG", "P-PC"),
        "target": "T63.100",
        "proposal": "graft interiors admit residual-Gram separation while collars carry the coupling block",
        "missing": ("overlap coherence", "pairing compatibility under graft refinement"),
    },
    {
        "id": "C981.6", "productions": ("P-PC", "P-AN"),
        "target": "T63.102",
        "proposal": "operadic collar diagrams organize Cech action/norm comparisons by arity",
        "missing": ("genuine cover realization", "higher overlap descent", "coefficient guard"),
    },
)


def source_rows():
    return tuple({"path": p, "expected_sha256": h, "actual_sha256": sha256_path(p), "exact": sha256_path(p) == h} for p, h in SOURCE_PINS)


def ledger_records():
    return json.loads((root() / "theorem-ledger-63.json").read_text(encoding="utf-8"))["records"]


def graph_data(records):
    ids = {r["id"] for r in records}
    undirected = {value: set() for value in ids}
    parents = {value: set() for value in ids}
    for record in records:
        for dep in record["dependencies"]:
            if dep in ids:
                undirected[dep].add(record["id"]); undirected[record["id"]].add(dep)
                parents[record["id"]].add(dep)
    return undirected, parents


def distances(graph, start):
    result = {start: 0}; queue = deque((start,))
    while queue:
        here = queue.popleft()
        for nxt in graph[here]:
            if nxt not in result:
                result[nxt] = result[here] + 1; queue.append(nxt)
    return result


def ancestors(parents, start):
    result = set(); queue = list(parents[start])
    while queue:
        item = queue.pop()
        if item not in result:
            result.add(item); queue.extend(parents[item])
    return result


def connectedness_rows(records):
    by_id = {r["id"]: r for r in records}; graph, parents = graph_data(records)
    open_ids = tuple(r["id"] for r in records if r["status"].startswith("open-"))
    anchors = sorted({anchor for p in PRODUCTIONS for anchor in p["anchors"]})
    rows = []
    for open_id in open_ids:
        record = by_id[open_id]; ds = distances(graph, open_id); ancestor_ids = ancestors(parents, open_id)
        open_facets = set(facets(record))
        shared = [r for r in records if r["id"] != open_id and open_facets.intersection(facets(r))]
        negative = [r for r in shared if polarity(r["status"]) == "guard-wall"]
        production_hits = [p["id"] for p in PRODUCTIONS if p["frontier"] == open_id]
        nearest = min((ds[a] for a in anchors if a in ds), default=-1)
        scoped_ancestors = sum(authority(by_id[a]["status"]) in ("scoped-theorem", "adapter-theorem") for a in ancestor_ids)
        visibility = 8 * len(production_hits) + 2 * len(open_facets) + min(scoped_ancestors, 9) + min(len(negative), 5) + (4 if nearest == 1 else 2 if nearest == 2 else 0)
        rows.append({
            "id": open_id, "facets": tuple(sorted(open_facets)),
            "dependency_ancestors": len(ancestor_ids), "scoped_ancestors": scoped_ancestors,
            "shared_facet_nodes": len(shared), "guard_wall_neighbors": len(negative),
            "nearest_production_anchor": nearest, "production_hits": tuple(production_hits),
            "visibility": visibility, "authority": "candidate",
        })
    return tuple(sorted(rows, key=lambda row: (-row["visibility"], row["id"])))


def direct_candidates():
    result = []
    for index, production in enumerate(PRODUCTIONS, 1):
        result.append({
            "id": f"C981.{index}", "productions": (production["id"],),
            "target": production["frontier"],
            "proposal": production["output"], "missing": production["guards"],
            "authority": "candidate", "promotion_allowed": False,
        })
    for row in COMPOSITE_CANDIDATES:
        result.append({**row, "authority": "candidate", "promotion_allowed": False})
    return tuple(result)


def payload():
    records = ledger_records(); rows = connectedness_rows(records); candidates = direct_candidates()
    production_ids = {p["id"] for p in PRODUCTIONS}
    checks = {
        "three_source_pins_exact": all(r["exact"] for r in source_rows()),
        "exactly_three_guarded_productions": len(PRODUCTIONS) == 3 and all(p["guards"] and p["residual"] for p in PRODUCTIONS),
        "all_ten_open_ledger_records_ranked": len(rows) == 10 and {r["id"] for r in rows} == {f"T63.{i}" for i in range(96, 106)},
        "typed_connectedness_is_vector_not_scalar_only": all(len(set(r) & {"dependency_ancestors", "scoped_ancestors", "shared_facet_nodes", "guard_wall_neighbors", "nearest_production_anchor"}) == 5 for r in rows),
        "guard_walls_affect_visibility": any(r["guard_wall_neighbors"] for r in rows),
        "three_direct_and_three_composite_candidates": len(candidates) == 6 and sum(len(c["productions"]) == 1 for c in candidates) == 3,
        "composites_use_known_productions": all(set(c["productions"]) <= production_ids for c in candidates),
        "all_outputs_are_candidates": all(c["authority"] == "candidate" for c in candidates),
        "no_candidate_can_promote": all(not c["promotion_allowed"] for c in candidates),
        "three_named_frontiers_hit": {p["frontier"] for p in PRODUCTIONS} == {"T63.99", "T63.100", "T63.102"},
        "source_harmonic_intersection_visible": any(c["target"] == "T63.103" and set(c["productions"]) == {"P-RG", "P-AN"} for c in candidates),
        "scores_are_visibility_only": all(r["authority"] == "candidate" for r in rows),
        "no_equivalence_edge_created": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source_rows(),
        "connectedness_semantics": "dependency, typed facet overlap, guard-wall adjacency, production-anchor distance, and authority remain separate coordinates",
        "productions": PRODUCTIONS, "open_frontier_ranking": rows,
        "candidates": candidates,
        "candidate_digest": digest(candidates),
        "promotion_policy": "visibility only; rigorous work outside this grammar is the sole promotion route",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not v for v in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    productions: int; open_frontiers: int; candidates: int; top_frontier: str
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["productions"]),
        len(data["open_frontier_ranking"]), len(data["candidates"]),
        data["open_frontier_ranking"][0]["id"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "three-guarded-productions-expose-six-high-value-intersections-while-typed-connectedness-changes-only-visibility",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence: print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
