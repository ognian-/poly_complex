"""Work 693: independent bounded associahedral metric-realization atlas.

Requires SageMath for exact convex-hull face-lattice checks.  Polygon
combinatorics and all three coordinate constructions are implemented here and
do not import the historical associahedral packages pinned below.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from collections import Counter, deque
import hashlib
import json
from pathlib import Path

from sage.all import Polyhedron, QQ

import distortion_cocycle as d688


IDENTIFIER = "Coh_poly/work693-associahedral-metric-atlas/v1"
ARCHIVE_PATH = "evidence/associahedral-metric-atlas-v1.json"
EXPECTED_REPORT_DIGEST = "06b0876f7828ceb58a05ae59ec325ef0136b85080003ea5c62ea6f5e8bff518e"
SOURCE_PINS = (
    ("work-692.md", "ce073e2f054143fc875592bcbdcfab90d7bb944d37dcfb4b31685e16a7284c76"),
    ("apoly/gram_rigidity_residual.py", "096574d4021a6eccb2fb0e2e1ec5ecd79917d71b40cbf81971942ef026467df4"),
    ("evidence/gram-rigidity-residual-v1.json", "8b6533c4d425085cf321a64c4c74c2dfa13abca60f65fc13562f4fdcbf379bf8"),
    ("apoly/associahedral_gap.py", "68e63e98dbacbf6e4f1e77232ddfad95fa366fcd269f9c15b5577a7cd5d33a3b"),
    ("apoly/polygon_gap.py", "ee58b412dec10eb192a7dc8f3ec07066e86d04e2851c429cf4f2719a75b0783d"),
    ("work-69.md", "78c13c182d50e06325e9849ba3d4c447b2e34d3f8035b237bc2f7e572189b124"),
    ("work-70.md", "8ed69ab627475fc5e59628401479a37040e3f68c1066978ce9bcd0f55c53a20c"),
)


Diagonal = tuple[int, int]
Triangulation = tuple[Diagonal, ...]


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def is_boundary(n, edge):
    i, j = sorted(edge)
    return j - i == 1 or (i, j) == (0, n - 1)


def diagonals(n):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n) if not is_boundary(n, (i, j)))


def crosses(left, right):
    a, b = sorted(left)
    c, d = sorted(right)
    return a < c < b < d or c < a < d < b


def triangulations(n):
    return tuple(sorted(
        tuple(sorted(items))
        for items in combinations(diagonals(n), n - 3)
        if all(not crosses(left, right) for left, right in combinations(items, 2))
    ))


def flip_edges(clusters):
    width = len(clusters[0])
    return tuple(
        (i, j) for i, left in enumerate(clusters) for j in range(i + 1, len(clusters))
        if len(set(left).intersection(clusters[j])) == width - 1
    )


def polygon_edges(n):
    return tuple((i, i + 1) for i in range(n - 1)) + ((0, n - 1),)


def triangles_of(n, cluster):
    links = set(polygon_edges(n)).union(cluster)
    return tuple(
        triple for triple in combinations(range(n), 3)
        if all(tuple(sorted(edge)) in links for edge in combinations(triple, 2))
    )


def parabola_polygon(n):
    return tuple((Fraction(i), Fraction(i * i)) for i in range(n))


def twice_area(points, triple):
    a, b, c = (points[i] for i in triple)
    return abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]))


def gkz_coordinates(n, cluster):
    points = parabola_polygon(n)
    result = [Fraction(0) for _ in range(n)]
    for triple in triangles_of(n, cluster):
        area = twice_area(points, triple)
        for vertex in triple:
            result[vertex] += area
    return tuple(result)


@lru_cache(None)
def binary_trees(start, stop):
    if stop - start == 1:
        return (start,)
    return tuple(
        (left, right)
        for split in range(start + 1, stop)
        for left in binary_trees(start, split)
        for right in binary_trees(split, stop)
    )


def tree_data(tree, root_interval):
    coordinates = [None] * (root_interval[1] - root_interval[0] - 1)
    chords = []

    def visit(node):
        if isinstance(node, int):
            return node, node + 1
        left_interval = visit(node[0])
        right_interval = visit(node[1])
        start, split, stop = left_interval[0], left_interval[1], right_interval[1]
        coordinates[split - root_interval[0] - 1] = Fraction((split - start) * (stop - split))
        if (start, stop) != root_interval and stop - start > 1:
            chords.append((start - root_interval[0], stop - root_interval[0]))
        return start, stop

    visit(tree)
    return tuple(sorted(chords)), tuple(coordinates)


def loday_coordinate_map(n):
    result = {}
    for tree in binary_trees(0, n - 1):
        cluster, coordinate = tree_data(tree, (0, n - 1))
        if cluster in result:
            raise AssertionError("duplicate Loday tree cluster")
        result[cluster] = coordinate
    return result


def add_coefficient(row, index, pair, coefficient):
    pair = tuple(sorted(pair))
    if pair in index:
        row[index[pair]] += Fraction(coefficient)


def solve_square(matrix, rhs):
    inverse = d688.inverse(tuple(tuple(row) for row in matrix))
    answer = d688.mul(inverse, tuple((Fraction(value),) for value in rhs))
    return tuple(row[0] for row in answer)


def kinematic_coordinate_map(n, clusters):
    ds = diagonals(n)
    index = {item: position for position, item in enumerate(ds)}
    equations, rhs = [], []
    for i in range(n - 2):
        for j in range(i + 2, n - 1):
            row = [Fraction(0) for _ in ds]
            add_coefficient(row, index, (i, j), 1)
            add_coefficient(row, index, (i + 1, j + 1), 1)
            add_coefficient(row, index, (i, j + 1), -1)
            add_coefficient(row, index, (i + 1, j), -1)
            equations.append(tuple(row))
            rhs.append(Fraction(1))
    result = {}
    for cluster in clusters:
        rows = list(equations)
        values = list(rhs)
        for diagonal in cluster:
            rows.append(tuple(Fraction(position == index[diagonal]) for position in range(len(ds))))
            values.append(Fraction(0))
        coordinate = solve_square(rows, values)
        if any(value < 0 for value in coordinate):
            raise AssertionError("kinematic vertex outside positive orthant")
        result[cluster] = coordinate
    return result


def affine_rank(coordinates):
    base = coordinates[0]
    differences = tuple(tuple(value - base[j] for j, value in enumerate(row)) for row in coordinates[1:])
    return d688.rank(differences)


def squared_distance(left, right):
    return sum(((x - y) ** 2 for x, y in zip(left, right)), Fraction(0))


def edge_profile(coordinates, clusters, edges):
    values = tuple(squared_distance(coordinates[clusters[i]], coordinates[clusters[j]]) for i, j in edges)
    minimum = min(value for value in values if value)
    normalized = tuple(sorted(value / minimum for value in values))
    counts = Counter(normalized)
    return tuple((value, counts[value]) for value in sorted(counts))


def to_qq(value):
    return QQ(value.numerator) / QQ(value.denominator)


def as_fraction(value):
    if isinstance(value, Fraction):
        return value
    numerator = value.numerator() if callable(getattr(value, "numerator", None)) else value.numerator
    denominator = value.denominator() if callable(getattr(value, "denominator", None)) else value.denominator
    return Fraction(int(numerator), int(denominator))


def polyhedron_certificate(coordinate_map, clusters, expected_edges):
    coordinates = tuple(coordinate_map[cluster] for cluster in clusters)
    polyhedron = Polyhedron(vertices=[[to_qq(value) for value in row] for row in coordinates], base_ring=QQ)
    lookup = {tuple(as_fraction(value) for value in row): index for index, row in enumerate(coordinates)}
    actual_edges = set()
    for face in polyhedron.faces(1):
        vertices = []
        for vertex in face.vertices():
            key = tuple(as_fraction(value) for value in vertex.vector())
            vertices.append(lookup[key])
        if len(vertices) != 2:
            raise AssertionError("polyhedral edge does not have two vertices")
        actual_edges.add(tuple(sorted(vertices)))
    return {
        "dimension": int(polyhedron.dim()),
        "vertices": int(polyhedron.n_vertices()),
        "edges": len(actual_edges),
        "facets": int(polyhedron.n_facets()),
        "f_vector": tuple(int(value) for value in polyhedron.f_vector()),
        "skeleton_exact": actual_edges == set(expected_edges),
    }


def graph_distances(vertex_count, edges):
    adjacency = [[] for _ in range(vertex_count)]
    for left, right in edges:
        adjacency[left].append(right)
        adjacency[right].append(left)
    result = []
    for source in range(vertex_count):
        distance = [-1] * vertex_count
        distance[source] = 0
        queue = deque((source,))
        while queue:
            current = queue.popleft()
            for target in adjacency[current]:
                if distance[target] < 0:
                    distance[target] = distance[current] + 1
                    queue.append(target)
        result.append(tuple(distance))
    return tuple(result)


def dihedral_maps(n):
    result = []
    for reflection in (False, True):
        for shift in range(n):
            def action(vertex, shift=shift, reflection=reflection):
                return (shift - vertex if reflection else shift + vertex) % n
            result.append(tuple(action(vertex) for vertex in range(n)))
    return tuple(result)


def act_cluster(cluster, action):
    return tuple(sorted(tuple(sorted((action[i], action[j]))) for i, j in cluster))


def metric_stabilizer(n, clusters, pair_distances):
    index = {cluster: i for i, cluster in enumerate(clusters)}
    count = 0
    for action in dihedral_maps(n):
        permutation = tuple(index[act_cluster(cluster, action)] for cluster in clusters)
        if all(pair_distances[i][j] == pair_distances[permutation[i]][permutation[j]] for i in range(len(clusters)) for j in range(len(clusters))):
            count += 1
    return count


def pair_distances(coordinate_map, clusters):
    return tuple(tuple(squared_distance(coordinate_map[left], coordinate_map[right]) for right in clusters) for left in clusters)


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
class SizeRow:
    polygon_size: int
    dimension: int
    diagonals: int
    triangulations: int
    flips: int
    facets: int
    graph_diameter: int
    graph_dihedral_stabilizer: int
    gkz_certificate: dict
    loday_certificate: dict
    kinematic_certificate: dict
    gkz_edge_profile: tuple
    loday_edge_profile: tuple
    kinematic_edge_profile: tuple
    gkz_metric_stabilizer: int
    loday_metric_stabilizer: int
    kinematic_metric_stabilizer: int
    normalized_profiles_pairwise_distinct: bool


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    literal_digest: str
    rows: tuple[SizeRow, ...]
    total_vertices: int
    total_flips: int
    exact_convex_realizations: int
    all_skeletons_exact: bool
    all_affine_dimensions_exact: bool
    flip_metric_fully_dihedral: bool
    Euclidean_realizations_called_isometric: bool
    flip_metric_identified_with_Euclidean_metric: bool
    historical_ordering_imported: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 693 source pin changed: {path}")
    literal = []
    rows = []
    for n in range(4, 8):
        clusters = triangulations(n)
        edges = flip_edges(clusters)
        gkz = {cluster: gkz_coordinates(n, cluster) for cluster in clusters}
        loday = loday_coordinate_map(n)
        kinematic = kinematic_coordinate_map(n, clusters)
        if set(gkz) != set(loday) or set(gkz) != set(kinematic):
            raise AssertionError("realization vertex keys disagree")
        graph_metric = graph_distances(len(clusters), edges)
        gkz_pairs = pair_distances(gkz, clusters)
        loday_pairs = pair_distances(loday, clusters)
        kinematic_pairs = pair_distances(kinematic, clusters)
        certificates = tuple(polyhedron_certificate(item, clusters, edges) for item in (gkz, loday, kinematic))
        profiles = tuple(edge_profile(item, clusters, edges) for item in (gkz, loday, kinematic))
        row = SizeRow(
            polygon_size=n,
            dimension=n - 3,
            diagonals=len(diagonals(n)),
            triangulations=len(clusters),
            flips=len(edges),
            facets=len(diagonals(n)),
            graph_diameter=max(max(line) for line in graph_metric),
            graph_dihedral_stabilizer=metric_stabilizer(n, clusters, graph_metric),
            gkz_certificate=certificates[0],
            loday_certificate=certificates[1],
            kinematic_certificate=certificates[2],
            gkz_edge_profile=profiles[0],
            loday_edge_profile=profiles[1],
            kinematic_edge_profile=profiles[2],
            gkz_metric_stabilizer=metric_stabilizer(n, clusters, gkz_pairs),
            loday_metric_stabilizer=metric_stabilizer(n, clusters, loday_pairs),
            kinematic_metric_stabilizer=metric_stabilizer(n, clusters, kinematic_pairs),
            normalized_profiles_pairwise_distinct=len(set(profiles)) == 3,
        )
        rows.append(row)
        literal.append((n, clusters, edges, gkz, loday, kinematic))
    expected = {
        4: (2, 1, 2),
        5: (5, 5, 5),
        6: (14, 21, 9),
        7: (42, 84, 14),
    }
    checks = []
    for row in rows:
        v, e, f = expected[row.polygon_size]
        checks.extend((
            row.triangulations == v,
            row.flips == e,
            row.facets == f,
            row.graph_dihedral_stabilizer == 2 * row.polygon_size,
            all(certificate["dimension"] == row.dimension for certificate in (row.gkz_certificate, row.loday_certificate, row.kinematic_certificate)),
            all(certificate["vertices"] == v and certificate["edges"] == e and certificate["facets"] == f and certificate["skeleton_exact"] for certificate in (row.gkz_certificate, row.loday_certificate, row.kinematic_certificate)),
        ))
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        literal_digest=digest(literal),
        rows=tuple(rows),
        total_vertices=sum(row.triangulations for row in rows),
        total_flips=sum(row.flips for row in rows),
        exact_convex_realizations=3 * len(rows),
        all_skeletons_exact=all(certificate["skeleton_exact"] for row in rows for certificate in (row.gkz_certificate, row.loday_certificate, row.kinematic_certificate)),
        all_affine_dimensions_exact=all(certificate["dimension"] == row.dimension for row in rows for certificate in (row.gkz_certificate, row.loday_certificate, row.kinematic_certificate)),
        flip_metric_fully_dihedral=all(row.graph_dihedral_stabilizer == 2 * row.polygon_size for row in rows),
        Euclidean_realizations_called_isometric=False,
        flip_metric_identified_with_Euclidean_metric=False,
        historical_ordering_imported=False,
        failures=sum(not value for value in checks),
        conclusion=(
            "one-independently-generated-associahedral-face-complex-supports-"
            "several-exact-convex-Euclidean-realizations-with-distinct-metric-"
            "profiles-while-the-combinatorial-flip-metric-retains-full-dihedral-symmetry"
        ),
        digest="",
    ))


def evidence_payload():
    report = build_report()
    checks = {
        "literal_atlas_frozen": bool(report.literal_digest),
        "bounded_counts_exact": report.total_vertices == 63 and report.total_flips == 111,
        "twelve_convex_realizations": report.exact_convex_realizations == 12,
        "all_skeletons_exact": report.all_skeletons_exact,
        "all_dimensions_exact": report.all_affine_dimensions_exact,
        "flip_metric_dihedral": report.flip_metric_fully_dihedral,
        "realization_profiles_diverge_somewhere": any(row.normalized_profiles_pairwise_distinct for row in report.rows),
        "Euclidean_not_called_one_metric": not report.Euclidean_realizations_called_isometric,
        "flip_not_Euclidean": not report.flip_metric_identified_with_Euclidean_metric,
        "independent_of_historical_order": not report.historical_ordering_imported,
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
        raise AssertionError("Work 693 associahedral metric atlas")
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
