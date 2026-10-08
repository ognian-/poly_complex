"""Integral top lattice and an explicitly NEW completed four-torus receiver.

The retained source still has no C4.  Its 84 top coordinates are primitive
integral coordinates, not the four coordinates of the completed receiver.
No atlas mutation, automatic promotion, floating point or source retrieval.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import theory345_overlap as cubical
import theory347_primary as prior

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "4a6c622c89bf83ec4c8e1172121af56cefdd0141"
SCHEMA = "Theory348IntegralReceiverInput-v1"
INPUT_SORT = "Theory348IntegralReceiverInput"
OUTPUT_SORT = "Theory348IntegralReceiverConstruction"
RETAINED = "retained-3-skeleton"
COMPLETED = "completed-4-torus"
MODES = ("retained-top-lattice", "completed-four-cells", "completed-degree3-correction")
CELL_COUNTS = (81, 324, 486, 324, 81)
AXIS_SETS = cubical.AXIS_SETS
VERTICES = cubical.VERTICES
DEFAULT_ROOT = 79
add = prior.cadd
encode = prior.encode
evaluate = prior.evaluate
centered = prior.centered
inf_norm = prior.inf_norm


def receiver_guard(receiver):
    if type(receiver) is not str or receiver not in (RETAINED, COMPLETED):
        raise ValueError("explicit retained or completed receiver")
    return receiver


def degree_guard(degree, receiver=RETAINED):
    receiver_guard(receiver)
    if type(degree) is not int or not 0 <= degree <= (3 if receiver == RETAINED else 4):
        raise ValueError("literal attached receiver degree; retained C4 is absent")


def chain_guard(degree, chain, receiver=RETAINED, integral=True):
    degree_guard(degree, receiver)
    if type(chain) is not dict:
        raise ValueError("sparse addressed exact chain/cochain")
    for address, value in chain.items():
        if type(address) is not int or not 0 <= address < CELL_COUNTS[degree]:
            raise ValueError("literal attached cell address")
        if type(value) not in ((int,) if integral else (int, Fraction)) or not value:
            raise ValueError("nonzero exact integer/rational coefficients; no bool/float")
        q = Fraction(value)
        if max(abs(q.numerator).bit_length(), q.denominator.bit_length()) > 256:
            raise ValueError("coefficient bound256bits")
    return chain


def root_guard(root):
    if type(root) is not int or not 0 <= root < 81:
        raise ValueError("literal omitted four-cell root0..80")


def top_label_guard(label, root):
    if type(label) is not tuple or len(label) != 2 or type(label[0]) is not str:
        raise ValueError("literal retained top label")
    if label[0] == "boundary":
        if type(label[1]) is not int or not 0 <= label[1] < 81 or label[1] == root:
            raise ValueError("literal nonroot boundary label")
    elif label[0] == "torus":
        axis_guard(3, {label[1]: 1})
    else:
        raise ValueError("named boundary or torus label")


def decode_cell(degree, address, receiver=RETAINED):
    chain_guard(degree, {address: 1}, receiver)
    vertex, slot = divmod(address, len(AXIS_SETS[degree]))
    return VERTICES[vertex], AXIS_SETS[degree][slot]


def cell_address(vertex, axes, receiver=RETAINED):
    if (type(vertex) is not tuple or len(vertex) != 4 or
            any(type(v) is not int or not 0 <= v < 3 for v in vertex) or
            type(axes) is not tuple or len(axes) > 4 or
            any(type(a) is not int for a in axes) or axes not in AXIS_SETS[len(axes)]):
        raise ValueError("literal cubical origin and increasing axes")
    degree_guard(len(axes), receiver)
    return len(AXIS_SETS[len(axes)]) * cubical.VERTEX_INDEX[vertex] + AXIS_SETS[len(axes)].index(axes)


def boundary(degree, chain, receiver=RETAINED):
    """Actual signed incidence; degree4 exists ONLY in the new completion."""
    chain_guard(degree, chain, receiver)
    terms = []
    for address, value in chain.items():
        vertex, axes = decode_cell(degree, address, receiver)
        for k, axis in enumerate(axes):
            face = axes[:k] + axes[k + 1:]
            shifted = tuple((v + int(j == axis)) % 3 for j, v in enumerate(vertex))
            terms.extend([({cell_address(shifted, face, receiver): value * (-1) ** k}, 1),
                          ({cell_address(vertex, face, receiver): -value * (-1) ** k}, 1)])
    return add(*terms)


@lru_cache(None)
def boundary_columns(degree, receiver=RETAINED):
    degree_guard(degree, receiver)
    return tuple(boundary(degree, {a: 1}, receiver) for a in range(CELL_COUNTS[degree]))


def axis_guard(degree, coefficients):
    if (type(coefficients) is not dict or any(type(axes) is not tuple or
            any(type(a) is not int for a in axes) or axes not in AXIS_SETS[degree] or
            type(value) is not int or not value for axes, value in coefficients.items())):
        raise ValueError("literal integral minimal coordinate chain")


def coordinate_inclusion(degree, coefficients, receiver=COMPLETED):
    degree_guard(degree, receiver)
    axis_guard(degree, coefficients)
    terms = []
    for axes, value in coefficients.items():
        for positions in product(range(3), repeat=degree):
            values = dict(zip(axes, positions))
            vertex = tuple(values.get(axis, 0) for axis in range(4))
            terms.append(({cell_address(vertex, axes, receiver): value}, 1))
    return add(*terms)


def coordinate_projection(degree, chain, receiver=COMPLETED):
    chain_guard(degree, chain, receiver)
    result = {}
    for address, value in chain.items():
        vertex, axes = decode_cell(degree, address, receiver)
        if all(vertex[a] == 2 for a in axes):
            result[axes] = result.get(axes, 0) + value
    return {key: value for key, value in result.items() if value}


def contraction(degree, chain, receiver=RETAINED):
    """Tensor contraction. The retained top contraction is zero, NOT ambient H3."""
    chain_guard(degree, chain, receiver)
    if degree == (3 if receiver == RETAINED else 4):
        return {}
    terms = []
    for address, value in chain.items():
        vertex, directions = decode_cell(degree, address, receiver)
        for axis in range(4):
            if axis in directions:
                continue
            preceding = tuple(a for a in directions if a < axis)
            if any(vertex[a] != 2 for a in preceding):
                continue
            for positions in product(range(3), repeat=len(preceding)):
                for step in range(vertex[axis]):
                    origin = list(vertex)
                    for a in range(axis):
                        origin[a] = 0
                    for a, position in zip(preceding, positions):
                        origin[a] = position
                    origin[axis] = step
                    output = cell_address(tuple(origin), tuple(sorted(directions + (axis,))), receiver)
                    terms.append(({output: value * (-1) ** len(preceding)}, 1))
    return add(*terms)


@lru_cache(None)
def top_labels(root=DEFAULT_ROOT):
    root_guard(root)
    return tuple(("boundary", v) for v in range(81) if v != root) + tuple(
        ("torus", axes) for axes in AXIS_SETS[3])


@lru_cache(None)
def top_basis(root=DEFAULT_ROOT):
    """Actual retained cycles. B_v are NOT boundaries in the retained source."""
    root_guard(root)
    return {**{("boundary", v): boundary(4, {v: 1}, COMPLETED)
               for v in range(81) if v != root},
            **{("torus", axes): coordinate_inclusion(3, {axes: 1}) for axes in AXIS_SETS[3]}}


@lru_cache(None)
def top_dual(root=DEFAULT_ROOT):
    """Integral cochains on retained C3; no retained four-cell filler is exposed."""
    root_guard(root)
    h_columns = [contraction(3, {a: 1}, COMPLETED) for a in range(324)]
    result = {("boundary", v): {a: column.get(v, 0) - column.get(root, 0)
              for a, column in enumerate(h_columns) if column.get(v, 0) != column.get(root, 0)}
              for v in range(81) if v != root}
    result.update({("torus", axes): cubical.seam_cochain(axes) for axes in AXIS_SETS[3]})
    return result


def top_coordinates(chain, root=DEFAULT_ROOT, require_cycle=True):
    chain_guard(3, chain, RETAINED)
    root_guard(root)
    if type(require_cycle) is not bool:
        raise ValueError("literal cycle guard")
    if require_cycle and boundary(3, chain):
        raise ValueError("top homology coordinates require an actual retained cycle")
    return {label: value for label, dual in top_dual(root).items()
            if (value := evaluate(dual, chain))}


def inclusion(degree, coefficients, receiver=RETAINED, root=DEFAULT_ROOT):
    degree_guard(degree, receiver)
    if receiver == RETAINED and degree == 3:
        root_guard(root)
        if type(coefficients) is not dict:
            raise ValueError("84 literal integral retained top-basis coordinates")
        for label, value in coefficients.items():
            top_label_guard(label, root)
            if type(value) is not int or not value:
                raise ValueError("84 literal integral retained top-basis coordinates")
        return add(*[(top_basis(root)[label], value) for label, value in coefficients.items()])
    return coordinate_inclusion(degree, coefficients, receiver)


def projection(degree, chain, receiver=RETAINED, root=DEFAULT_ROOT):
    degree_guard(degree, receiver)
    if receiver == RETAINED and degree == 3:
        return top_coordinates(chain, root, require_cycle=False)
    return coordinate_projection(degree, chain, receiver)


def change_top_root(coordinates, source_root, target_root):
    """Unimodular coordinate transport; a'_v=a_v-a_target, with a_source=0."""
    root_guard(source_root); root_guard(target_root)
    if type(coordinates) is not dict:
        raise ValueError("literal retained integral top coordinates at source root")
    for label, value in coordinates.items():
        top_label_guard(label, source_root)
        if type(value) is not int or not value:
            raise ValueError("literal retained integral top coordinates at source root")
    pivot = coordinates.get(("boundary", target_root), 0)
    result = {("boundary", v): coordinates.get(("boundary", v), 0) - pivot
              for v in range(81) if v != target_root}
    result.update({("torus", axes): coordinates.get(("torus", axes), 0) for axes in AXIS_SETS[3]})
    return {label: value for label, value in result.items() if value}


