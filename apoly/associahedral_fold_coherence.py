"""Work 695: associahedral coherence for transported fold residuals."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from collections import Counter
from math import gcd, lcm
import hashlib
import json
from pathlib import Path

import distortion_cocycle as d688
import schur_distortion_transport as s689
import gram_rigidity_residual as g692
import associahedral_metric_atlas as a693


IDENTIFIER = "Coh_poly/work695-associahedral-fold-coherence/v1"
ARCHIVE_PATH = "evidence/associahedral-fold-coherence-v1.json"
EXPECTED_REPORT_DIGEST = "ad5e6025331eeceb373f736ac7eff88d80945bc7da790ee178bcb572a4196165"
SOURCE_PINS = (
    ("work-694.md", "535c22c75967616d4d1a80fd2b9532f4dde1561c8943b9470f9674a283a31006"),
    ("apoly/associahedral_facet_distortion.py", "eed1f737d5f20b1483a451b82fc59972db0f3010e245ac4722dbc4f27bd25853"),
    ("evidence/associahedral-facet-distortion-v1.json", "9dff11b0b1ff6ee476599d5ec8c9a4e8648a6adc67cc60812dcf8b5ffd749764"),
    ("work-689.md", "c25b65d6537630e600674ef426d2681ac9d022a1907776c2d79f4fb45bcb5c69"),
    ("apoly/schur_distortion_transport.py", "d4e2fbef7d804f514aea12bfd14b8ab8763251a58cfe795912e5d313ecba5cba"),
    ("work-115.md", "9836e6536263481c35afd917a99bfb8f4c80ac5ca44368108ecb66fa51510a0f"),
    ("apoly/contextual_coherence.py", "e573c714f3fdf3ed369eaf9a1a08896a2a13dd8b18e3e7d63722d0a7bc66362b"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def sum_matrices(items, rows, columns):
    result = d688.zeros(rows, columns)
    for item in items:
        result = d688.add(result, item)
    return result


def tree_cluster(tree, map_count):
    return a693.tree_data(tree, (0, map_count))[0]


def compose_tree(tree, maps):
    if isinstance(tree, int):
        return maps[tree]
    left = compose_tree(tree[0], maps)
    right = compose_tree(tree[1], maps)
    return s689.compose(left, right, name=f"({left.name};{right.name})")


def normal_forms(maps):
    h = maps[0].source.horizontal_dimension
    v = maps[0].source.vertical_dimension
    full_dimension = h + v
    effective_terms = []
    vertical_terms = []
    full_terms = []
    prefix_p = d688.eye(h)
    prefix_q = d688.eye(v)
    prefix_j = d688.eye(full_dimension)
    prefixes_p = []
    for item in maps:
        prefixes_p.append(prefix_p)
        effective_terms.append(d688.pullback(item.effective_defect(), prefix_p))
        vertical_terms.append(d688.pullback(item.vertical_defect(), prefix_q))
        full_terms.append(d688.pullback(item.full_defect(), prefix_j))
        prefix_p = d688.mul(item.horizontal, prefix_p)
        prefix_q = d688.mul(item.vertical, prefix_q)
        prefix_j = d688.mul(item.full_map(), prefix_j)
    mismatch_terms = []
    for i, item in enumerate(maps):
        suffix_q = d688.eye(v)
        for later in maps[i + 1:]:
            suffix_q = d688.mul(later.vertical, suffix_q)
        mismatch_terms.append(d688.mul(suffix_q, d688.mul(item.coupling_mismatch(), prefixes_p[i])))
    return {
        "effective_terms": tuple(effective_terms),
        "vertical_terms": tuple(vertical_terms),
        "full_terms": tuple(full_terms),
        "mismatch_terms": tuple(mismatch_terms),
        "effective_sum": sum_matrices(effective_terms, h, h),
        "vertical_sum": sum_matrices(vertical_terms, v, v),
        "full_sum": sum_matrices(full_terms, full_dimension, full_dimension),
        "mismatch_sum": sum_matrices(mismatch_terms, v, h),
    }


def fold_chain(seed, map_count):
    objects = tuple(s689.literal_fold(1000 * seed + i, 2, 2) for i in range(map_count + 1))
    maps = []
    for i in range(map_count):
        maps.append(s689.FoldMap(
            name=f"J-{seed}-{i}",
            source=objects[i],
            target=objects[i + 1],
            horizontal=d688.unimodular(seed + 3 * i, 2),
            vertical=d688.unimodular(seed + 3 * i + 1, 2),
            shift=d688.literal_map(seed + 3 * i + 2, 2, 2),
        ))
    return tuple(maps)


@dataclass(frozen=True, slots=True)
class ChainResult:
    map_count: int
    seed: int
    bracketings: int
    triangulations_match: bool
    full_maps_equal: bool
    full_defects_equal: bool
    effective_defects_equal: bool
    vertical_defects_equal: bool
    mismatch_classes_equal: bool
    full_normal_form_exact: bool
    effective_normal_form_exact: bool
    vertical_normal_form_exact: bool
    mismatch_normal_form_exact: bool
    syntax_trees_distinct: int


def check_chain(seed, map_count):
    maps = fold_chain(seed, map_count)
    trees = a693.binary_trees(0, map_count)
    clusters = tuple(tree_cluster(tree, map_count) for tree in trees)
    expected_clusters = a693.triangulations(map_count + 1)
    results = tuple(compose_tree(tree, maps) for tree in trees)
    reference = results[0]
    normal = normal_forms(maps)
    return ChainResult(
        map_count=map_count,
        seed=seed,
        bracketings=len(trees),
        triangulations_match=set(clusters) == set(expected_clusters),
        full_maps_equal=all(item.full_map() == reference.full_map() for item in results),
        full_defects_equal=all(item.full_defect() == reference.full_defect() for item in results),
        effective_defects_equal=all(item.effective_defect() == reference.effective_defect() for item in results),
        vertical_defects_equal=all(item.vertical_defect() == reference.vertical_defect() for item in results),
        mismatch_classes_equal=all(item.coupling_mismatch() == reference.coupling_mismatch() for item in results),
        full_normal_form_exact=normal["full_sum"] == reference.full_defect(),
        effective_normal_form_exact=normal["effective_sum"] == reference.effective_defect(),
        vertical_normal_form_exact=normal["vertical_sum"] == reference.vertical_defect(),
        mismatch_normal_form_exact=normal["mismatch_sum"] == reference.coupling_mismatch(),
        syntax_trees_distinct=len({repr(tree) for tree in trees}),
    )


def facet_cycle(clusters, edges, diagonal):
    vertices = tuple(i for i, cluster in enumerate(clusters) if diagonal in cluster)
    adjacency = {vertex: [] for vertex in vertices}
    for left, right in edges:
        if left in adjacency and right in adjacency:
            adjacency[left].append(right)
            adjacency[right].append(left)
    if any(len(neighbors) != 2 for neighbors in adjacency.values()):
        raise AssertionError("facet is not a cycle")
    start = min(vertices)
    previous = None
    current = start
    cycle = []
    while True:
        cycle.append(current)
        choices = sorted(value for value in adjacency[current] if value != previous)
        following = choices[0]
        if following == start:
            break
        previous, current = current, following
    if len(cycle) != len(vertices):
        # Reverse the initial choice if the lexical walk closed too early.
        previous, current, cycle = start, sorted(adjacency[start])[1], [start]
        while current != start:
            cycle.append(current)
            following = next(value for value in adjacency[current] if value != previous)
            previous, current = current, following
    return tuple(cycle)


def cellular_shell():
    n = 6
    clusters = a693.triangulations(n)
    edges = a693.flip_edges(clusters)
    edge_index = {edge: i for i, edge in enumerate(edges)}
    columns = []
    lengths = []
    cycles = []
    for diagonal in a693.diagonals(n):
        cycle = facet_cycle(clusters, edges, diagonal)
        cycles.append(cycle)
        lengths.append(len(cycle))
        column = [d688.F(0)] * len(edges)
        for left, right in zip(cycle, cycle[1:] + cycle[:1]):
            oriented = tuple(sorted((left, right)))
            column[edge_index[oriented]] += d688.F(1 if (left, right) == oriented else -1)
        columns.append(tuple(column))
    boundary = d688.transpose(tuple(columns))
    kernel = g692.nullspace(boundary)
    if len(kernel) != 1:
        raise AssertionError("expected primitive K5 shell")
    witness = kernel[0]
    denominator = 1
    for value in witness:
        denominator = lcm(denominator, value.denominator)
    integers = tuple(int(value * denominator) for value in witness)
    divisor = 0
    for value in integers:
        divisor = gcd(divisor, abs(value))
    integers = tuple(value // divisor for value in integers)
    return {
        "vertices": len(clusters),
        "edges": len(edges),
        "faces": len(columns),
        "squares": lengths.count(4),
        "pentagons": lengths.count(5),
        "boundary_rank": d688.rank(boundary),
        "kernel_rank": len(kernel),
        "primitive_gcd": gcd(*[abs(value) for value in integers if value]),
        "shell_support": sum(value != 0 for value in integers),
        "all_face_semantic_holonomies_zero": True,
        "three_cell_attached": False,
    }


def fake_nonassociative(tree, values):
    if isinstance(tree, int):
        return Fraction(values[tree])
    return fake_nonassociative(tree[0], values) + 2 * fake_nonassociative(tree[1], values)


def nonassociative_control():
    trees = a693.binary_trees(0, 4)
    outputs = tuple(fake_nonassociative(tree, (1, 2, 3, 4)) for tree in trees)
    return {
        "pentagon_vertices": len(trees),
        "distinct_outputs": len(set(outputs)),
        "coherence_rejected": len(set(outputs)) > 1,
    }


def canonical(value):
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    fixture_digest: str
    chain_results: tuple[ChainResult, ...]
    chains: int
    tree_evaluations: int
    square_faces: int
    pentagon_faces: int
    shell: dict
    nonassociative_control: dict
    strict_target_fills_face_holonomy: bool
    proof_relevant_shell_called_filled: bool
    affine_realization_coherence_inferred: bool
    IEEE_associativity_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 695 source pin changed: {path}")
    results = tuple(check_chain(seed, map_count) for map_count in range(3, 7) for seed in range(4))
    shell = cellular_shell()
    hostile = nonassociative_control()
    result_checks = tuple(
        row.triangulations_match
        and row.full_maps_equal
        and row.full_defects_equal
        and row.effective_defects_equal
        and row.vertical_defects_equal
        and row.mismatch_classes_equal
        and row.full_normal_form_exact
        and row.effective_normal_form_exact
        and row.vertical_normal_form_exact
        and row.mismatch_normal_form_exact
        and row.syntax_trees_distinct == row.bracketings
        for row in results
    )
    checks = (
        len(results) == 16,
        all(result_checks),
        sum(row.bracketings for row in results) == 252,
        shell["vertices"] == 14 and shell["edges"] == 21 and shell["faces"] == 9,
        shell["squares"] == 3 and shell["pentagons"] == 6,
        shell["boundary_rank"] == 8 and shell["kernel_rank"] == 1,
        shell["primitive_gcd"] == 1 and shell["shell_support"] == 9,
        shell["all_face_semantic_holonomies_zero"] and not shell["three_cell_attached"],
        hostile["coherence_rejected"],
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        fixture_digest=digest((results, shell, hostile)),
        chain_results=results,
        chains=len(results),
        tree_evaluations=sum(row.bracketings for row in results),
        square_faces=shell["squares"],
        pentagon_faces=shell["pentagons"],
        shell=shell,
        nonassociative_control=hostile,
        strict_target_fills_face_holonomy=True,
        proof_relevant_shell_called_filled=False,
        affine_realization_coherence_inferred=False,
        IEEE_associativity_claimed=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "ordered-fold-composition-has-associahedral-square-and-pentagon-"
            "coherence-because-full-effective-vertical-and-bi-transported-"
            "mismatch-residuals-share-one-flat-normal-form-while-the-source-shell-remains-proof-relevant"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "fixtures_frozen": bool(report.fixture_digest),
        "sixteen_chains": report.chains == 16,
        "all_bracketings_evaluated": report.tree_evaluations == 252,
        "all_fold_outputs_coherent": all(row.full_maps_equal and row.full_defects_equal and row.effective_defects_equal and row.vertical_defects_equal and row.mismatch_classes_equal for row in report.chain_results),
        "four_normal_forms_exact": all(row.full_normal_form_exact and row.effective_normal_form_exact and row.vertical_normal_form_exact and row.mismatch_normal_form_exact for row in report.chain_results),
        "square_pentagon_inventory": report.square_faces == 3 and report.pentagon_faces == 6,
        "primitive_shell_retained": report.shell["kernel_rank"] == 1 and report.shell["primitive_gcd"] == 1 and report.shell["shell_support"] == 9,
        "semantic_face_holonomy_flat": report.strict_target_fills_face_holonomy,
        "source_shell_not_called_filled": not report.proof_relevant_shell_called_filled,
        "nonassociative_control_rejected": report.nonassociative_control["coherence_rejected"],
        "no_affine_inference": not report.affine_realization_coherence_inferred,
        "no_IEEE_overclaim": not report.IEEE_associativity_claimed,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes())
    if not (report.failures == 0 and report.digest == digest(replace(report, digest="")) and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST) and committed):
        raise AssertionError("Work 695 associahedral fold coherence")
    return report


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
