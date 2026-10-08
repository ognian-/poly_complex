"""Actual integral cubical 3-skeleton; ambient four-cells stay unadjoined.

Addresses, orientations and local covering multiplicities are preserved.
The integral contraction is a proof certificate, not rational rank guessing.
The H2 intersection comparison is explicitly ambient in the full four-torus.
"""
from argparse import ArgumentParser
from copy import deepcopy
from functools import lru_cache
from itertools import combinations, permutations, product
import json

import theory344_overlap as previous
from theory316_services import literal as envelope

BASELINE = "098a568df5635a33613ebea6368ca7bc76ac10b4"
SCHEMA = "Theory345IntegralThreeSkeletonInput-v1"
SOURCEINPUT_SORT = SCHEMA
OUTPUT_INTERFACE = "Theory345IntegralThreeSkeleton"
MODES = ("addressed-3cells",)
PERIODS = (3, 3, 3, 3)
VERTICES = tuple(product(range(3), repeat=4))
VERTEX_INDEX = {v: i for i, v in enumerate(VERTICES)}
AXIS_SETS = tuple(tuple(combinations(range(4), d)) for d in range(5))
CELL_COUNTS = (81, 324, 486, 324)
add = previous.add
sign = previous.sign


def degree_guard(degree, maximum=3):
    return previous.strict_int(degree, 0, maximum)


def _address(vertex, directions):
    degree = len(directions)
    return len(AXIS_SETS[degree])*VERTEX_INDEX[vertex]+AXIS_SETS[degree].index(directions)


def _decode(degree, address):
    degree_guard(degree, 4)
    previous.strict_int(address, 0, 81*len(AXIS_SETS[degree])-1)
    origin, axis_index = divmod(address, len(AXIS_SETS[degree]))
    return VERTICES[origin], AXIS_SETS[degree][axis_index]


def cell_address(vertex, directions):
    if (type(vertex) is not tuple or len(vertex) != 4 or
            any(type(v) is not int or not 0 <= v < 3 for v in vertex) or
            type(directions) is not tuple or len(directions) > 3 or
            any(type(a) is not int for a in directions) or directions not in AXIS_SETS[len(directions)]):
        raise ValueError("literal 3^4 cubical origin and increasing axes, degree0..3, required")
    return _address(vertex, directions)


def decode_cell(degree, address):
    degree_guard(degree)
    return _decode(degree, address)


def chain_guard(degree, chain, maximum=3):
    degree_guard(degree, maximum)
    if type(chain) is not dict:
        raise ValueError("sparse addressed integral chain required")
    for address, value in chain.items():
        _decode(degree, address)
        if type(value) is not int or not value:
            raise ValueError("nonzero literal integer chain coefficients required")
    return chain


def _boundary(degree, chain):
    chain_guard(degree, chain, 4)
    if not degree:
        return {}
    terms = []
    for address, value in chain.items():
        vertex, directions = _decode(degree, address)
        for k, axis in enumerate(directions):
            face = directions[:k]+directions[k+1:]
            terms.extend([({_address(previous.step(vertex, axis), face): value*(-1)**k}, 1),
                          ({_address(vertex, face): -value*(-1)**k}, 1)])
    return add(*terms)


def boundary(degree, chain):
    """Actual attached cellular differential, never an implicit four-cell."""
    degree_guard(degree)
    return _boundary(degree, chain)


def ambient_four_cell_boundary(address):
    """An explicit ambient relation among top cycles; its cell is NOT adjoined."""
    return _boundary(4, {address: 1})


def projection(degree, chain):
    """Canonical integral minimal coordinate: simultaneous selected seams."""
    chain_guard(degree, chain)
    terms = []
    for address, value in chain.items():
        vertex, directions = decode_cell(degree, address)
        if all(vertex[a] == 2 for a in directions):
            terms.append(({directions: value}, 1))
    return add(*terms)