def fold(degree, chain, receiver=RETAINED):
    chain_guard(degree, chain, receiver)
    return add(*[({decode_cell(degree, a, receiver)[1]: value}, 1) for a, value in chain.items()])


def transfer(degree, quotient_chain, receiver=RETAINED):
    degree_guard(degree, receiver)
    axis_guard(degree, quotient_chain)
    return add(*[({cell_address(vertex, axes, receiver): value}, 1)
                 for axes, value in quotient_chain.items() for vertex in VERTICES])


def native_cell(degree, address, receiver=RETAINED):
    chain_guard(degree, {address: 1}, receiver)
    return (cubical.ambient_native_four_cell(address) if degree == 4
            else cubical.native_cell(degree, address))


def delta(degree, cochain, receiver=RETAINED):
    chain_guard(degree, cochain, receiver, integral=False)
    if degree == (3 if receiver == RETAINED else 4):
        return {}
    return {a: value for a, column in enumerate(boundary_columns(degree + 1, receiver))
            if (value := evaluate(cochain, column))}


def dual_contraction(degree, cochain, receiver=RETAINED):
    chain_guard(degree, cochain, receiver, integral=False)
    if not degree:
        raise ValueError("dual contraction requires positive input degree")
    return {a: value for a in range(CELL_COUNTS[degree - 1])
            if (value := evaluate(cochain, contraction(degree - 1, {a: 1}, receiver)))}


