"""Work 480: read-only verification of the one Work2 incidence emission.

This module never imports or calls a Work2 builder.  It consumes the canonical
JSON archive and its provenance sidecar, checks the pinned byte stream and
semantic seal independently, and reconstructs the finite graph profile from
the rows themselves.  All later works depend on this archive, not on replay.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work480-frozen-work2-incidence-emission/v1"
EXPECTED_REPORT_DIGEST = "dbf04a25f41b43315575a936e87320e879f66845fe4f494bdac74df0c752217f"
WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
WORK2_TREE = "c0ff58a3ba68d5acb38e5d1122e122983a31ed61"
ARCHIVE_DIGEST = "c14b727dd567b1c3d7251481a3fecc25f66fae56c35b807caf9c1553c9870dbb"
ARCHIVE_FILE_SHA256 = "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"
ARCHIVE_BYTES = 9_196_940
PROVENANCE_FILE_SHA256 = "b383b01f296fc3ae194e0475d6c103e9065305dcca371d3ad235b3309be1db6b"
CERTIFICATE_DIGESTS = {
    "work48": "f5414dc2a53c4972c0ab276ec21aff2d5f5ff0c7d77085b614e21d0838171cdd",
    "work49": "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1",
    "work50": "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b",
}
STREAM_DIGESTS = {
    "work48_history": "a773655b8c148de8b63e6c89b8bed064a830fded852389cec926564b153e02e7",
    "work49_graph": "d944dbcc5023971e1c1f9996b6fadd7fbcf9e93ab86f982f344c089fa6049b74",
    "work49_slides": "ac005131c03f2f9cbe2f59dd1b040a1bb3378c38b460c1e4756c20fb05e665eb",
    "work49_transports": "e1cb4d65b871358c83d928b802bdb0b33aa972339d8cf7114600f8c5320f1ecb",
    "work50_alternate_slides": "eaf5240fc08f2728461a4d7ef05003b5da9e689cda36f82cf0081202b7099d87",
    "work50_connectors": "41fe29641e013e68628f56c2c366eedae36d290184431e1fdff96fe8a245d467",
    "work50_schemas": "ada744f4d6e51c7264ba5b4abcf6e88fb1bbf89624e2440d18395da9ae97cac2",
}
SOURCE_PINS = (
    ("work-479.md", "df57a937477522688e14119838499b6b001e183e4d51c5c392515ec725d98d05"),
    ("apoly/work2_incidence_archive.py", "2dfb1117aac6baf24968f59e0cf11492041c79e30d0e0b089958726e25d9eb71"),
    ("apoly/emit_frozen_work2_incidence.py", "8e4773579a68c787fcb6d59b5eab0e853946c6f9d59a773b808aae65bed188a7"),
    ("evidence/work2-history-incidence-v1.json", ARCHIVE_FILE_SHA256),
    ("evidence/work2-history-incidence-v1.provenance.json", PROVENANCE_FILE_SHA256),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _canonical_bytes(value):
    return json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")


def _digest(value):
    return hashlib.sha256(_canonical_bytes(value)).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _components(vertices, edges):
    parent = {row["index"]: row["index"] for row in vertices}

    def find(index):
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    for edge in edges:
        left, right = find(edge["source"]), find(edge["target"])
        if left != right:
            parent[max(left, right)] = min(left, right)
    return len({find(index) for index in parent})


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    source_commit: str
    source_tree: str
    archive_digest: str
    archive_file_sha256: str
    archive_bytes: int
    certificate_digests: tuple[tuple[str, str], ...]
    stream_digests: tuple[tuple[str, str], ...]
    generation_profile: tuple[tuple[int, int], ...]
    family_profile: tuple[tuple[str, int], ...]
    edge_profile: tuple[tuple[str, int], ...]
    vertex_count: int
    edge_count: int
    component_count: int
    cycle_rank: int
    residual_count: int
    frontier_count: int
    audit_counts: tuple[tuple[str, int], ...]
    byte_stream_pinned: bool
    semantic_seal_valid: bool
    canonical_serialization: bool
    provenance_pinned: bool
    exact_indices: bool
    strict_generation: bool
    no_dangling_incidence: bool
    frontier_partition_exact: bool
    audit_joins_exact: bool
    forest_identity: bool
    successful_builder_executions: int
    recurring_replay_required: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive_path = _root() / "evidence/work2-history-incidence-v1.json"
    provenance_path = _root() / "evidence/work2-history-incidence-v1.provenance.json"
    archive_raw = archive_path.read_bytes()
    provenance_raw = provenance_path.read_bytes()
    archive = json.loads(archive_raw)
    provenance = json.loads(provenance_raw)

    unsealed = dict(archive)
    unsealed.pop("archive_digest", None)
    semantic_seal = archive.get("archive_digest") == _digest(unsealed)
    canonical_serialization = archive_raw == (
        json.dumps(archive, sort_keys=True, indent=2, ensure_ascii=True).encode("ascii")
        + b"\n"
    )
    vertices = archive.get("vertices", ())
    edges = archive.get("edges", ())
    residual = archive.get("residual_rows", ())
    vertex_by_index = {row["index"]: row for row in vertices}
    exact_indices = (
        len(vertex_by_index) == len(vertices)
        and set(vertex_by_index) == set(range(len(vertices)))
        and {row["index"] for row in edges} == set(range(len(edges)))
    )
    no_dangling = all(
        row["source"] in vertex_by_index and row["target"] in vertex_by_index
        for row in edges
    )
    strict = no_dangling and all(
        vertex_by_index[row["target"]]["generation"]
        < vertex_by_index[row["source"]]["generation"]
        for row in edges
    )
    compatible_sources = {
        row["source"] for row in edges if row["kind"] == "compatible-choice"
    }
    residual_sources = {row["source"] for row in residual}
    frontier = compatible_sources | residual_sources
    frontier_exact = (
        len(compatible_sources) == 436 and len(residual_sources) == 157
        and not compatible_sources & residual_sources and len(frontier) == 593
        and all(vertex_by_index[index]["generation"] == 2 for index in frontier)
    )
    audit = archive.get("audit", {})
    audit_counts = tuple(sorted((key, len(value)) for key, value in audit.items()))
    history = {row["index"]: row for row in audit.get("history_witnesses", ())}
    transports = {row["index"]: row for row in audit.get("transport_witnesses", ())}
    connectors = {row["index"]: row for row in audit.get("connector_witnesses", ())}
    audit_joins = (
        len(history) == 900 and len(transports) == 593 and len(connectors) == 436
        and all(history[row["index"]]["digest"] == row["witness_digest"]
                for row in vertices)
        and all(
            edge["kind"] != "compatible-choice"
            or (
                transports[edge["transport_index"]]["digest"]
                == edge["transport_digest"]
                and connectors[edge["connector_index"]]["digest"]
                == edge["connector_digest"]
                and history[edge["source"]]["digest"] == edge["history_digest"]
            )
            for edge in edges
        )
        and all(transports[row["transport_index"]]["digest"]
                == row["transport_digest"] for row in residual)
    )
    components = _components(vertices, edges) if no_dangling else -1
    cycle_rank = len(edges) - len(vertices) + components
    generation_profile = tuple(sorted(Counter(
        row["generation"] for row in vertices).items()))
    family_profile = tuple(sorted(Counter(row["family"] for row in vertices).items()))
    edge_profile = tuple(sorted(Counter(row["kind"] for row in edges).items()))

    byte_stream_pinned = (
        len(archive_raw) == ARCHIVE_BYTES
        and hashlib.sha256(archive_raw).hexdigest() == ARCHIVE_FILE_SHA256
    )
    provenance_pinned = (
        hashlib.sha256(provenance_raw).hexdigest() == PROVENANCE_FILE_SHA256
        and provenance.get("format_version") == "work2-history-incidence-emission/v1"
        and provenance.get("source_commit") == WORK2_TIP
        and provenance.get("source_tree") == WORK2_TREE
        and provenance.get("certificate_digests") == CERTIFICATE_DIGESTS
        and provenance.get("archive_digest") == ARCHIVE_DIGEST
        and provenance.get("archive_file_sha256") == ARCHIVE_FILE_SHA256
        and provenance.get("archive_bytes") == ARCHIVE_BYTES
        and provenance.get("successful_builder_executions") == 1
        and provenance.get("recurring_replay_required") is False
    )
    checks = (
        byte_stream_pinned, semantic_seal, canonical_serialization, provenance_pinned,
        archive.get("format_version") == "work2-history-incidence/v1",
        archive.get("source_commit") == WORK2_TIP,
        archive.get("certificate_digests") == CERTIFICATE_DIGESTS,
        archive.get("stream_digests") == STREAM_DIGESTS,
        archive.get("archive_digest") == ARCHIVE_DIGEST,
        exact_indices, strict, no_dangling, frontier_exact, audit_joins,
        generation_profile == ((0, 19), (1, 225), (2, 656)),
        edge_profile == (("compatible-choice", 436), ("disjoint-erasure", 72)),
        len(vertices) == 900, len(edges) == 508, len(residual) == 157,
        components == 392, cycle_rank == 0,
        audit_counts == (
            ("connector_witnesses", 436), ("history_witnesses", 900),
            ("transport_witnesses", 593), ("work49_schemas", 44),
            ("work49_slides", 59), ("work50_alternate_slides", 7),
            ("work50_schemas", 16),
        ),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, WORK2_TIP, WORK2_TREE, ARCHIVE_DIGEST,
        ARCHIVE_FILE_SHA256, ARCHIVE_BYTES, tuple(sorted(CERTIFICATE_DIGESTS.items())),
        tuple(sorted(STREAM_DIGESTS.items())), generation_profile, family_profile,
        edge_profile, len(vertices), len(edges), components, cycle_rank, len(residual),
        len(frontier), audit_counts, byte_stream_pinned, semantic_seal,
        canonical_serialization, provenance_pinned, exact_indices, strict,
        no_dangling, frontier_exact, audit_joins, cycle_rank == 0,
        provenance.get("successful_builder_executions", -1),
        provenance.get("recurring_replay_required", True),
        sum(not check for check in checks),
        "one-pinned-work2-build-now-survives-byte-semantic-provenance-incidence-frontier-and-audit-join-validation-as-a-nine-megabyte-900-vertex-508-edge-392-component-cycle-rank-zero-archive-with-593-generation-two-frontier-rows-split-into-436-closed-choice-connectors-and-157-preserved-side-misses-and-all-future-work-is-read-only",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.byte_stream_pinned and report.semantic_seal_valid
        and report.canonical_serialization and report.provenance_pinned
        and report.exact_indices and report.strict_generation
        and report.no_dangling_incidence and report.frontier_partition_exact
        and report.audit_joins_exact and report.forest_identity
        and report.successful_builder_executions == 1
        and not report.recurring_replay_required
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 480 frozen Work2 incidence emission")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
