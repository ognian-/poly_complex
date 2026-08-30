"""Work 479: canonical Work2 history-incidence archive contract.

The transformer accepts already-built Work2-48/49/50 certificate objects by
duck typing.  It performs no old computation itself.  A synthetic certificate
chain exercises the exact joins, semantic core, full audit payload, canonical
digest, writer and consumer before the one authorized frozen build.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, is_dataclass, replace
import hashlib
import json
from pathlib import Path
import tempfile


IDENTIFIER = "Coh_poly/work479-work2-incidence-archive/v1"
EXPECTED_REPORT_DIGEST = "f26f3af7ebd63e4826606559b2112a084070808244844a5a4cc89e9cbbac7158"
FORMAT_VERSION = "work2-history-incidence/v1"
WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
EXPECTED_WORK2_DIGESTS = {
    "work48": "f5414dc2a53c4972c0ab276ec21aff2d5f5ff0c7d77085b614e21d0838171cdd",
    "work49": "a77c40421c6ed4c4dfe0374506beafabb4d429601847b2c2788842712ae25cd1",
    "work50": "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b",
}
SOURCE_PINS = (
    ("work-478.md", "856b4c6db657d889e2c965ef8193b4675c6995bc497d5798348d9d54b015aef8"),
    ("apoly/work2_twisted_descent_charter.py", "6e83f1959f9ea70b3e733b319278c29e95410da640655062f7bd76bde7f300f9"),
    ("work-473.md", "2b405b28a3f6e85e20345aed316f1f8079677ca676d33cedc5c8de2258cd070d"),
    ("apoly/work2_history_descent_contract.py", "5db21013dbc0db7725f2deda37c587be4e04aaf5f037f540ce636ff728f1f0be"),
)


def _canonical(value):
    if is_dataclass(value):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(
            value.items(), key=lambda row: str(row[0]))}
    return value


def canonical_bytes(value):
    return json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")


def _digest(value):
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _row_dict(row):
    if is_dataclass(row):
        return _canonical(row)
    if hasattr(row, "__dict__"):
        return _canonical(vars(row))
    raise TypeError("archive rows must expose named fields")


@dataclass(frozen=True, slots=True)
class ExpectedProfile:
    vertices: int
    disjoint_edges: int
    compatible_edges: int
    residual_rows: int
    components: int


WORK2_PROFILE = ExpectedProfile(900, 72, 436, 157, 392)
SYNTHETIC_PROFILE = ExpectedProfile(7, 2, 2, 1, 3)


def _components(vertex_indices, edges):
    parent = {index: index for index in vertex_indices}

    def find(index):
        while parent[index] != index:
            parent[index] = parent[parent[index]]
            index = parent[index]
        return index

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[max(left, right)] = min(left, right)

    for row in edges:
        union(row["source"], row["target"])
    return len({find(index) for index in vertex_indices})


def archive_from_certificates(work48, work49, work50, source_commit,
                              include_audit=True):
    history = tuple(work48.history_witnesses)
    transports = tuple(work49.transports)
    connectors = tuple(work50.connectors)
    vertices = tuple({
        "index": row.index,
        "generation": row.generation,
        "family": row.family,
        "raw_pair_multiplicity": row.raw_pair_multiplicity,
        "initial_germ_digest": row.initial_germ_digest,
        "reduced_generation": row.reduced_generation,
        "reduced_germ_digest": row.reduced_germ_digest,
        "witness_digest": row.digest,
    } for row in history)

    by_initial = {}
    for row in history:
        key = (row.generation, row.initial_germ_digest)
        if key in by_initial:
            raise ValueError("history registry key is not unique")
        by_initial[key] = row

    edges = []
    for row in history:
        if row.reduced_generation >= row.generation:
            continue
        target = by_initial.get((row.reduced_generation, row.reduced_germ_digest))
        if target is None:
            raise ValueError("a reduced history target is absent")
        edges.append({
            "index": len(edges), "source": row.index, "target": target.index,
            "kind": "disjoint-erasure", "history_witness_index": row.index,
            "parent_witness_index": target.index,
            "transport_index": None, "connector_index": None,
            "schema_key": None, "history_digest": row.digest,
            "transport_digest": None, "connector_digest": None,
        })

    transport_by_history = {}
    for row in transports:
        if row.history_witness_index in transport_by_history:
            raise ValueError("transport history index is not unique")
        transport_by_history[row.history_witness_index] = row

    connector_histories = set()
    for connector in connectors:
        history_index = connector.history_witness_index
        if history_index in connector_histories:
            raise ValueError("connector history index is not unique")
        connector_histories.add(history_index)
        transport = transport_by_history.get(history_index)
        if transport is None or transport.parent_witness_index is None:
            raise ValueError("connector lacks its parent transport")
        if transport.side_status != "productive":
            raise ValueError("connector joined a nonproductive transport")
        if not connector.closes or not connector.graph_edge_retained:
            raise ValueError("an unproved connector was offered as an edge")
        edges.append({
            "index": len(edges), "source": history_index,
            "target": transport.parent_witness_index,
            "kind": "compatible-choice",
            "history_witness_index": history_index,
            "parent_witness_index": transport.parent_witness_index,
            "transport_index": transport.index,
            "connector_index": connector.index,
            "schema_key": _canonical(connector.schema_key),
            "history_digest": history[history_index].digest,
            "transport_digest": transport.digest,
            "connector_digest": connector.digest,
        })

    residual = tuple({
        "source": row.history_witness_index,
        "transport_index": row.index,
        "side_status": row.side_status,
        "critical_shape": row.critical_shape,
        "critical_schema_key": _canonical(row.critical_schema_key),
        "transport_digest": row.digest,
    } for row in transports if row.history_witness_index not in connector_histories)

    counts = {
        "vertices": len(vertices),
        "disjoint_edges": sum(row["kind"] == "disjoint-erasure" for row in edges),
        "compatible_edges": sum(row["kind"] == "compatible-choice" for row in edges),
        "residual_rows": len(residual),
        "components": _components(tuple(row["index"] for row in vertices), edges),
        "generation_profile": tuple(sorted(Counter(
            row["generation"] for row in vertices).items())),
        "edge_generation_profile": tuple(sorted(Counter(
            (vertices[row["source"]]["generation"],
             vertices[row["target"]]["generation"], row["kind"])
            for row in edges
        ).items())),
    }
    audit = None
    if include_audit:
        audit = {
            "history_witnesses": tuple(_row_dict(row) for row in history),
            "transport_witnesses": tuple(_row_dict(row) for row in transports),
            "connector_witnesses": tuple(_row_dict(row) for row in connectors),
            "work49_slides": tuple(_row_dict(row) for row in work49.slides),
            "work49_schemas": tuple(_row_dict(row) for row in work49.critical_schemas),
            "work50_alternate_slides": tuple(_row_dict(row) for row in work50.alternate_slides),
            "work50_schemas": tuple(_row_dict(row) for row in work50.schemas),
        }
    payload = {
        "format_version": FORMAT_VERSION,
        "source_commit": source_commit,
        "certificate_digests": {
            "work48": work48.digest, "work49": work49.digest,
            "work50": work50.digest,
        },
        "stream_digests": {
            "work48_history": work48.history_stream_digest,
            "work49_slides": work49.slide_stream_digest,
            "work49_transports": work49.transport_stream_digest,
            "work49_graph": work49.graph_stream_digest,
            "work50_alternate_slides": work50.alternate_slide_stream_digest,
            "work50_connectors": work50.connector_stream_digest,
            "work50_schemas": work50.schema_stream_digest,
        },
        "counts": counts,
        "vertices": vertices,
        "edges": tuple(edges),
        "residual_rows": residual,
        "audit": audit,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def validate_archive(archive, profile, require_work2_pins=False,
                     require_audit=True):
    failures = []
    digest = archive.get("archive_digest", "")
    unsealed = dict(archive)
    unsealed.pop("archive_digest", None)
    if digest != _digest(unsealed):
        failures.append("archive-digest")
    if archive.get("format_version") != FORMAT_VERSION:
        failures.append("format-version")
    if require_work2_pins and (
            archive.get("source_commit") != WORK2_TIP
            or archive.get("certificate_digests") != EXPECTED_WORK2_DIGESTS):
        failures.append("work2-pins")
    vertices = archive.get("vertices", ())
    edges = archive.get("edges", ())
    residual = archive.get("residual_rows", ())
    vertex_by_index = {row["index"]: row for row in vertices}
    if len(vertex_by_index) != len(vertices):
        failures.append("duplicate-vertex")
    if set(vertex_by_index) != set(range(len(vertices))):
        failures.append("vertex-index-range")
    if len({row["index"] for row in edges}) != len(edges):
        failures.append("duplicate-edge")
    if any(row["source"] not in vertex_by_index or row["target"] not in vertex_by_index
           for row in edges):
        failures.append("dangling-edge")
    if any(vertex_by_index[row["target"]]["generation"] >=
           vertex_by_index[row["source"]]["generation"] for row in edges
           if row["source"] in vertex_by_index and row["target"] in vertex_by_index):
        failures.append("generation-not-strict")
    edge_profile = Counter(row["kind"] for row in edges)
    expected_counts = {
        "vertices": profile.vertices,
        "disjoint_edges": profile.disjoint_edges,
        "compatible_edges": profile.compatible_edges,
        "residual_rows": profile.residual_rows,
        "components": profile.components,
    }
    counts = archive.get("counts", {})
    if any(counts.get(key) != value for key, value in expected_counts.items()):
        failures.append("count-profile")
    if edge_profile != Counter({"disjoint-erasure": profile.disjoint_edges,
                                "compatible-choice": profile.compatible_edges}):
        failures.append("edge-kinds")
    compatible_sources = {row["source"] for row in edges
                          if row["kind"] == "compatible-choice"}
    residual_sources = {row["source"] for row in residual}
    if (len(compatible_sources) != profile.compatible_edges
            or len(residual_sources) != profile.residual_rows
            or compatible_sources & residual_sources):
        failures.append("frontier-partition")
    if any(vertex_by_index[source]["generation"] != 2
           for source in compatible_sources | residual_sources):
        failures.append("frontier-generation")
    if require_audit and not archive.get("audit"):
        failures.append("audit-absent")
    if archive.get("audit"):
        audit = archive["audit"]
        if len(audit.get("history_witnesses", ())) != len(vertices):
            failures.append("audit-history-count")
        transport_digests = {row["index"]: row["digest"]
                             for row in audit.get("transport_witnesses", ())}
        connector_digests = {row["index"]: row["digest"]
                             for row in audit.get("connector_witnesses", ())}
        for edge in edges:
            if edge["kind"] == "compatible-choice":
                if transport_digests.get(edge["transport_index"]) != edge["transport_digest"]:
                    failures.append("transport-join")
                if connector_digests.get(edge["connector_index"]) != edge["connector_digest"]:
                    failures.append("connector-join")
    return tuple(failures)


def write_archive(path, archive):
    path = Path(path)
    path.write_bytes(json.dumps(
        _canonical(archive), sort_keys=True, indent=2, ensure_ascii=True,
    ).encode("ascii") + b"\n")
    return hashlib.sha256(path.read_bytes()).hexdigest()


# Synthetic certificate chain with the same join semantics as Work2.
@dataclass(frozen=True, slots=True)
class HRow:
    index: int; generation: int; family: str; raw_pair_multiplicity: int
    initial_germ_digest: str; reduced_generation: int
    reduced_germ_digest: str; digest: str


@dataclass(frozen=True, slots=True)
class TRow:
    index: int; history_witness_index: int; parent_witness_index: int | None
    side_status: str; critical_shape: str; critical_schema_key: tuple; digest: str


@dataclass(frozen=True, slots=True)
class CRow:
    index: int; history_witness_index: int; schema_key: tuple
    closes: bool; graph_edge_retained: bool; digest: str


@dataclass(frozen=True, slots=True)
class Certificate:
    digest: str
    history_witnesses: tuple = ()
    history_stream_digest: str = ""
    transports: tuple = ()
    slides: tuple = ()
    critical_schemas: tuple = ()
    slide_stream_digest: str = ""
    transport_stream_digest: str = ""
    graph_stream_digest: str = ""
    connectors: tuple = ()
    alternate_slides: tuple = ()
    schemas: tuple = ()
    alternate_slide_stream_digest: str = ""
    connector_stream_digest: str = ""
    schema_stream_digest: str = ""


def _hex(label):
    return hashlib.sha256(label.encode("ascii")).hexdigest()


def synthetic_certificates():
    history = (
        HRow(0, 2, "alpha", 1, _hex("g0"), 2, _hex("g0"), _hex("h0")),
        HRow(1, 2, "beta", 1, _hex("g1"), 2, _hex("g1"), _hex("h1")),
        HRow(2, 2, "residue", 1, _hex("g2"), 2, _hex("g2"), _hex("h2")),
        HRow(3, 2, "strict", 1, _hex("g3"), 1, _hex("g4"), _hex("h3")),
        HRow(4, 1, "parent-a", 1, _hex("g4"), 0, _hex("g6"), _hex("h4")),
        HRow(5, 1, "parent-b", 1, _hex("g5"), 1, _hex("g5"), _hex("h5")),
        HRow(6, 0, "root", 1, _hex("g6"), 0, _hex("g6"), _hex("h6")),
    )
    transports = (
        TRow(0, 0, 4, "productive", "square", ("a",), _hex("t0")),
        TRow(1, 1, 5, "productive", "long", ("b",), _hex("t1")),
        TRow(2, 2, None, "side-miss", "missing", ("c",), _hex("t2")),
    )
    connectors = (
        CRow(0, 0, ("a",), True, True, _hex("c0")),
        CRow(1, 1, ("b",), True, True, _hex("c1")),
    )
    return (
        Certificate(_hex("w48"), history, _hex("history")),
        Certificate(_hex("w49"), transports=transports,
                    slide_stream_digest=_hex("slides"),
                    transport_stream_digest=_hex("transports"),
                    graph_stream_digest=_hex("graph")),
        Certificate(_hex("w50"), connectors=connectors,
                    alternate_slide_stream_digest=_hex("alternate"),
                    connector_stream_digest=_hex("connectors"),
                    schema_stream_digest=_hex("schemas")),
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    format_version: str
    semantic_core_fields: tuple[str, ...]
    audit_payload_fields: tuple[str, ...]
    synthetic_profile: ExpectedProfile
    synthetic_archive_digest: str
    synthetic_archive_valid: bool
    deterministic_rebuild_equal: bool
    canonical_file_roundtrip: bool
    strict_generation_guard: bool
    exact_frontier_partition: bool
    tampered_digest_rejected: bool
    dangling_edge_rejected: bool
    missing_audit_rejected: bool
    old_builder_called: bool
    opaque_pickle_used: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    certificates = synthetic_certificates()
    first = archive_from_certificates(*certificates, _hex("synthetic-commit"))
    second = archive_from_certificates(*certificates, _hex("synthetic-commit"))
    valid = not validate_archive(first, SYNTHETIC_PROFILE)
    tampered = json.loads(json.dumps(_canonical(first)))
    tampered["vertices"][0]["family"] = "tampered"
    dangling = json.loads(json.dumps(_canonical(first)))
    dangling["edges"][0]["target"] = 999
    dangling["archive_digest"] = _digest({key: value for key, value in dangling.items()
                                           if key != "archive_digest"})
    no_audit = json.loads(json.dumps(_canonical(first)))
    no_audit["audit"] = None
    no_audit["archive_digest"] = _digest({key: value for key, value in no_audit.items()
                                           if key != "archive_digest"})
    with tempfile.TemporaryDirectory(prefix="work479-") as directory:
        path = Path(directory) / "archive.json"
        file_sha = write_archive(path, first)
        loaded = json.loads(path.read_text())
        roundtrip = (
            loaded == _canonical(first)
            and file_sha == hashlib.sha256(path.read_bytes()).hexdigest()
            and not validate_archive(loaded, SYNTHETIC_PROFILE)
        )
    checks = (
        valid, first == second, roundtrip,
        first["counts"]["components"] == 3,
        first["counts"]["disjoint_edges"] == 2,
        first["counts"]["compatible_edges"] == 2,
        len(first["residual_rows"]) == 1,
        "archive-digest" in validate_archive(tampered, SYNTHETIC_PROFILE),
        "dangling-edge" in validate_archive(dangling, SYNTHETIC_PROFILE),
        "audit-absent" in validate_archive(no_audit, SYNTHETIC_PROFILE),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, FORMAT_VERSION,
        ("format_version", "source_commit", "certificate_digests",
         "stream_digests", "counts", "vertices", "edges", "residual_rows",
         "archive_digest"),
        ("history_witnesses", "transport_witnesses", "connector_witnesses",
         "work49_slides", "work49_schemas", "work50_alternate_slides",
         "work50_schemas"),
        SYNTHETIC_PROFILE, first["archive_digest"], valid, first == second,
        roundtrip,
        all(first["vertices"][row["target"]]["generation"] <
            first["vertices"][row["source"]]["generation"]
            for row in first["edges"]),
        ({row["source"] for row in first["edges"]
          if row["kind"] == "compatible-choice"}
         | {row["source"] for row in first["residual_rows"]}) == {0, 1, 2},
        "archive-digest" in validate_archive(tampered, SYNTHETIC_PROFILE),
        "dangling-edge" in validate_archive(dangling, SYNTHETIC_PROFILE),
        "audit-absent" in validate_archive(no_audit, SYNTHETIC_PROFILE),
        False, False, sum(not check for check in checks),
        "a-deterministic-canonical-json-transform-now-joins-history-transport-and-connector-certificates-into-a-nine-field-semantic-archive-with-complete-named-audit-payload-strict-generation-frontier-and-provenance-validation-and-rejects-tampering-dangling-incidence-and-missing-audit-before-any-frozen-work2-builder-is-called",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.synthetic_archive_valid and report.deterministic_rebuild_equal
        and report.canonical_file_roundtrip
        and report.strict_generation_guard and report.exact_frontier_partition
        and report.tampered_digest_rejected and report.dangling_edge_rejected
        and report.missing_audit_rejected and not report.old_builder_called
        and not report.opaque_pickle_used
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 479 Work2 incidence archive")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