def top_filler_fibre(chain, root=DEFAULT_ROOT):
    """All integral completed fillers, with exact l1 and linf minimizers.

    This is a new completed receiver construction. The retained top class
    may be nonzero. Its torus coordinates must vanish for a filler to exist.
    """
    chain_guard(3, chain, RETAINED)
    if boundary(3, chain) or coordinate_projection(3, chain):
        raise ValueError("actual closed top cycle with zero completed periods required")
    root_guard(root)
    default = contraction(3, chain, COMPLETED)
    if boundary(4, default, COMPLETED) != chain:
        raise ArithmeticError("completed top filler failed")
    coefficients = [default.get(a, 0) for a in range(81)]
    median = sorted(coefficients)[40]
    lower, upper = min(coefficients), max(coefficients)
    midpoint_floor = (lower + upper) // 2
    def shifted(center):
        return {a: value - center for a, value in enumerate(coefficients) if value != center}
    l1_filler = shifted(median)
    linf_filler = shifted(midpoint_floor)
    for filler in (l1_filler, linf_filler):
        if boundary(4, filler, COMPLETED) != chain:
            raise ArithmeticError("balanced completed filler changed boundary")
    minimum_l1 = sum(abs(value - median) for value in coefficients)
    minimum_linf = (upper - lower + 1) // 2
    if inf_norm(linf_filler) != minimum_linf:
        raise ArithmeticError("integer midpoint norm failed")
    # Root-normalized potential is an alternate member of the SAME affine fibre.
    coordinates = top_coordinates(chain, root)
    normalized = {label[1]: value for label, value in coordinates.items() if label[0] == "boundary"}
    if boundary(4, normalized, COMPLETED) != chain:
        raise ArithmeticError("root-normalized completed filler failed")
    return dict(receiver=COMPLETED, source_cycle=chain, source_top_coordinates=coordinates,
        default_filler=default, root_normalized_filler=normalized,
        all_fillers="default_filler+n*fundamental_four_cycle, n in Z",
        fundamental_four_cycle={a: 1 for a in range(81)}, coefficient_histogram={
            str(value): coefficients.count(value) for value in sorted(set(coefficients))},
        l1_minimizing_shift=-median, l1_minimizing_filler=l1_filler, minimum_integral_l1=minimum_l1,
        linf_minimizing_shift=-midpoint_floor, linf_minimizing_filler=linf_filler,
        minimum_integral_linf=minimum_linf, potential_oscillation=upper - lower,
        affine_fibre_complete=True, proof="connected cubical dual graph; median and integer midpoint",
        automatic_promotions=0)