def inclusion(degree, minimal_chain):
    degree_guard(degree)
    if (type(minimal_chain) is not dict or any(type(directions) is not tuple or any(type(a) is not int for a in directions)
            or directions not in AXIS_SETS[degree]
            or type(value) is not int or not value for directions, value in minimal_chain.items())):
        raise ValueError("literal integral minimal axis-class chain required")
    terms = []
    for directions, value in minimal_chain.items():
        for positions in product(range(3), repeat=degree):
            point = dict(zip(directions, positions))
            vertex = tuple(point.get(axis, 0) for axis in range(4))
            terms.append(({_address(vertex, directions): value}, 1))
    return add(*terms)


def _contraction(degree, chain):
    """sum (IP)^a tensor h tensor Id, with every tensor Koszul sign."""
    chain_guard(degree, chain)
    terms = []
    for address, value in chain.items():
        vertex, directions = decode_cell(degree, address)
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
                    output = _address(tuple(origin), tuple(sorted(directions+(axis,))))
                    terms.append(({output: value*(-1)**len(preceding)}, 1))
    return add(*terms)


def contraction(degree, chain):
    """Only attached fillers: a degree2 input now has actual degree3 output."""
    degree_guard(degree, 2)
    return _contraction(degree, chain)


def cycle_filler(degree, chain):
    degree_guard(degree, 2)
    if boundary(degree, chain):
        raise ValueError("closed integral chain required")
    result = contraction(degree, chain)
    expected = add((chain, 1), (inclusion(degree, projection(degree, chain)), -1))
    if boundary(degree+1, result) != expected:
        raise ArithmeticError("actual integral cycle filler failed")
    return result


def homology_class(degree, chain):
    degree_guard(degree, 2)
    cycle_filler(degree, chain)
    return projection(degree, chain)


def _native_cell(degree, address):
    vertex, directions = _decode(degree, address)
    terms = []
    for word in permutations(directions):
        point = vertex
        entered = [previous.native4.vertex_id(point, PERIODS)]
        for axis in word:
            point = previous.step(point, axis)
            entered.append(previous.native4.vertex_id(point, PERIODS))
        native = tuple(sorted(entered))
        previous.normalized_lift(PERIODS, native)
        terms.append(({native: sign(word)*sign(entered)}, 1))
    return add(*terms)


def native_cell(degree, address):
    """Signed Freudenthal subdivision of an actual attached cubical cell."""
    degree_guard(degree)
    return _native_cell(degree, address)


def ambient_native_four_cell(address):
    """Named ambient comparison only, never admitted as a source four-cell."""
    return _native_cell(4, address)


def native_chain(degree, chain):
    chain_guard(degree, chain)
    return add(*[(native_cell(degree, address), value) for address, value in chain.items()])


def cellular_diagonal(degree, address):
    """Tensor interval AW: left at v, right at v+sum(left axes)."""
    vertex, directions = decode_cell(degree, address)
    result = {}
    for count in range(degree+1):
        for left_axes in combinations(directions, count):
            right_axes = tuple(a for a in directions if a not in left_axes)
            right_vertex = vertex
            for axis in left_axes:
                right_vertex = previous.step(right_vertex, axis)
            epsilon = (-1)**sum(j < i for j in right_axes for i in left_axes)
            result[((count, _address(vertex, left_axes)),
                    (degree-count, _address(right_vertex, right_axes)))] = epsilon
    return result


def diagonal_boundary(chain):
    terms = []
    for ((p, left), (q, right)), value in chain.items():
        terms.extend([({((p-1, a), (q, right)): value*c}, 1)
                      for a, c in boundary(p, {left: 1}).items()])
        terms.extend([({((p, left), (q-1, a)): value*(-1)**p*c}, 1)
                      for a, c in boundary(q, {right: 1}).items()])
    return add(*terms)


def cochain_guard(degree, cochain):
    chain_guard(degree, cochain)
    return cochain


def coboundary(degree, cochain):
    degree_guard(degree, 2)
    cochain_guard(degree, cochain)
    return {address: value for address in range(CELL_COUNTS[degree+1])
            if (value := sum(c*cochain.get(a, 0) for a, c in boundary(degree+1, {address: 1}).items()))}


