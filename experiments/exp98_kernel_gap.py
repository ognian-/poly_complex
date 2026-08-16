"""Experiment 98 -- integral local-kernel gap and functorial tower.

This no-argument Work-83 gate reconstructs the decisive arithmetic from
primitive integer matrices.  Production ``verifies`` methods are tested, but
never used to invent the expected chain condition, integral kernel, quotient
invariants, membership obstruction, transition square, or functor law.

The experiment keeps four coordinate layers disjoint: oriented occurrences,
compressed defect polynomials, graph cycles, and minimal/Koszul coordinates.
The labelled-hexagon panel is a regression fixture only.  Neither finite
vanishing nor three selected transition maps is promoted to global finite
generation, an FI-module, or representation stability.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import FrozenInstanceError, fields, is_dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path
import re
import sys
from typing import Iterable, Sequence

from sage.all import QQ, ZZ, diagonal_matrix, identity_matrix, matrix, vector


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from apoly import kernel_gap as kg  # noqa: E402
from apoly import kernel_gap_functor as kgf  # noqa: E402


if len(sys.argv) != 1:
    raise SystemExit("exp98 accepts no arguments")


PASS = 0


def section(title: str) -> None:
    print(f"\n{title}\n{'-' * len(title)}", flush=True)


def check(label: str, condition: bool, detail: object = "") -> None:
    global PASS
    if not condition:
        raise AssertionError(f"{label}: {detail!r}")
    PASS += 1
    suffix = "" if detail == "" else f" -- {detail}"
    print(f"  [PASS] {label}{suffix}", flush=True)


def rejects(thunk, exception: type[BaseException], text: str = "") -> bool:
    try:
        thunk()
    except exception as error:
        return not text or text in str(error)
    return False


def rejects_either(thunk, text: str = "") -> bool:
    try:
        thunk()
    except (TypeError, ValueError, ArithmeticError) as error:
        return not text or text in str(error)
    return False


def sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Independent exact-ZZ oracle
# ---------------------------------------------------------------------------


Rows = tuple[tuple[int, ...], ...]


def strict_rows(value: Iterable[Sequence[int]], ncols: int | None = None) -> Rows:
    if isinstance(value, (str, bytes)):
        raise TypeError("integer matrix rows cannot be text")
    rows = tuple(tuple(row) for row in value)
    if any(type(row) is not tuple for row in rows):
        raise TypeError("integer matrix rows must be exact tuples")
    width = ncols if ncols is not None else (len(rows[0]) if rows else 0)
    if type(width) is not int or width < 0:
        raise TypeError("matrix width must be an exact nonnegative integer")
    if any(len(row) != width for row in rows):
        raise ValueError("integer matrix rows have inconsistent lengths")
    if any(type(entry) is not int for row in rows for entry in row):
        raise TypeError("integer matrices reject Boolean and rational aliases")
    return rows


def zz_matrix(rows: Rows, ncols: int | None = None):
    frozen = strict_rows(rows, ncols)
    width = ncols if ncols is not None else (len(frozen[0]) if frozen else 0)
    return matrix(ZZ, len(frozen), width, [entry for row in frozen for entry in row])


def rows_of(value) -> Rows:
    if value.base_ring() != ZZ:
        raise TypeError("independent oracle accepts only ZZ matrices")
    return tuple(
        tuple(int(value[row, column]) for column in range(value.ncols()))
        for row in range(value.nrows())
    )


def matmul(left: Rows, right: Rows, right_ncols: int | None = None) -> Rows:
    left_matrix = zz_matrix(left)
    right_matrix = zz_matrix(right, right_ncols)
    if left_matrix.ncols() != right_matrix.nrows():
        raise ValueError("matrix product dimensions do not match")
    return rows_of(left_matrix * right_matrix)


def is_zero_rows(value: Rows) -> bool:
    return all(entry == 0 for row in strict_rows(value) for entry in row)


def determinant_is_unimodular(value) -> bool:
    return value.base_ring() == ZZ and value.nrows() == value.ncols() \
        and abs(int(value.det())) == 1


def independent_smith(value):
    """Return exact ``D,U,V`` with ``D = U*A*V`` and replay every gate."""

    if value.base_ring() != ZZ:
        raise TypeError("Smith oracle requires ZZ")
    diagonal, left, right = value.smith_form(transformation=True)
    if left * value * right != diagonal:
        raise AssertionError("independent Smith transform identity failed")
    if not determinant_is_unimodular(left) or not determinant_is_unimodular(right):
        raise AssertionError("independent Smith transforms are not unimodular")
    width = min(diagonal.nrows(), diagonal.ncols())
    entries = tuple(int(diagonal[index, index]) for index in range(width))
    if any(diagonal[row, column] != 0
           for row in range(diagonal.nrows())
           for column in range(diagonal.ncols()) if row != column):
        raise AssertionError("independent Smith form is not diagonal")
    if any(value < 0 for value in entries):
        raise AssertionError("independent Smith diagonal has a negative entry")
    nonzero = tuple(value for value in entries if value)
    if entries != nonzero + (0,) * (width - len(nonzero)):
        raise AssertionError("independent Smith nonzero entries are not leading")
    if any(right_value % left_value != 0
           for left_value, right_value in zip(nonzero, nonzero[1:])):
        raise AssertionError("independent Smith divisibility failed")
    return diagonal, left, right


def independent_kernel_basis(d_phi):
    """Saturated integral columns spanning ``ker_Z(d_phi)``."""

    diagonal, _, right = independent_smith(d_phi)
    rank = sum(
        diagonal[index, index] != 0
        for index in range(min(diagonal.nrows(), diagonal.ncols()))
    )
    kernel = right[:, rank:]
    if d_phi * kernel != 0:
        raise AssertionError("independent Smith kernel columns do not vanish")
    return kernel


def integral_coordinates(basis, columns):
    """Solve ``basis * X = columns`` and reject rational-only coordinates."""

    if basis.base_ring() != ZZ or columns.base_ring() != ZZ:
        raise TypeError("integral-coordinate oracle requires ZZ matrices")
    if basis.nrows() != columns.nrows():
        raise ValueError("basis and columns inhabit different ambient modules")
    if basis.ncols() == 0:
        if columns == 0:
            return matrix(ZZ, 0, columns.ncols())
        raise ValueError("nonzero columns cannot lie in the zero lattice")
    rational = matrix(QQ, basis).solve_right(matrix(QQ, columns))
    if any(entry.denominator() != 1 for entry in rational.list()):
        raise ArithmeticError("rational solution is not an integral lattice lift")
    result = matrix(ZZ, rational)
    if basis * result != columns:
        raise AssertionError("integral coordinates failed exact reconstruction")
    return result


def independent_gap(d_phi, d_move) -> dict[str, object]:
    """Compute ``ker_Z(d_phi)/im_Z(d_move)`` without production helpers."""

    if d_phi.base_ring() != ZZ or d_move.base_ring() != ZZ:
        raise TypeError("gap oracle is integral")
    if d_phi.ncols() != d_move.nrows():
        raise ValueError("chain maps have incompatible occurrence ranks")
    chain = d_phi * d_move
    if chain != 0:
        raise ArithmeticError(f"failed chain condition: {rows_of(chain)!r}")
    kernel = independent_kernel_basis(d_phi)
    move_coordinates = integral_coordinates(kernel, d_move)
    diagonal, left, right = independent_smith(move_coordinates)
    width = min(diagonal.nrows(), diagonal.ncols())
    invariants = tuple(int(diagonal[index, index]) for index in range(width)
                       if diagonal[index, index] != 0)
    rank = len(invariants)
    torsion = tuple(value for value in invariants if value > 1)
    free_rank = kernel.ncols() - rank
    return {
        "kernel": kernel,
        "move_coordinates": move_coordinates,
        "diagonal": diagonal,
        "left": left,
        "right": right,
        "invariants": invariants,
        "torsion": torsion,
        "free_rank": free_rank,
    }


def independent_integral_lift(matrix_, target) -> tuple[bool, tuple[int, ...] | None]:
    """Exact membership in an image lattice using Smith transforms."""

    if matrix_.base_ring() != ZZ or target.base_ring() != ZZ:
        raise TypeError("membership oracle requires ZZ")
    if target.ncols() != 1 or target.nrows() != matrix_.nrows():
        raise ValueError("membership target has the wrong ambient rank")
    diagonal, left, right = independent_smith(matrix_)
    transformed = left * target
    rank = matrix_.rank()
    for index in range(rank):
        divisor = int(diagonal[index, index])
        if int(transformed[index, 0]) % divisor:
            return False, None
    if any(transformed[index, 0] != 0 for index in range(rank, matrix_.nrows())):
        return False, None
    smith_coordinates = vector(ZZ, matrix_.ncols(), [0] * matrix_.ncols())
    for index in range(rank):
        smith_coordinates[index] = transformed[index, 0] // diagonal[index, index]
    solution = right * smith_coordinates
    if matrix_ * solution != target.column(0):
        raise AssertionError("independent integral image lift does not reconstruct")
    return True, tuple(int(value) for value in solution)


def rationally_solvable(matrix_, target) -> bool:
    try:
        matrix(QQ, matrix_).solve_right(matrix(QQ, target))
        return True
    except ValueError:
        return False


def conjugate_chain(d_phi, d_move, occurrence_change):
    """Transport a complex through one unimodular occurrence basis change."""

    if not determinant_is_unimodular(occurrence_change):
        raise ValueError("basis transport must be unimodular")
    inverse = matrix(ZZ, occurrence_change.inverse())
    transported_phi = d_phi * occurrence_change
    transported_move = inverse * d_move
    if transported_phi * transported_move != d_phi * d_move:
        raise AssertionError("basis transport changed the chain composite")
    return transported_phi, transported_move


def exact_square(target_map, source_boundary, target_boundary, source_map) -> Rows:
    """Entrywise naturality residual ``F_out d - d F_in``."""

    residual = target_map * source_boundary - target_boundary * source_map
    if residual.base_ring() != ZZ:
        raise TypeError("transition square left ZZ")
    return rows_of(residual)


def all_frozen(value: object, seen: set[int] | None = None) -> bool:
    """Finite recursive immutability audit for public certificate fixtures."""

    if seen is None:
        seen = set()
    if id(value) in seen:
        return True
    seen.add(id(value))
    if is_dataclass(value):
        params = getattr(type(value), "__dataclass_params__", None)
        return bool(params and params.frozen) and all(
            all_frozen(getattr(value, field.name), seen) for field in fields(value)
        )
    if isinstance(value, tuple):
        return all(all_frozen(item, seen) for item in value)
    return not isinstance(value, (list, dict, set, bytearray))


def primitive_kernel_fixture(
    presentation: "kg.PresentationParameter | None" = None,
) -> dict[str, object]:
    """One nontrivial 0/1 panel with integral gap Z/2.

    The four occurrence coordinates have ``dPhi = [1,-1,0,0]``.  In the
    saturated kernel basis ``((1,1,0,0),e_2,e_3)``, the three move columns
    are the determinant-two zero/one matrix from panel A.
    """

    labels = kg.FiniteLabelScope(
        kg.LabelScopeKind.FINITE_ATOMIC_ALPHABET,
        ("x:0", "x:1"),
    )
    bound = kg.LocalityBound(4, 4, 4, 16, 4, 2, labels)
    interface = kg.OuterInterface(
        "I.edge.1-x0",
        ("1", "x:0"),
        (kg.InterfaceCell.from_oriented((0, 1)),),
    )
    patch_cells = (
        (
            kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (0, 2)),
            kg.PatchCell.from_oriented(kg.PatchLayer.FINE, (1, 2)),
        ),
        (
            kg.PatchCell.from_oriented(kg.PatchLayer.FINE, (0, 2)),
            kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (1, 2)),
        ),
        (
            kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (0, 2)),
            kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (1, 2)),
        ),
        (
            kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (0, 1, 2)),
        ),
    )
    patches = tuple(
        kg.canonical_patch(
            2, ("1", "x:0", "0"), cells, labels, interface.cells,
        )
        for cells in patch_cells
    )
    occurrences = tuple(
        kg.OccurrenceRecord(
            f"occ.{index}", patch, kg.full_stabilizer(patch),
            1 if index % 2 == 0 else -1,
        )
        for index, patch in enumerate(patches)
    )
    module = kg.build_occurrence_module(bound, interface, occurrences)
    parameter = kg.PresentationParameter.seed() if presentation is None else presentation
    columns = (
        (1, 1, 1, 0),
        (1, 1, 0, 1),
        (0, 0, 1, 1),
    )
    moves = tuple(
        kg.ExactMove(
            f"move.{index}", f"schema.{index}", interface, coefficients,
            bound.coordinates, f"occ.{index}", f"occ.{(index + 1) % 4}",
            f"schema.{index}.inverse",
            kg.MoveEvidenceKind.TYPED_LOCAL_MOVE,
            "experiments/exp98_kernel_gap.py",
            hashlib.sha256(f"exp98.seed.move.{index}".encode("ascii")).hexdigest(),
        )
        for index, coefficients in enumerate(columns)
    )
    kernel = kg.build_kernel_presentation(
        bound, interface, module, ("eval.delta",), ((1, -1, 0, 0),),
        moves, parameter,
    )
    return {
        "labels": labels,
        "bound": bound,
        "interface": interface,
        "patches": patches,
        "occurrences": occurrences,
        "module": module,
        "moves": moves,
        "presentation": kernel,
    }


def independent_stabilizer_images(patch: "kg.FinitePatch") -> tuple[tuple[int, ...], ...]:
    boundary = patch.boundary_vertex_count
    degree = len(patch.vertex_labels)
    interior = tuple(range(boundary, degree))
    original_cells = tuple(
        (cell.layer.value, cell.dimension, cell.vertices, cell.orientation)
        for cell in patch.cells
    )
    answer = []
    for images in itertools.permutations(interior):
        mapping = tuple(range(boundary)) + images
        labels = [""] * degree
        for source, target in enumerate(mapping):
            labels[target] = patch.vertex_labels[source]
        cells = []
        for cell in patch.cells:
            mapped = tuple(mapping[vertex] for vertex in cell.vertices)
            support = tuple(sorted(mapped))
            positions = {vertex: index for index, vertex in enumerate(support)}
            sign = 1 if sum(
                positions[mapped[left]] > positions[mapped[right]]
                for left in range(len(mapped)) for right in range(left + 1, len(mapped))
            ) % 2 == 0 else -1
            cells.append((cell.layer.value, cell.dimension, support,
                          cell.orientation * sign))
        if tuple(labels) == patch.vertex_labels and tuple(sorted(cells)) == original_cells:
            answer.append(mapping)
    return tuple(sorted(answer))


def finite_input_panel(fixture: dict[str, object]) -> None:
    section("B. Frozen bounds, labels, interfaces, occurrences, and stabilizers")
    labels = fixture["labels"]
    bound = fixture["bound"]
    interface = fixture["interface"]
    module = fixture["module"]
    presentation = fixture["presentation"]
    check("B1 the literal label alphabet is finite and includes constants explicitly",
          labels.kind is kg.LabelScopeKind.FINITE_ATOMIC_ALPHABET
          and labels.atomic_tokens == ("x:0", "x:1")
          and labels.finite_tokens == ("-1", "0", "1", "x:0", "x:1"))
    check("B2 the six locality coordinates and coefficient convention are frozen",
          bound.coordinates == (4, 4, 4, 16, 4, 2)
          and bound.coefficient_alphabet == (-1, 0, 1)
          and all(type(value) is int for value in bound.coordinates))
    check("B3 one literal oriented interface owns the complete panel",
          interface.key == "I.edge.1-x0"
          and interface.vertex_labels == ("1", "x:0")
          and len(interface.cells) == 1
          and re.fullmatch(r"[0-9a-f]{64}", interface.canonical_key) is not None)
    check("B4 four canonical oriented occurrences remain in their free module",
          module.verifies() and module.rank == 4
          and module.basis.kind is kg.CoordinateKind.ORIENTED_PATCH_OCCURRENCE
          and module.basis.keys == ("occ.0", "occ.1", "occ.2", "occ.3"))
    check("B5 every retained stabilizer equals an independent exhaustive permutation oracle",
          all(
              tuple(item.images for item in occurrence.stabilizer.elements)
              == independent_stabilizer_images(occurrence.patch)
              for occurrence in module.occurrences
          ))
    check("B6 the presentation uses exactly one occurrence and one evaluation basis",
          presentation.verifies_types()
          and presentation.occurrences == module
          and presentation.evaluation_basis.kind
          is kg.CoordinateKind.RELATIVE_EVALUATION
          and presentation.evaluation_basis.keys == ("eval.delta",))

    orbit = kg.FiniteLabelScope(kg.LabelScopeKind.CANONICAL_RENAME_ORBITS, (), 1)
    check("B7 a proved one-atom rename orbit canonicalizes arbitrary atom names finitely",
          orbit.finite_tokens == ("-1", "0", "1", "x:0")
          and orbit.canonicalize(("x:99", "x:99", "1"))
          == ("x:0", "x:0", "1"))
    check("B8 a second fresh atom cannot hide behind the one-atom support bound",
          rejects(lambda: orbit.canonicalize(("x:99", "x:100")),
                  ValueError, "exceeds")
          and rejects(lambda: kg.LocalityBound(
              1, 1, 2, 2, 2, 1,
              kg.FiniteLabelScope(kg.LabelScopeKind.CANONICAL_RENAME_ORBITS, (), 0),
          ), ValueError, "support"))
    check("B9 malformed or infinite-looking literal atom tokens fail their declared syntax",
          rejects(lambda: kg.FiniteLabelScope(
              kg.LabelScopeKind.FINITE_ATOMIC_ALPHABET, ("fresh",),
          ), ValueError, "x:<nonnegative")
          and rejects(lambda: kg.FiniteLabelScope(
              kg.LabelScopeKind.FINITE_ATOMIC_ALPHABET, ("x:-1",),
          ), ValueError, "x:<nonnegative"))
    check("B10 Boolean signs cannot alias exact integral orientations",
          rejects_either(lambda: kg.InterfaceCell(0, (0,), True), "exact")
          and rejects_either(lambda: kg.PatchCell(
              kg.PatchLayer.SEMANTIC, 0, (0,), True,
          ), "exact")
          and rejects_either(
              lambda: replace(module.occurrences[0], orientation=True), "exact",
          ))

    other_interface = kg.OuterInterface(
        "I.other", interface.vertex_labels,
        (kg.InterfaceCell.from_oriented((0,), coefficient=-1),),
    )
    mixed_move = replace(fixture["moves"][0], interface=other_interface)
    check("B11 a move from another literal interface cannot enter this matrix",
          rejects(lambda: kg.build_kernel_presentation(
              bound, interface, module, presentation.evaluation_basis.keys,
              presentation.d_phi, (mixed_move, *fixture["moves"][1:]),
              presentation.presentation,
          ), ValueError, "typed"))

    forged_outer = (
        kg.InterfaceCell(
            interface.cells[0].dimension,
            interface.cells[0].vertices,
            -interface.cells[0].orientation,
        ),
    )
    forged_patch = kg.canonical_patch(
        module.occurrences[0].patch.boundary_vertex_count,
        module.occurrences[0].patch.vertex_labels,
        module.occurrences[0].patch.cells,
        labels,
        forged_outer,
    )
    forged_occurrence = replace(
        module.occurrences[0], patch=forged_patch,
        stabilizer=kg.full_stabilizer(forged_patch),
    )
    check("B11b equal boundary labels and count cannot hide different oriented outer cells",
          forged_patch.boundary_vertex_count
          == module.occurrences[0].patch.boundary_vertex_count
          and forged_patch.vertex_labels[:forged_patch.boundary_vertex_count]
          == interface.vertex_labels
          and forged_patch.outer_interface_cells != interface.cells
          and rejects(lambda: kg.build_occurrence_module(
              bound, interface, (forged_occurrence, *module.occurrences[1:]),
          ), ValueError, "exact replay"))

    point_cells = (kg.InterfaceCell.from_oriented((0,)),)
    symmetric_patch = kg.canonical_patch(
        1, ("1", "0", "0"),
        (
            kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (0, 1)),
            kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (0, 2)),
        ),
        labels,
        point_cells,
    )
    symmetric_stabilizer = kg.full_stabilizer(symmetric_patch)
    symmetric_occurrence = kg.OccurrenceRecord(
        "occ.symmetric", symmetric_patch, symmetric_stabilizer,
    )
    check("B12 the symmetric fixture has the independently expected order-two stabilizer",
          tuple(item.images for item in symmetric_stabilizer.elements)
          == independent_stabilizer_images(symmetric_patch)
          and len(symmetric_stabilizer.elements) == 2)
    lost = replace(
        symmetric_occurrence,
        stabilizer=kg.StabilizerCertificate(
            3, (kg.FinitePermutation.identity(3),),
        ),
    )
    check("B13 dropping a nontrivial stabilizer fails occurrence-module replay",
          not kg.OccurrenceModule(
              bound, kg.OuterInterface(
                  "I.point", ("1",),
                  point_cells,
              ),
              kg.TypedBasis(kg.CoordinateKind.ORIENTED_PATCH_OCCURRENCE,
                            ("occ.symmetric",)),
              (lost,),
          ).verifies())
    check("B14 the finite fixture graph is recursively immutable",
          all_frozen(fixture["occurrences"])
          and all_frozen(fixture["moves"])
          and rejects(lambda: setattr(bound, "max_vertices", 99),
                      FrozenInstanceError))


def arithmetic_oracle_panel() -> None:
    section("A. Independent integral arithmetic controls")
    torsion_phi = matrix(ZZ, 1, 2, [0, 0])
    torsion_move = matrix(ZZ, 2, 1, [2, 0])
    torsion = independent_gap(torsion_phi, torsion_move)
    check("A1 the primitive torsion fixture satisfies dPhi*dM=0 entrywise",
          torsion_phi * torsion_move == matrix(ZZ, 1, 1, 0))
    check("A2 its exact integral gap is Z plus Z/2, not a rational rank gap",
          torsion["free_rank"] == 1
          and torsion["torsion"] == (2,)
          and torsion["invariants"] == (2,))
    target = matrix(ZZ, 2, 1, [1, 0])
    integral, lift = independent_integral_lift(torsion_move, target)
    check("A3 the primitive class is rationally liftable but has no integral lift",
          rationally_solvable(torsion_move, target)
          and not integral and lift is None)
    doubled = matrix(ZZ, 2, 1, [2, 0])
    integral2, lift2 = independent_integral_lift(torsion_move, doubled)
    check("A4 doubling the torsion class has the exact integral lift one",
          integral2 and lift2 == (1,)
          and torsion_move * vector(ZZ, lift2) == doubled.column(0))

    shear = matrix(ZZ, 2, 2, [1, 0, 1, 1])
    transported_phi, transported_move = conjugate_chain(
        torsion_phi, torsion_move, shear,
    )
    transported = independent_gap(transported_phi, transported_move)
    check("A5 a nontrivial unimodular occurrence-basis change alters coordinates",
          transported_move != torsion_move
          and transported_phi * transported_move == torsion_phi * torsion_move
          and abs(int(shear.det())) == 1)
    check("A6 the same basis change preserves free rank and torsion invariant factors",
          transported["free_rank"] == torsion["free_rank"]
          and transported["torsion"] == torsion["torsion"]
          and transported["invariants"] == torsion["invariants"])

    failed_phi = matrix(ZZ, 1, 2, [1, 0])
    failed_move = matrix(ZZ, 2, 1, [1, 0])
    check("A7 matching-looking rank-one maps can still fail the chain square",
          failed_phi.rank() == failed_move.rank() == 1
          and failed_phi * failed_move == matrix(ZZ, 1, 1, [1]))
    check("A8 the independent quotient oracle refuses a failed chain before Smith",
          rejects(lambda: independent_gap(failed_phi, failed_move),
                  ArithmeticError, "chain condition"))
    check("A9 strict integer rows reject Boolean truthiness and rational entries",
          rejects(lambda: strict_rows(((True, 0),)), TypeError, "Boolean")
          and rejects(lambda: strict_rows(((QQ(1) / 2, 0),)), TypeError,
                      "Boolean"))
    check("A10 every independent Smith transform is exact and unimodular",
          determinant_is_unimodular(torsion["left"])
          and determinant_is_unimodular(torsion["right"])
          and torsion["left"] * torsion["move_coordinates"] * torsion["right"]
          == torsion["diagonal"])

    convention_phi = matrix(ZZ, 1, 3, [0, 0, 0])
    convention_move = matrix(ZZ, 3, 3, [
        1, 1, 0,
        1, 0, 1,
        0, 1, 1,
    ])
    convention_gap = independent_gap(convention_phi, convention_move)
    check("A11 a pure zero/one move matrix already has determinant magnitude two",
          set(convention_move.list()) <= {0, 1}
          and abs(int(convention_move.det())) == 2)
    check("A12 the coefficient-convention fixture has exact gap Z/2 and no free part",
          convention_gap["torsion"] == (2,)
          and convention_gap["free_rank"] == 0
          and convention_gap["invariants"] == (1, 1, 2))
    convention_target = matrix(ZZ, 3, 1, [1, 0, 0])
    convention_integral, convention_lift = independent_integral_lift(
        convention_move, convention_target,
    )
    check("A13 its primitive target has a QQ lift but no ZZ lift",
          rationally_solvable(convention_move, convention_target)
          and not convention_integral and convention_lift is None)
    check("A14 torsion is not an artifact of using coefficient 2 in one move column",
          all(entry in (-1, 0, 1) for entry in convention_move.list())
          and 2 not in convention_move.list()
          and -2 not in convention_move.list())


def mutate_snapshot(
    value: "kg.IntegerMatrixSnapshot", row: int = 0, column: int = 0,
) -> "kg.IntegerMatrixSnapshot":
    entries = [list(line) for line in value.entries]
    entries[row][column] += 1
    return kg.IntegerMatrixSnapshot(
        value.nrows, value.ncols, tuple(tuple(line) for line in entries),
    )


def production_integral_panel(fixture: dict[str, object]) -> "kg.IntegralGapCertificate":
    section("C. Production chain, integral quotient, and replay witnesses")
    presentation = fixture["presentation"]
    d_phi = presentation.d_phi.sage_matrix()
    d_move = presentation.d_move.sage_matrix()
    oracle = independent_gap(d_phi, d_move)
    gap = kg.certify_integral_gap(presentation)

    check("C1 production forms the quotient only after the literal chain product vanishes",
          gap.verifies() and gap.chain_condition.valid
          and rows_of(d_phi * d_move) == gap.chain_condition.composite.entries
          and is_zero_rows(gap.chain_condition.composite.entries))
    check("C2 the retained kernel is the independently saturated integral kernel",
          gap.kernel_basis.sage_matrix() == oracle["kernel"]
          and d_phi * gap.kernel_basis.sage_matrix() == 0
          and determinant_is_unimodular(gap.evaluation_smith.right.sage_matrix()))
    check("C3 every move has exact integral coordinates in that saturated kernel",
          gap.move_in_kernel_coordinates.sage_matrix()
          == oracle["move_coordinates"]
          and gap.kernel_basis.sage_matrix()
          * gap.move_in_kernel_coordinates.sage_matrix() == d_move)
    check("C4 the production and independent quotient signatures are exactly Z/2",
          gap.basis_independent_signature == (oracle["free_rank"], oracle["torsion"])
          == (0, (2,)))
    check("C5 Smith and Hermite transformations replay literal integer equalities",
          gap.evaluation_smith.verifies()
          and gap.relation_smith.verifies()
          and gap.relation_hermite.verifies()
          and gap.relation_smith.left.sage_matrix()
          * gap.move_in_kernel_coordinates.sage_matrix()
          * gap.relation_smith.right.sage_matrix()
          == gap.relation_smith.diagonal.sage_matrix()
          and gap.move_in_kernel_coordinates.sage_matrix()
          * gap.relation_hermite.right.sage_matrix()
          == gap.relation_hermite.hermite.sage_matrix())

    check("C6 the sole positive gap class is primitive torsion of exact order two",
          not gap.free_classes and len(gap.torsion_classes) == 1
          and gap.torsion_classes[0].primitive
          and gap.torsion_classes[0].order == 2
          and gap.torsion_classes[0].verifies(gap))
    torsion = gap.torsion_classes[0]
    target = matrix(ZZ, presentation.occurrence_rank, 1,
                    list(torsion.occurrence_representative))
    is_integral, lift = independent_integral_lift(d_move, target)
    membership = gap.certify_membership(torsion.occurrence_representative)
    check("C7 the representative has a rational move lift but no integral one",
          rationally_solvable(d_move, target)
          and not is_integral and lift is None
          and not membership.is_member and membership.no_lift is not None
          and membership.verifies(gap))
    doubled = matrix(ZZ, presentation.occurrence_rank, 1,
                     [2 * value for value in torsion.occurrence_representative])
    doubled_integral, doubled_lift = independent_integral_lift(d_move, doubled)
    doubled_membership = gap.certify_membership(
        tuple(2 * value for value in torsion.occurrence_representative),
    )
    check("C8 exactly the order-two multiple has a replayable integral move lift",
          doubled_integral and doubled_lift is not None
          and doubled_membership.is_member
          and doubled_membership.lift is not None
          and doubled_membership.verifies(gap)
          and torsion.order_lift is not None
          and torsion.order_lift.verifies(gap.move_in_kernel_coordinates))
    check("C9 no-lift and order-lift witnesses are expressed in kernel coordinates",
          torsion.no_lift.kernel_vector == torsion.kernel_coordinates
          and torsion.no_lift.verifies(gap.move_in_kernel_coordinates)
          and torsion.order_lift.kernel_vector
          == tuple(2 * value for value in torsion.kernel_coordinates))
    check("C10 a nonkernel occurrence vector is refused before image membership",
          rejects(lambda: gap.certify_membership((1, 0, 0, 0)),
                  ValueError, "ker_Z"))

    forged_smith_left = replace(
        gap.relation_smith, left=mutate_snapshot(gap.relation_smith.left),
    )
    forged_smith_diagonal = replace(
        gap.relation_smith,
        diagonal=mutate_snapshot(gap.relation_smith.diagonal),
    )
    forged_hermite = replace(
        gap.relation_hermite, right=mutate_snapshot(gap.relation_hermite.right),
    )
    check("C11 altered Smith transformations and diagonals cannot replay",
          not forged_smith_left.verifies()
          and not forged_smith_diagonal.verifies())
    check("C12 an altered Hermite transformation cannot certify the image lattice",
          not forged_hermite.verifies())
    check("C13 quotient replay detects a forged lattice witness transitively",
          not replace(gap, relation_smith=forged_smith_left).verifies()
          and not replace(gap, relation_hermite=forged_hermite).verifies())
    forged_no_lift = replace(torsion.no_lift, residue=0)
    forged_lift = replace(
        torsion.order_lift,
        move_coefficients=tuple(0 for _ in torsion.order_lift.move_coefficients),
    )
    check("C14 altered lift and no-lift witnesses fail exact reconstruction",
          not forged_no_lift.verifies(gap.move_in_kernel_coordinates)
          and not forged_lift.verifies(gap.move_in_kernel_coordinates))

    failed_phi = kg.IntegerMatrixSnapshot.from_rows(((1, -1, 0, 1),))
    failed_presentation = replace(presentation, d_phi=failed_phi)
    check("C15 a rank-preserving failed chain still passes only the structural type layer",
          failed_presentation.verifies_types()
          and failed_phi.sage_matrix().rank() == d_phi.rank()
          and failed_phi.sage_matrix() * d_move != 0)
    check("C16 certification refuses the failed chain instead of hiding it behind ranks",
          rejects(lambda: kg.certify_integral_gap(failed_presentation),
                  kg.ChainConditionError, "dPhi*dM"))

    occurrence_change = diagonal_matrix(ZZ, (-1, 1, 1, 1))
    transported_phi, transported_move = conjugate_chain(
        d_phi, d_move, occurrence_change,
    )
    transported_occurrences = tuple(
        replace(row, orientation=-row.orientation) if index == 0 else row
        for index, row in enumerate(fixture["occurrences"])
    )
    transported_module = kg.build_occurrence_module(
        fixture["bound"], fixture["interface"], transported_occurrences,
    )
    transported_moves = tuple(
        replace(move, coefficients=tuple(
            int(transported_move[row, column])
            for row in range(transported_move.nrows())
        ))
        for column, move in enumerate(fixture["moves"])
    )
    transported_presentation = kg.build_kernel_presentation(
        fixture["bound"], fixture["interface"], transported_module,
        presentation.evaluation_basis.keys, transported_phi,
        transported_moves, presentation.presentation,
    )
    transported_gap = kg.certify_integral_gap(transported_presentation)
    check("C17 a signed occurrence-basis transport changes the displayed matrices",
          transported_presentation.d_phi != presentation.d_phi
          and transported_presentation.d_move != presentation.d_move
          and transported_presentation.structural_digest
          != presentation.structural_digest)
    check("C18 the certified free and torsion data survive that basis transport",
          transported_gap.basis_independent_signature
          == gap.basis_independent_signature
          and independent_gap(transported_phi, transported_move)["torsion"] == (2,))

    first_move = presentation.moves[0]
    metadata_variants = (
        replace(first_move, source_patch_key="occ.2"),
        replace(first_move, target_patch_key="occ.3"),
        replace(first_move, inverse_schema_key="schema.changed.inverse"),
    )
    metadata_presentations = tuple(
        replace(presentation, moves=(variant, *presentation.moves[1:]))
        for variant in metadata_variants
    )
    check("C19 source, target, and inverse metadata are structural, not decorative",
          all(row.verifies_types() for row in metadata_presentations)
          and all(row.structural_digest != presentation.structural_digest
                  for row in metadata_presentations)
          and len({row.structural_digest for row in metadata_presentations}) == 3)
    check("C20 exact matrix and move constructors reject Boolean integer aliases",
          rejects(lambda: kg.IntegerMatrixSnapshot(1, 1, ((True,),)),
                  TypeError, "exact")
          and rejects(lambda: replace(
              first_move,
              coefficients=(True, *first_move.coefficients[1:]),
          ), TypeError, "exact"))
    return gap


def independently_enumerated_relations(d_phi) -> tuple[tuple[int, ...], ...]:
    answer: set[tuple[int, ...]] = set()
    for raw in itertools.product((-1, 0, 1), repeat=d_phi.ncols()):
        if not any(raw):
            continue
        column = matrix(ZZ, d_phi.ncols(), 1, list(raw))
        if d_phi * column != 0:
            continue
        first = next(value for value in raw if value)
        answer.add(tuple(-value for value in raw) if first < 0 else raw)
    return tuple(sorted(answer))


def candidate_and_all_exact_panel(
    fixture: dict[str, object], seed_gap: "kg.IntegralGapCertificate",
) -> "kg.KernelGapFixturePanel":
    section("D. Seed/AllExact separation and candidate prioritization")
    seed = fixture["presentation"]
    all_exact = kg.enumerate_all_exact(seed)
    all_gap = kg.certify_integral_gap(all_exact)
    expected_columns = independently_enumerated_relations(seed.d_phi.sage_matrix())
    observed_columns = tuple(move.coefficients for move in all_exact.moves)
    check("D1 AllExact exhausts every oriented nonzero {-1,0,1} kernel column",
          observed_columns == expected_columns
          and len(observed_columns) == 13
          and all(next(value for value in row if value) == 1
                  for row in observed_columns))
    check("D2 the enumeration includes no zero, duplicate, or opposite duplicate",
          all(any(row) for row in observed_columns)
          and len(set(observed_columns)) == len(observed_columns)
          and not any(tuple(-value for value in row) in set(observed_columns)
                      for row in observed_columns))
    check("D3 every AllExact column independently satisfies the literal evaluation map",
          all(seed.d_phi.sage_matrix()
              * matrix(ZZ, seed.occurrence_rank, 1, list(row)) == 0
              for row in observed_columns))
    check("D4 AllExact carries exhaustive evidence and its own coordinate type",
          all_exact.presentation.kind is kg.PresentationKind.ALL_EXACT
          and all_exact.move_basis.kind is kg.CoordinateKind.ALL_EXACT_MOVE
          and all(move.evidence_kind
                  is kg.MoveEvidenceKind.EXHAUSTIVE_EXACT_RELATION
                  for move in all_exact.moves)
          and len({move.evidence_digest for move in all_exact.moves}) == 1
          and all(re.fullmatch(r"[0-9a-f]{64}", move.evidence_digest)
                  for move in all_exact.moves))
    check("D5 seed and AllExact remain distinct presentation parameters and digests",
          seed.presentation.kind is kg.PresentationKind.SEED
          and seed.move_basis.kind is kg.CoordinateKind.SEED_EXACT_MOVE
          and all_exact.presentation != seed.presentation
          and all_exact.structural_digest != seed.structural_digest)
    check("D6 the finite ceiling kills this bounded gap without rewriting the seed result",
          seed_gap.basis_independent_signature == (0, (2,))
          and all_gap.basis_independent_signature == (0, ())
          and kg.certify_integral_gap(seed).basis_independent_signature == (0, (2,)))
    check("D7 candidate discovery refuses to silently rank against AllExact",
          rejects(lambda: kg.rank_candidate_schemata(all_gap, ()),
                  ValueError, "seed"))

    def candidate_move(
        key: str, coefficients: tuple[int, ...], locality: tuple[int, ...],
    ) -> "kg.ExactMove":
        return kg.ExactMove(
            key, key, fixture["interface"], coefficients, locality,
            "occ.0", "occ.3", f"{key}.inverse",
            kg.MoveEvidenceKind.ALGEBRAIC_CANDIDATE,
            "experiments/exp98_kernel_gap.py",
            hashlib.sha256(repr((key, coefficients)).encode("ascii")).hexdigest(),
        )

    kill_move = candidate_move(
        "candidate.high-kill.move",
        seed_gap.torsion_classes[0].occurrence_representative,
        fixture["bound"].coordinates,
    )
    redundant_move = candidate_move(
        "candidate.low-redundant.move",
        fixture["moves"][0].coefficients,
        (0, 0, 0, 0, 0, 0),
    )
    kill_schema = kg.CandidateSchema(
        "candidate.high-kill", (kill_move,), fixture["bound"].coordinates,
    )
    redundant_schema = kg.CandidateSchema(
        "candidate.low-redundant", (redundant_move,), (0, 0, 0, 0, 0, 0),
    )
    rankings = kg.rank_candidate_schemata(
        seed_gap, (redundant_schema, kill_schema),
    )
    check("D8 ranking is deterministic and killed primitive classes outrank locality cost",
          tuple(row.schema_key for row in rankings)
          == ("candidate.high-kill", "candidate.low-redundant")
          and rankings[0].killed_torsion == 1
          and rankings[1].killed_torsion == 0
          and rankings[0].locality > rankings[1].locality)
    check("D9 a killed class is independently in the augmented integral move lattice",
          independent_integral_lift(
              matrix(ZZ, seed.d_move.sage_matrix()).augment(
                  matrix(ZZ, seed.occurrence_rank, 1, list(kill_move.coefficients))
              ),
              matrix(ZZ, seed.occurrence_rank, 1,
                     list(seed_gap.torsion_classes[0].occurrence_representative)),
          )[0]
          and rankings[0].resulting_signature == (0, ())
          and len(rankings[0].kill_witnesses) == 1
          and rankings[0].kill_witnesses[0].lift.verifies(
              rankings[0].augmented_relation,
          ))
    check("D10 a duplicate seed direction independently leaves the torsion class alive",
          not independent_integral_lift(
              matrix(ZZ, seed.d_move.sage_matrix()).augment(
                  matrix(ZZ, seed.occurrence_rank, 1,
                         list(redundant_move.coefficients))
              ),
              matrix(ZZ, seed.occurrence_rank, 1,
                     list(seed_gap.torsion_classes[0].occurrence_representative)),
          )[0]
          and rankings[1].resulting_signature == (0, (2,)))
    check("D11 rankings are research records, not forged geometric-soundness claims",
          {
              "schema_key", "killed_class_keys", "kill_witnesses", "killed_free",
              "killed_torsion", "locality", "resulting_signature",
              "augmented_relation", "relation_smith", "relation_hermite",
          } == set(field.name for field in fields(kg.CandidateRanking))
          and all(row.verifies_against(
              seed_gap,
              {kill_schema.key: kill_schema,
               redundant_schema.key: redundant_schema}[row.schema_key],
          ) for row in rankings)
          and not hasattr(rankings[0], "geometrically_sound"))

    foreign = kg.OuterInterface(
        "I.foreign", fixture["interface"].vertex_labels,
        (kg.InterfaceCell.from_oriented((0, 1), coefficient=-1),),
    )
    mixed_schema = kg.CandidateSchema(
        "candidate.mixed",
        (replace(kill_move, key="candidate.mixed.move", interface=foreign),),
        fixture["bound"].coordinates,
    )
    check("D12 a candidate from another literal interface is rejected before ranking",
          rejects(lambda: kg.rank_candidate_schemata(seed_gap, (mixed_schema,)),
                  ValueError, "mix"))
    nonexact_schema = kg.CandidateSchema(
        "candidate.nonexact",
        (candidate_move(
            "candidate.nonexact.move", (1, 0, 0, 0),
            fixture["bound"].coordinates,
        ),),
        fixture["bound"].coordinates,
    )
    check("D13 a non-kernel candidate cannot be scored behind a plausible rank profile",
          rejects(lambda: kg.rank_candidate_schemata(seed_gap, (nonexact_schema,)),
                  ValueError, "not an exact"))

    core = kg.build_kernel_gap_fixture_panel()
    check("D14 the production atlas independently replays Z plus Z/2 at all three bounds",
          core.verifies()
          and all(independent_gap(
              row.d_phi.sage_matrix(), row.d_move.sage_matrix(),
          )["free_rank"] == 1 for row in core.seed_presentations)
          and all(independent_gap(
              row.d_phi.sage_matrix(), row.d_move.sage_matrix(),
          )["torsion"] == (2,) for row in core.seed_presentations))
    core_expected = independently_enumerated_relations(
        core.seed_presentations[0].d_phi.sage_matrix(),
    )
    check("D15 the core thirteen-column ceiling is independently complete and finite",
          len(core_expected) == 13
          and all(tuple(move.coefficients for move in row.moves) == core_expected
                  for row in core.all_exact_presentations)
          and all(gap.basis_independent_signature == (0, ())
                  for gap in core.all_exact_gaps))

    independently_killed = {}
    core_seed = core.seed_gaps[0]
    for schema in core.candidates:
        combined = core_seed.d_move.sage_matrix()
        for move in schema.moves:
            combined = combined.augment(matrix(
                ZZ, combined.nrows(), 1, list(move.coefficients),
            ))
        independently_killed[schema.key] = tuple(
            row.kind.value
            for row in core_seed.free_classes + core_seed.torsion_classes
            if independent_integral_lift(
                combined,
                matrix(ZZ, combined.nrows(), 1,
                       list(row.occurrence_representative)),
            )[0]
        )
    check("D16 core candidate kill counts equal independent integral membership tests",
          all(
              ranking.killed_free
              == Counter(independently_killed[ranking.schema_key])["free"]
              and ranking.killed_torsion
              == Counter(independently_killed[ranking.schema_key])["torsion"]
              for ranking in core.rankings
          ))
    check("D17 the two-class killer ranks first without being promoted to a move theorem",
          core.rankings[0].schema_key == "candidate:kill-both"
          and core.rankings[0].killed_free == core.rankings[0].killed_torsion == 1
          and core.rankings[0].resulting_signature == (0, ()))
    return core


def hexagon_coordinate_panel() -> "kg.HexagonKoszulRegression":
    section("E. Hexagon regression and four noncoercible coordinate layers")
    regression = kg.hexagon_koszul_regression()
    maps = (
        regression.cycles_to_raw,
        regression.cycles_to_compressed,
        regression.compressed_to_minimal,
        regression.cycles_to_minimal,
    )
    check("E1 the frozen Work-69 hexagon regression replays all declared comparison maps",
          regression.verifies() and all(row.verifies() for row in maps))
    check("E2 graph, raw, compressed, and minimal coordinates are four exact enum cases",
          (
              regression.graph_cycles.kind,
              regression.raw_occurrence_syzygies.kind,
              regression.compressed_defect_syzygies.kind,
              regression.minimal_resolution.kind,
          ) == (
              kg.CoordinateKind.GRAPH_CYCLE,
              kg.CoordinateKind.RAW_OCCURRENCE_SYZYGY,
              kg.CoordinateKind.COMPRESSED_DEFECT_SYZYGY,
              kg.CoordinateKind.MINIMAL_RESOLUTION,
          )
          and len({row.source.kind for row in maps}
                  | {row.target.kind for row in maps}) == 4)
    check("E3 comparison-map dimensions retain all four coordinate ranks",
          (regression.graph_cycles.rank,
           regression.raw_occurrence_syzygies.rank,
           regression.compressed_defect_syzygies.rank,
           regression.minimal_resolution.rank) == (8, 20, 5, 1)
          and tuple((row.matrix.nrows, row.matrix.ncols) for row in maps)
          == ((20, 8), (5, 8), (1, 5), (1, 8)))
    independently_composed = (
        regression.compressed_to_minimal.matrix.sage_matrix()
        * regression.cycles_to_compressed.matrix.sage_matrix()
    )
    check("E4 the declared comparison triangle commutes entrywise",
          independently_composed
          == regression.cycles_to_minimal.matrix.sage_matrix()
          and independently_composed == matrix(ZZ, 1, 8, 0))
    check("E5 independent integer ranks recover raw eight, compressed three, minimal zero",
          regression.cycles_to_raw.matrix.sage_matrix().rank() == 8
          and regression.cycles_to_compressed.matrix.sage_matrix().rank() == 3
          and regression.compressed_to_minimal.matrix.sage_matrix().rank() == 1
          and regression.cycles_to_minimal.matrix.sage_matrix().rank() == 0)
    check("E6 the primitive minimal Koszul direction has a replayable free no-lift witness",
          regression.missed_koszul_representative == (1,)
          and regression.missed_koszul_no_lift.modulus == 0
          and regression.missed_koszul_no_lift.verifies(
              regression.cycles_to_minimal.matrix,
          ))

    graph_vector_as_minimal = replace(
        regression,
        missed_koszul_representative=(1,) + (0,) * 7,
    )
    check("E7 a graph-cycle vector cannot be submitted directly as a minimal syzygy",
          not graph_vector_as_minimal.verifies())
    fake_graph_target = kg.TypedBasis(
        kg.CoordinateKind.GRAPH_CYCLE,
        regression.minimal_resolution.keys,
    )
    shape_alias = kg.TypedIntegerMap(
        regression.graph_cycles,
        fake_graph_target,
        regression.cycles_to_minimal.matrix,
    )
    check("E8 tuple shape and key coincidence do not erase the target coordinate type",
          shape_alias.verifies()
          and shape_alias.target.keys == regression.minimal_resolution.keys
          and shape_alias.target != regression.minimal_resolution
          and not replace(regression, cycles_to_minimal=shape_alias).verifies())

    altered_compressed = replace(
        regression.cycles_to_compressed,
        matrix=mutate_snapshot(regression.cycles_to_compressed.matrix),
    )
    check("E9 one altered comparison entry breaks the exact composition replay",
          altered_compressed.verifies()
          and not replace(
              regression, cycles_to_compressed=altered_compressed,
          ).verifies())
    altered_direct = replace(
        regression.cycles_to_minimal,
        matrix=mutate_snapshot(regression.cycles_to_minimal.matrix),
    )
    check("E10 a forged nonzero cycle-to-minimal image destroys the missed-direction record",
          altered_direct.verifies()
          and not replace(regression, cycles_to_minimal=altered_direct).verifies())
    check("E11 the associahedral counts are fixed to this labelled hexagon regression",
          (regression.triangulation_count, regression.flip_count,
           regression.facet_count) == (14, 21, 9)
          and not replace(regression, triangulation_count=42).verifies())
    public_fields = {field.name.lower() for field in fields(kg.HexagonKoszulRegression)}
    check("E12 the regression exposes no universal polygon or geometric prediction field",
          not any(token in name for name in public_fields
                  for token in ("universal", "all_polygon", "geometric_claim", "prediction"))
          and not hasattr(regression, "predict_polygon")
          and "without analogy" in kg.hexagon_koszul_regression.__doc__.lower())
    return regression


def relabelled_gap_object(
    source: "kg.IntegralGapCertificate",
    atom: str,
    name: str,
) -> "kgf.GapTowerObject":
    labels = kg.FiniteLabelScope(
        kg.LabelScopeKind.FINITE_ATOMIC_ALPHABET, (atom,),
    )
    bound = kg.LocalityBound(*source.bound.coordinates, labels)
    records = []
    old_atoms = set(source.labels.atomic_tokens)
    for row in source.occurrences.occurrences:
        patch_labels = tuple(
            atom if label in old_atoms else label for label in row.patch.vertex_labels
        )
        patch = kg.canonical_patch(
            row.patch.boundary_vertex_count,
            patch_labels,
            row.patch.cells,
            labels,
            row.patch.outer_interface_cells,
        )
        records.append(kg.OccurrenceRecord(
            row.key, patch, kg.full_stabilizer(patch), row.orientation,
        ))
    module = kg.build_occurrence_module(bound, source.interface, tuple(records))
    presentation = kg.build_kernel_presentation(
        bound,
        source.interface,
        module,
        source.evaluation_basis.keys,
        source.d_phi,
        source.moves,
        source.presentation,
    )
    gap = kg.certify_integral_gap(presentation)
    finite = kgf.FiniteLabelSet(name, labels.atomic_tokens)
    return kgf.build_gap_tower_object(
        name,
        gap,
        finite_labels=finite,
        evaluation_label_words=tuple(() for _ in gap.evaluation_basis.keys),
    )


def labelled_identity_coordinate_map(
    injection: "kgf.LabelInjection",
    source: "kgf.GapTowerObject",
    target: "kgf.GapTowerObject",
) -> "kgf.LabelledGapMap":
    ranks = source.ranks
    if ranks != target.ranks:
        raise ValueError("the independent labelled fixture uses equal coordinate ranks")
    images = tuple(
        tuple((index, 1) for index in range(rank)) for rank in ranks
    )
    occurrence = kgf.LayerRelabellingWitness(
        "occurrence",
        source.label_words("occurrence"),
        target.label_words("occurrence"),
        images[0],
    )
    evaluation = kgf.LayerRelabellingWitness(
        "evaluation",
        source.label_words("evaluation"),
        target.label_words("evaluation"),
        images[1],
    )
    moves = kgf.LayerRelabellingWitness(
        "move",
        source.label_words("move"),
        target.label_words("move"),
        images[2],
    )
    return kgf.certify_labelled_gap_map(
        injection,
        source,
        target,
        identity_matrix(ZZ, ranks[0]),
        identity_matrix(ZZ, ranks[1]),
        identity_matrix(ZZ, ranks[2]),
        occurrence,
        evaluation,
        moves,
    )


def functor_panel(
    core: "kg.KernelGapFixturePanel",
) -> "kgf.BoundPosetPersistence":
    section("F. Literal transition squares, bound persistence, and finite labels")
    finite_labels = kgf.FiniteLabelSet(
        "fixture-labels", core.bounds[0].labels.atomic_tokens,
    )
    objects = tuple(
        kgf.build_gap_tower_object(
            f"Gap(b{index},I)", gap, finite_labels=finite_labels,
            evaluation_label_words=tuple(
                () for _ in gap.evaluation_basis.keys
            ),
        )
        for index, gap in enumerate(core.seed_gaps)
    )
    check("F1 all three consecutive-bound objects retain certified gaps and honest finite labels",
          all(row.verifies() for row in objects)
          and all(row.finite_labels == finite_labels for row in objects)
          and tuple(row.bound.coordinates for row in objects)
          == tuple(row.coordinates for row in core.bounds))
    check("F2 the tower uses one literal interface and one shared presentation parameter",
          len({row.interface for row in objects}) == 1
          and len({row.presentation for row in objects}) == 1
          and objects[0].interface == core.primary_interface)

    consecutive = tuple(
        kgf.certify_gap_transition(
            objects[index], objects[index + 1],
            identity_matrix(ZZ, objects[index].ranks[0]),
            identity_matrix(ZZ, objects[index].ranks[1]),
            identity_matrix(ZZ, objects[index].ranks[2]),
        )
        for index in range(2)
    )
    check("F3 both consecutive arrows are literal integral coordinate maps",
          all(row.verifies() for row in consecutive)
          and all(row.map_kind == "coordinate-inclusion" for row in consecutive)
          and all(row.matrices_checked_entrywise
                  and row.quotient_formed_after_squares for row in consecutive))
    check("F3b Boolean-like certificate flags cannot impersonate exact replay booleans",
          not replace(consecutive[0], matrices_checked_entrywise=1).verifies()
          and not replace(consecutive[0], quotient_formed_after_squares=1).verifies())
    check("F4 an independent oracle finds both evaluation squares exactly zero",
          all(is_zero_rows(exact_square(
              row.f_evaluation.sage_matrix(),
              row.source.certificate.d_phi.sage_matrix(),
              row.target.certificate.d_phi.sage_matrix(),
              row.f_occurrence.sage_matrix(),
          )) for row in consecutive))
    check("F5 an independent oracle finds both move squares exactly zero",
          all(is_zero_rows(exact_square(
              row.f_occurrence.sage_matrix(),
              row.source.certificate.d_move.sage_matrix(),
              row.target.certificate.d_move.sage_matrix(),
              row.f_move.sage_matrix(),
          )) for row in consecutive))
    check("F6 basis-image certificates name every signed coordinate image",
          all(
              row.occurrence_images.images == tuple((i, 1) for i in range(4))
              and row.evaluation_images.images == ((0, 1),)
              and row.move_images.images == ((0, 1), (1, 1))
              for row in consecutive
          ))
    check("F7 full occurrence stabilizers are retained on every actual basis image",
          all(row.stabilizers.verifies(
              row.source, row.target, row.f_occurrence,
          ) for row in consecutive))
    check("F8 the induced maps retain complete Smith profiles and act identically on Z/2 plus Z",
          all(row.induced.verifies(row.source, row.target, row.f_move)
                  for row in consecutive)
          and all(row.induced.source_profile.torsion_invariants == (2,)
                  and row.induced.source_profile.free_rank == 1
                  and row.induced.displayed_generator_map
                  == kg.IntegerMatrixSnapshot.identity(2)
                  for row in consecutive))

    persistence = kgf.build_bound_poset_persistence(objects, consecutive)
    check("F9 the surviving object is the full finite thin bound-poset chain",
          persistence.verifies()
          and persistence.arrows
          == ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2))
          and len(persistence.transitions) == 6)
    check("F10 all three identities and all ten declared compositions replay",
          persistence.identity_laws == (True, True, True)
          and len(persistence.composition_laws) == 10
          and all(persistence.composition_laws))
    composite = kgf.compose_gap_transitions(consecutive[0], consecutive[1])
    check("F11 the literal consecutive composite equals the stored long arrow",
          composite == persistence.map_for(0, 2)
          and composite.verifies())
    check("F12 absent reverse and out-of-chain arrows remain absent",
          rejects(lambda: persistence.map_for(2, 0), ValueError, "outside")
          and rejects(lambda: persistence.map_for(0, 3), ValueError, "outside"))
    check("F13 bound persistence explicitly makes neither FI nor stability claims",
          persistence.actual_category
          == "finite thin bound-poset chain on explicitly supplied locality bounds"
          and not persistence.fi_module_claimed
          and not persistence.representation_stability_claimed)

    bad_occurrence = identity_matrix(ZZ, 4)
    bad_occurrence.swap_rows(0, 2)
    evaluation_failure = kgf.attempt_gap_transition(
        objects[0], objects[1], bad_occurrence,
        identity_matrix(ZZ, 1), identity_matrix(ZZ, 2),
    )
    evaluation_residual = exact_square(
        identity_matrix(ZZ, 1),
        objects[0].certificate.d_phi.sage_matrix(),
        objects[1].certificate.d_phi.sage_matrix(),
        bad_occurrence,
    )
    check("F14 equal ranks and a bijective coordinate map cannot hide a failed evaluation square",
          objects[0].ranks == objects[1].ranks
          and isinstance(evaluation_failure, kgf.TransitionObstruction)
          and evaluation_failure.code == "evaluation-square-failed"
          and not is_zero_rows(evaluation_residual)
          and evaluation_failure.ranks_alone_ignored)
    check("F15 the typed evaluation obstruction retains the independently expected residual",
          evaluation_failure.residual.entries
          == tuple(tuple(-value for value in row) for row in evaluation_residual)
          or evaluation_failure.residual.entries == evaluation_residual)
    check("F15b obstruction replay rejects integer truthiness in its rank warning flag",
          evaluation_failure.verifies()
          and not replace(
              evaluation_failure, ranks_alone_ignored=1,
          ).verifies())

    bad_move = identity_matrix(ZZ, 2)
    bad_move.swap_rows(0, 1)
    move_failure = kgf.attempt_gap_transition(
        objects[0], objects[1], identity_matrix(ZZ, 4),
        identity_matrix(ZZ, 1), bad_move,
    )
    move_residual = exact_square(
        identity_matrix(ZZ, 4),
        objects[0].certificate.d_move.sage_matrix(),
        objects[1].certificate.d_move.sage_matrix(),
        bad_move,
    )
    check("F16 equal move ranks cannot hide a failed transition relation square",
          isinstance(move_failure, kgf.TransitionObstruction)
          and move_failure.code == "move-square-failed"
          and not is_zero_rows(move_residual)
          and move_failure.residual.entries == move_residual)
    check("F17 the certifying wrapper refuses both failed squares rather than returning a quotient map",
          rejects(lambda: kgf.certify_gap_transition(
              objects[0], objects[1], bad_occurrence,
              identity_matrix(ZZ, 1), identity_matrix(ZZ, 2),
          ), ValueError, "evaluation-square-failed")
          and rejects(lambda: kgf.certify_gap_transition(
              objects[0], objects[1], identity_matrix(ZZ, 4),
              identity_matrix(ZZ, 1), bad_move,
          ), ValueError, "move-square-failed"))
    coefficient_two = 2 * identity_matrix(ZZ, 4)
    coordinate_failure = kgf.attempt_gap_transition(
        objects[0], objects[1], coefficient_two,
        identity_matrix(ZZ, 1), identity_matrix(ZZ, 2),
    )
    nonintegral = kgf.attempt_gap_transition(
        objects[0], objects[1], matrix(QQ, 4, 4, QQ(1) / 2),
        identity_matrix(ZZ, 1), identity_matrix(ZZ, 2),
    )
    boolean_alias = kgf.attempt_gap_transition(
        objects[0], objects[1],
        tuple(tuple(True if row == column else 0 for column in range(4))
              for row in range(4)),
        identity_matrix(ZZ, 1), identity_matrix(ZZ, 2),
    )
    check("F18 coordinate arrows reject scaling aliases and nonintegral matrices",
          isinstance(coordinate_failure, kgf.TransitionObstruction)
          and coordinate_failure.code == "not-a-coordinate-map"
          and isinstance(nonintegral, kgf.TransitionObstruction)
          and nonintegral.code == "nonintegral-matrix"
          and isinstance(boolean_alias, kgf.TransitionObstruction)
          and boolean_alias.code == "nonintegral-matrix")

    altered_bound = core.bounds[1]
    altered_cells = (
        kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (0, 1)),
        kg.PatchCell.from_oriented(kg.PatchLayer.SEMANTIC, (0, 3)),
    )
    altered_patch = kg.canonical_patch(
        1, ("1", "x:0", "0", "0"), altered_cells,
        altered_bound.labels, core.primary_interface.cells,
    )
    altered_first = replace(
        core.seed_gaps[1].occurrences.occurrences[0],
        patch=altered_patch,
        stabilizer=kg.full_stabilizer(altered_patch),
    )
    altered_module = kg.build_occurrence_module(
        altered_bound, core.primary_interface,
        (altered_first, *core.seed_gaps[1].occurrences.occurrences[1:]),
    )
    altered_presentation = kg.build_kernel_presentation(
        altered_bound, core.primary_interface, altered_module,
        core.seed_presentations[1].evaluation_basis.keys,
        core.seed_presentations[1].d_phi,
        core.seed_presentations[1].moves,
        core.seed_presentations[1].presentation,
    )
    altered_object = kgf.build_gap_tower_object(
        "Gap(b1,altered-stabilizer)",
        kg.certify_integral_gap(altered_presentation),
        finite_labels=finite_labels,
        evaluation_label_words=((),),
    )
    lost_stabilizer = kgf.attempt_gap_transition(
        objects[0], altered_object, identity_matrix(ZZ, 4),
        identity_matrix(ZZ, 1), identity_matrix(ZZ, 2),
    )
    check("F19 a valid target with a changed full stabilizer blocks coordinate inclusion",
          altered_object.verifies()
          and len(altered_patch.vertex_labels) == 4
          and isinstance(lost_stabilizer, kgf.TransitionObstruction)
          and lost_stabilizer.code == "stabilizer-not-retained")

    renamed = relabelled_gap_object(core.seed_gaps[0], "x:1", "renamed-labels")
    injection = kgf.LabelInjection(
        objects[0].finite_labels,
        renamed.finite_labels,
        ("x:1",),
    )
    labelled = labelled_identity_coordinate_map(injection, objects[0], renamed)
    check("F20 one honest total finite-label injection induces all three literal maps",
          injection.apply("x:0") == "x:1"
          and labelled.verifies()
          and labelled.transition.map_kind == "label-coordinate-map"
          and "finite-label injection" in labelled.scope)
    check("F21 every relabelling word witnesses the displayed coordinate image",
          labelled.occurrence_words.verifies(
              injection, labelled.transition.occurrence_images,
              objects[0].label_words("occurrence"),
              renamed.label_words("occurrence"),
          )
          and labelled.evaluation_words.verifies(
              injection, labelled.transition.evaluation_images,
              objects[0].label_words("evaluation"),
              renamed.label_words("evaluation"),
          )
          and labelled.move_words.verifies(
              injection, labelled.transition.move_images,
              objects[0].label_words("move"),
              renamed.label_words("move"),
          ))
    singleton_occurrences = tuple(
        (("x:0",) if index == 0 else word)
        for index, word in enumerate(labelled.occurrence_words.source_words)
    )
    check("F21b invented coordinate words cannot replace object-bound label annotations",
          labelled.occurrence_words.source_words
          == objects[0].occurrence_label_words
          and labelled.move_words.source_words == objects[0].move_label_words
          and not replace(
              labelled,
              occurrence_words=replace(
                  labelled.occurrence_words,
                  source_words=singleton_occurrences,
              ),
          ).verifies()
          and not replace(
              labelled,
              evaluation_words=replace(
                  labelled.evaluation_words, source_words=(("x:0",),),
              ),
          ).verifies()
          and not replace(
              labelled,
              move_words=replace(
                  labelled.move_words,
                  source_words=tuple(("x:0",) for _ in range(2)),
              ),
          ).verifies())
    check("F22 partial, duplicate, and out-of-target label maps fail closed",
          rejects(lambda: kgf.LabelInjection(
              objects[0].finite_labels, renamed.finite_labels, (),
          ), TypeError, "one image")
          and rejects(lambda: kgf.LabelInjection(
              kgf.FiniteLabelSet("two-source", ("x:0", "x:2")),
              kgf.FiniteLabelSet("two-target", ("x:1", "x:3")),
              ("x:1", "x:1"),
          ), ValueError, "injective")
          and rejects(lambda: kgf.LabelInjection(
              objects[0].finite_labels, renamed.finite_labels,
              ("x:999",),
          ), ValueError, "outside")
          and rejects(lambda: kgf.FiniteLabelSet(
              "bad-constants", ("1",),
          ), ValueError, "not atomic"))

    source_identity = labelled_identity_coordinate_map(
        kgf.LabelInjection.identity(objects[0].finite_labels),
        objects[0], objects[0],
    )
    target_identity = labelled_identity_coordinate_map(
        kgf.LabelInjection.identity(renamed.finite_labels),
        renamed, renamed,
    )
    fi_audit = kgf.audit_fi_promotion(
        (source_identity, labelled, target_identity),
    )
    check("F23 the three selected maps replay their displayed identities and compositions",
          fi_audit.verifies()
          and all(fi_audit.checked_identity_laws)
          and all(fi_audit.checked_composition_laws))
    check("F24 a concrete missing injection prevents promotion to FI",
          fi_audit.obstruction.code == "missing-injection-map"
          and fi_audit.obstruction.missing_images is not None
          and not fi_audit.obstruction.every_finite_set_object_constructed
          and not fi_audit.obstruction.every_injection_map_constructed)
    check("F25 selected label maps never advertise FI functoriality or representation stability",
          not fi_audit.fi_functor_claimed
          and not fi_audit.representation_stability_claimed
          and "separate from bound persistence" in fi_audit.surviving_category)
    check("F26 every successful functorial certificate graph is recursively immutable",
          all_frozen(objects) and all_frozen(consecutive)
          and all_frozen(persistence) and all_frozen(labelled))
    return persistence


def repository_panel(
    core: "kg.KernelGapFixturePanel",
    regression: "kg.HexagonKoszulRegression",
    persistence: "kgf.BoundPosetPersistence",
) -> dict[str, object]:
    section("G. Repository surface, deterministic probe, and exact nonclaims")
    required = (
        "apoly/kernel_gap.py",
        "apoly/kernel_gap_functor.py",
        "experiments/exp98_kernel_gap.py",
        "work-83.md",
        "audit-4.md",
        "audit-4-coverage.md",
        "theorem-ledger.json",
    )
    check("G1 every Work-83 implementation, gate, log, and cumulative artifact exists",
          all((ROOT / path).is_file() for path in required))
    audit_text = (ROOT / "audit-4.md").read_text(encoding="utf-8")
    check("G2 the reviewed audit names the implementation surfaces and integral obligation",
          all(path in audit_text for path in required[:3])
          and "Work 83" in audit_text
          and "exact Smith and Hermite" in audit_text
          and "bound-poset" in audit_text
          and "persistence object" in audit_text)
    work_text = (ROOT / "work-83.md").read_text(encoding="utf-8")
    normalized_work = " ".join(work_text.split())
    check("G3 the Work log states the finite gap and exact chain contracts",
          "dPhi * dM = 0" in normalized_work
          and "ker_Z(dPhi" in normalized_work
          and "A rational solution that is not integral is rejected" in normalized_work
          and "Seed and all-exact computations are distinct" in normalized_work)
    check("G4 the Work log retains every central nonclaim after implementation",
          all(fragment in normalized_work for fragment in (
              "does not prove global finite generation",
              "geometric soundness",
              "FI functoriality",
              "representation stability",
              "unbounded stabilization",
          )))
    check("G5 both production modules publish unique, fully resolved exports",
          len(kg.__all__) == len(set(kg.__all__))
          and len(kgf.__all__) == len(set(kgf.__all__))
          and all(hasattr(kg, name) for name in kg.__all__)
          and all(hasattr(kgf, name) for name in kgf.__all__))

    probe = kgf.build_gap_functor_probe()
    check("G6 the public deterministic functor probe now resolves and replays in full",
          probe.verifies()
          and probe.seed_persistence.verifies()
          and probe.all_exact_persistence.verifies()
          and probe.basis_covariance.verifies())
    check("G7 the core probe keeps seed and AllExact towers categorically separate",
          all(row.certificate.basis_independent_signature == (1, (2,))
                  for row in probe.seed_persistence.objects)
          and all(row.certificate.basis_independent_signature == (0, ())
                  for row in probe.all_exact_persistence.objects)
          and probe.mixed_presentation.code == "mixed-presentation-parameter"
          and probe.mixed_presentation.verifies())
    check("G8 the probe retains a real wrong-square obstruction and exact basis covariance",
          probe.wrong_square.code == "evaluation-square-failed"
          and probe.wrong_square.residual is not None
          and not is_zero_rows(probe.wrong_square.residual.entries)
          and all(is_zero_rows(getattr(
              probe.basis_covariance, name,
          ).entries) for name in (
              "occurrence_square", "evaluation_square", "move_square",
              "kernel_square", "smith_square",
          )))
    check("G9 tampering either stored probe obstruction is detected by full reconstruction",
          not replace(
              probe, wrong_square=replace(probe.wrong_square, detail="forged"),
          ).verifies()
          and not replace(
              probe,
              mixed_presentation=replace(
                  probe.mixed_presentation, code="evaluation-square-failed",
              ),
          ).verifies())
    check("G10 the public probe serializes all five exact limits verbatim",
          probe.exact_nonclaims == (
              "three nested bounds are a finite persistence object, not an FI functor",
              "basis-dependent Smith coordinates carry their complete transport witnesses",
              "finite gap vanishing does not prove global finite generation",
              "seed, final, and AllExact presentation parameters remain distinct",
              "no representation-stability or unbounded-stabilization claim is made",
          ))

    kernel_source = (ROOT / required[0]).read_text(encoding="utf-8")
    functor_source = (ROOT / required[1]).read_text(encoding="utf-8")
    check("G11 exact arithmetic dependencies and both lattice normal forms are explicit",
          "SageMath ZZ" in kernel_source
          and "smith_form" in kernel_source
          and "hermite_form" in kernel_source
          and "solve_right" in functor_source
          and "matrix(QQ" not in kernel_source)
    check("G12 neither implementation contains a random, timed, or floating fallback",
          all(token not in kernel_source + functor_source for token in (
              "import random", "from random", "time.time", "numpy", "float(",
          )))
    check("G13 rebuilding the complete kernel atlas is deterministic as an immutable value",
          kg.build_kernel_gap_fixture_panel() == core
          and all_frozen(core)
          and all_frozen(probe))
    check("G14 the finite hexagon regression and bound tower stay scoped in repository data",
          regression.verifies()
          and persistence.verifies()
          and not persistence.fi_module_claimed
          and not persistence.representation_stability_claimed)

    ledger = json.loads((ROOT / "theorem-ledger.json").read_text(encoding="utf-8"))
    record = next(item for item in ledger["records"]
                  if item["id"] == "geometry.kernel-gap")
    artifacts = ledger["artifact_index"]["geometry.kernel-gap"]
    implementation = set(required[:4])
    phase_consistent = (
        record["status"] == "open"
        and ledger["updated_after_work"] <= 82
        and set(record["evidence"]) == {"audit-4.md", "audit-4-coverage.md"}
    ) or (
        record["status"] in {"definition", "computed", "proved", "conditional"}
        and ledger["updated_after_work"] >= 83
        and implementation <= set(record["evidence"])
        and implementation <= set(artifacts)
    )
    check("G15 the phase-aware theorem-ledger row neither lags nor self-promotes",
          "integral" in record["object"]
          and "finite generation" in record["forbidden_wording"]
          and phase_consistent
          and all((ROOT / path).is_file() for path in artifacts))
    coverage = (ROOT / "audit-4-coverage.md").read_text(encoding="utf-8")
    stage_line = next(line for line in coverage.splitlines()
                      if line.startswith("| 83 | `exp98` |"))
    check("G16 cumulative coverage retains one phase-aware Work-83 row",
          coverage.count("| 83 | `exp98` |") == 1
          and "kernel-gap" in stage_line
          and any(stage in stage_line for stage in ("planned", "live", "complete")))
    digests = {
        path: hashlib.sha256((ROOT / path).read_bytes()).hexdigest()
        for path in required[:4]
    }
    check("G17 all four primary artifact hashes are exact lowercase SHA-256",
          all(re.fullmatch(r"[0-9a-f]{64}", value) for value in digests.values())
          and len(set(digests.values())) == len(digests))
    return {
        "artifact_digests": digests,
        "seed_signatures": tuple(
            row.basis_independent_signature for row in core.seed_gaps
        ),
        "all_exact_signatures": tuple(
            row.basis_independent_signature for row in core.all_exact_gaps
        ),
        "hexagon_ranks": (
            int(regression.cycles_to_raw.matrix.sage_matrix().rank()),
            int(regression.cycles_to_compressed.matrix.sage_matrix().rank()),
            int(regression.cycles_to_minimal.matrix.sage_matrix().rank()),
        ),
        "bound_arrows": persistence.arrows,
    }


print("Experiment 98 -- integral local-kernel gap and functorial tower", flush=True)
arithmetic_oracle_panel()
_fixture = primitive_kernel_fixture()
finite_input_panel(_fixture)
_seed_gap = production_integral_panel(_fixture)
_core = candidate_and_all_exact_panel(_fixture, _seed_gap)
_hexagon = hexagon_coordinate_panel()
_persistence = functor_panel(_core)
_manifest = repository_panel(_core, _hexagon, _persistence)


EXPECTED_CHECKS = 124
if PASS != EXPECTED_CHECKS:
    raise AssertionError(f"expected {EXPECTED_CHECKS} checks, observed {PASS}")
MANIFEST_SHA256 = sha256(_manifest)
print(f"\nExperiment 98 complete: {PASS} PASS, 0 FAIL", flush=True)
print(f"Manifest SHA-256: {MANIFEST_SHA256}", flush=True)