def flat_cochain(degree, coefficients, receiver=COMPLETED):
    degree_guard(degree, receiver)
    if receiver != COMPLETED or degree != 3 or type(coefficients) is not dict:
        raise ValueError("proved flat degree3 completed receiver only")
    if any(type(axes) is not tuple or any(type(a) is not int for a in axes) or
           axes not in AXIS_SETS[degree] or type(value) not in (int, Fraction)
           for axes, value in coefficients.items()):
        raise ValueError("exact period coefficients at increasing axes")
    return {a: value for a in range(CELL_COUNTS[degree]) if (value := Fraction(
        coefficients.get(decode_cell(degree, a, receiver)[1], 0), 3 ** degree))}


def correction_fixture():
    witness = {i: (i * 7 + 3) % 11 - 5 for i in range(324) if (i * 7 + 3) % 11 != 5}
    lower = {i: Fraction((i * 5 + 1) % 17 - 8, 13)
             for i in range(486) if (i * 5 + 1) % 17 != 8}
    coefficients = {axes: Fraction(19 + j * 7, 6) for j, axes in enumerate(AXIS_SETS[3])}
    return add((witness, 1), (flat_cochain(3, coefficients), 1),
               (delta(2, lower, COMPLETED), 1)), witness


def coefficient_correction(degree, f, integral_witness, receiver=COMPLETED):
    """Actual witness-driven correction. Degree3 complete lift is sharp1/54."""
    degree_guard(degree, receiver)
    if degree != 3:
        raise ValueError("new degree3 correction; prior lower-degree receiver retained")
    chain_guard(degree, f, receiver, integral=False)
    chain_guard(degree, integral_witness, receiver)
    df = delta(degree, f, receiver)
    if df != delta(degree, integral_witness, receiver):
        raise ValueError("actual integral coboundary witness does not fill delta f")
    if receiver == RETAINED:
        g = {a: centered(value) for a, value in f.items() if centered(value)}
        corrected = {a: int(value) for a, value in add((f, 1), (g, -1)).items()}
        return dict(receiver=receiver, degree=3, f=f, supplied_integral_witness=integral_witness,
                    corrected_integral_cochain=corrected, error=inf_norm(g), bound=Fraction(1, 2),
                    reason="retained delta3=0; coordinate rounding is sharp for coefficient correction",
                    sharp_homological_lifting_volume_claimed=False, automatic_promotions=0)
    z = add((f, 1), (integral_witness, -1))
    beta = {axes: evaluate(z, coordinate_inclusion(3, {axes: 1})) for axes in AXIS_SETS[3]}
    reduced = {axes: centered(value) for axes, value in beta.items()}
    winding = {axes: int(beta[axes] - reduced[axes]) for axes in beta}
    g = flat_cochain(3, reduced)
    seam = add(*[(cubical.seam_cochain(axes), n) for axes, n in winding.items() if n])
    w = add((z, 1), (g, -1), (seam, -1))
    if delta(3, g, COMPLETED) or delta(3, w, COMPLETED) or any(
            evaluate(w, coordinate_inclusion(3, {axes: 1})) for axes in AXIS_SETS[3]):
        raise ArithmeticError("completed closed flat or zero-period construction failed")
    h = {a: -value for a, value in dual_contraction(3, w, COMPLETED).items()}
    if delta(2, h, COMPLETED) != {a: -value for a, value in w.items()}:
        raise ArithmeticError("completed zero-period primitive failed")
    h_tilde = {a: value for a, v in h.items() if (value := centered(v))}
    corrected = add((f, 1), (g, -1), (delta(2, h_tilde, COMPLETED), 1))
    if any(Fraction(value).denominator != 1 for value in corrected.values()):
        raise ArithmeticError("coefficient correction escaped Z")
    corrected = {a: int(value) for a, value in corrected.items()}
    if delta(3, corrected, COMPLETED) != df:
        raise ArithmeticError("correction changed actual four-cell coboundary")
    operator_norm = max(sum(map(abs, c.values())) for c in boundary_columns(3, COMPLETED))
    lifting_volume = Fraction(1, 54)
    bound = lifting_volume + Fraction(operator_norm, 2)
    error = inf_norm(add((corrected, 1), (f, -1)))
    if inf_norm(g) > lifting_volume or inf_norm(h_tilde) > Fraction(1, 2) or error > bound:
        raise ArithmeticError("degree3 fixed-basis norm estimate failed")
    return dict(receiver=receiver, degree=3, f=f, supplied_integral_witness=integral_witness,
                coboundary=df, cocycle=z, periods=beta, reduced_periods=reduced,
                integer_period_winding=winding, flat_lift=g, zero_period_cocycle=w,
                quotient_primitive=h, half_unit_primitive=h_tilde,
                corrected_integral_cochain=corrected, lifting_volume=lifting_volume,
                boundary_l1_operator_norm=operator_norm, error=error, bound=bound,
                coefficient="Q in R; corrected lattice Z", four_cells_adjoined=81,
                automatic_promotions=0)