def seam_cochain(directions):
    if (type(directions) is not tuple or not 1 <= len(directions) <= 3 or
            any(type(a) is not int for a in directions) or directions not in AXIS_SETS[len(directions)]):
        raise ValueError("increasing degree1..3 seam axes required")
    degree = len(directions)
    return {_address(vertex, directions): 1 for vertex in VERTICES
            if all(vertex[a] == 2 for a in directions)}


def evaluate(cochain, chain):
    return sum(value*cochain.get(address, 0) for address, value in chain.items())


def cup(p, a, q, b):
    degree_guard(p); degree_guard(q); degree_guard(p+q)
    cochain_guard(p, a); cochain_guard(q, b)
    result = {}
    for address in range(CELL_COUNTS[p+q]):
        value = sum(epsilon*a.get(left, 0)*b.get(right, 0)
                    for ((r, left), (s, right)), epsilon in cellular_diagonal(p+q, address).items()
                    if (r, s) == (p, q))
        if value:
            result[address] = value
    return result


@lru_cache(None)
def simplicial_seam(axis, edge):
    previous.strict_int(axis, 0, 3)
    if len(edge) != 2:
        raise ValueError("actual sorted native edge required")
    lifts = previous.normalized_lift(PERIODS, edge)
    points = tuple(previous.native4.vertex_point(v, PERIODS) for v in edge)
    numerator = lifts[1][axis]-lifts[0][axis]-points[1][axis]+points[0][axis]
    if numerator % 3:
        raise ArithmeticError("native winding failed integral seam divisibility")
    return numerator//3


def simplicial_cup_word(word, simplex):
    if len(simplex) != len(word)+1:
        raise ValueError("native cup word must match simplex degree")
    value = 1
    for k, axis in enumerate(word):
        value *= simplicial_seam(axis, simplex[k:k+2])
    return value


def fold(degree, chain):
    """Honest quotient CW cell, with coefficient sums, not division by sheets."""
    chain_guard(degree, chain)
    return add(*[({decode_cell(degree, address)[1]: value}, 1) for address, value in chain.items()])


def transfer(degree, quotient_chain):
    degree_guard(degree)
    if type(quotient_chain) is not dict or any(type(directions) is not tuple or any(type(a) is not int for a in directions)
                                             or directions not in AXIS_SETS[degree] or type(value) is not int or not value
                                             for directions, value in quotient_chain.items()):
        raise ValueError("literal integral quotient CW chain required")
    return add(*[({_address(vertex, directions): value}, 1)
                 for directions, value in quotient_chain.items() for vertex in VERTICES])


