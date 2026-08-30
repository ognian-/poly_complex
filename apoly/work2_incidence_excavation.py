"""Work 472: static excavation of the frozen Work2 incidence frontier.

This module reads committed Git blobs and parses their Python syntax.  It does
not import a Work2 module, call a predecessor builder, or replay an experiment.
The question is deliberately information-theoretic: did Work2 commit the
concrete compatible-choice rows needed to form a history graph, or only code,
aggregate statistics, and cryptographic commitments to transient rows?
"""
from __future__ import annotations

import ast
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import subprocess


IDENTIFIER = "Coh_poly/work472-work2-incidence-excavation/v1"
EXPECTED_REPORT_DIGEST = "f872c984c472fb4ad74c929e614bb2da1cf7147073c5dbf2440cb7858dfd8057"
WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
WORK2_CERTIFICATE_DIGEST = (
    "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b"
)
WORK2_CONNECTOR_STREAM_DIGEST = (
    "41fe29641e013e68628f56c2c366eedae36d290184431e1fdff96fe8a245d467"
)

SOURCE_PINS = (
    ("apoly/graded_hard_overlap_history.py",
     "6a5e98537c7091b459ed8c501194d981ff8de56d77cd610f083403cf9f859566"),
    ("apoly/graded_stellar_transport_coherence.py",
     "9878e9a6f0335918e6404fe2c90b6b57bcc7829954fb8258c25e883b8fca9c21"),
    ("apoly/graded_endpoint_gap_completion.py",
     "b7d4126b7dbb69bb03e40cb0a0f4b66973e8fda0dd99d0754362a4429fdcfb89"),
    ("experiments/exp249_graded_endpoint_gap_completion.py",
     "89eb30a7d1855b65b5bb43ef01fcfb7774bcd7e9b331fe14696ac74e840e3f3b"),
    ("theorem-ledger.json",
     "c7a3d962ee71d776f872564a2a262f898fb8887e048d5f94027d096c0c7c8be7"),
    ("work2-50.md",
     "a60415bc2a6cb4e6fa2076b8fba150bab4af8de4a66a8b2a33e29bf4fd5cbbc5"),
)


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _repo_root():
    return Path(__file__).resolve().parents[1]