def split_checks(receiver, root=DEFAULT_ROOT):
    checks = 0
    maximum = 3 if receiver == RETAINED else 4
    for degree in range(maximum + 1):
        for address in range(CELL_COUNTS[degree]):
            cell = {address: 1}
            lower = boundary(degree, cell, receiver)
            rhs = add((cell, 1), (inclusion(degree, projection(degree, cell, receiver, root),
                                           receiver, root), -1))
            lhs = (boundary(degree + 1, contraction(degree, cell, receiver), receiver)
                   if degree < maximum else {})
            if degree:
                lhs = add((lhs, 1), (contraction(degree - 1, lower, receiver), 1))
                if boundary(degree - 1, lower, receiver):
                    raise ArithmeticError("d squared nonzero")
            if lhs != rhs:
                raise ArithmeticError("receiver-local integral split identity failed")
            checks += 1
    basis_checks = 0
    for degree in range(maximum + 1):
        labels = top_labels(root) if receiver == RETAINED and degree == 3 else AXIS_SETS[degree]
        for label in labels:
            image = inclusion(degree, {label: 1}, receiver, root)
            if boundary(degree, image, receiver):
                raise ArithmeticError("minimal basis inclusion is not closed")
            if projection(degree, image, receiver, root) != {label: 1}:
                raise ArithmeticError("primitive integral PI=Id failed")
            basis_checks += 1
    return dict(split_columns_checked=checks, primitive_basis_checked=basis_checks,
                primitive_top_basis_checked=(84 if receiver == RETAINED else 4),
                identity="Id-IP=dH+Hd; PI=Id", integral=True)