def cup_certificate():
    pairings = []
    for directions in AXIS_SETS[2]:
        basis = inclusion(2, {directions: 1})
        pairings.append([evaluate(seam_cochain(other), basis) for other in AXIS_SETS[2]])
    checks = 0
    for degree in range(1, 4):
        for word in permutations(range(4), degree):
            axes = tuple(sorted(word))
            target = {a: sign(word)*c for a, c in seam_cochain(axes).items()}
            cellular = seam_cochain((word[0],))
            for p, axis in enumerate(word[1:], 1):
                cellular = cup(p, cellular, 1, seam_cochain((axis,)))
            if cellular != target:
                raise ArithmeticError("signed cellular exterior representative failed")
            for address in range(CELL_COUNTS[degree]):
                value = sum(c*simplicial_cup_word(word, simplex)
                            for simplex, c in native_cell(degree, address).items())
                if value != target.get(address, 0):
                    raise ArithmeticError("signed cellular-to-simplicial seam cup comparison failed")
                checks += 1
    # This is an independently named FULL4-torus receiver, not source homology.
    ambient = [ambient_native_four_cell(address) for address in range(81)]
    fundamental = add(*[(cell, 1) for cell in ambient])
    if len(fundamental) != 1944 or previous.simplex_boundary(fundamental):
        raise ArithmeticError("actual ambient oriented4-fundamental chain failed")
    # Geometric PD(T_I)=sign(I,I^c) times the complementary seam2-class.
    dual_axes = [tuple(a for a in range(4) if a not in axes) for axes in AXIS_SETS[2]]
    dual_signs = [sign(axes+other) for axes, other in zip(AXIS_SETS[2], dual_axes)]
    form = [[dual_signs[i]*dual_signs[j]*sum(c*simplicial_cup_word(one+two, simplex)
             for simplex, c in fundamental.items()) for j, two in enumerate(dual_axes)]
             for i, one in enumerate(dual_axes)]
    expected_form = [[sign(one+two) if len(set(one+two)) == 4 else 0
                     for two in AXIS_SETS[2]] for one in AXIS_SETS[2]]
    if form != expected_form:
        raise ArithmeticError("ambient native cup evaluation disagrees with signed transverse planes")
    return dict(seam_classes=[list(a) for a in AXIS_SETS[2]], integral_H2_dual_pairing=pairings,
                signed_native_cup_columns_checked=checks, repeated_axis_square_zero=True,
                ambient_intersection=dict(receiver="full oriented R^4/(3Z)^4, NOT the 3-skeleton",
                    representative="coordinate plane through0, oriented by its increasing axes",
                    ambient_orientation="dx0 wedge dx1 wedge dx2 wedge dx3",
                    actual_ambient_four_cubes=81, actual_ambient_four_simplices=len(fundamental),
                    native_fundamental_boundary_zero=True,
                    Poincare_dual_axes=[list(a) for a in dual_axes], Poincare_dual_signs=dual_signs,
                    complementary_plane_matrix=form, four_cells_adjoined_to_source=0,
                    intrinsic_3skeleton_intersection_form_claimed=False))


def fold_certificate():
    local_checks = 0
    top_corrections = []
    for degree in range(4):
        for directions in AXIS_SETS[degree]:
            lifted = transfer(degree, {directions: 1})
            if len(lifted) != 81 or fold(degree, lifted) != {directions: 81} or boundary(degree, lifted):
                raise ArithmeticError("local quotient cover multiplicity/signs failed")
            minimal = inclusion(degree, {directions: 1})
            if fold(degree, minimal) != {directions: 3**degree}:
                raise ArithmeticError("homology fold lost degree-sensitive winding")
            if projection(degree, lifted) != {directions: 3**(4-degree)}:
                raise ArithmeticError("transfer confused local degree with minimal-class scaling")
            if degree == 3:
                correction = add((lifted, 1), (inclusion(3, {directions: 3}), -1))
                ambient_filler = _contraction(3, correction)
                if (not correction or boundary(3, correction) or projection(3, correction) or fold(3, correction)
                        or _boundary(4, ambient_filler) != correction):
                    raise ArithmeticError("actual top transfer lost its nonzero unfilled ambient correction")
                top_corrections.append(dict(axes=list(directions),
                    actual_three_cell_coefficients=[[a, c] for a, c in sorted(correction.items())],
                    ambient_four_cell_filler=[[a, c] for a, c in sorted(ambient_filler.items())],
                    source_H3_nonzero=True, minimal_projection_zero=True, quotient_image_zero=True,
                    four_cell_filler_adjoined=False))
            local_checks += 1
    for degree in range(1, 4):
        for address in range(CELL_COUNTS[degree]):
            if fold(degree-1, boundary(degree, {address: 1})):
                raise ArithmeticError("actual cellular quotient does not commute with boundary")
    return dict(quotient_cell_counts=[1, 4, 6, 4], quotient_cellular_differentials="zero",
                covering_degree=81, local_fibre_per_addressed_axis_cell=81,
                local_transfer_fold_identity="qT=81 Id in every cellular degree",
                local_transfer_columns_checked=local_checks,
                homology_fold_multipliers=[1, 3, 9, 27],
                homology_transfer_multipliers_through_degree2=[81, 27, 9],
                minimal_projection_transfer_multipliers=[81, 27, 9, 3],
                top_transfer_not_just_three_times_coordinate_torus=True,
                top_transfer_retained_kernel_corrections=top_corrections,
                integral_H2_matrix=[[9*int(i == j) for j in range(6)] for i in range(6)],
                integral_H2_image="9Z^6", integral_H2_cokernel_invariants=[9]*6,
                integral_H2_kernel_rank=0, integral_H2_F3_rank=0, integral_H2_Q_rank=6,
                integral_H3_image="27Z^4", integral_H3_kernel_rank=80,
                integral_H3_cokernel_invariants=[27]*4,
                bare_bouquet_native_extension=False, divided_fold_is_not_integral_cell_map=True,
                ambient_lie_or_building_extension=False)


