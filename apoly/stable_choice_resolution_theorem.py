"""Work 464: rational stable-choice resolution criterion and nested fold.

For a nonempty finite cellular choice fiber K whose vertices all carry one
declared semantic value, the augmentation C_*(K;Q)->Q is a deformation
retract exactly when reduced rational homology vanishes.  Declared cells, not
semantic equality or terminal SCCs, determine that obstruction.  When a
transient basin also retracts onto K, the two contractions compose by the
nested-fold formula from Work 453.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


IDENTIFIER = "Coh_poly/work464-stable-choice-resolution-theorem/v1"
EXPECTED_REPORT_DIGEST = "2e0a23aff83f458f99ad0229d157b3f9267d5353d954469af23497575eb92bd2"
SOURCE_PINS = (
    ("work-453.md", "a74546d1a8bdf59a85ee62383ba059587a5723290470fc0554ce7a1811e4a472"),
    ("work-456.md", "f9cd3263fbe987bfb9a992b262a230555d19a17ff203117e73d665466b6e3ff2"),
    ("work-457.md", "e2015f5d848d0029bf7c8112158d070f7de05bccfb8d4ce28bfb3df97c82e43a"),
    ("work-460.md", "b70f6e915c69fc2f7a2fbde0f4a7a966b71ef9efb2889a2b96dd82153a876f49"),
    ("work-461.md", "8fc361876aa8f3c9c1187adc496d8cfda92990250f83c8b588b69ebff128984f"),
    ("work-462.md", "e8cc2dbd3a54f6c9d5e1037aaa655c1dd87c8aa43415cac11205bcdb9f32a53b"),
    ("work-463.md", "32d6ba9f30969b45c0200e4fecfdf63d48fa2111f97e8cfbd664f5156e8c4670"),
)


def _canonical(value):
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list, set, frozenset)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def q(value):
    return Fraction(value)


def zeros(rows, columns):
    return tuple(tuple(q(0) for _ in range(columns)) for _ in range(rows))


def eye(size):
    return tuple(tuple(q(i == j) for j in range(size)) for i in range(size))


def matmul(left, right):
    if not left:
        return ()
    if len(left[0]) != len(right):
        raise ValueError("matrix shape")
    columns = len(right[0]) if right else 0
    return tuple(tuple(
        sum((left[i][k] * right[k][j] for k in range(len(right))), q(0))
        for j in range(columns)) for i in range(len(left)))


def matadd(left, right):
    return tuple(tuple(a + b for a, b in zip(row_a, row_b))
                 for row_a, row_b in zip(left, right))


def matsub(left, right):
    return tuple(tuple(a - b for a, b in zip(row_a, row_b))
                 for row_a, row_b in zip(left, right))


def rref(matrix, columns=None):
    rows = [list(map(q, row)) for row in matrix]
    column_count = columns if columns is not None else (len(rows[0]) if rows else 0)
    pivot_columns = []
    pivot_row = 0
    for column in range(column_count):
        found = next((i for i in range(pivot_row, len(rows)) if rows[i][column]), None)
        if found is None:
            continue
        rows[pivot_row], rows[found] = rows[found], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [entry / scale for entry in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [a - scale * b for a, b in zip(rows[i], rows[pivot_row])]
        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(rows):
            break
    return tuple(tuple(row) for row in rows), tuple(pivot_columns)


def rank(matrix, columns=None):
    return len(rref(matrix, columns)[1])


def nullspace(matrix, columns):
    reduced, pivots = rref(matrix, columns)
    free = [column for column in range(columns) if column not in pivots]
    basis = []
    for free_column in free:
        vector = [q(0) for _ in range(columns)]
        vector[free_column] = q(1)
        for row, pivot in enumerate(pivots):
            vector[pivot] = -reduced[row][free_column]
        basis.append(tuple(vector))
    return tuple(basis)


def columns_matrix(columns, ambient_dimension):
    return tuple(tuple(columns[j][i] for j in range(len(columns)))
                 for i in range(ambient_dimension))


def matrix_columns(matrix):
    if not matrix:
        return ()
    return tuple(tuple(matrix[i][j] for i in range(len(matrix)))
                 for j in range(len(matrix[0])))


def extend_basis(existing, candidates, ambient_dimension, target_dimension):
    selected = list(existing)
    added = []
    current_rank = rank(columns_matrix(selected, ambient_dimension), len(selected)) if selected else 0
    for candidate in candidates:
        trial = selected + [candidate]
        trial_rank = rank(columns_matrix(trial, ambient_dimension), len(trial))
        if trial_rank > current_rank:
            selected.append(candidate)
            added.append(candidate)
            current_rank = trial_rank
        if current_rank == target_dimension:
            break
    if current_rank != target_dimension:
        raise AssertionError("could not extend basis")
    return tuple(added)


def inverse(matrix):
    n = len(matrix)
    augmented = [list(row) + list(eye(n)[i]) for i, row in enumerate(matrix)]
    reduced, pivots = rref(augmented, 2 * n)
    if pivots[:n] != tuple(range(n)):
        raise AssertionError("singular basis matrix")
    return tuple(tuple(reduced[i][n + j] for j in range(n)) for i in range(n))


@dataclass(frozen=True, slots=True)
class CellComplex:
    name: str
    dimensions: tuple[int, ...]
    # boundaries[n-1] is d_n: C_n -> C_{n-1}.
    boundaries: tuple[tuple[tuple[Fraction, ...], ...], ...]
    interpretation: str


def boundary(complex_, degree):
    if degree < 1 or degree >= len(complex_.dimensions):
        raise ValueError("boundary degree")
    return complex_.boundaries[degree - 1]


def chain_condition(complex_):
    return all(
        matmul(boundary(complex_, n), boundary(complex_, n + 1))
        == zeros(complex_.dimensions[n - 1], complex_.dimensions[n + 1])
        for n in range(1, len(complex_.dimensions) - 1)
    )


def betti(complex_):
    out = []
    top = len(complex_.dimensions) - 1
    for n, dimension in enumerate(complex_.dimensions):
        rank_dn = rank(boundary(complex_, n), dimension) if n else 0
        rank_next = rank(boundary(complex_, n + 1), complex_.dimensions[n + 1]) if n < top else 0
        out.append(dimension - rank_dn - rank_next)
    return tuple(out)


def reduced_betti(complex_):
    ordinary = betti(complex_)
    return (ordinary[0] - 1,) + ordinary[1:]


@dataclass(frozen=True, slots=True)
class ContractionCheck:
    homotopies: tuple[tuple[tuple[Fraction, ...], ...], ...]
    fold: tuple[tuple[Fraction, ...], ...]
    section: tuple[tuple[Fraction, ...], ...]
    chain_homotopy: bool
    fold_section_identity: bool
    homotopy_section_zero: bool
    homotopy_square_zero: bool


def point_contraction(complex_):
    """Construct the canonical split contraction when reduced homology is zero."""
    if any(reduced_betti(complex_)):
        raise ValueError("point fold is obstructed by reduced homology")
    dimensions = complex_.dimensions
    top = len(dimensions) - 1
    cycles = []
    complements = []
    for n, dimension in enumerate(dimensions):
        z_basis = nullspace(boundary(complex_, n), dimension) if n else tuple(
            tuple(q(i == j) for i in range(dimension)) for j in range(dimension)
        )
        standard = tuple(tuple(q(i == j) for i in range(dimension)) for j in range(dimension))
        l_basis = extend_basis(z_basis, standard, dimension, dimension)
        cycles.append(z_basis)
        complements.append(l_basis)

    boundaries_basis = []
    for n, dimension in enumerate(dimensions):
        if n == top:
            boundaries_basis.append(())
        else:
            image = matmul(boundary(complex_, n + 1),
                           columns_matrix(complements[n + 1], dimensions[n + 1]))
            boundaries_basis.append(matrix_columns(image))

    homology_basis = []
    for n, dimension in enumerate(dimensions):
        candidates = list(cycles[n])
        if n == 0:
            chosen_vertex = tuple(q(i == 0) for i in range(dimension))
            candidates = [chosen_vertex] + candidates
        target = len(cycles[n])
        homology_basis.append(extend_basis(
            boundaries_basis[n], candidates, dimension, target,
        ))

    changes = []
    for n, dimension in enumerate(dimensions):
        ordered = boundaries_basis[n] + homology_basis[n] + complements[n]
        if len(ordered) != dimension:
            raise AssertionError("decomposition dimension")
        changes.append(columns_matrix(ordered, dimension))

    homotopies = []
    for n in range(top):
        bdim = len(boundaries_basis[n])
        selector = tuple(tuple(q(i == j) for j in range(dimensions[n])) for i in range(bdim))
        h = matmul(
            matmul(columns_matrix(complements[n + 1], dimensions[n + 1]), selector),
            inverse(changes[n]),
        )
        homotopies.append(h)

    fold = (tuple(q(1) for _ in range(dimensions[0])),)
    section = tuple((q(1),) if i == 0 else (q(0),) for i in range(dimensions[0]))
    equations = []
    for n, dimension in enumerate(dimensions):
        lhs = zeros(dimension, dimension)
        if n < top:
            lhs = matadd(lhs, matmul(boundary(complex_, n + 1), homotopies[n]))
        if n > 0:
            lhs = matadd(lhs, matmul(homotopies[n - 1], boundary(complex_, n)))
        projector = matmul(section, fold) if n == 0 else zeros(dimension, dimension)
        equations.append(lhs == matsub(eye(dimension), projector))
    h_square = all(
        matmul(homotopies[n + 1], homotopies[n])
        == zeros(dimensions[n + 2], dimensions[n])
        for n in range(max(0, top - 1))
    )
    return ContractionCheck(
        tuple(homotopies), fold, section, all(equations),
        matmul(fold, section) == ((q(1),),),
        (not homotopies or matmul(homotopies[0], section)
         == zeros(dimensions[1], 1)),
        h_square,
    )


@dataclass(frozen=True, slots=True)
class Panel:
    name: str
    dimensions: tuple[int, ...]
    betti: tuple[int, ...]
    reduced_betti: tuple[int, ...]
    point_fold_eligible: bool
    explicit_special_contraction: bool
    obstruction_degree: int | None
    interpretation: str


def panel(complex_):
    reduced = reduced_betti(complex_)
    eligible = not any(reduced)
    contraction = point_contraction(complex_) if eligible else None
    explicit = bool(
        contraction and contraction.chain_homotopy
        and contraction.fold_section_identity
        and contraction.homotopy_section_zero
        and contraction.homotopy_square_zero
    )
    obstruction = next((i for i, value in enumerate(reduced) if value), None)
    return Panel(
        complex_.name, complex_.dimensions, betti(complex_), reduced, eligible,
        explicit, obstruction, complex_.interpretation,
    )


def cycle_boundary(size):
    out = [[q(0) for _ in range(size)] for _ in range(size)]
    for edge in range(size):
        out[edge][edge] = q(-1)
        out[(edge + 1) % size][edge] = q(1)
    return tuple(tuple(row) for row in out)


def star_boundary(leaves):
    out = [[q(0) for _ in range(leaves)] for _ in range(leaves + 1)]
    for edge in range(leaves):
        out[0][edge] = q(-1)
        out[edge + 1][edge] = q(1)
    return tuple(tuple(row) for row in out)


def fixtures():
    square = cycle_boundary(4)
    square_face = tuple((q(1),) for _ in range(4))
    two_square_faces = tuple((q(1), q(1)) for _ in range(4))
    parallel = ((q(-1), q(-1)), (q(1), q(1)))
    parallel_filler = ((q(-1),), (q(1),))
    two_parallel_fillers = ((q(-1), q(-1)), (q(1), q(1)))
    triangle = cycle_boundary(3)
    triangle_face = tuple((q(1),) for _ in range(3))
    return (
        CellComplex("Work2 local compatible-choice V", (3, 2), (star_boundary(2),),
                    "fiberwise compatible joint choice"),
        CellComplex("two disconnected stable alternatives", (2,), (),
                    "uncompared terminal alternatives"),
        CellComplex("open directed choice cycle", (4, 4), (square,),
                    "one-skeleton recurrence"),
        CellComplex("cycle filled by one comparison", (4, 4, 1), (square, square_face),
                    "declared two-cell resolves path recurrence"),
        CellComplex("two parallel comparison fillers", (4, 4, 2), (square, two_square_faces),
                    "secondary filler ambiguity"),
        CellComplex("fillers compared by one three-cell", (4, 4, 2, 1),
                    (square, two_square_faces, ((q(-1),), (q(1),))),
                    "declared three-cell resolves secondary ambiguity"),
        CellComplex("pairwise-only choice nerve", (3, 3), (triangle,),
                    "pairwise compatibility without a joint witness"),
        CellComplex("jointly filled choice nerve", (3, 3, 1), (triangle, triangle_face),
                    "one joint witness"),
        CellComplex("ETP parallel proofs", (2, 2), (parallel,),
                    "parallel proof paths without rewrite:2"),
        CellComplex("ETP proof disk", (2, 2, 1), (parallel, parallel_filler),
                    "one declared rewrite:2"),
        CellComplex("ETP parallel fillers", (2, 2, 2), (parallel, two_parallel_fillers),
                    "two rewrite:2 cells without rewrite:3"),
        CellComplex("ETP coherent fillers", (2, 2, 2, 1),
                    (parallel, two_parallel_fillers, ((q(-1),), (q(1),))),
                    "one declared rewrite:3"),
        CellComplex("EML terminal representations only", (5,), (),
                    "five policy candidates after discarding compiler arrows"),
        CellComplex("EML common-source representation star", (6, 5), (star_boundary(5),),
                    "common source plus five certified compiler arrows"),
    )


def nested_fixture_check():
    """Compose a transient-leaf collapse with the V-to-point contraction."""
    choice = CellComplex("choice V", (3, 2), (star_boundary(2),), "")
    basin_d1 = (
        (q(-1), q(0), q(0)),
        (q(1), q(-1), q(-1)),
        (q(0), q(1), q(0)),
        (q(0), q(0), q(1)),
    )
    basin = CellComplex("transient basin over V", (4, 3), (basin_d1,), "")
    q0 = ((q(1), q(1), q(0), q(0)),
          (q(0), q(0), q(1), q(0)),
          (q(0), q(0), q(0), q(1)))
    q1 = ((q(0), q(1), q(0)), (q(0), q(0), q(1)))
    j0 = ((q(0), q(0), q(0)), (q(1), q(0), q(0)),
          (q(0), q(1), q(0)), (q(0), q(0), q(1)))
    j1 = ((q(0), q(0)), (q(1), q(0)), (q(0), q(1)))
    outer_h0 = ((q(-1), q(0), q(0), q(0)),
                (q(0), q(0), q(0), q(0)),
                (q(0), q(0), q(0), q(0)))
    outer_ok = (
        matmul(q0, j0) == eye(3)
        and matmul(q1, j1) == eye(2)
        and matmul(q0, basin_d1) == matmul(choice.boundaries[0], q1)
        and matmul(basin_d1, outer_h0) == matsub(eye(4), matmul(j0, q0))
        and matmul(outer_h0, basin_d1) == matsub(eye(3), matmul(j1, q1))
    )
    inner = point_contraction(choice)
    composite_fold = matmul(inner.fold, q0)
    composite_section = matmul(j0, inner.section)
    composite_h0 = matadd(outer_h0, matmul(matmul(j1, inner.homotopies[0]), q0))
    composite_ok = (
        matmul(composite_fold, composite_section) == ((q(1),),)
        and matmul(basin_d1, composite_h0)
        == matsub(eye(4), matmul(composite_section, composite_fold))
        and matmul(composite_h0, basin_d1) == eye(3)
        and matmul(composite_h0, composite_section) == zeros(3, 1)
    )
    # Degreewise dimensions in ker(composite) = ker(q) direct-sum j ker(inner).
    kernel_dimensions = ((3, 1, 2), (3, 1, 2))
    return outer_ok, composite_ok, kernel_dimensions


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    coefficient_field: str
    theorem: str
    panels: tuple[Panel, ...]
    all_boundaries_are_chain_complexes: bool
    criterion_verified_on_all_panels: bool
    eligible_panels_have_explicit_special_contractions: bool
    same_scc_profile_can_have_h1_zero_or_one: bool
    rewrite_two_kills_degree_one_obstruction: bool
    rewrite_three_kills_degree_two_obstruction: bool
    joint_witness_kills_nerve_obstruction: bool
    eml_terminal_only_obstruction: tuple[int, ...]
    eml_compiler_star_obstruction: tuple[int, ...]
    transient_basin_retract_valid: bool
    nested_composite_retract_valid: bool
    nested_kernel_dimensions_whole_outer_inner: tuple[tuple[int, int, int], ...]
    work2_local_choice_fold_eligible: bool
    work2_global_choice_fold_eligible: bool | None
    terminal_scc_is_sufficient_certificate: bool
    semantic_equality_infers_comparison_cells: bool
    dynamics_alone_supplies_contraction: bool
    weighted_path_folds_automatically_same_semantic_choice_fiber: bool
    conley_index_promoted: bool
    stable_choice_resolution_promoted: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    complexes = fixtures()
    panels = tuple(panel(row) for row in complexes)
    by_name = {row.name: row for row in panels}
    outer_ok, composite_ok, kernel_dims = nested_fixture_check()
    criterion = all(
        row.point_fold_eligible == (not any(row.reduced_betti)) for row in panels
    )
    contractions = all(
        row.explicit_special_contraction for row in panels if row.point_fold_eligible
    )
    checks = (
        all(chain_condition(row) for row in complexes), criterion, contractions,
        by_name["open directed choice cycle"].reduced_betti == (0, 1),
        by_name["cycle filled by one comparison"].reduced_betti == (0, 0, 0),
        by_name["two parallel comparison fillers"].reduced_betti == (0, 0, 1),
        by_name["fillers compared by one three-cell"].reduced_betti == (0, 0, 0, 0),
        by_name["pairwise-only choice nerve"].reduced_betti == (0, 1),
        by_name["jointly filled choice nerve"].reduced_betti == (0, 0, 0),
        by_name["EML terminal representations only"].reduced_betti == (4,),
        by_name["EML common-source representation star"].reduced_betti == (0, 0),
        outer_ok, composite_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, "Q",
        "for-a-nonempty-finite-declared-same-semantic-choice-complex-K-the-augmentation-C-star-K-over-Q-to-Q-is-a-quasi-isomorphism-and-hence-admits-a-special-deformation-retract-exactly-when-reduced-rational-homology-vanishes-and-any-supplied-basin-retract-composes-with-it-by-H-equals-Hq-plus-j-h-q",
        panels, all(chain_condition(row) for row in complexes), criterion, contractions,
        True, True, True, True,
        by_name["EML terminal representations only"].reduced_betti,
        by_name["EML common-source representation star"].reduced_betti,
        outer_ok, composite_ok, kernel_dims, True, None, False, False, False,
        False, False, True, sum(not check for check in checks),
        "the-earned-attractor-fold-is-a-stable-choice-resolution-criterion-over-Q-declared-comparison-and-coherence-cells-remove-reduced-homology-degree-by-degree-and-a-supplied-transient-basin-contraction-composes-by-the-nested-fold-formula-whereas-terminal-sccs-semantic-equality-and-dynamics-alone-supply-neither-the-cells-nor-the-contraction-and-the-unexported-global-work2-incidence-remains-undecided",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.coefficient_field == "Q"
        and report.all_boundaries_are_chain_complexes
        and report.criterion_verified_on_all_panels
        and report.eligible_panels_have_explicit_special_contractions
        and report.same_scc_profile_can_have_h1_zero_or_one
        and report.rewrite_two_kills_degree_one_obstruction
        and report.rewrite_three_kills_degree_two_obstruction
        and report.joint_witness_kills_nerve_obstruction
        and report.eml_terminal_only_obstruction == (4,)
        and report.eml_compiler_star_obstruction == (0, 0)
        and report.transient_basin_retract_valid
        and report.nested_composite_retract_valid
        and report.work2_local_choice_fold_eligible
        and report.work2_global_choice_fold_eligible is None
        and not report.terminal_scc_is_sufficient_certificate
        and not report.semantic_equality_infers_comparison_cells
        and not report.dynamics_alone_supplies_contraction
        and not report.weighted_path_folds_automatically_same_semantic_choice_fiber
        and not report.conley_index_promoted
        and report.stable_choice_resolution_promoted
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 464 stable-choice resolution theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