def root_norm_table():
    result = []
    for root in range(81):
        dual = top_dual(root)
        boundary_duals = [dual[label] for label in top_labels(root)[:80]]
        result.append(dict(root=root,
            boundary_dual_max_l1=max(sum(map(abs, row.values())) for row in boundary_duals),
            full_coordinate_projection_l1=max(sum(abs(row.get(a, 0)) for row in dual.values())
                                               for a in range(324)),
            boundary_dual_max_inf=max(inf_norm(row) for row in boundary_duals)))
    return result


def retained_certificate(root=DEFAULT_ROOT):
    checks = split_checks(RETAINED, root)
    basis, dual = top_basis(root), top_dual(root)
    pairings = [[evaluate(dual[label], basis[other]) for other in top_labels(root)]
                for label in top_labels(root)]
    expected = [[int(i == j) for j in range(84)] for i in range(84)]
    if pairings != expected:
        raise ArithmeticError("actual top integral pairing is not identity")
    norm_table = root_norm_table()
    row_minimum = min(row["boundary_dual_max_l1"] for row in norm_table)
    column_minimum = min(row["full_coordinate_projection_l1"] for row in norm_table)
    minimizers = [row["root"] for row in norm_table if row["boundary_dual_max_l1"] == row_minimum
                  and row["full_coordinate_projection_l1"] == column_minimum]
    transports = []
    for source, target in ((0, root), (root, 80), (80, 0)):
        columns = [change_top_root({label: 1}, source, target) for label in top_labels(source)]
        for label, column in zip(top_labels(source), columns):
            if inclusion(3, column, root=target) != top_basis(source)[label]:
                raise ArithmeticError("root transport changed retained cycle")
        transports.append(dict(source_root=source, target_root=target, columns=columns,
                               inverse_integral=True, boundary_l1_operator_norm=80,
                               boundary_linf_operator_norm=2))
    return dict(receiver=RETAINED, cell_counts=list(CELL_COUNTS[:4]), chosen_root=root,
                integral_homology_ranks=[1, 4, 6, 84], primitive_basis=basis,
                integral_dual=dual, pairing_matrix=pairings, checks=checks,
                source_four_cells_adjoined=0, basis_l1_norms={label: sum(map(abs, chain.values()))
                    for label, chain in basis.items()}, root_choice_norm_table=norm_table,
                norm_minimum=dict(unique_root=minimizers, boundary_dual_max_l1=row_minimum,
                                  full_coordinate_projection_l1=column_minimum),
                root_transports=transports,
                homological_lifting_volume_bounds=dict(lower=Fraction(1, 16), upper=Fraction(1, 2),
                    exact_value_proved=False, lower_witness="half period on primitive eight-cell B_v"),
                retained_coefficient_rounding_sharp_bound=Fraction(1, 2), automatic_promotions=0)


