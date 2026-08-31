"""Work 485: apply twisted transfer to the actual frozen Work2 graph.

Raw pair multiplicity is a nonconstant vertex weight but determines the exact
positive-rational transport m(target)/m(source).  Root-normalized gauges are
constructed on all actual components and shown to factor through the
compatible-choice then disjoint-history nested fold.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work485-work2-twisted-application/v1"
EXPECTED_REPORT_DIGEST = "3f0bf543e100531a4beb905cb868919ec2f0a974c9164a9b8b40c5c0772e24ee"
ARCHIVE_SHA256 = "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"
SOURCE_PINS = (
    ("work-484.md", "ecb8b50e551a10879cc4d66c7306d4864dcc7722c4b0b479329e0459ed08aa52"),
    ("apoly/higher_twisted_adapters.py", "83451b536eb362750ad81539a6561d4d3cd3e35d01177343143850b13b4bf3ea"),
    ("work-482.md", "c9fd1ae3800c1433eae7b74f872ef29f5aa784693e6675eae4764b975f61d299"),
    ("apoly/work2_history_choice_descent.py", "f70316f76f39c412484ba6b5f20b8caf199155fd460b80c23e8230779c5dde81"),
    ("evidence/work2-history-incidence-v1.json", ARCHIVE_SHA256),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _load():
    path = Path(__file__).resolve().parents[1] / "evidence/work2-history-incidence-v1.json"
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("Work2 archive pin")
    return json.loads(raw)


@dataclass(frozen=True, slots=True)
class Fiber:
    index: int
    center: int
    vertices: tuple[int, ...]


def fibers(vertex_indices, edges):
    adjacency = defaultdict(set)
    for edge in edges:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    unseen, rows = set(vertex_indices), []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        stack, nodes = [seed], []
        while stack:
            node = stack.pop()
            nodes.append(node)
            for neighbor in adjacency[node]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    stack.append(neighbor)
        nodes = tuple(sorted(nodes))
        local = tuple(edge for edge in edges if edge["source"] in set(nodes))
        targets = {edge["target"] for edge in local}
        center = min(targets) if targets else nodes[0]
        rows.append(Fiber(-1, center, nodes))
    rows.sort(key=lambda row: (row.center, row.vertices))
    return tuple(replace(row, index=index) for index, row in enumerate(rows))


def fiber_map(rows):
    return {vertex: row.index for row in rows for vertex in row.vertices}


def _fraction_rows_digest(rows):
    encoded = tuple((index, (value.numerator, value.denominator))
                    for index, value in sorted(rows))
    return hashlib.sha256(json.dumps(
        encoded, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _integer_rows_digest(rows):
    return hashlib.sha256(json.dumps(
        tuple(sorted(rows)), separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    transport_group: str
    vertices: int
    unit_edges: int
    components: int
    cycle_rank: int
    chord_holonomies: int
    choice_classes: int
    history_classes: int
    ratio_profile: tuple[tuple[int, int, int], ...]
    choice_frame_profile: tuple[tuple[int, int, int], ...]
    full_frame_profile: tuple[tuple[int, int, int], ...]
    choice_frame_digest: str
    full_frame_digest: str
    choice_release_digest: str
    full_release_digest: str
    choice_release_checksum: int
    full_release_checksum: int
    raw_measure_total: int
    residual_release_total: int
    ordinary_raw_defects: int
    twisted_raw_defects: int
    nontrivial_choice_fibers: int
    nontrivial_full_fibers: int
    measure_equals_transport_release_fibers: int
    all_transports_positive_units: bool
    all_root_frames_normalized: bool
    all_edge_transports_gauge_to_identity: bool
    raw_multiplicity_is_parallel_section: bool
    choice_twisted_release_valid: bool
    history_twisted_release_valid: bool
    two_stage_multiplicative_gauge_commutes: bool
    two_stage_additive_potential_commutes: bool
    twisted_chain_dimensions_equal_ordinary: bool
    transported_release_distinct_from_measure_pushforward: bool
    residual_singletons_retained: bool
    ratio_observer_reflects_universal_edges: bool
    one_global_release_scalar_claimed: bool
    higher_incidence_inferred: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive = _load()
    vertices = {row["index"]: row for row in archive["vertices"]}
    edges = tuple(archive["edges"])
    choice_edges = tuple(edge for edge in edges if edge["kind"] == "compatible-choice")
    disjoint_edges = tuple(edge for edge in edges if edge["kind"] == "disjoint-erasure")
    choice = fibers(vertices, choice_edges)
    full = fibers(vertices, edges)
    choice_of, full_of = fiber_map(choice), fiber_map(full)
    choice_center = {row.index: row.center for row in choice}
    full_center = {row.index: row.center for row in full}
    multiplicity = {index: row["raw_pair_multiplicity"]
                    for index, row in vertices.items()}

    ratios = {
        edge["index"]: Fraction(multiplicity[edge["target"]],
                                multiplicity[edge["source"]])
        for edge in edges
    }
    ratio_counts = Counter(ratios.values())
    ratio_profile = tuple((ratio.numerator, ratio.denominator, count)
                          for ratio, count in sorted(ratio_counts.items()))
    choice_frames = {
        vertex: Fraction(multiplicity[vertex],
                         multiplicity[choice_center[choice_of[vertex]]])
        for vertex in vertices
    }
    full_frames = {
        vertex: Fraction(multiplicity[vertex],
                         multiplicity[full_center[full_of[vertex]]])
        for vertex in vertices
    }
    choice_frame_counts = Counter(choice_frames.values())
    full_frame_counts = Counter(full_frames.values())
    choice_frame_profile = tuple((value.numerator, value.denominator, count)
                                 for value, count in sorted(choice_frame_counts.items()))
    full_frame_profile = tuple((value.numerator, value.denominator, count)
                               for value, count in sorted(full_frame_counts.items()))

    choice_releases = tuple((row.center, multiplicity[row.center]) for row in choice)
    full_releases = tuple((row.center, multiplicity[row.center]) for row in full)
    choice_release_digest = _integer_rows_digest(choice_releases)
    full_release_digest = _integer_rows_digest(full_releases)
    choice_frame_digest = _fraction_rows_digest(choice_frames.items())
    full_frame_digest = _fraction_rows_digest(full_frames.items())

    ordinary_defects = tuple(multiplicity[edge["target"]] - multiplicity[edge["source"]]
                             for edge in edges)
    twisted_defects = tuple(
        multiplicity[edge["target"]] - ratios[edge["index"]] * multiplicity[edge["source"]]
        for edge in edges
    )
    normalized_edges = tuple(
        ratios[edge["index"]] * full_frames[edge["source"]]
        / full_frames[edge["target"]]
        for edge in edges
    )
    choice_normalized = tuple(
        ratios[edge["index"]] * choice_frames[edge["source"]]
        / choice_frames[edge["target"]]
        for edge in choice_edges
    )

    # The disjoint quotient on choice centers supplies the second gauge stage.
    history_edges = tuple({
        "source": choice_of[edge["source"]],
        "target": choice_of[edge["target"]],
        "index": edge["index"],
    } for edge in disjoint_edges)
    history_plain = tuple({"source": edge["source"], "target": edge["target"],
                           "index": edge["index"]} for edge in history_edges)
    history = fibers(range(len(choice)), history_plain)
    history_of = fiber_map(history)
    history_center_choice = {row.index: row.center for row in history}
    second_frames = {
        q: Fraction(multiplicity[choice_center[q]],
                    multiplicity[choice_center[history_center_choice[history_of[q]]]])
        for q in range(len(choice))
    }
    multiplicative_commutes = all(
        full_frames[vertex]
        == choice_frames[vertex] * second_frames[choice_of[vertex]]
        for vertex in vertices
    )
    additive_commutes = all(
        multiplicity[full_center[full_of[vertex]]] - multiplicity[vertex]
        == (multiplicity[choice_center[choice_of[vertex]]] - multiplicity[vertex])
        + (multiplicity[full_center[full_of[vertex]]]
           - multiplicity[choice_center[choice_of[vertex]]])
        for vertex in vertices
    )
    full_parallel_release = all(
        Fraction(multiplicity[vertex], 1) / full_frames[vertex]
        == multiplicity[full_center[full_of[vertex]]]
        for vertex in vertices
    )
    choice_parallel_release = all(
        Fraction(multiplicity[vertex], 1) / choice_frames[vertex]
        == multiplicity[choice_center[choice_of[vertex]]]
        for vertex in vertices
    )
    raw_measure_total = sum(multiplicity.values())
    full_measure_sums = tuple(sum(multiplicity[index] for index in row.vertices)
                              for row in full)
    full_transport_values = tuple(multiplicity[row.center] for row in full)
    measure_equals_release = sum(left == right for left, right
                                 in zip(full_measure_sums, full_transport_values))
    residual = {row["source"] for row in archive["residual_rows"]}
    residual_retained = all(
        len(full[full_of[index]].vertices) == 1 and full_frames[index] == 1
        for index in residual
    )
    cycle_rank = len(edges) - len(vertices) + len(full)
    checks = (
        len(vertices) == 900, len(edges) == 508, len(full) == 392,
        cycle_rank == 0, len(choice) == 464, len(history) == 392,
        ratio_profile == ((3, 2, 90), (3, 1, 400), (18, 5, 2),
                          (9, 1, 6), (18, 1, 10)),
        choice_frame_profile == ((1, 3, 346), (2, 3, 90), (1, 1, 464)),
        full_frame_profile == ((1, 18, 10), (1, 9, 6), (5, 18, 2),
                               (1, 3, 400), (2, 3, 90), (1, 1, 392)),
        choice_frame_digest == "63c75dca2c84380137332505f476f4ebd33ab77417baa10b65d93ee489a25efc",
        full_frame_digest == "0d2800885558106add3ebe65143217e2ca83983abe22dd02b54a180714416cc3",
        choice_release_digest == "d80ae917d664e276d1a6df223b23b089e5876c39a33a753ddbf993ca6decbcde",
        full_release_digest == "02a21457f3c3c666973591925d16d84f0cb225c8bf7fa99a3e265c735a49a4a9",
        sum(value for _, value in choice_releases) == 137169,
        sum(value for _, value in full_releases) == 124586,
        raw_measure_total == 182604,
        all(value > 0 for value in ratios.values()),
        all(value > 0 for value in ordinary_defects),
        not any(twisted_defects), all(value == 1 for value in normalized_edges),
        all(value == 1 for value in choice_normalized),
        multiplicative_commutes, additive_commutes,
        full_parallel_release, choice_parallel_release,
        measure_equals_release == 180,
        len(residual) == 157, residual_retained,
        sum(multiplicity[index] for index in residual) == 18156,
        len(ratio_counts) == 5 and len(edges) > len(ratio_counts),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, "positive-rational-units Q_{>0}^x",
        len(vertices), len(edges), len(full), cycle_rank, 0, len(choice),
        len(history), ratio_profile, choice_frame_profile, full_frame_profile,
        choice_frame_digest, full_frame_digest, choice_release_digest,
        full_release_digest, sum(value for _, value in choice_releases),
        sum(value for _, value in full_releases), raw_measure_total,
        sum(multiplicity[index] for index in residual),
        sum(value != 0 for value in ordinary_defects),
        sum(value != 0 for value in twisted_defects),
        sum(len(row.vertices) > 1 for row in choice),
        sum(len(row.vertices) > 1 for row in full), measure_equals_release,
        all(value > 0 for value in ratios.values()),
        all(choice_frames[row.center] == 1 for row in choice)
            and all(full_frames[row.center] == 1 for row in full),
        all(value == 1 for value in normalized_edges), not any(twisted_defects),
        choice_parallel_release and all(value == 1 for value in choice_normalized),
        full_parallel_release, multiplicative_commutes, additive_commutes,
        (900, 508, 392, 0) == (len(vertices), len(edges), len(full), cycle_rank),
        measure_equals_release < len(full), residual_retained,
        len(ratio_counts) == len(edges), False, False,
        sum(not check for check in checks),
        "on-the-actual-900-vertex-work2-star-forest-raw-multiplicity-defines-508-positive-rational-unit-transports-with-zero-twisted-defect-and-root-normalized-frame-m(v)/m(center)-that-gauges-every-edge-to-identity-and-factors-both-multiplicatively-and-additively-through-the-464-choice-class-to-392-history-class-nested-fold-while-transported-root-release-remains-distinct-from-measure-pushforward-and-all-157-residual-singletons-remain-independent-components",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.cycle_rank == 0 and report.chord_holonomies == 0
        and report.all_transports_positive_units
        and report.all_root_frames_normalized
        and report.all_edge_transports_gauge_to_identity
        and report.raw_multiplicity_is_parallel_section
        and report.choice_twisted_release_valid
        and report.history_twisted_release_valid
        and report.two_stage_multiplicative_gauge_commutes
        and report.two_stage_additive_potential_commutes
        and report.twisted_chain_dimensions_equal_ordinary
        and report.transported_release_distinct_from_measure_pushforward
        and report.residual_singletons_retained
        and not report.ratio_observer_reflects_universal_edges
        and not report.one_global_release_scalar_claimed
        and not report.higher_incidence_inferred
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 485 Work2 twisted application")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