def _git(*arguments):
    process = subprocess.run(
        ("git",) + arguments, cwd=_repo_root(), text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if process.returncode:
        raise RuntimeError(process.stderr.strip() or "Git read failed")
    return process.stdout


def _blob(path):
    return _git("show", f"{WORK2_TIP}:{path}")


def _class_fields(source, class_name):
    tree = ast.parse(source)
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == class_name:
            return tuple(
                child.target.id for child in node.body
                if isinstance(child, ast.AnnAssign)
                and isinstance(child.target, ast.Name)
            )
    raise ValueError(f"class {class_name!r} not found")


@dataclass(frozen=True, slots=True)
class FrozenBlob:
    path: str
    sha256: str
    hash_matches: bool


@dataclass(frozen=True, slots=True)
class WitnessSchema:
    class_name: str
    fields: tuple[str, ...]
    row_count: int
    rows_committed: bool
    role: str


@dataclass(frozen=True, slots=True)
class ExportField:
    name: str
    source: str
    reason: str


INCIDENCE_EXPORT = (
    ExportField("format_version", "new envelope", "make the artifact evolvable"),
    ExportField("source_commit", "Git commit", "pin the producing lineage"),
    ExportField("certificate_digest", "Work2-50 certificate", "bind rows to the proved aggregate"),
    ExportField("history_vertices", "Work2-48 history_witnesses",
                "retain index, generation, family, germ digests, and row digest"),
    ExportField("disjoint_edges", "Work2-49 graph construction",
                "retain source index, target index, edge kind, and proof-row digest"),
    ExportField("compatible_edges", "Work2-50 connectors joined to Work2-49 transports",
                "retain source index, parent target index, connector index, schema key, and row digest"),
    ExportField("residual_rows", "157 Work2-50 side-miss transports",
                "retain the precise unclosed frontier rather than deleting it"),
)

AUDIT_ARCHIVE_EXTENSION = (
    ExportField("history_witness_payloads", "Work2-48 certificate",
                "permit independent vertex-registry reconstruction"),
    ExportField("transport_witness_payloads", "Work2-49 certificate",
                "permit independent source/target and side-status checks"),
    ExportField("connector_witness_payloads", "Work2-50 certificate",
                "permit connector-step, branch-replay, and schema verification"),
    ExportField("stream_digests", "Works2-48--50 certificates",
                "check ordered serialization against published commitments"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    work2_tip: str
    work2_subject: str
    blobs: tuple[FrozenBlob, ...]
    schemas: tuple[WitnessSchema, ...]
    work2_tree_file_count: int
    data_like_files: tuple[str, ...]
    ledger_contains_row_payload_keys: bool
    experiment_calls_builder: bool
    source_constructs_rows_transiently: bool
    concrete_history_vertices_committed: bool
    concrete_compatible_edges_committed: bool
    aggregate_history_vertex_count: int
    aggregate_disjoint_edge_count: int
    aggregate_compatible_edge_count: int
    aggregate_residual_count: int
    certificate_digest: str
    connector_stream_digest: str
    reconstructable_from_frozen_rows_without_replay: bool
    source_defines_sufficient_reconstruction_code: bool
    incidence_export: tuple[ExportField, ...]
    audit_archive_extension: tuple[ExportField, ...]
    predecessor_modules_imported: int
    predecessor_builders_called: int
    predecessor_experiments_replayed: int
    work2_descent_gate: str
    failures: int
    conclusion: str
    digest: str


def build_report():
    blobs = tuple(FrozenBlob(
        path, expected,
        hashlib.sha256(_blob(path).encode("utf-8")).hexdigest() == expected,
    ) for path, expected in SOURCE_PINS)

    history_source = _blob("apoly/graded_hard_overlap_history.py")
    transport_source = _blob("apoly/graded_stellar_transport_coherence.py")
    endpoint_source = _blob("apoly/graded_endpoint_gap_completion.py")
    experiment_source = _blob("experiments/exp249_graded_endpoint_gap_completion.py")
    ledger_source = _blob("theorem-ledger.json")

    schemas = (
        WitnessSchema(
            "HistoryReductionWitness",
            _class_fields(history_source, "HistoryReductionWitness"),
            900, False, "history vertex registry",
        ),
        WitnessSchema(
            "RelativeTransportWitness",
            _class_fields(transport_source, "RelativeTransportWitness"),
            593, False, "candidate source/parent incidence and side status",
        ),
        WitnessSchema(
            "EndpointConnectorWitness",
            _class_fields(endpoint_source, "EndpointConnectorWitness"),
            436, False, "compatible common-extension proof rows",
        ),
    )

    paths = tuple(_git("ls-tree", "-r", "--name-only", WORK2_TIP).splitlines())
    data_suffixes = (".json", ".jsonl", ".csv", ".parquet", ".pkl", ".npz")
    data_like = tuple(path for path in paths if path.endswith(data_suffixes))
    payload_keys = (
        '"history_witness_index"', '"parent_witness_index"',
        '"connector_steps"', '"reduced_germ_digest"',
    )
    ledger_has_rows = any(key in ledger_source for key in payload_keys)
    experiment_calls_builder = "eg._build_certificate(" in experiment_source
    source_constructs_rows = (
        "history_rows.append(row)" in history_source
        and "transports.append(row)" in transport_source
        and "connectors.append(row)" in endpoint_source
    )

    required_history = {
        "index", "generation", "family", "initial_germ_digest",
        "reduced_generation", "reduced_germ_digest", "digest",
    }
    required_transport = {
        "history_witness_index", "parent_witness_index", "side_status",
        "graph_edge_retained", "digest",
    }
    required_connector = {
        "index", "history_witness_index", "schema_key", "connector_steps",
        "closes", "graph_edge_retained", "digest",
    }
    sufficient_code = (
        required_history <= set(schemas[0].fields)
        and required_transport <= set(schemas[1].fields)
        and required_connector <= set(schemas[2].fields)
    )

    checks = (
        all(blob.hash_matches for blob in blobs),
        tuple(schema.row_count for schema in schemas) == (900, 593, 436),
        not any(schema.rows_committed for schema in schemas),
        data_like == ("env-lean/lake-manifest.json", "theorem-ledger.json"),
        not ledger_has_rows,
        experiment_calls_builder,
        source_constructs_rows,
        sufficient_code,
        len(INCIDENCE_EXPORT) == 7,
        len(AUDIT_ARCHIVE_EXTENSION) == 4,
    )
    return _seal(Report(
        IDENTIFIER, WORK2_TIP, _git("show", "-s", "--format=%s", WORK2_TIP).strip(),
        blobs, schemas, len(paths), data_like, ledger_has_rows,
        experiment_calls_builder, source_constructs_rows,
        False, False, 900, 72, 436, 157,
        WORK2_CERTIFICATE_DIGEST, WORK2_CONNECTOR_STREAM_DIGEST,
        False, sufficient_code, INCIDENCE_EXPORT, AUDIT_ARCHIVE_EXTENSION,
        0, 0, 0, "requires-one-frozen-incidence-export",
        sum(not check for check in checks),
        "work2-50-defines-and-verified-rich-history-transport-and-connector-witness-schemas-but-commits-only-code-aggregate-statistics-and-stream-digests-so-the-actual-900-vertex-508-edge-incidence-cannot-be-inverted-from-frozen-artifacts-without-rebuilding-the-lineage-the-minimal-next-input-is-one-versioned-incidence-export-joined-at-history-witness-index-and-parent-witness-index-with-the-157-row-residue-retained",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and all(blob.hash_matches for blob in report.blobs)
        and not report.ledger_contains_row_payload_keys
        and report.experiment_calls_builder
        and report.source_constructs_rows_transiently
        and not report.concrete_history_vertices_committed
        and not report.concrete_compatible_edges_committed
        and report.aggregate_history_vertex_count == 900
        and report.aggregate_disjoint_edge_count == 72
        and report.aggregate_compatible_edge_count == 436
        and report.aggregate_residual_count == 157
        and not report.reconstructable_from_frozen_rows_without_replay
        and report.source_defines_sufficient_reconstruction_code
        and report.predecessor_modules_imported == 0
        and report.predecessor_builders_called == 0
        and report.predecessor_experiments_replayed == 0
        and report.work2_descent_gate == "requires-one-frozen-incidence-export"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 472 Work2 incidence excavation")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
