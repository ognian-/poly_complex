"""Work 482: actual Work2 history/choice/weighted descent.

The frozen incidence separates into compatible-choice stars followed by a
72-edge disjoint-erasure history graph.  This module constructs the two-stage
quotient, its explicit componentwise contractions, the port-typed universal
history polynomial, and additive/multiplicative/raw-measure observers.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work482-work2-history-choice-descent/v1"
EXPECTED_REPORT_DIGEST = "1ac4ad31b9f044c70b30b4421bcba797abdfd91aa896c629aaf1df57e8aef875"
ARCHIVE_SHA256 = "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"
SOURCE_PINS = (
    ("work-481.md", "75cbab8fcd31849ad820fd1aad696b3a5092d5f8997b2a5acec14ba088402026"),
    ("apoly/work2_incidence_atlas.py", "49f1b5114322c98adb4b96dfcbe7cc06d9a9bc5fd4c143daa2f1fc055393e0bd"),
    ("theory-32.md", "eda02fc5cace8e6f843cb83c6e9a3a00062450ed37e849617b154542da683f9c"),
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
    edge_indices: tuple[int, ...]


def fibers(vertex_indices, edges):
    adjacency = defaultdict(set)
    for edge in edges:
        adjacency[edge["source"]].add(edge["target"])
        adjacency[edge["target"]].add(edge["source"])
    unseen = set(vertex_indices)
    rows = []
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
        node_set = set(nodes)
        local_edges = tuple(edge for edge in edges if edge["source"] in node_set)
        targets = {edge["target"] for edge in local_edges}
        center = min(targets) if targets else nodes[0]
        rows.append(Fiber(-1, center, nodes,
                          tuple(edge["index"] for edge in local_edges)))
    rows.sort(key=lambda row: (row.center, row.vertices))
    return tuple(replace(row, index=index) for index, row in enumerate(rows))


def fiber_map(rows):
    return {vertex: row.index for row in rows for vertex in row.vertices}


def contraction_holds(rows, edges):
    """Check the explicit star contraction p, i, h over the integers.

    With boundary d(e)=target-source, h(source)=-e and h(center)=0,
    d h = id-i p on C0 and h d = id on C1.
    """
    edge_by_source = {edge["source"]: edge for edge in edges}
    edge_by_index = {edge["index"]: edge for edge in edges}
    if len(edge_by_source) != len(edges):
        return False
    for row in rows:
        for vertex in row.vertices:
            edge = edge_by_source.get(vertex)
            if vertex == row.center:
                if edge is not None:
                    return False
            elif edge is None or edge["target"] != row.center:
                return False
        for index in row.edge_indices:
            edge = edge_by_index[index]
            # h(target)-h(source) = 0-(-edge) = edge.
            if edge["target"] != row.center or edge["source"] == row.center:
                return False
    return True


@dataclass(frozen=True, slots=True)
class PortHistory:
    origin_choice_class: int
    terminal_history_class: int
    edge_word: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    presentation_vertices: int
    compatible_edges: int
    choice_classes: int
    choice_fiber_size_profile: tuple[tuple[int, int], ...]
    choice_chain_dimensions: tuple[int, int, int, int]
    choice_global_reduced_h0: int
    history_edges: int
    history_classes: int
    history_chain_dimensions: tuple[int, int, int, int]
    history_global_reduced_h0: int
    full_chain_dimensions: tuple[int, int, int, int]
    presentation_generation_profile: tuple[tuple[int, int], ...]
    choice_release_generation_profile: tuple[tuple[int, int], ...]
    history_release_generation_profile: tuple[tuple[int, int], ...]
    history_edge_generation_profile: tuple[tuple[tuple[int, int], int], ...]
    universal_port_histories: int
    universal_polynomial_terms: int
    universal_empty_coefficient: int
    universal_edge_terms: int
    universal_total_coefficient: int
    raw_pair_total: int
    choice_measure_digest: str
    history_measure_digest: str
    largest_choice_measure: int
    largest_history_measure: int
    nontrivial_choice_fibers: int
    raw_constant_nontrivial_choice_fibers: int
    raw_nonzero_choice_boundaries: int
    raw_ratio_profile: tuple[tuple[int, int, int], ...]
    choice_contraction_explicit: bool
    history_contraction_explicit: bool
    two_stage_projection_commutes: bool
    quotient_history_is_height_one_forest: bool
    componentwise_not_global_acyclic: bool
    raw_measure_pushforward_preserves_total: bool
    raw_weight_does_not_descend_ordinarily: bool
    additive_raw_gradient_is_positive_coboundary: bool
    multiplicative_raw_ratio_is_positive_rational_transport: bool
    coarse_history_collision_found: bool
    residue_retained_as_history_classes: bool
    failures: int
    conclusion: str
    digest: str


def _measure_digest(rows, vertices):
    payload = tuple(sorted(
        (row.center, sum(vertices[index]["raw_pair_multiplicity"]
                         for index in row.vertices))
        for row in rows
    ))
    return hashlib.sha256(json.dumps(
        payload, separators=(",", ":"), ensure_ascii=True,
    ).encode("ascii")).hexdigest(), max(value for _, value in payload)


def build_report():
    archive = _load()
    vertices = {row["index"]: row for row in archive["vertices"]}
    all_edges = tuple(archive["edges"])
    choice_edges = tuple(edge for edge in all_edges
                         if edge["kind"] == "compatible-choice")
    history_edges_original = tuple(edge for edge in all_edges
                                   if edge["kind"] == "disjoint-erasure")
    choice = fibers(vertices, choice_edges)
    choice_of = fiber_map(choice)
    full = fibers(vertices, all_edges)
    full_of = fiber_map(full)

    # Disjoint erasures descend to a graph on compatible-choice classes.
    quotient_edges = tuple({
        "index": edge["index"],
        "source": choice_of[edge["source"]],
        "target": choice_of[edge["target"]],
        "original": edge,
    } for edge in history_edges_original)
    quotient_vertices = tuple(range(len(choice)))
    quotient_plain_edges = tuple({
        "index": edge["index"], "source": edge["source"], "target": edge["target"]
    } for edge in quotient_edges)
    history = fibers(quotient_vertices, quotient_plain_edges)
    history_of_choice = fiber_map(history)

    # Unique terminal route from every choice class: empty at a sink, otherwise
    # the one disjoint-erasure generator.  Ports prevent empty words at distinct
    # sinks from being confused before the global polynomial is requested.
    outgoing = {edge["source"]: edge for edge in quotient_edges}
    ports = []
    for origin in quotient_vertices:
        edge = outgoing.get(origin)
        if edge is None:
            terminal = history_of_choice[origin]
            word = ()
        else:
            terminal = history_of_choice[edge["target"]]
            word = ("d" + str(edge["index"]),)
        ports.append(PortHistory(origin, terminal, word))
    word_counter = Counter(row.edge_word for row in ports)

    choice_center_generation = {
        row.index: vertices[row.center]["generation"] for row in choice
    }
    presentation_generation = tuple(sorted(Counter(
        row["generation"] for row in vertices.values()).items()))
    choice_generation = tuple(sorted(Counter(choice_center_generation.values()).items()))
    history_generation = tuple(sorted(Counter(
        choice_center_generation[choice[row.center].index] for row in history).items()))
    history_edge_generation = tuple(sorted(Counter(
        (choice_center_generation[edge["source"]],
         choice_center_generation[edge["target"]])
        for edge in quotient_edges
    ).items()))

    choice_measure_digest, largest_choice = _measure_digest(choice, vertices)
    full_measure_digest, largest_full = _measure_digest(full, vertices)
    raw_total = sum(row["raw_pair_multiplicity"] for row in vertices.values())
    nontrivial_choice = tuple(row for row in choice if len(row.vertices) > 1)
    constant_choice = sum(
        len({vertices[index]["raw_pair_multiplicity"] for index in row.vertices}) == 1
        for row in nontrivial_choice
    )
    raw_boundary = tuple(
        vertices[edge["target"]]["raw_pair_multiplicity"]
        - vertices[edge["source"]]["raw_pair_multiplicity"]
        for edge in all_edges
    )
    choice_raw_boundary = tuple(
        vertices[edge["target"]]["raw_pair_multiplicity"]
        - vertices[edge["source"]]["raw_pair_multiplicity"]
        for edge in choice_edges
    )
    ratios = Counter(Fraction(
        vertices[edge["target"]]["raw_pair_multiplicity"],
        vertices[edge["source"]]["raw_pair_multiplicity"],
    ) for edge in all_edges)
    ratio_profile = tuple((ratio.numerator, ratio.denominator, count)
                          for ratio, count in sorted(ratios.items()))

    # Direct full projection agrees with compatible release followed by the
    # disjoint-history component projection.
    full_by_center = {row.center: row.index for row in full}
    history_full_class = {}
    for hrow in history:
        released_vertex = choice[hrow.center].center
        history_full_class[hrow.index] = full_by_center[released_vertex]
    two_stage = all(
        full_of[vertex] == history_full_class[history_of_choice[choice_of[vertex]]]
        for vertex in vertices
    )
    quotient_sources = {edge["source"] for edge in quotient_edges}
    quotient_targets = {edge["target"] for edge in quotient_edges}
    quotient_pairs = Counter((edge["source"], edge["target"])
                             for edge in quotient_edges)
    quotient_height_one = (
        not quotient_sources & quotient_targets
        and len(quotient_sources) == len(quotient_edges)
        and max(quotient_pairs.values()) == 1
        and len(quotient_edges) - len(choice) + len(history) == 0
    )
    coarse = defaultdict(list)
    for edge in quotient_edges:
        original = edge["original"]
        source_vertex = choice[edge["source"]].center
        target_vertex = choice[edge["target"]].center
        ratio = Fraction(vertices[target_vertex]["raw_pair_multiplicity"],
                         vertices[source_vertex]["raw_pair_multiplicity"])
        key = (choice_center_generation[edge["source"]],
               choice_center_generation[edge["target"]],
               vertices[source_vertex]["family"], ratio)
        coarse[key].append(original["index"])
    coarse_collision = any(len(indices) > 1 for indices in coarse.values())
    residue = {row["source"] for row in archive["residual_rows"]}
    residue_choice_classes = {choice_of[index] for index in residue}

    checks = (
        len(vertices) == 900, len(choice_edges) == 436, len(choice) == 464,
        tuple(sorted(Counter(len(row.vertices) for row in choice).items()))
            == ((1, 261), (2, 64), (3, 45), (4, 94)),
        contraction_holds(choice, choice_edges),
        len(history_edges_original) == 72, len(history) == 392,
        contraction_holds(history, quotient_plain_edges),
        contraction_holds(full, all_edges), two_stage, quotient_height_one,
        presentation_generation == ((0, 19), (1, 225), (2, 656)),
        choice_generation == ((0, 19), (1, 225), (2, 220)),
        history_generation == ((0, 19), (1, 216), (2, 157)),
        history_edge_generation == (((1, 0), 9), ((2, 0), 9), ((2, 1), 54)),
        len(ports) == 464, len(word_counter) == 73,
        word_counter[()] == 392,
        sum(len(word) == 1 for word in word_counter) == 72,
        sum(word_counter.values()) == 464,
        raw_total == 182604,
        choice_measure_digest == "1fc5a1258c1a80baa8950ca3bd9fbbfc7d07fbed415c695a77780de01d795a60",
        full_measure_digest == "7769dbb17454ce0e772a29611b869e0bb9d179cad94b2e33fd523f50f584a83b",
        largest_choice == 13824, largest_full == 15360,
        len(nontrivial_choice) == 203, constant_choice == 0,
        all(value > 0 for value in raw_boundary),
        ratio_profile == ((3, 2, 90), (3, 1, 400), (18, 5, 2),
                          (9, 1, 6), (18, 1, 10)),
        coarse_collision, len(residue_choice_classes) == 157,
        all(len(choice[index].vertices) == 1 for index in residue_choice_classes),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, len(vertices), len(choice_edges), len(choice),
        tuple(sorted(Counter(len(row.vertices) for row in choice).items())),
        (900, 436, 464, 0), len(choice) - 1,
        len(history_edges_original), len(history), (464, 72, 392, 0),
        len(history) - 1, (900, 508, 392, 0),
        presentation_generation, choice_generation, history_generation,
        history_edge_generation, len(ports), len(word_counter), word_counter[()],
        sum(len(word) == 1 for word in word_counter), sum(word_counter.values()),
        raw_total, choice_measure_digest, full_measure_digest, largest_choice,
        largest_full, len(nontrivial_choice), constant_choice,
        sum(value != 0 for value in choice_raw_boundary), ratio_profile,
        contraction_holds(choice, choice_edges),
        contraction_holds(history, quotient_plain_edges), two_stage,
        quotient_height_one, len(choice) > 1 and len(history) > 1,
        raw_total == sum(sum(vertices[index]["raw_pair_multiplicity"]
                             for index in row.vertices) for row in choice)
                   == sum(sum(vertices[index]["raw_pair_multiplicity"]
                              for index in row.vertices) for row in full),
        constant_choice == 0 and len(nontrivial_choice) > 0,
        all(value > 0 for value in raw_boundary),
        all(ratio > 1 for ratio in ratios), coarse_collision,
        len(residue_choice_classes) == 157,
        sum(not check for check in checks),
        "actual-work2-descent-factors-900-presentations-through-464-compatible-choice-classes-to-a-392-class-height-one-disjoint-history-forest-with-explicit-componentwise-contractions-and-a-port-typed-universal-polynomial-392-empty-plus-72-distinct-edge-words-while-raw-multiplicity-pushes-forward-as-a-measure-but-fails-ordinary-choice-weight-descent-on-all-203-nontrivial-fibers-and-instead-supplies-a-strict-positive-additive-coboundary-and-five-valued-positive-rational-transport",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.choice_classes == 464 and report.history_classes == 392
        and report.choice_contraction_explicit
        and report.history_contraction_explicit
        and report.two_stage_projection_commutes
        and report.quotient_history_is_height_one_forest
        and report.componentwise_not_global_acyclic
        and report.raw_measure_pushforward_preserves_total
        and report.raw_weight_does_not_descend_ordinarily
        and report.additive_raw_gradient_is_positive_coboundary
        and report.multiplicative_raw_ratio_is_positive_rational_transport
        and report.coarse_history_collision_found
        and report.residue_retained_as_history_classes
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 482 Work2 history-choice descent")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
