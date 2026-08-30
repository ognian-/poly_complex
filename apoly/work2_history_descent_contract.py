"""Work 473: a plug-compatible Work2 history-incidence descent contract.

The actual Work2 rows were not serialized, so this work does not fabricate
them.  It defines the smallest typed consumer, validates a complete synthetic
fixture, and gives two nonisomorphic graphs with the same aggregate signature
but different portwise history polynomials.  Hence counts and stream digests
cannot substitute for the missing incidence export.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
import hashlib
import json


IDENTIFIER = "Coh_poly/work473-work2-history-descent-contract/v1"
EXPECTED_REPORT_DIGEST = "464cf0890d6f1fcd9d0cd16af0d97cd96c2849aba316d0e8abaa9a3ae48a3e12"
WORK2_TIP = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"
WORK2_CERTIFICATE_DIGEST = (
    "b63ad8b558896216546330b37f98fff3d66c1c29c30cd644206aa030d2941d2b"
)
WORK2_CONNECTOR_STREAM_DIGEST = (
    "41fe29641e013e68628f56c2c366eedae36d290184431e1fdff96fe8a245d467"
)
SOURCE_PINS = (
    ("work-472.md", "8b71952201157004c48d8d3c04a9d7c7ad5f80f3c403c82a2307a9ca5414d6c1"),
    ("apoly/work2_incidence_excavation.py", "df670db154caaff6ba3f3adc225a1b65df527b4aa94c110df9ceb8be490f4729"),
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


def _fake_digest(label):
    return hashlib.sha256(label.encode("ascii")).hexdigest()


@dataclass(frozen=True, slots=True)
class HistoryVertex:
    index: int
    generation: int
    family: str
    initial_germ_digest: str
    reduced_generation: int
    reduced_germ_digest: str
    witness_digest: str


@dataclass(frozen=True, slots=True)
class HistoryEdge:
    index: int
    source: int
    target: int
    kind: str
    witness_index: int
    schema_key: tuple
    witness_digest: str


@dataclass(frozen=True, slots=True)
class ResidualRow:
    source: int
    side_status: str
    transport_digest: str


@dataclass(frozen=True, slots=True)
class IncidenceExport:
    format_version: str
    source_commit: str
    certificate_digest: str
    connector_stream_digest: str
    vertices: tuple[HistoryVertex, ...]
    edges: tuple[HistoryEdge, ...]
    residual_rows: tuple[ResidualRow, ...]


@dataclass(frozen=True, slots=True)
class ExpectedProfile:
    vertices: int
    disjoint_edges: int
    compatible_edges: int
    residual_rows: int
    strict_frontier_size: int


WORK2_PROFILE = ExpectedProfile(900, 72, 436, 157, 593)
SYNTHETIC_PROFILE = ExpectedProfile(6, 2, 2, 0, 2)


@dataclass(frozen=True, slots=True)
class Validation:
    valid: bool
    failures: tuple[str, ...]
    vertex_count: int
    edge_profile: tuple[tuple[str, int], ...]
    residual_count: int
    all_edges_strictly_decrease_generation: bool
    frontier_partition_exact: bool


def validate_export(export, profile, require_work2_pins=False):
    failures = []
    vertices = {row.index: row for row in export.vertices}
    if len(vertices) != len(export.vertices):
        failures.append("duplicate-vertex-index")
    edge_indices = {row.index for row in export.edges}
    if len(edge_indices) != len(export.edges):
        failures.append("duplicate-edge-index")
    if len(vertices) != profile.vertices:
        failures.append("vertex-count")
    edge_profile = Counter(row.kind for row in export.edges)
    if edge_profile != Counter({
            "disjoint-erasure": profile.disjoint_edges,
            "compatible-choice": profile.compatible_edges}):
        failures.append("edge-profile")
    if len(export.residual_rows) != profile.residual_rows:
        failures.append("residual-count")
    if any(row.source not in vertices or row.target not in vertices
           for row in export.edges):
        failures.append("dangling-edge")
    if any(row.source not in vertices for row in export.residual_rows):
        failures.append("dangling-residual")

    strict = all(
        vertices[row.target].generation < vertices[row.source].generation
        for row in export.edges
        if row.source in vertices and row.target in vertices
    )
    if not strict:
        failures.append("nondecreasing-history-edge")

    compatible_sources = [row.source for row in export.edges
                          if row.kind == "compatible-choice"]
    residual_sources = [row.source for row in export.residual_rows]
    frontier = set(compatible_sources) | set(residual_sources)
    frontier_exact = (
        len(compatible_sources) == len(set(compatible_sources))
        and len(residual_sources) == len(set(residual_sources))
        and not (set(compatible_sources) & set(residual_sources))
        and len(frontier) == profile.strict_frontier_size
        and all(vertices[index].generation == 2 for index in frontier)
    )
    if not frontier_exact:
        failures.append("frontier-partition")
    if any(row.kind not in {"disjoint-erasure", "compatible-choice"}
           for row in export.edges):
        failures.append("unknown-edge-kind")
    if any(len(row.witness_digest) != 64 for row in export.vertices):
        failures.append("vertex-provenance")
    if any(len(row.witness_digest) != 64 for row in export.edges):
        failures.append("edge-provenance")
    if any(len(row.transport_digest) != 64 for row in export.residual_rows):
        failures.append("residual-provenance")
    if require_work2_pins and (
            export.format_version != "work2-history-incidence/v1"
            or export.source_commit != WORK2_TIP
            or export.certificate_digest != WORK2_CERTIFICATE_DIGEST
            or export.connector_stream_digest != WORK2_CONNECTOR_STREAM_DIGEST):
        failures.append("work2-envelope-pins")
    return Validation(
        not failures, tuple(failures), len(vertices),
        tuple(sorted(edge_profile.items())), len(export.residual_rows),
        strict, frontier_exact,
    )


def _vertex(index, generation, name):
    return HistoryVertex(
        index, generation, name, _fake_digest("initial-" + name), generation,
        _fake_digest("reduced-" + name), _fake_digest("vertex-" + name),
    )


VERTICES = (
    _vertex(0, 2, "a"), _vertex(1, 2, "b"),
    _vertex(2, 1, "c"), _vertex(3, 1, "d"),
    _vertex(4, 0, "e"), _vertex(5, 0, "f"),
)


def _edge(index, source, target, kind):
    return HistoryEdge(
        index, source, target, kind, index, (kind, index),
        _fake_digest(f"edge-{index}-{source}-{target}-{kind}"),
    )


def synthetic_export(variant):
    if variant == "separated-chains":
        endpoints = ((0, 2), (1, 3), (2, 4), (3, 5))
    elif variant == "merged-middle":
        endpoints = ((0, 2), (1, 2), (2, 4), (3, 5))
    else:
        raise ValueError("unknown synthetic variant")
    kinds = ("compatible-choice", "compatible-choice",
             "disjoint-erasure", "disjoint-erasure")
    return IncidenceExport(
        "synthetic/v1", _fake_digest("commit"), _fake_digest("certificate"),
        _fake_digest("stream"), VERTICES,
        tuple(_edge(index, source, target, kinds[index])
              for index, (source, target) in enumerate(endpoints)), (),
    )


def aggregate_signature(export):
    vertices = {row.index: row for row in export.vertices}
    adjacency = defaultdict(set)
    for edge in export.edges:
        adjacency[edge.source].add(edge.target)
        adjacency[edge.target].add(edge.source)
    components = 0
    unseen = set(vertices)
    while unseen:
        components += 1
        stack = [unseen.pop()]
        while stack:
            for neighbor in adjacency[stack.pop()]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
    return (
        len(vertices), len(export.edges), components,
        tuple(sorted(Counter(row.generation for row in vertices.values()).items())),
        tuple(sorted(Counter(row.kind for row in export.edges).items())),
        tuple(sorted(Counter(
            (vertices[row.source].generation, vertices[row.target].generation)
            for row in export.edges
        ).items())),
    )


def history_words(export, sources, targets):
    """Return the free noncommutative history polynomial as ordered words."""
    outgoing = defaultdict(list)
    for edge in export.edges:
        outgoing[edge.source].append(edge)
    for rows in outgoing.values():
        rows.sort(key=lambda row: row.index)
    targets = set(targets)
    words = []

    def visit(vertex, word, seen):
        if vertex in targets and word:
            words.append(word)
        for edge in outgoing[vertex]:
            if edge.target in seen:
                raise ValueError("history export is not acyclic")
            visit(edge.target, word + (edge.index,), seen | {edge.target})

    for source in sources:
        visit(source, (), {source})
    return tuple(sorted(words))


def maximum_indegree(export):
    return max(Counter(row.target for row in export.edges).values(), default=0)


@dataclass(frozen=True, slots=True)
class AmbiguityPanel:
    aggregate_signatures_equal: bool
    maximum_indegrees: tuple[int, int]
    generation_preserving_graphs_nonisomorphic: bool
    separated_port_words: tuple[tuple[int, ...], ...]
    merged_port_words: tuple[tuple[int, ...], ...]
    portwise_history_polynomials_differ: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    contract_fields: tuple[str, ...]
    synthetic_validations: tuple[Validation, Validation]
    ambiguity: AmbiguityPanel
    work2_aggregate_profile: ExpectedProfile
    work2_actual_export_present: bool
    work2_actual_descent_performed: bool
    aggregate_signature_descends: bool
    placement_sensitive_history_fold_descends: bool
    consumer_contract_complete: bool
    stream_digest_treated_as_invertible: bool
    predecessor_builders_called: int
    exact_missing_artifact: str
    failures: int
    conclusion: str
    digest: str


def build_report():
    separated = synthetic_export("separated-chains")
    merged = synthetic_export("merged-middle")
    validations = (
        validate_export(separated, SYNTHETIC_PROFILE),
        validate_export(merged, SYNTHETIC_PROFILE),
    )
    separated_words = history_words(separated, (1,), (4,))
    merged_words = history_words(merged, (1,), (4,))
    ambiguity = AmbiguityPanel(
        aggregate_signature(separated) == aggregate_signature(merged),
        (maximum_indegree(separated), maximum_indegree(merged)),
        maximum_indegree(separated) != maximum_indegree(merged),
        separated_words, merged_words, separated_words != merged_words,
    )
    contract_fields = tuple(field.name for field in IncidenceExport.__dataclass_fields__.values())
    checks = (
        all(row.valid for row in validations),
        ambiguity.aggregate_signatures_equal,
        ambiguity.maximum_indegrees == (1, 2),
        ambiguity.generation_preserving_graphs_nonisomorphic,
        ambiguity.portwise_history_polynomials_differ,
        len(contract_fields) == 7,
        WORK2_PROFILE.compatible_edges + WORK2_PROFILE.residual_rows
        == WORK2_PROFILE.strict_frontier_size,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, contract_fields, validations, ambiguity,
        WORK2_PROFILE, False, False, True, False, True, False, 0,
        "work2-history-incidence-v1.json",
        sum(not check for check in checks),
        "the-work2-aggregate-descends-only-to-a-coarse-signature-because-two-generation-graded-history-graphs-can-have-identical-vertex-edge-component-kind-and-generation-pair-counts-yet-be-nonisomorphic-and-have-different-portwise-free-history-polynomials-the-versioned-seven-field-consumer-is-complete-but-actual-work2-descent-correctly-awaits-one-concrete-incidence-export",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and all(row.valid for row in report.synthetic_validations)
        and report.ambiguity.aggregate_signatures_equal
        and report.ambiguity.generation_preserving_graphs_nonisomorphic
        and report.ambiguity.portwise_history_polynomials_differ
        and not report.work2_actual_export_present
        and not report.work2_actual_descent_performed
        and report.aggregate_signature_descends
        and not report.placement_sensitive_history_fold_descends
        and report.consumer_contract_complete
        and not report.stream_digest_treated_as_invertible
        and report.predecessor_builders_called == 0
        and report.exact_missing_artifact == "work2-history-incidence-v1.json"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 473 Work2 history descent contract")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
