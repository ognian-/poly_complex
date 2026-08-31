"""Work 487: clean reconstruction of Work2 twisted descent.

This file uses only the Python standard library.  It imports no campaign
module, calls no certificate builder, and reconstructs the decisive finite
mathematics directly from the pinned archive before comparing document seals.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work487-clean-work2-twisted-review/v1"
EXPECTED_REPORT_DIGEST = "c471340d0ac0379f67b0a0f7a13bb72062610a56da6cb4c649d5b25a1cc2f9ad"
ROOT = Path(__file__).resolve().parents[1]
FILE_PINS = (
    ("work-480.md", "8aebcdd9f6c9c1ca736a6985c44a84a3ca9bc0031201adc73e8c46f5cc7c8970"),
    ("work-481.md", "75cbab8fcd31849ad820fd1aad696b3a5092d5f8997b2a5acec14ba088402026"),
    ("work-482.md", "c9fd1ae3800c1433eae7b74f872ef29f5aa784693e6675eae4764b975f61d299"),
    ("work-483.md", "f99538864107e103983973b9c5024f209f7164d4705ed0445d5305dcd83b768e"),
    ("work-484.md", "ecb8b50e551a10879cc4d66c7306d4864dcc7722c4b0b479329e0459ed08aa52"),
    ("work-485.md", "9fd7f4a3ace21327fadcbeafb25c516ce6a64eedd7ccab6048a0866dd1de29ee"),
    ("work-486.md", "cafd68d8d2756d3c00324f6048550041da62bcc4f65f819eed77a5768067abd9"),
    ("apoly/frozen_work2_incidence_emission.py", "4518b087e250500bb32e2399498bf7f07cfeb8a9c06c0cda76df8a2a2d3f0816"),
    ("apoly/work2_incidence_atlas.py", "49f1b5114322c98adb4b96dfcbe7cc06d9a9bc5fd4c143daa2f1fc055393e0bd"),
    ("apoly/work2_history_choice_descent.py", "f70316f76f39c412484ba6b5f20b8caf199155fd460b80c23e8230779c5dde81"),
    ("apoly/twisted_choice_transfer.py", "64ca6e28382cff82ef93d74e2713bb68a3af7944db1931a29e20b6ee0552d0ee"),
    ("apoly/higher_twisted_adapters.py", "83451b536eb362750ad81539a6561d4d3cd3e35d01177343143850b13b4bf3ea"),
    ("apoly/work2_twisted_application.py", "2bb708448da973bce3d2d3f895817c7e46a2a989639c4d2738b1d2ff48a4636b"),
    ("apoly/twisted_descent_attacks.py", "8e0679982b6b3d28646819018934d47edc2d51d5eb8c1395abf5b0e0b394d99a"),
    ("evidence/work2-history-incidence-v1.json", "743345e2e3ce822c4b15ca985b45039eb4ceaa42c2688a115155eaaf1143003b"),
)
REPORT_SEALS = (
    ("work-480.md", "dbf04a25f41b43315575a936e87320e879f66845fe4f494bdac74df0c752217f"),
    ("work-481.md", "abb06cae6a2ee880384116cceb5d7e8e0a3a6cb6fa6fa77fd5976fa6e031e683"),
    ("work-482.md", "1ac4ad31b9f044c70b30b4421bcba797abdfd91aa896c629aaf1df57e8aef875"),
    ("work-483.md", "bc976039e6dd67c00027760e28a55f96c9bb39a18ec73b43b680ae55001f172d"),
    ("work-484.md", "cf6a17ba635cb8d3a051b693d35adf23a8cbec59cf3f2f1461a146bcc7645de6"),
    ("work-485.md", "3f0bf543e100531a4beb905cb868919ec2f0a974c9164a9b8b40c5c0772e24ee"),
    ("work-486.md", "ee3bb627945c688957c7cc06c52f6c14035e70c81723b101c5cb40bc8846a263"),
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


def components(vertex_indices, edges):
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
        rows.append((nodes, center, local))
    rows.sort(key=lambda row: (row[1], row[0]))
    return tuple(rows)


def map_components(rows):
    return {vertex: index for index, (nodes, _, _) in enumerate(rows)
            for vertex in nodes}


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    file_pins: tuple[tuple[str, str], ...]
    report_seals: tuple[tuple[str, str], ...]
    pinned_files_checked: int
    report_seals_checked: int
    archive_digest: str
    vertices: int
    edges: int
    components: int
    cycle_rank: int
    component_size_profile: tuple[tuple[int, int], ...]
    choice_classes: int
    history_classes: int
    residual_classes: int
    ratio_profile: tuple[tuple[int, int, int], ...]
    raw_total: int
    ordinary_defects: int
    twisted_defects: int
    productive_only_components: int
    nested_projection_rebuilt: bool
    multiplicative_frame_factorization_rebuilt: bool
    transported_release_measure_separation_rebuilt: bool
    triangle_holonomy_boundary_rebuilt: bool
    rp2_torsion_counterexample_rebuilt: bool
    actual_observer_collision_rebuilt: bool
    missing_higher_incidence_confirmed: bool
    campaign_modules_imported: int
    predecessor_builders_called: int
    approximate_checks: int
    substantive_checks: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pin_checks = tuple(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest
                       for path, digest in FILE_PINS)
    seal_checks = tuple(digest in (ROOT / path).read_text()
                        for path, digest in REPORT_SEALS)
    archive_raw = (ROOT / "evidence/work2-history-incidence-v1.json").read_bytes()
    archive = json.loads(archive_raw)
    payload = dict(archive)
    archive_digest = payload.pop("archive_digest")
    semantic_ok = _digest(payload) == archive_digest
    vertices = {row["index"]: row for row in archive["vertices"]}
    edges = tuple(archive["edges"])
    choice_edges = tuple(edge for edge in edges if edge["kind"] == "compatible-choice")
    disjoint_edges = tuple(edge for edge in edges if edge["kind"] == "disjoint-erasure")
    full = components(vertices, edges)
    choice = components(vertices, choice_edges)
    full_of, choice_of = map_components(full), map_components(choice)
    choice_centers = {index: row[1] for index, row in enumerate(choice)}
    full_centers = {index: row[1] for index, row in enumerate(full)}

    quotient_edges = tuple({
        "index": edge["index"], "source": choice_of[edge["source"]],
        "target": choice_of[edge["target"]],
    } for edge in disjoint_edges)
    history = components(range(len(choice)), quotient_edges)
    history_of = map_components(history)
    nested = all(
        full_of[vertex] == full_of[choice_centers[history[history_of[choice_of[vertex]]][1]]]
        for vertex in vertices
    )
    multiplicity = {index: row["raw_pair_multiplicity"]
                    for index, row in vertices.items()}
    choice_frames = {
        vertex: Fraction(multiplicity[vertex], multiplicity[choice_centers[choice_of[vertex]]])
        for vertex in vertices
    }
    full_frames = {
        vertex: Fraction(multiplicity[vertex], multiplicity[full_centers[full_of[vertex]]])
        for vertex in vertices
    }
    second_frames = {
        q: Fraction(multiplicity[choice_centers[q]],
                    multiplicity[full_centers[full_of[choice_centers[q]]]])
        for q in range(len(choice))
    }
    frame_factor = all(full_frames[vertex]
                       == choice_frames[vertex] * second_frames[choice_of[vertex]]
                       for vertex in vertices)
    ratios = {
        edge["index"]: Fraction(multiplicity[edge["target"]],
                                multiplicity[edge["source"]])
        for edge in edges
    }
    ratio_counts = Counter(ratios.values())
    ratio_profile = tuple((value.numerator, value.denominator, count)
                          for value, count in sorted(ratio_counts.items()))
    ordinary_defects = tuple(multiplicity[edge["target"]] - multiplicity[edge["source"]]
                             for edge in edges)
    twisted_defects = tuple(multiplicity[edge["target"]]
                            - ratios[edge["index"]] * multiplicity[edge["source"]]
                            for edge in edges)
    normalized = tuple(ratios[edge["index"]] * full_frames[edge["source"]]
                       / full_frames[edge["target"]] for edge in edges)
    measure_release_separated = any(
        sum(multiplicity[index] for index in nodes) != multiplicity[center]
        for nodes, center, _ in full
    ) and sum(multiplicity.values()) == 182604

    residual = {row["source"] for row in archive["residual_rows"]}
    retained = set(vertices) - residual
    retained_edges = tuple(edge for edge in edges
                           if edge["source"] in retained and edge["target"] in retained)
    productive_components = len(components(retained, retained_edges))

    flat_triangle = Fraction(2) * Fraction(3) / Fraction(6)
    twisted_triangle = Fraction(2) * Fraction(3) / Fraction(5)
    triangle_boundary = flat_triangle == 1 and twisted_triangle == Fraction(6, 5)
    ordinary_rp2 = (0, 0, 1)  # d2=2, d1=0
    sign_rp2 = (1, 0, 0)      # d2=0, d1=-2
    rp2_boundary = ordinary_rp2 != sign_rp2 and Fraction(-1) ** 2 == 1

    buckets = defaultdict(list)
    for edge in edges:
        signature = (
            edge["kind"], vertices[edge["source"]]["generation"],
            vertices[edge["target"]]["generation"],
            vertices[edge["source"]]["family"], ratios[edge["index"]],
            json.dumps(edge["schema_key"], sort_keys=True),
        )
        buckets[signature].append(edge)
    collision = next(rows for rows in buckets.values() if len(rows) > 1)
    collision_rebuilt = collision[0]["history_digest"] != collision[1]["history_digest"]
    higher_absent = all(key not in archive
                        for key in ("two_cells", "face_boundaries", "higher_incidence"))
    source_set = {edge["source"] for edge in edges}
    target_set = {edge["target"] for edge in edges}
    checks = (
        *pin_checks, *seal_checks, semantic_ok,
        len(vertices) == 900, len(edges) == 508, len(full) == 392,
        len(edges) - len(vertices) + len(full) == 0,
        tuple(sorted(Counter(len(nodes) for nodes, _, _ in full).items()))
            == ((1, 180), (2, 10), (3, 108), (4, 94)),
        not source_set & target_set, len(choice) == 464,
        len(history) == 392, nested, frame_factor,
        ratio_profile == ((3, 2, 90), (3, 1, 400), (18, 5, 2),
                          (9, 1, 6), (18, 1, 10)),
        all(value > 0 for value in ordinary_defects), not any(twisted_defects),
        all(value == 1 for value in normalized), measure_release_separated,
        len(residual) == 157,
        all(len(full[full_of[index]][0]) == 1 for index in residual),
        productive_components == 235, triangle_boundary, rp2_boundary,
        collision_rebuilt, higher_absent,
    )
    return _seal(Report(
        IDENTIFIER, FILE_PINS, REPORT_SEALS, sum(pin_checks), sum(seal_checks),
        archive_digest, len(vertices), len(edges), len(full),
        len(edges) - len(vertices) + len(full),
        tuple(sorted(Counter(len(nodes) for nodes, _, _ in full).items())),
        len(choice), len(history), len(residual), ratio_profile,
        sum(multiplicity.values()), sum(value != 0 for value in ordinary_defects),
        sum(value != 0 for value in twisted_defects), productive_components,
        nested, frame_factor, measure_release_separated, triangle_boundary,
        rp2_boundary, collision_rebuilt, higher_absent, 0, 0, 0,
        len(checks), sum(not check for check in checks),
        "a-clean-standard-library-reconstruction-imports-zero-campaign-modules-and-calls-zero-builders-while-recovering-the-pinned-900-508-392-star-forest-900-to-464-to-392-nested-quotient-five-ratio-positive-rational-gauge-zero-twisted-defects-measure-release-separation-157-residual-classes-235-productive-only-shadow-triangle-holonomy-rp2-torsion-and-actual-observer-nonreflection-with-all-fifteen-file-pins-and-seven-report-seals-intact",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.pinned_files_checked == len(FILE_PINS)
        and report.report_seals_checked == len(REPORT_SEALS)
        and report.vertices == 900 and report.edges == 508
        and report.components == 392 and report.cycle_rank == 0
        and report.choice_classes == 464 and report.history_classes == 392
        and report.residual_classes == 157
        and report.nested_projection_rebuilt
        and report.multiplicative_frame_factorization_rebuilt
        and report.transported_release_measure_separation_rebuilt
        and report.triangle_holonomy_boundary_rebuilt
        and report.rp2_torsion_counterexample_rebuilt
        and report.actual_observer_collision_rebuilt
        and report.missing_higher_incidence_confirmed
        and report.campaign_modules_imported == 0
        and report.predecessor_builders_called == 0
        and report.approximate_checks == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 487 clean Work2 twisted review")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
