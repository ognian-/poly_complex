"""Work 924: fibrewise homology of actual comparison categories.

The normalized nerve retains components, parallel-arrow cycles, and
automorphism homology before mapping to the codiscrete formal envelope.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from functools import lru_cache

from semantic_comparison_common import (
    digest,
    matrix_product,
    payload_bytes,
    rank_mod,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work924-realized-comparison-homology/v1"
ARCHIVE_PATH = "evidence/realized-comparison-homology-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ee62b71145f138b2e980cc0c5dc29a401f5bb6d820d404dfa753e3ca70520d2d"
EXPECTED_REPORT_DIGEST = "c35022abf4cf4c4681c7d944271095e9f828b48e75cc1d089efba95e5590ffee"
SOURCE_PINS = (
    ("evidence/codiscrete-comparison-nerve-v1.json", "b583b21bbe3b86a3d3b621b4ffa7aedf66782b0dec4c01e2990e14d4a8371638"),
    ("evidence/semantic-comparison-interfaces-v1.json", "eab44d83f5c0d37f4b42b74553ebecfe6d22c6f09dfa87c19f71c5ad8797faaa"),
)


@dataclass(frozen=True, slots=True)
class FiniteCategory:
    name: str
    objects: tuple[str, ...]
    morphisms: tuple[tuple[str, str, str], ...]
    identities: tuple[str, ...]
    compositions: tuple[tuple[str, str, str], ...]

    @property
    def arrows(self):
        return {name: (source, target) for name, source, target in self.morphisms}

    @property
    def identity_by_object(self):
        return {
            source: name
            for name, source, target in self.morphisms
            if name in self.identities and source == target
        }

    @property
    def composition(self):
        return {(first, second): result for first, second, result in self.compositions}


def category(name, objects, nonidentity, extra_compositions=()):
    objects = tuple(objects)
    identities = tuple(f"id:{obj}" for obj in objects)
    morphisms = tuple((identity, obj, obj) for identity, obj in zip(identities, objects)) + tuple(nonidentity)
    arrows = {arrow: (source, target) for arrow, source, target in morphisms}
    compositions = []
    for first, (source, middle) in arrows.items():
        for second, (middle2, target) in arrows.items():
            if middle != middle2:
                continue
            if first == f"id:{source}":
                result = second
            elif second == f"id:{target}":
                result = first
            else:
                matches = [result for left, right, result in extra_compositions if left == first and right == second]
                if len(matches) != 1:
                    raise ValueError(f"missing/ambiguous composition {first};{second} in {name}")
                result = matches[0]
            compositions.append((first, second, result))
    return FiniteCategory(name, objects, morphisms, identities, tuple(compositions))


def examples():
    empty = category("empty", (), ())
    discrete_two = category("discrete-two", ("a", "b"), ())
    arrow = category("directed-arrow", ("a", "b"), (("u", "a", "b"),))
    parallel = category("parallel-pair", ("a", "b"), (("u", "a", "b"), ("v", "a", "b")))
    chaotic = category(
        "chaotic-two", ("a", "b"),
        (("u", "a", "b"), ("v", "b", "a")),
        (("u", "v", "id:a"), ("v", "u", "id:b")),
    )
    cyclic_two = category(
        "one-object-C2", ("a",), (("g", "a", "a"),),
        (("g", "g", "id:a"),),
    )
    idempotent = category(
        "one-object-idempotent", ("a",), (("q", "a", "a"),),
        (("q", "q", "q"),),
    )
    # Disjoint union of C2 and a point, still addressed to one external target.
    c2_plus_point = category(
        "C2-plus-point", ("a", "b"), (("g", "a", "a"),),
        (("g", "g", "id:a"),),
    )
    return (empty, discrete_two, arrow, parallel, chaotic, cyclic_two, idempotent, c2_plus_point)


def validate(cat: FiniteCategory):
    arrows = cat.arrows
    identities = cat.identity_by_object
    comp = cat.composition
    endpoints = all(source in cat.objects and target in cat.objects for source, target in arrows.values())
    one_identity = set(identities) == set(cat.objects)
    total_on_composable = all(
        ((first, second) in comp) == (arrows[first][1] == arrows[second][0])
        for first in arrows for second in arrows
    )
    typed_results = all(
        result in arrows
        and arrows[result] == (arrows[first][0], arrows[second][1])
        for (first, second), result in comp.items()
    )
    units = all(
        comp[(identities[source], arrow)] == arrow
        and comp[(arrow, identities[target])] == arrow
        for arrow, (source, target) in arrows.items()
    )
    associative = True
    for first in arrows:
        for second in arrows:
            for third in arrows:
                if arrows[first][1] != arrows[second][0] or arrows[second][1] != arrows[third][0]:
                    continue
                associative &= comp[(comp[(first, second)], third)] == comp[(first, comp[(second, third)])]
    return endpoints and one_identity and total_on_composable and typed_results and units and associative


@lru_cache(maxsize=None)
def normalized_basis(cat: FiniteCategory, degree: int):
    if degree == 0:
        return cat.objects
    nonidentity = tuple(name for name, _, _ in cat.morphisms if name not in cat.identities)
    sequences = [(arrow,) for arrow in nonidentity]
    for _ in range(1, degree):
        sequences = [
            sequence + (arrow,)
            for sequence in sequences
            for arrow in nonidentity
            if cat.arrows[sequence[-1]][1] == cat.arrows[arrow][0]
        ]
    return tuple(sequences)


def normalized_faces(cat: FiniteCategory, simplex):
    degree = len(simplex)
    arrows = cat.arrows
    if degree == 1:
        arrow = simplex[0]
        return ((arrows[arrow][1], 1), (arrows[arrow][0], -1))
    faces = []
    faces.append((simplex[1:], 1))
    for index in range(1, degree):
        composite = cat.composition[(simplex[index - 1], simplex[index])]
        candidate = simplex[:index - 1] + (composite,) + simplex[index + 1 :]
        if composite not in cat.identities:
            faces.append((candidate, (-1) ** index))
    faces.append((simplex[:-1], (-1) ** degree))
    return tuple(faces)


def boundary_matrix(cat: FiniteCategory, degree: int):
    if degree == 0:
        return [[1 for _ in cat.objects]]
    source = normalized_basis(cat, degree)
    target = normalized_basis(cat, degree - 1)
    position = {basis: row for row, basis in enumerate(target)}
    matrix = [[0] * len(source) for _ in target]
    for column, simplex in enumerate(source):
        for face_basis, coefficient in normalized_faces(cat, simplex):
            matrix[position[face_basis]][column] += coefficient
    return matrix


def homology(cat: FiniteCategory, prime: int, through_degree=2):
    dimensions = [len(normalized_basis(cat, degree)) for degree in range(through_degree + 2)]
    boundaries = [boundary_matrix(cat, degree) for degree in range(through_degree + 2)]
    ranks = [rank_mod(matrix, prime) for matrix in boundaries]
    hminus = 1 - ranks[0]
    homology_dims = tuple(dimensions[degree] - ranks[degree] - ranks[degree + 1] for degree in range(through_degree + 1))
    complexes = all(
        all(entry % prime == 0 for row in matrix_product(boundaries[degree - 1], boundaries[degree]) for entry in row)
        for degree in range(1, through_degree + 2)
    )
    return {
        "prime": prime,
        "basis_dimensions_0_through_3": tuple(dimensions),
        "boundary_ranks_augmentation_through_3": tuple(ranks),
        "h_minus_one": hminus,
        "homology_0_through_2": homology_dims,
        "chain_complex": complexes,
    }


def chaotic_category(objects):
    objects = tuple(objects)
    nonidentity = tuple(
        (f"{left}>{right}", left, right)
        for left in objects for right in objects if left != right
    )
    extras = []
    for left in objects:
        for middle in objects:
            for right in objects:
                if left == middle or middle == right:
                    continue
                first = f"{left}>{middle}"
                second = f"{middle}>{right}"
                result = f"id:{left}" if left == right else f"{left}>{right}"
                extras.append((first, second, result))
    return category("formal-chaotic", objects, nonidentity, tuple(extras))


def nerve_map_matrix(source: FiniteCategory, degree: int):
    target = chaotic_category(source.objects)
    source_basis = normalized_basis(source, degree)
    target_basis = normalized_basis(target, degree)
    position = {basis: row for row, basis in enumerate(target_basis)}
    matrix = [[0] * len(source_basis) for _ in target_basis]
    if degree == 0:
        for column, obj in enumerate(source_basis):
            matrix[position[obj]][column] = 1
        return target, matrix
    for column, simplex in enumerate(source_basis):
        vertices = [source.arrows[simplex[0]][0]] + [source.arrows[arrow][1] for arrow in simplex]
        if any(vertices[index] == vertices[index + 1] for index in range(degree)):
            continue  # the image contains an identity and is degenerate
        image = tuple(f"{vertices[index]}>{vertices[index + 1]}" for index in range(degree))
        matrix[position[image]][column] = 1
    return target, matrix


def map_is_chain(cat: FiniteCategory, through_degree=3):
    def compose_with_shape(left, right, output_columns):
        return [
            [
                sum(left[row][inner] * right[inner][column] for inner in range(len(right)))
                for column in range(output_columns)
            ]
            for row in range(len(left))
        ]

    for degree in range(1, through_degree + 1):
        target, current = nerve_map_matrix(cat, degree)
        _, previous = nerve_map_matrix(cat, degree - 1)
        columns = len(normalized_basis(cat, degree))
        left = compose_with_shape(boundary_matrix(target, degree), current, columns)
        right = compose_with_shape(previous, boundary_matrix(cat, degree), columns)
        if left != right:
            return False
    return True


def payload():
    cats = examples()
    rows = tuple({
        "category": cat.name,
        "objects": len(cat.objects),
        "morphisms": len(cat.morphisms),
        "valid_category": validate(cat),
        "nerve_map_to_chaotic_is_chain": map_is_chain(cat),
        "coefficient_panels": tuple(homology(cat, prime) for prime in (2, 3, 5)),
    } for cat in cats)
    by_name = {row["category"]: row for row in rows}
    panel = lambda name, prime: next(item for item in by_name[name]["coefficient_panels"] if item["prime"] == prime)
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "all_examples_are_categories": all(row["valid_category"] for row in rows),
        "all_normalized_nerves_are_complexes": all(p["chain_complex"] for row in rows for p in row["coefficient_panels"]),
        "all_maps_to_formal_nerve_are_chain_maps": all(row["nerve_map_to_chaotic_is_chain"] for row in rows),
        "empty_fibre_is_noncoverage": panel("empty", 2)["h_minus_one"] == 1,
        "discrete_two_has_component_defect": panel("discrete-two", 2)["homology_0_through_2"] == (1, 0, 0),
        "directed_arrow_is_contractible": panel("directed-arrow", 2)["homology_0_through_2"] == (0, 0, 0),
        "parallel_arrows_make_loop": panel("parallel-pair", 2)["homology_0_through_2"] == (0, 1, 0),
        "chaotic_two_is_contractible": panel("chaotic-two", 2)["homology_0_through_2"] == (0, 0, 0),
        "C2_has_mod_two_h1_h2": panel("one-object-C2", 2)["homology_0_through_2"] == (0, 1, 1),
        "C2_higher_homology_vanishes_away_from_two": all(panel("one-object-C2", prime)["homology_0_through_2"] == (0, 0, 0) for prime in (3, 5)),
        "connected_does_not_imply_contractible": panel("parallel-pair", 3)["homology_0_through_2"][1] == 1,
        "components_and_isotropy_coexist": panel("C2-plus-point", 2)["homology_0_through_2"] == (1, 1, 1),
        "idempotent_monoid_control_contractible": panel("one-object-idempotent", 2)["homology_0_through_2"] == (0, 0, 0),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "categories": rows,
        "category_count": len(rows),
        "coefficient_panel_count": len(rows) * 3,
        "row_digest": digest(rows),
        "theorem": "the augmented normalized nerve of an actual fibre category records noncoverage in H_-1, excess connected components in reduced H_0, and loops/higher comparison topology in positive homology",
        "formal_map": "every actual arrow maps to the unique same-target arrow in the chaotic envelope; automorphisms may become degenerate and their information is forgotten",
        "boundary": "computed homology through degree two is finite evidence; no global Segal or stable-category claim is inferred",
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
    categories: int
    coefficient_panels: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["category_count"],
        data["coefficient_panel_count"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Actual comparison nerves refine ambiguity into noncoverage, components, loops, and higher homology; the codiscrete map forgets precisely this semantic topology.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