def completed_certificate(root=DEFAULT_ROOT):
    checks = split_checks(COMPLETED, root)
    comparisons, transfers = [], []
    for degree in range(5):
        for axes in AXIS_SETS[degree]:
            t = transfer(degree, {axes: 1}, COMPLETED)
            i = coordinate_inclusion(degree, {axes: 1})
            correction = add((t, 1), (i, -(3 ** (4 - degree))))
            filler = contraction(degree, correction, COMPLETED)
            if (boundary(degree, t, COMPLETED) or fold(degree, t, COMPLETED) != {axes: 81}
                    or fold(degree, i, COMPLETED) != {axes: 3 ** degree}
                    or projection(degree, t, COMPLETED) != {axes: 3 ** (4 - degree)}):
                raise ArithmeticError("actual fold/transfer multiplicity mismatch")
            if degree < 4 and boundary(degree + 1, filler, COMPLETED) != correction:
                raise ArithmeticError("actual completed transfer filler failed")
            transfers.append(dict(degree=degree, axes=axes, actual_transfer=t,
                coordinate_torus=i, correction=correction, actual_completed_filler=filler,
                retained_top_coordinates=(top_coordinates(correction, root) if degree == 3 else None),
                complete_top_filler_fibre=(top_filler_fibre(correction, root) if degree == 3 else None),
                correction_nonzero=bool(correction), filler_l1=sum(map(abs, filler.values()))))
    for label in top_labels(root):
        cycle = top_basis(root)[label]
        image = projection(3, cycle, COMPLETED)
        filler = ({label[1]: 1} if label[0] == "boundary" else {})
        if add((cycle, 1), (inclusion(3, image, COMPLETED), -1)) != boundary(4, filler, COMPLETED):
            raise ArithmeticError("source-completion primitive top comparison failed")
        comparisons.append(dict(retained_label=label, completed_coordinate=image,
                                completed_filler=filler))
    four_cells = [dict(address=a, vertex=VERTICES[a], orientation=1,
                      boundary=boundary(4, {a: 1}, COMPLETED),
                      native_four_simplices=native_cell(4, a, COMPLETED)) for a in range(81)]
    for cell in four_cells:
        native_boundary = cubical.previous.simplex_boundary(cell["native_four_simplices"])
        expected = add(*[(native_cell(3, a), c) for a, c in cell["boundary"].items()])
        if native_boundary != expected:
            raise ArithmeticError("new actual signed four-cell triangulation failed")
    fundamental = {a: 1 for a in range(81)}
    if boundary(4, fundamental, COMPLETED) or projection(4, fundamental, COMPLETED) != {(0, 1, 2, 3): 1}:
        raise ArithmeticError("actual primitive four-dimensional fundamental cycle failed")
    return dict(receiver=COMPLETED, retained_source_receiver=RETAINED,
                four_cells_adjoined_to_NEW_receiver=81, source_four_cells_adjoined=0,
                cell_counts=list(CELL_COUNTS), integral_homology_ranks=[1, 4, 6, 4, 1],
                actual_four_cells=four_cells, checks=checks, comparison_basis_columns=comparisons,
                attachment_kernel_primitive_rank=80, retained_H3_rank=84, completed_H3_rank=4,
                fundamental_four_cycle=fundamental, fold_transfer=transfers,
                local_transfer_fold_multiplicity=81, homology_fold=[1, 3, 9, 27, 81],
                homology_transfer=[81, 27, 9, 3, 1], quotient_cell_counts=[1, 4, 6, 4, 1],
                quotient_differentials="zero", automatic_promotions=0)


def construction_maps(receiver, root=DEFAULT_ROOT):
    maximum = 3 if receiver == RETAINED else 4
    degrees = []
    for degree in range(maximum + 1):
        labels = top_labels(root) if degree == 3 and receiver == RETAINED else AXIS_SETS[degree]
        degrees.append(dict(degree=degree, boundary_columns=boundary_columns(degree, receiver),
            inclusion_columns={label: inclusion(degree, {label: 1}, receiver, root) for label in labels},
            projection_columns=[projection(degree, {a: 1}, receiver, root)
                                for a in range(CELL_COUNTS[degree])],
            contraction_columns=[contraction(degree, {a: 1}, receiver)
                                 for a in range(CELL_COUNTS[degree])],
            fold_columns=[fold(degree, {a: 1}, receiver) for a in range(CELL_COUNTS[degree])],
            transfer_columns={axes: transfer(degree, {axes: 1}, receiver) for axes in AXIS_SETS[degree]}))
    return dict(receiver=receiver, degrees=degrees)


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("named integral receiver mode")
    packet = dict(schema=SCHEMA, input_sort=INPUT_SORT, baseline=BASELINE, mode=mode,
                  receiver=RETAINED if mode == MODES[0] else COMPLETED,
                  coefficient="Q->Z" if mode == MODES[2] else "Z",
                  periods=[3, 3, 3, 3], orientation="increasing-axis-wedge",
                  root=DEFAULT_ROOT, automatic_promotions=0)
    if mode == MODES[2]:
        f, witness = correction_fixture()
        packet.update(degree=3, f=encode(f), integral_witness=encode(witness))
    return packet