def three_skeleton_certificate():
    contraction_checks = 0
    native_checks = 0
    diagonal_checks = 0
    tetrahedra = set()
    native_cubes = {}
    for degree in range(4):
        for address in range(CELL_COUNTS[degree]):
            cell = {address: 1}
            if degree and boundary(degree-1, boundary(degree, cell)):
                raise ArithmeticError("addressed cellular boundary squared is nonzero")
            native = native_cell(degree, address)
            if previous.simplex_boundary(native) != (native_chain(degree-1, boundary(degree, cell)) if degree else {}):
                raise ArithmeticError("actual signed cube triangulation does not commute with boundary")
            native_checks += 1
            if degree == 3:
                tetrahedra.update(native)
                native_cubes[address] = native
            lhs = diagonal_boundary(cellular_diagonal(degree, address))
            rhs = add(*[(cellular_diagonal(degree-1, face), value)
                        for face, value in boundary(degree, cell).items()]) if degree else {}
            if lhs != rhs:
                raise ArithmeticError("cubical AW lost a tensor sign or shifted endpoint")
            diagonal_checks += 1
            if degree <= 2:
                lhs = add((boundary(degree+1, contraction(degree, cell)), 1),
                          (contraction(degree-1, boundary(degree, cell)), 1) if degree else ({}, 1))
                rhs = add((cell, 1), (inclusion(degree, projection(degree, cell)), -1))
                if lhs != rhs:
                    raise ArithmeticError("integral primitive product contraction failed")
                contraction_checks += 1
    if len(tetrahedra) != 1944:
        raise ArithmeticError("addressed cubes lost distinct tetrahedral occurrences")
    subdivided_counts = [len({face for cell in tetrahedra for face in combinations(cell, degree+1)})
                         for degree in range(4)]
    if subdivided_counts != [81, 1134, 2916, 1944]:
        raise ArithmeticError("actual 3-skeleton subdivision confused with the full native3-skeleton")
    equivariance_checks = 0
    for displacement in VERTICES:
        images = {v: previous.native4.vertex_id(previous.translate(previous.native4.vertex_point(v, PERIODS), displacement), PERIODS)
                  for v in range(81)}
        for address, native in native_cubes.items():
            origin, directions = decode_cell(3, address)
            translated = _address(previous.translate(origin, displacement), directions)
            transported = add(*[({tuple(sorted(images[v] for v in simplex)):
                            coefficient*sign(tuple(images[v] for v in simplex))}, 1)
                            for simplex, coefficient in native.items()])
            if transported != native_cubes[translated]:
                raise ArithmeticError("native three-cell deck action lost an entered permutation sign")
            equivariance_checks += 1
    # An independent ambient identity explains the eighty retained top cycles.
    ambient_checks = 0
    for address in range(CELL_COUNTS[3]):
        cell = {address: 1}
        lhs = add((_boundary(4, _contraction(3, cell)), 1),
                  (contraction(2, boundary(3, cell)), 1))
        rhs = add((cell, 1), (inclusion(3, projection(3, cell)), -1))
        if lhs != rhs:
            raise ArithmeticError("ambient top comparison failed; no ambient cells may be silently attached")
        ambient_checks += 1
    for address in range(81):
        relation = ambient_four_cell_boundary(address)
        if boundary(3, relation) or projection(3, relation) or fold(3, relation):
            raise ArithmeticError("ambient four-boundary is not the retained zero-projection top cycle")
    return dict(receiver="periodic cubical product-circle3-skeleton, NOT full native Freudenthal3-skeleton",
                cell_counts=list(CELL_COUNTS), adjoined_three_cells=324, adjoined_four_cells=0,
                integral_homology=[dict(degree=d, rank=r, torsion=[]) for d, r in enumerate((1, 4, 6, 84))],
                cellular_boundary_ranks=[80, 240, 240], H2_generators="six9-square oriented coordinate planes",
                integral_proof="dK+Kd=Id-IP, PI=Id, Pd=0 through degree2; all actual addressed3-fillers",
                H3_split=dict(coordinate_three_tori_rank=4, retained_ambient_four_boundary_rank=80,
                              ambient_four_boundaries_are_NOT_boundaries_in_source=True,
                              full_four_torus_H3_rank=4, full_four_torus_H4_rank=1),
                signed_native_tetrahedra=1944, native_chain_map_columns_checked=native_checks,
                subdivided_cell_counts=subdivided_counts,
                full_native_four_torus_three_skeleton_cell_counts=[81, 1215, 4050, 4860],
                signed_cube_action_squares_checked=equivariance_checks,
                integral_contraction_columns_checked=contraction_checks,
                cubical_diagonal_columns_checked=diagonal_checks,
                ambient_top_contraction_columns_checked=ambient_checks,
                cup=cup_certificate(), fold=fold_certificate(),
                standing_hard_gate_discharged=False, automatic_promotions=0)


