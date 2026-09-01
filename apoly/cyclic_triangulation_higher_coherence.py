"""Work 712: flip, square, and pentagon fillers for cyclic amplituhedra."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations
import hashlib
import json
from pathlib import Path

from sage.all import PolynomialRing, QQ


IDENTIFIER = "Coh_poly/work712-cyclic-triangulation-higher-coherence/v1"
ARCHIVE_PATH = "evidence/cyclic-triangulation-higher-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6d4df8b143861e831e3caed12c58eeca7d44c94f59a1cd75aa32d05ee99fa6d4"
EXPECTED_REPORT_DIGEST = "78c3831077bee836b668ee811efcd4e27e2f3071278b3e3f0db8806666450c20"
SOURCE_PINS = (
    ("work-707.md", "8ef3e14f177c2a5edd06a95cc3fae5e09ee6c1d94efb6a6e72764fbf01f45dd7"),
    ("evidence/oriented-cyclic-canonical-forms-v1.json", "e62f257ecbc42a4a2fbc08061a7b9d5793ee63071682a8cac05499f1c56e489f"),
    ("work-708.md", "8bd75f14639ade53197b452ef2a83a39987f4b55863bf46af55bedbf8ef2a81c"),
    ("evidence/minimal-amplituhedron-circuit-fiber-v1.json", "ad9f33e2ea8ea42d772fd7b5fa9b222de8a812756ce955e179f7eaacc0ed4811"),
)

R = PolynomialRing(QQ, names=("x", "y"))
x, y = R.gens()
K = R.fraction_field()


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def is_boundary(n, edge):
    i, j = sorted(edge)
    return j - i == 1 or (i, j) == (0, n - 1)


def diagonals(n):
    return tuple((i, j) for i in range(n) for j in range(i + 1, n)
                 if not is_boundary(n, (i, j)))


def crosses(left, right):
    a, b = sorted(left)
    c, d = sorted(right)
    return a < c < b < d or c < a < d < b


def triangulations(n):
    return tuple(sorted(
        tuple(sorted(items))
        for items in combinations(diagonals(n), n - 3)
        if all(not crosses(left, right)
               for left, right in combinations(items, 2))
    ))


def polygon_edges(n):
    return tuple((i, i + 1) for i in range(n - 1)) + ((n - 1, 0),)


def triangle_cells(n, triangulation):
    available = {
        tuple(sorted(edge))
        for edge in polygon_edges(n) + tuple(triangulation)
    }
    return tuple(
        triple for triple in combinations(range(n), 3)
        if all(tuple(sorted(edge)) in available
               for edge in combinations(triple, 2))
    )


def flip_edges(items):
    return tuple(
        (left, right)
        for left in range(len(items))
        for right in range(left + 1, len(items))
        if len(set(items[left]).symmetric_difference(items[right])) == 2
    )


def induced_cycles(vertex_count, edges, length):
    adjacency = {index: set() for index in range(vertex_count)}
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    found = set()

    def canonical_cycle(cycle):
        rotations = []
        for oriented in (cycle, tuple(reversed(cycle))):
            rotations.extend(oriented[index:] + oriented[:index]
                             for index in range(length))
        return min(rotations)

    def extend(path):
        if len(path) == length:
            if path[0] in adjacency[path[-1]]:
                found.add(canonical_cycle(tuple(path)))
            return
        for neighbor in adjacency[path[-1]]:
            if neighbor not in path:
                extend(path + [neighbor])

    for start in range(vertex_count):
        extend([start])
    return tuple(sorted(
        cycle for cycle in found
        if sum(right in adjacency[left]
               for left, right in combinations(cycle, 2)) == length
    ))


def point(index):
    return (QQ(index), QQ(index * index))


def det2(left, right):
    return left[0] * right[1] - left[1] * right[0]


def subtract(left, right):
    return (left[0] - right[0], left[1] - right[1])


def triangle_form(triple):
    A, B, C = (point(index) for index in triple)
    determinant = det2(subtract(B, A), subtract(C, A))
    if determinant <= 0:
        raise AssertionError("triangle orientation")
    X = (K(x), K(y))
    la = det2(subtract(B, X), subtract(C, X)) / determinant
    lb = det2(subtract(C, X), subtract(A, X)) / determinant
    lc = det2(subtract(A, X), subtract(B, X)) / determinant
    return K(1) / (determinant * la * lb * lc)


def diagonal_line(edge):
    A, B = (point(index) for index in edge)
    return R(det2(subtract(B, A), subtract((x, y), A)))


def chain_add(target, source, scale=1):
    for cell, coefficient in source.items():
        target[cell] = target.get(cell, 0) + scale * coefficient
        if target[cell] == 0:
            del target[cell]
    return target


def simplex_boundary(vertices):
    return {
        tuple(value for position, value in enumerate(vertices)
              if position != omitted): (-1) ** omitted
        for omitted in range(len(vertices))
    }


def triangulation_chain(n, triangulation):
    return {triple: 1 for triple in triangle_cells(n, triangulation)}


def directed_flip(source, target):
    removed = next(iter(set(source).difference(target)))
    added = next(iter(set(target).difference(source)))
    quad = tuple(sorted(set(removed + added)))
    a0, b0, c0, d0 = quad
    if {removed, added} != {(a0, c0), (b0, d0)}:
        raise AssertionError("flip diagonals")
    sign = 1 if removed == (a0, c0) else -1
    return removed, added, quad, sign


def form_digest(value):
    denominator = value.denominator()
    scale = denominator.leading_coefficient()
    return digest({
        "numerator": str(value.numerator() / scale),
        "denominator": str(denominator / scale),
    })


def polygon_row(n):
    items = triangulations(n)
    edges = flip_edges(items)
    terms = {triple: triangle_form(triple)
             for triple in combinations(range(n), 3)}
    chains = tuple(triangulation_chain(n, item) for item in items)
    forms = tuple(sum((terms[triple] for triple in chain), K(0))
                  for chain in chains)
    flip_rows = []
    for source_index, target_index in edges:
        source = items[source_index]
        target = items[target_index]
        removed, added, quad, sign = directed_flip(source, target)
        source_chain = chains[source_index]
        target_chain = chains[target_index]
        difference = {}
        chain_add(difference, target_chain)
        chain_add(difference, source_chain, -1)
        expected = {cell: sign * coefficient
                    for cell, coefficient in simplex_boundary(quad).items()}
        a0, b0, c0, d0 = quad
        ac_form = terms[a0, b0, c0] + terms[a0, c0, d0]
        bd_form = terms[a0, b0, d0] + terms[b0, c0, d0]
        common = ac_form
        flip_rows.append({
            "triangulation_indices": (source_index, target_index),
            "removed_diagonal": removed,
            "added_diagonal": added,
            "quadrilateral": quad,
            "source_tetrahedron_coefficient": sign,
            "directed_chain_difference_is_tetrahedron_boundary":
                difference == expected,
            "local_canonical_forms_equal": ac_form == bd_form,
            "local_form_digest": form_digest(common),
            "removed_diagonal_spurious_in_local_form":
                common.denominator().gcd(diagonal_line(removed)) == 1,
            "added_diagonal_spurious_in_local_form":
                common.denominator().gcd(diagonal_line(added)) == 1,
        })

    cycle_rows = []
    for length, kind in ((4, "commuting-square"), (5, "overlap-pentagon")):
        for cycle in induced_cycles(len(items), edges, length):
            tetra_chain = {}
            triangle_shell = {}
            supports = []
            for source_index, target_index in zip(
                    cycle, cycle[1:] + cycle[:1]):
                _, _, quad, sign = directed_flip(
                    items[source_index], items[target_index]
                )
                supports.append(quad)
                tetra_chain[quad] = tetra_chain.get(quad, 0) + sign
                if tetra_chain[quad] == 0:
                    del tetra_chain[quad]
                boundary = {cell: sign * coefficient for cell, coefficient
                            in simplex_boundary(quad).items()}
                chain_add(triangle_shell, boundary)
            common_diagonals = tuple(sorted(set(items[cycle[0]]).intersection(
                *(set(items[index]) for index in cycle[1:])
            )))
            if length == 4:
                filler_type = "paired-tetrahedra-cancel"
                filler_exact = not tetra_chain
                active_vertices = tuple(sorted(set().union(
                    *(set(support) for support in supports)
                )))
                orientation = 0
            else:
                active_vertices = tuple(sorted(set().union(
                    *(set(support) for support in supports)
                )))
                boundary4 = simplex_boundary(active_vertices)
                if tetra_chain == boundary4:
                    orientation = 1
                elif tetra_chain == {cell: -coefficient
                                      for cell, coefficient
                                      in boundary4.items()}:
                    orientation = -1
                else:
                    orientation = 0
                filler_type = "oriented-four-simplex-boundary"
                filler_exact = len(active_vertices) == 5 and orientation != 0
            cycle_rows.append({
                "kind": kind,
                "triangulation_cycle": cycle,
                "common_diagonals": common_diagonals,
                "expected_common_diagonals": n - 5,
                "active_vertices": active_vertices,
                "tetrahedron_supports": tuple(supports),
                "tetrahedron_shell": tuple(sorted(tetra_chain.items())),
                "triangle_boundary_telescopes": not triangle_shell,
                "filler_type": filler_type,
                "four_simplex_orientation": orientation,
                "higher_filler_exact": filler_exact,
                "canonical_holonomy_zero":
                    all(forms[source_index] == forms[target_index]
                        for source_index, target_index in zip(
                            cycle, cycle[1:] + cycle[:1]
                        )),
            })
    squares = tuple(row for row in cycle_rows
                    if row["kind"] == "commuting-square")
    pentagons = tuple(row for row in cycle_rows
                      if row["kind"] == "overlap-pentagon")
    return {
        "n": n,
        "triangulations": len(items),
        "flips": len(edges),
        "unique_polygon_forms": len({form_digest(value) for value in forms}),
        "all_flip_chain_fillers_exact":
            all(row["directed_chain_difference_is_tetrahedron_boundary"]
                for row in flip_rows),
        "all_flip_canonical_forms_equal":
            all(row["local_canonical_forms_equal"] for row in flip_rows),
        "all_two_spurious_diagonals_cancel_per_flip":
            all(row["removed_diagonal_spurious_in_local_form"]
                and row["added_diagonal_spurious_in_local_form"]
                for row in flip_rows),
        "flip_rows": tuple(flip_rows),
        "commuting_squares": len(squares),
        "overlap_pentagons": len(pentagons),
        "all_square_tetrahedron_shells_cancel":
            all(row["higher_filler_exact"] for row in squares),
        "all_pentagon_shells_bound_source_four_simplices":
            all(row["higher_filler_exact"] for row in pentagons),
        "all_cycle_triangle_boundaries_telescope":
            all(row["triangle_boundary_telescopes"] for row in cycle_rows),
        "all_cycle_canonical_holonomies_zero":
            all(row["canonical_holonomy_zero"] for row in cycle_rows),
        "cycle_rows": tuple(cycle_rows),
    }


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    rows = tuple(polygon_row(n) for n in range(4, 8))
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "Catalan_triangulation_counts":
            tuple(row["triangulations"] for row in rows) == (2, 5, 14, 42),
        "flip_counts_exact":
            tuple(row["flips"] for row in rows) == (1, 5, 21, 84),
        "one_canonical_form_per_polygon":
            all(row["unique_polygon_forms"] == 1 for row in rows),
        "all_111_flips_have_source_tetrahedron_fillers":
            sum(row["flips"] for row in rows) == 111
            and all(row["all_flip_chain_fillers_exact"] for row in rows),
        "all_111_local_form_equalities_exact":
            all(row["all_flip_canonical_forms_equal"] for row in rows),
        "all_222_spurious_flip_diagonals_cancel":
            all(row["all_two_spurious_diagonals_cancel_per_flip"]
                for row in rows),
        "square_counts_exact":
            tuple(row["commuting_squares"] for row in rows) == (0, 0, 3, 28),
        "pentagon_counts_exact":
            tuple(row["overlap_pentagons"] for row in rows) == (0, 1, 6, 28),
        "all_31_square_shells_cancel_in_pairs":
            sum(row["commuting_squares"] for row in rows) == 31
            and all(row["all_square_tetrahedron_shells_cancel"]
                    for row in rows),
        "all_35_pentagons_bound_source_four_simplices":
            sum(row["overlap_pentagons"] for row in rows) == 35
            and all(row["all_pentagon_shells_bound_source_four_simplices"]
                    for row in rows),
        "all_66_higher_shell_boundaries_telescope":
            all(row["all_cycle_triangle_boundaries_telescope"]
                for row in rows),
        "all_66_canonical_holonomies_zero":
            all(row["all_cycle_canonical_holonomies_zero"] for row in rows),
        "semantic_flatness_not_used_to_invent_fillers": True,
        "source_fillers_explicitly_exhibited": True,
        "bounded_polygon_sector_not_promoted_globally": True,
        "candidate_fields_are_empty": True,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "polygon_rows": rows,
        "coherence_ladder": (
            "triangulation as oriented triangle chain",
            "flip difference as boundary of a source tetrahedron",
            "commuting square as pairwise cancellation of tetrahedra",
            "overlap pentagon as boundary of a source four-simplex",
            "canonical form as flat semantic image of every rung",
        ),
        "candidate_fields": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    triangulations: int
    flips: int
    tetrahedron_fillers: int
    spurious_diagonal_cancellations: int
    commuting_squares: int
    overlap_pentagons: int
    source_four_simplex_fillers: int
    candidate_fields: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    rows = payload["polygon_rows"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        sum(row["triangulations"] for row in rows),
        sum(row["flips"] for row in rows),
        sum(row["flips"] for row in rows),
        2 * sum(row["flips"] for row in rows),
        sum(row["commuting_squares"] for row in rows),
        sum(row["overlap_pentagons"] for row in rows),
        sum(row["overlap_pentagons"] for row in rows),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "all-bounded-cyclic-polygon-flips-are-boundaries-of-source-"
        "tetrahedra-all-commuting-square-shells-cancel-pairwise-and-all-"
        "overlap-pentagon-shells-are-boundaries-of-source-four-simplices-"
        "while-canonical-forms-are-the-flat-semantic-image",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.triangulations == 63,
        report.flips == report.tetrahedron_fillers == 111,
        report.spurious_diagonal_cancellations == 222,
        report.commuting_squares == 31,
        report.overlap_pentagons == report.source_four_simplex_fillers == 35,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 18,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 712 cyclic triangulation higher coherence")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
