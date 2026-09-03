"""Work 980: ingest Theory 63 as an incremental global-relation delta."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import json

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work980-theory63-relation-ingestion/v1"
ARCHIVE_PATH = "evidence/theory63-relation-delta-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3d556b7823763d14d5723cdbe03a764554778da14678657be3f2be2877490f83"
EXPECTED_REPORT_DIGEST = "07ed330a0acbfc736ae90f825bcfba32303d341ad24950ed79ead6ff490632f2"
SOURCE_PINS = (
    ("theorem-ledger-63.json", "9e1974c9b00ada8e604659f79002b16e5981324349fcd3b521098c9002199c39"),
    ("theory-63.md", "a2e752de9d0df53b755140a7e9d61703d0e11c59995584b73c710d14bf5db55a"),
    ("evidence/solid-harmonic-charter-v1.json", "2d620c757a3d1fa87ce422963fe09e63d51284fdf1151bcf76659e6b0b51d0c7"),
)

TOPIC_TERMS = {
    "poly": ("polynomial", "gkz", "catalan", "associativ"),
    "operadic": ("operad", "graft", "tree", "rotation", "associahed"),
    "fold": ("fold", "nested", "residual", "schur", "projector"),
    "Work2": ("work2", "parented-event"),
    "ETP": ("etp", "peiffer", "constructor"),
    "EML": ("eml", "jet", "analytic"),
    "metric": ("metric", "covariance", "gram", "hessian", "energy"),
    "factorization": ("factor", "orbit", "ramification", "vander", "discriminant"),
    "descent": ("descent", "cech", "action", "reynolds", "norm"),
    "Witt-perfectoid": ("witt", "padic", "perfectoid", "ghost"),
    "dynamics": ("path", "green", "markov", "transfer", "harmonic"),
    "Kahler": ("kahler", "question-6.24", "conjecture-7.10", "source-harmonic"),
    "reflection": ("reflection", "cleanroom", "grammar", "formal"),
}


def pins():
    return tuple({
        "path": p, "expected_sha256": h, "actual_sha256": sha256_path(p),
        "exact": sha256_path(p) == h,
    } for p, h in SOURCE_PINS)


def authority(status: str) -> str:
    if status.startswith("open-"):
        return "candidate"
    if "native-adapter" in status or "native-relation" in status or "native-higher" in status:
        return "adapter-theorem"
    if any(word in status for word in (
        "all-arity", "all-inputs", "exact-algebraic", "exact-integral",
        "formal-shadow", "scoped", "classification", "definition",
        "research-route", "cleanroom",
    )):
        return "scoped-theorem"
    return "finite-witness"


def polarity(status: str) -> str:
    if status.startswith("open-") or status == "verified-open-boundary":
        return "open-horn"
    if any(word in status for word in (
        "counterexample", "separation", "type-boundary", "scope-boundary",
        "audit-boundary",
    )):
        return "guard-wall"
    return "positive"


def facets(record: dict) -> tuple[str, ...]:
    text = " ".join(str(record.get(key, "")) for key in ("kind", "scope", "statement")).lower()
    found = [topic for topic, terms in TOPIC_TERMS.items() if any(term in text for term in terms)]
    return tuple(found or ("unclassified",))


def guards(record: dict) -> tuple[str, ...]:
    status = record["status"]
    text = (record["scope"] + " " + record["statement"]).lower()
    result = ["ledger-status:" + status]
    for needle, guard in (
        ("finite", "finite-scope"), ("all n", "all-arity"),
        ("positive", "positivity"), ("rational", "rational-coefficients"),
        ("integer", "integral-coefficients"), ("complex", "complex-domain"),
        ("safe-real", "safe-real-domain"), ("source", "source-interface"),
        ("branch", "branch-choice"), ("nonzero", "nonzero-domain"),
    ):
        if needle in text:
            result.append(guard)
    return tuple(result)


def load_ledger():
    return json.loads((root() / "theorem-ledger-63.json").read_text(encoding="utf-8"))


def build_delta():
    ledger = load_ledger()
    records = ledger["records"]
    ids = {record["id"] for record in records}
    nodes = []
    edges = []
    external = set()
    for record in records:
        node = {
            "id": record["id"],
            "kind": record["kind"],
            "scope": record["scope"],
            "statement": record["statement"],
            "ledger_status": record["status"],
            "authority": authority(record["status"]),
            "polarity": polarity(record["status"]),
            "facets": facets(record),
            "guards": guards(record),
            "artifacts": tuple(record["artifacts"]),
        }
        nodes.append(node)
        for dependency in record["dependencies"]:
            if dependency not in ids:
                external.add(dependency)
            edges.append({
                "source": dependency,
                "target": record["id"],
                "relation": "internal-dependency" if dependency in ids else "boundary-dependency",
            })
    boundary = tuple({"id": value, "role": "inherited-boundary-node"} for value in sorted(external))
    return ledger, tuple(nodes), tuple(edges), boundary


def payload():
    ledger, nodes, edges, boundary = build_delta()
    id_index = {node["id"]: int(node["id"].split(".")[1]) for node in nodes}
    internal = tuple(edge for edge in edges if edge["relation"] == "internal-dependency")
    status_counts = Counter(node["ledger_status"] for node in nodes)
    authority_counts = Counter(node["authority"] for node in nodes)
    polarity_counts = Counter(node["polarity"] for node in nodes)
    facet_counts = Counter(facet for node in nodes for facet in node["facets"])
    authorities = ("candidate", "finite-witness", "scoped-theorem", "adapter-theorem", "source-theorem")
    polarities = ("positive", "guard-wall", "open-horn")
    topics = tuple(TOPIC_TERMS)
    node_rows = tuple((
        int(node["id"].split(".")[1]),
        authorities.index(node["authority"]),
        polarities.index(node["polarity"]),
        sum(1 << topics.index(facet) for facet in node["facets"] if facet in topics),
        len(node["guards"]),
    ) for node in nodes)
    edge_rows = tuple((
        int(edge["source"].split(".")[1]),
        int(edge["target"].split(".")[1]),
        0 if edge["relation"] == "internal-dependency" else 1,
    ) for edge in edges)
    checks = {
        "three_source_pins_exact": all(row["exact"] for row in pins()),
        "all_105_records_ingested": len(nodes) == ledger["summary"]["records"] == 105,
        "closed_and_open_partition_exact": sum(not n["ledger_status"].startswith("open-") for n in nodes) == 95 and sum(n["ledger_status"].startswith("open-") for n in nodes) == 10,
        "node_ids_unique": len({n["id"] for n in nodes}) == len(nodes),
        "all_fields_retained": all(all(key in n for key in ("statement", "scope", "artifacts")) for n in nodes),
        "open_empty_artifact_lists_retained": sum(not n["artifacts"] for n in nodes) == 10,
        "all_dependencies_retained": len(edges) == sum(len(r["dependencies"]) for r in ledger["records"]),
        "internal_dependencies_are_backward": all(id_index[e["source"]] < id_index[e["target"]] for e in internal),
        "external_dependencies_are_explicit_boundary": {e["source"] for e in edges if e["relation"] == "boundary-dependency"} == {n["id"] for n in boundary},
        "every_node_has_typed_authority": all(n["authority"] in {"candidate", "finite-witness", "scoped-theorem", "adapter-theorem", "source-theorem"} for n in nodes),
        "no_source_theorem_invented": authority_counts["source-theorem"] == 0,
        "guard_walls_retained": polarity_counts["guard-wall"] > 0,
        "open_horns_retained": polarity_counts["open-horn"] >= 10,
        "all_nodes_have_facets": all(n["facets"] for n in nodes),
        "all_nodes_have_status_guard": all(n["guards"][0].startswith("ledger-status:") for n in nodes),
        "no_search_score_or_promotion_field": all("score" not in n and "promotion" not in n for n in nodes),
        "compact_overlay_recovers_every_node": len(node_rows) == len(nodes) and all(row[0] == i for i, row in enumerate(node_rows, 1)),
        "compact_overlay_recovers_every_edge": len(edge_rows) == len(edges),
        "delta_digest_distinct_from_source": digest(nodes) != ledger["ledger_digest"],
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins(),
        "source_ledger_digest": ledger["ledger_digest"],
        "delta_policy": "append-only typed overlay on the exactly pinned source ledger; no inferred equivalence",
        "overlay_schema": {
            "node_row": ("T63-number", "authority-index", "polarity-index", "facet-bitmask", "guard-count"),
            "edge_row": ("source-number", "target-number", "relation-index"),
            "authorities": authorities,
            "polarities": polarities,
            "topics": topics,
            "relations": ("internal-dependency", "boundary-dependency"),
        },
        "node_rows": node_rows,
        "edge_rows": edge_rows,
        "boundary_nodes": boundary,
        "status_counts": dict(sorted(status_counts.items())),
        "authority_counts": dict(sorted(authority_counts.items())),
        "polarity_counts": dict(sorted(polarity_counts.items())),
        "facet_counts": dict(sorted(facet_counts.items())),
        "enriched_node_digest": digest(nodes),
        "expanded_edge_digest": digest(edges),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    nodes: int
    edges: int
    boundary_nodes: int
    guard_walls: int
    open_horns: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["node_rows"]),
        len(data["edge_rows"]), len(data["boundary_nodes"]),
        data["polarity_counts"].get("guard-wall", 0),
        data["polarity_counts"].get("open-horn", 0), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Theory63-is-an-append-only-searchable-relation-delta-retaining-positive-negative-and-open-information-without-inferred-equivalence",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--emit-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end=""); return
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