def receive_packet(packet):
    if type(packet) is not dict:
        raise ValueError("literal integral receiver packet")
    mode = packet.get("mode")
    expected = fixture(mode)
    if mode == MODES[2]:
        fixed = set(expected) - {"f", "integral_witness"}
        if (set(packet) != set(expected) or any(not cubical.previous.exact_literal(packet.get(k), expected[k])
                                                for k in fixed)):
            raise ValueError("changed literal completed correction receiver guard")
        f = prior.decode_addressed_cochain(packet["f"], 3)
        witness = prior.decode_addressed_cochain(packet["integral_witness"], 3, integral=True)
        result = coefficient_correction(3, f, witness, COMPLETED)
    else:
        if not cubical.previous.exact_literal(packet, expected):
            raise ValueError("changed literal coefficient, root, orientation or receiver recipe")
        result = retained_certificate() if mode == MODES[0] else completed_certificate()
    result.update(output_sort=OUTPUT_SORT, mode=mode,
                  authority="receiver-local derivation and exact finite checks; root alone adjudicates",
                  formal_verification=False, automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=encode(result)), automatic_promotions=0)


def certificate():
    f, witness = correction_fixture()
    correction = coefficient_correction(3, f, witness, COMPLETED)
    if not correction["coboundary"]:
        raise ArithmeticError("positive degree3 correction must exercise actual nonzero delta3")
    attachment = boundary(4, {0: 1}, COMPLETED)
    period_loss = {a: Fraction(value, 16) for a, value in attachment.items()}
    return encode(dict(schema="Theory348IntegralReceiverEvidence-v1", baseline=BASELINE,
        dependencies={name: sha256((ROOT / name).read_bytes()).hexdigest() for name in (
            "apoly/theory345_overlap.py", "apoly/theory347_primary.py")},
        question_proposal_probe_feedback=[dict(question="Q1 primitive top period lattice",
            proposal="B_v=d4e_v except one root; dual completed-H3 row differences and p3",
            origin="prospective root task; inherited actual cubical receiver, no new source claim",
            probe="all PI pairs, all retained split columns, all81 root choices",
            feedback="primitive rank84; uniquely optimized root79, row7 and projection28; fixed81-root family only"),
            dict(question="Q2 actual completion and Q3 degree3 correction",
            proposal="new81-cell completed receiver; flat27-cell period representative and actual witness",
            origin="prospective inherited347 mechanism proposal; numerical1/54 was advisory before proof",
            probe="all completed split/native columns, nonzero81-address delta fixture",
            feedback="primitive attachment kernel80, sharp completed lifting1/54, correction bound163/54"),
            dict(question="Q2/Q3 top transfer filler norms and choice fibre",
            proposal="inspect actual H3 transfer fillers; ker d4 is the fundamental integer line",
            origin="receiver-local adaptive continuation after first full transfer probe; no source suggestion",
            probe="actual coefficient histograms; median and integer-midpoint gauge shifts",
            feedback="each H3 filler l1=81; exact full-fibre minima integral l1=54 and linf=1")],
        retained=retained_certificate(), completed=completed_certificate(),
        actual_maps=[construction_maps(RETAINED), construction_maps(COMPLETED)],
        completed_degree3_correction=correction,
        retained_degree3_correction=coefficient_correction(3, period_loss, {}, RETAINED),
        hostile=dict(retained_cycle=attachment, half_period_cochain=period_loss,
                     pairing_on_primitive_cycle=evaluate(period_loss, attachment),
                     completed_delta_of_retained_cochain=delta(3, period_loss, COMPLETED),
                     cannot_use_completed_closed_lifting_on_this_retained_class=True,
                     all_four_boundary_sum=boundary(4, {a: 1 for a in range(81)}, COMPLETED),
                     deleted_four_cell_fundamental_residual=boundary(4, {a: 1 for a in range(1, 81)}, COMPLETED),
                     reversed_four_cell_fundamental_residual=boundary(4, {a: (-1 if a == 0 else 1)
                                                                        for a in range(81)}, COMPLETED)),
        formal_verification=False, automatic_promotions=0))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output", type=Path)
    arguments = parser.parse_args()
    payload = json.dumps(certificate(), indent=2, sort_keys=True) + "\n"
    if arguments.output:
        arguments.output.write_text(payload)
        print(json.dumps(dict(path=str(arguments.output), bytes=len(payload.encode()),
                              sha256=sha256(payload.encode()).hexdigest(), automatic_promotions=0)))
    else:
        print(payload, end="")