def recipe():
    return dict(schema="Theory345AddressedCubicalThreeSkeleton-v1", periods=[3]*4,
                coefficient="Z", origin_order="historical-lexicographic-four-tuples",
                degree_axis_order="lexicographic-increasing-axis-subsets",
                address="binomial(4,degree)*origin-index+axis-subset-index",
                orientation="increasing-axis-wedge", cell_counts=list(CELL_COUNTS),
                cube_addresses=list(range(324)), cube_orientations=[1]*324,
                cube_boundary="sum_k (-1)^k (upper-face_k-lower-face_k)",
                native_cube="six axis permutations; permutation sign times sorted-vertex sign",
                adjoined_three_cells=324, adjoined_four_cells=0,
                contraction="tensor-circle integral dK+Kd=Id-IP through degree2",
                cup="tensor-interval AW; left-origin v, right-origin v+sum(left axes)",
                quotient="actual CW deck quotient; no periods1 Freudenthal vertex cast",
                ambient_intersection="full4-torus comparison only; no fundamental4-class in source",
                automatic_promotions=0)


def fixture(mode=MODES[0]):
    if mode not in MODES:
        raise ValueError("named native345 addressed3cell mode required")
    return dict(schema=SCHEMA, input_sort=SCHEMA, mode=mode, baseline=BASELINE,
                coefficient="Z", recipe=recipe(),
                authority="guarded integral native receiver; root alone adjudicates", automatic_promotions=0)


def receive_packet(packet):
    envelope(packet)
    if type(packet) is not dict or not previous.exact_literal(packet, fixture(packet.get("mode"))):
        raise ValueError("changed cell occurrence, degree, coefficient, orientation, receiver or authority recipe")
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=dict(output_sort=OUTPUT_INTERFACE,
                mode=packet["mode"], construction=three_skeleton_certificate(),
                standing_hard_gate_discharged=False, automatic_promotions=0)), automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    return dict(schema="Theory345IntegralThreeSkeletonEvidence-v1", baseline=BASELINE,
                modes={mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},
                automatic_promotions=0)


if __name__ == "__main__":
    parser = ArgumentParser(); parser.add_argument("--mode", choices=MODES); args = parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(), sort_keys=True, separators=(",", ":")))
