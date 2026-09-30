"""Native lifted chain maps for actual bounded integral torus homomorphisms.

Manhattan edge paths and signed grid-square fillings are retained explicitly.
Ordered AW need not commute strictly with this nonsimplicial chain map: native
binary comparison primitives and their exact H1 ambiguities are separate data.
The companion proof, not finite matrix checks, supplies the general theorem.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
import json

import theory334_overlap as inherited

BASELINE = "356588eb99e2352a48da994fb4ac23d5d40635b0"
SCHEMA = "Theory335NativeIntegralTorusMapInput-v1"
MODES = ("torus-map", "covering-map", "singular-map", "filler-transport", "map-composition")


def matrix_input(matrix):
    if (type(matrix) is not list or len(matrix) != 2
            or any(type(row) is not list or len(row) != 2 for row in matrix)):
        raise ValueError("literal two-by-two integral matrix required")
    for row in matrix:
        for value in row:
            inherited.integer(value, -2, 2)
    return deepcopy(matrix)


def determinant(matrix):
    return matrix[0][0]*matrix[1][1]-matrix[0][1]*matrix[1][0]


def apply_matrix(matrix, point):
    return [sum(a*x for a, x in zip(row, point)) for row in matrix]


def transpose_apply(matrix, coordinates):
    return [sum(matrix[j][i]*coordinates[j] for j in range(2)) for i in range(2)]


def manhattan_path(start, end):
    """Retain the actual lifted unit-edge path, x first and then y."""
    current = list(start)
    vertices = [list(current)]
    for coordinate in range(2):
        while current[coordinate] != end[coordinate]:
            current[coordinate] += 1 if current[coordinate] < end[coordinate] else -1
            vertices.append(list(current))
    return vertices


def path_value(path, parameter):
    """Exact constant-speed PL parametrization of a retained lifted path."""
    parameter = Fraction(parameter)
    if not 0 <= parameter <= 1:
        raise ValueError("unit interval parameter required")
    length = len(path)-1
    if length == 0:
        return list(map(Fraction, path[0]))
    scaled = parameter*length
    step = min(scaled.numerator//scaled.denominator, length-1)
    fraction = scaled-step
    return [(1-fraction)*a+fraction*b for a, b in zip(path[step], path[step+1])]


def cellular_triangle_value(lifts, matrix, barycentric):
    """The actual PL disk map: cone the parametrized boundary from barycenter."""
    weights = list(map(Fraction, barycentric))
    if len(weights) != 3 or min(weights) < 0 or sum(weights) != 1:
        raise ValueError("three nonnegative barycentric weights summing to one required")
    images = [apply_matrix(matrix, point) for point in lifts]
    center = [sum(p[k] for p in images)/Fraction(3) for k in range(2)]
    minimum = min(weights)
    radial = 1-3*minimum
    if radial == 0:
        return center
    boundary = [(value-minimum)/radial for value in weights]
    if boundary[2] == 0:
        i, j, parameter = 0, 1, boundary[1]
    elif boundary[0] == 0:
        i, j, parameter = 1, 2, boundary[2]
    else:
        i, j, parameter = 0, 2, boundary[2]
    point = path_value(manhattan_path(images[i], images[j]), parameter)
    return [(1-radial)*c+radial*p for c, p in zip(center, point)]


def projected_path(model, size, path):
    chain = [0]*len(model["edges"])
    for p, q in zip(path, path[1:]):
        u, v = ((r[1] % size)*size+(r[0] % size) for r in (p, q))
        edge, sign = inherited.oriented_edge(model, u, v)
        chain[edge] += sign
    return chain


def lifted_square_filling(paths):
    """Integer winding at square centers; no rational linear-system fitting."""
    steps = [(p, q) for path in paths for p, q in zip(path, path[1:])]
    if not steps:
        return []
    charges = {}
    for p, q in steps:
        if abs(q[0]-p[0])+abs(q[1]-p[1]) != 1:
            raise ValueError("lifted unit axis steps required")
        for point, sign in ((p, -1), (q, 1)):
            key = tuple(point)
            charges[key] = charges.get(key, 0)+sign
    if any(charges.values()):
        raise ValueError("closed lifted path boundary required")
    xmin, xmax = min(p[0] for p, _ in steps), max(p[0] for p, _ in steps)
    ymin, ymax = min(p[1] for p, _ in steps), max(p[1] for p, _ in steps)
    squares = []
    for j in range(ymin, ymax):
        for i in range(xmin, xmax):
            winding = sum((1 if q[1] > p[1] else -1)
                for p, q in steps if p[0] == q[0] and p[0] > i
                and min(p[1], q[1]) <= j < max(p[1], q[1]))
            if winding:
                squares.append([i, j, winding])
    # Check the full lifted boundary, before any quotient can hide an error.
    boundary = {}
    def add_edge(p, q, coefficient):
        left, right = sorted((tuple(p), tuple(q)))
        sign = 1 if tuple(p) == left else -1
        boundary[left, right] = boundary.get((left, right), 0)+sign*coefficient
    for i, j, coefficient in squares:
        for p, q in (((i, j), (i+1, j)), ((i+1, j), (i+1, j+1)),
                     ((i+1, j+1), (i, j+1)), ((i, j+1), (i, j))):
            add_edge(p, q, coefficient)
    for p, q in steps:
        add_edge(p, q, -1)
    if any(boundary.values()):
        raise ArithmeticError("lifted grid-square filling has incorrect boundary")
    return squares


def matvec(matrix, vector):
    return [sum(a*b for a, b in zip(row, vector)) for row in matrix]


def matrix_product(left, right):
    if not left:
        return []
    if len(left[0]) != len(right):
        raise ValueError("matrix dimension mismatch")
    return [[sum(left[i][k]*right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def chain_map(model, size, matrix):
    """Construct every F0,F1,F2 column from actual lifted occurrences."""
    dimensions = [len(model[key]) for key in ("vertices_grid", "edges", "triangles")]
    maps = [[[0]*dimension for _ in range(dimension)] for dimension in dimensions]
    edge_receipts, triangle_receipts = [], []
    for vertex, point in enumerate(model["vertices_grid"]):
        image = apply_matrix(matrix, point)
        target = (image[1] % size)*size+(image[0] % size)
        maps[0][target][vertex] = 1
    for edge, entered in enumerate(model["edges"]):
        point = model["vertices_grid"][entered["vertices"][0]]
        end = [x+y for x, y in zip(point, entered["lift_displacement_grid"])]
        path = manhattan_path(apply_matrix(matrix, point), apply_matrix(matrix, end))
        column = projected_path(model, size, path)
        for target, coefficient in enumerate(column):
            maps[1][target][edge] = coefficient
        edge_receipts.append({"source_edge": edge, "source_lift": [list(point), end],
            "mapped_lifted_unit_path": path,
            "edge_homotopy": "H(u,t)=(1-t)*((1-u)*A*p+u*A*q)+t*P(u); constant-speed P"})
    for triangle, entered in enumerate(model["triangles"]):
        images = [apply_matrix(matrix, p) for p in entered["ordered_lifted_grid"]]
        paths = [manhattan_path(images[i], images[j]) for i, j in ((0, 1), (1, 2), (2, 0))]
        # The 2->0 path must reverse the chosen 0->2 path, not select a new one.
        paths[2] = list(reversed(manhattan_path(images[0], images[2])))
        squares = lifted_square_filling(paths)
        occurrences = []
        for i, j, charge in squares:
            for half, lifted in enumerate(([[i, j], [i+1, j], [i+1, j+1]],
                                           [[i, j], [i+1, j+1], [i, j+1]])):
                target = 2*((j % size)*size+i % size)+half
                orientation = model["triangles"][target]["orientation"]
                maps[2][target][triangle] += charge*orientation
                occurrences.append({"lifted_positive_vertices": lifted, "target_triangle": target,
                                    "ordered_coefficient": charge*orientation})
        doubled_polygon_area = sum(p[0]*q[1]-p[1]*q[0]
            for path in paths for p, q in zip(path, path[1:]))
        if doubled_polygon_area != 2*sum(s[2] for s in squares):
            raise ArithmeticError("lifted polygon and native signed area disagree")
        triangle_receipts.append({"source_triangle": triangle, "mapped_affine_vertices": images,
            "lifted_boundary_paths_01_12_minus02": paths, "lifted_square_winding": squares,
            "target_triangle_occurrences": occurrences, "doubled_grid_area": doubled_polygon_area,
            "cellular_fan_center_grid": [str(sum(p[k] for p in images)/Fraction(3)) for k in range(2)],
            "cellular_disk_rule": "radial cone from source barycenter to constant-speed edge paths",
            "triangle_homotopy": "H(x,t)=(1-t)*A*x+t*g_A(x), equivariant under all grid deck translations"})
    d1, d2 = inherited.boundary_matrices(model)
    if matrix_product(d1, maps[1]) != matrix_product(maps[0], d1):
        raise ArithmeticError("native degree-one chain-map identity failed")
    if matrix_product(d2, maps[2]) != matrix_product(maps[1], d2):
        raise ArithmeticError("native degree-two chain-map identity failed")
    degree = determinant(matrix)
    if matvec(maps[2], model["fundamental_chain"]) != [degree*v for v in model["fundamental_chain"]]:
        raise ArithmeticError("native fundamental chain image differs from determinant degree")
    return {"matrices_F0_F1_F2": maps, "edge_lifts": edge_receipts,
            "triangle_lifts_and_fillings": triangle_receipts,
            "chain_map_identities": True, "fundamental_chain_image_is_degree_times_target": True,
            "representative": "g_A cellular PL disk maps, explicitly homotopic to actual f_A; not f_A simplicial",
            "top_cell_coefficients": "relative degrees of g_A computed by lifted boundary winding"}


def composition_homotopy(model, size, first, second, first_map, second_map):
    """Lifted disk homotopy F_B F_A-F_(BA)=dH+Hd, with H0=0."""
    product_matrix = matrix_product(second, first)
    direct = chain_map(model, size, product_matrix)
    first_matrices, second_matrices = first_map["matrices_F0_F1_F2"], second_map["matrices_F0_F1_F2"]
    composed = [matrix_product(b, a) for a, b in zip(first_matrices, second_matrices)]
    differences = [[[x-y for x, y in zip(row, other)] for row, other in zip(comp, native)]
                   for comp, native in zip(composed, direct["matrices_F0_F1_F2"])]
    homotopy = [[0]*len(model["edges"]) for _ in model["triangles"]]
    receipts = []
    for edge, receipt in enumerate(first_map["edge_lifts"]):
        path = receipt["mapped_lifted_unit_path"]
        composed_path = [apply_matrix(second, path[0])]
        for p, q in zip(path, path[1:]):
            u, v = ((r[1] % size)*size+r[0] % size for r in (p, q))
            if u < v:
                step = manhattan_path(apply_matrix(second, p), apply_matrix(second, q))
            else:
                step = list(reversed(manhattan_path(apply_matrix(second, q), apply_matrix(second, p))))
            composed_path.extend(step[1:])
        start, end = receipt["source_lift"]
        direct_path = manhattan_path(apply_matrix(product_matrix, start), apply_matrix(product_matrix, end))
        squares = lifted_square_filling([composed_path, list(reversed(direct_path))])
        for i, j, charge in squares:
            for half in (0, 1):
                target = 2*((j % size)*size+i % size)+half
                homotopy[target][edge] += charge*model["triangles"][target]["orientation"]
        receipts.append({"source_edge": edge, "composed_lifted_path": composed_path,
            "direct_lifted_path": direct_path, "lifted_difference_square_filling": squares})
    d1, d2 = inherited.boundary_matrices(model)
    if any(v for row in differences[0] for v in row):
        raise ArithmeticError("integral linear composition must agree on vertices")
    if matrix_product(d2, homotopy) != differences[1]:
        raise ArithmeticError("native composition homotopy degree-one identity failed")
    if matrix_product(homotopy, d2) != differences[2]:
        raise ArithmeticError("native composition homotopy degree-two identity failed")
    return {"matrix_BA": product_matrix, "direct_chain_map": direct,
        "composed_chain_matrices": composed, "difference_composed_minus_direct": differences,
        "homotopy_H1_C1_to_C2": homotopy, "homotopy_H0": "zero", "homotopy_H2": "zero",
        "lifted_edge_homotopy_receipts": receipts, "dH_plus_Hd_equals_difference": True,
        "strict_chain_composition": not any(v for level in differences for row in level for v in row)}


def pullback(chain_maps, degree, cochain):
    matrix = chain_maps[degree]
    if len(cochain) != len(matrix):
        raise ValueError("one target cochain value per retained cell required")
    return [sum(cochain[i]*matrix[i][j] for i in range(len(matrix)))
            for j in range(len(matrix[0]))]


def subtract(left, right):
    return [x-y for x, y in zip(left, right)]


def cup_comparison(model, maps, x, y):
    px, py = pullback(maps, 1, x), pullback(maps, 1, y)
    native = inherited.cup(model, 1, px, 1, py)
    pulled = pullback(maps, 2, inherited.cup(model, 1, x, 1, y))
    defect = subtract(pulled, native)
    primitive = inherited.two_primitive(model, defect)
    return {"pullback_of_target_cup": pulled, "cup_of_pullbacks": native,
            "defect": defect, "native_integer_primitive": primitive,
            "primitive_differential_equals_defect": True}


def fixture(mode="torus-map", m=4, n=4, matrix=None, second_matrix=None):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal native torus-map mode")
    inherited.integer(m, 3, 5)
    inherited.integer(n, 3, 5)
    if m != n:
        raise ValueError("this receiver requires a common square source/target grid")
    if matrix is None:
        matrix = [[1, 1], [0, 0]] if mode == "singular-map" else [[2, 1], [0, 1]]
    matrix = matrix_input(matrix)
    second_matrix = matrix_input([[1, 0], [1, 1]] if second_matrix is None else second_matrix)
    degree = determinant(matrix)
    if mode == "covering-map" and not degree:
        raise ValueError("singular torus homomorphism is not a covering")
    if mode == "singular-map" and degree:
        raise ValueError("singular-map profile requires determinant zero")
    old = inherited.fixture("integral-laws", m, n)
    return {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
        "receiver": "actual-R2-mod-Z2-integral-linear-map-with-lifted-grid-chain-map",
        "coefficient": "Z", "m": m, "n": n, "matrix": matrix, "second_matrix": second_matrix,
        "map_definition": "[x] -> [A*x] on R2/Z2", "source_model": old["model"],
        "target_model": deepcopy(old["model"]), "cochain_a": old["cochain_a"],
        "cochain_b": old["cochain_b"], "orientation": "source-and-target-dx-wedge-dy",
        "ordering": "global-vertex-front-back-AW", "edge_rule": "lifted-x-then-y-unit-path",
        "triangle_rule": "signed-unit-square-winding-of-01-12-minus02-boundary",
        "output": "native-chain-pushforward-cochain-pullback-cup-and-filler-comparison",
        "authority": "written geometric chain and integral-cohomological proof plus bounded exact companion",
        "automatic_promotions": 0}


def analyze(packet):
    inherited.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal native torus-map packet required")
    expected = fixture(packet.get("mode"), packet.get("m"), packet.get("n"), packet.get("matrix"), packet.get("second_matrix"))
    variable = {"cochain_a", "cochain_b"}
    if set(packet) != set(expected) or any(packet[k] != v for k, v in expected.items() if k not in variable):
        raise ValueError("changed actual map, geometry, occurrence, orientation, ordering or authority")
    packet = deepcopy(packet)
    model, size, matrix = packet["target_model"], packet["n"], packet["matrix"]
    for key in variable:
        if type(packet[key]) is not list or len(packet[key]) != len(model["edges"]):
            raise ValueError("one integer per retained target edge required")
        for value in packet[key]:
            inherited.integer(value, -64, 64)
    target_packet = inherited.fixture("integral-laws", size, size)
    target_packet["cochain_a"], target_packet["cochain_b"] = packet["cochain_a"], packet["cochain_b"]
    target = inherited.analyze(target_packet)["analysis"]["result"]
    geometry = chain_map(model, size, matrix)
    maps = geometry["matrices_F0_F1_F2"]
    second_geometry = chain_map(model, size, packet["second_matrix"])
    composition = composition_homotopy(model, size, matrix, packet["second_matrix"], geometry, second_geometry)
    degree = determinant(matrix)
    a, b = packet["cochain_a"], packet["cochain_b"]
    alpha, beta = ([e["winding"][k] for e in model["edges"]] for k in (0, 1))
    pa, pb = pullback(maps, 1, a), pullback(maps, 1, b)
    ra, rb = inherited.one_reduction(model, size, size, pa), inherited.one_reduction(model, size, size, pb)
    for key, reduction in (("a", ra), ("b", rb)):
        expected_periods = transpose_apply(matrix, target["cochain_reductions"][key]["periods"])
        if reduction["periods"] != expected_periods:
            raise ArithmeticError("native pullback periods differ from A transpose")

    def comparison(x, y):
        return cup_comparison(model, maps, x, y)

    comparisons = {"a_b": comparison(a, b), "b_a": comparison(b, a),
                   "a_a": comparison(a, a), "b_b": comparison(b, b),
                   "alpha_beta": comparison(alpha, beta)}
    second_maps = second_geometry["matrices_F0_F1_F2"]
    direct_maps = composition["direct_chain_map"]["matrices_F0_F1_F2"]
    qa_on_b = cup_comparison(model, maps, pullback(second_maps, 1, a), pullback(second_maps, 1, b))
    qb = cup_comparison(model, second_maps, a, b)
    qdirect = cup_comparison(model, direct_maps, a, b)
    iterated_filler = [x+y for x, y in zip(qa_on_b["native_integer_primitive"],
                       pullback(maps, 1, qb["native_integer_primitive"]))]
    target_product = inherited.cup(model, 1, a, 1, b)
    homotopy_matrix = composition["homotopy_H1_C1_to_C2"]
    top_homotopy_cochain = [sum(target_product[t]*homotopy_matrix[t][e] for t in range(len(model["triangles"])))
                           for e in range(len(model["edges"]))]
    direct_corrected = [x+y for x, y in zip(qdirect["native_integer_primitive"], top_homotopy_cochain)]
    composition_filler_difference = subtract(iterated_filler, direct_corrected)
    composition_reduction = inherited.one_reduction(model, size, size, composition_filler_difference)
    composition["binary_cup_filler_comparison"] = {"iterated_filler_QA_PBa_PBb_plus_PA_QB": iterated_filler,
        "direct_filler_QBA_plus_Hstar_target_cup": direct_corrected,
        "chain_homotopy_cochain_Hstar_target_cup": top_homotopy_cochain,
        "difference_iterated_minus_direct_corrected": composition_filler_difference,
        "difference_periods": composition_reduction["periods"],
        "zero_period_remainder_potential": composition_reduction["potential_at_vertices"],
        "difference_is_coboundary": not any(composition_reduction["periods"]),
        "higher_coherent_functor_claimed": False}
    gamma = inherited.cup(model, 1, alpha, 1, beta)
    top_difference = subtract(pullback(maps, 2, gamma), [degree*v for v in gamma])
    top_primitive = inherited.two_primitive(model, top_difference)
    class_coefficient = target["fundamental_evaluations"]["a_b"]
    source_class_difference = subtract(comparisons["a_b"]["cup_of_pullbacks"],
                                       [degree*class_coefficient*v for v in gamma])
    canonical_source = inherited.two_primitive(model, source_class_difference)
    transported = {}
    for route in ("class_reduction", "class_reduction_DGA_formula"):
        pulled = pullback(maps, 1, target["integer_primitives"][route])
        value = [x-q+class_coefficient*r for x, q, r in
                 zip(pulled, comparisons["a_b"]["native_integer_primitive"], top_primitive)]
        if inherited.differential(model, 1, value) != source_class_difference:
            raise ArithmeticError("corrected native class filler transport failed")
        difference = subtract(value, canonical_source)
        reduction = inherited.one_reduction(model, size, size, difference)
        transported[route] = {"pullback_target_filler": pulled, "corrected_source_filler": value,
            "difference_from_source_tree_filler": difference, "difference_periods": reduction["periods"],
            "zero_period_remainder_potential": reduction["potential_at_vertices"],
            "difference_is_coboundary": not any(reduction["periods"])}
    route_difference = subtract(transported["class_reduction"]["corrected_source_filler"],
                                transported["class_reduction_DGA_formula"]["corrected_source_filler"])
    route_reduction = inherited.one_reduction(model, size, size, route_difference)
    expected_residual = transpose_apply(matrix, target["proof_route_comparison"]["periods"])
    if route_reduction["periods"] != expected_residual:
        raise ArithmeticError("transported route residual differs from pullback of target residual")
    law_transport = {}
    for name, target_name, source_formula, defect_keys in (
        ("commutativity", "commutativity", [-x*y for x, y in zip(pa, pb)], ("a_b", "b_a")),
        ("a_square", "a_square", [-x*(x-1)//2 for x in pa], ("a_a",)),
        ("b_square", "b_square", [-x*(x-1)//2 for x in pb], ("b_b",))):
        corrected = pullback(maps, 1, target["integer_primitives"][target_name])
        for key in defect_keys:
            corrected = subtract(corrected, comparisons[key]["native_integer_primitive"])
        if inherited.differential(model, 1, corrected) != inherited.differential(model, 1, source_formula):
            raise ArithmeticError("corrected native law-filler transport failed")
        difference = subtract(corrected, source_formula)
        reduction = inherited.one_reduction(model, size, size, difference)
        law_transport[name] = {"corrected_target_filler": corrected, "native_source_formula_filler": source_formula,
            "difference": difference, "difference_periods": reduction["periods"],
            "zero_period_remainder_potential": reduction["potential_at_vertices"],
            "difference_is_coboundary": not any(reduction["periods"])}
    cycles = inherited.period_chains(model, size, size)
    pushed_cycles = [matvec(maps[1], cycle) for cycle in cycles]
    pushed_periods = [[sum(x*y for x, y in zip(cocycle, cycle)) for cocycle in (alpha, beta)]
                      for cycle in pushed_cycles]
    if pushed_periods != [[matrix[0][k], matrix[1][k]] for k in (0, 1)]:
        raise ArithmeticError("native homological pushforward differs from A")
    rank = 2 if degree else int(any(v for row in matrix for v in row))
    result = {"profile": packet["mode"], "geometric_map": {"matrix": matrix, "degree": degree,
        "linear_rank": rank, "is_covering": bool(degree), "covering_sheet_count": abs(degree) if degree else 0,
        "orientation": "preserving" if degree > 0 else "reversing" if degree < 0 else "rank-deficient",
        "affine_definition": "[x] -> [A*x]", "native_chain_realizes_map_up_to_explicit_edge_path_homotopy": True},
        "native_chain_map": geometry,
        "native_map_composition": composition,
        "chain_pushforward": {"period_cycles_images": pushed_cycles, "image_periods_columns": pushed_periods,
            "H0": [[1]], "H1": matrix, "H2": [[degree]],
            "is_cover_transfer_or_Gysin_cochain_map": False},
        "cochain_pullback": {"a": pa, "b": pb, "a_reduction": ra, "b_reduction": rb,
            "H0": [[1]], "H1": [[matrix[j][i] for j in range(2)] for i in range(2)], "H2": [[degree]],
            "commutes_with_differential_by_native_chain_identity": True},
        "cup_comparison": comparisons,
        "cohomological_law_transport": {"target_a_b": class_coefficient,
            "source_a_b": inherited.evaluate(model, comparisons["a_b"]["cup_of_pullbacks"]),
            "expected_source_a_b": degree*class_coefficient,
            "cohomology_pullback_is_unital_graded_ring_map": True,
            "strict_native_AW_cup_naturality": not any(comparisons["a_b"]["defect"]),
            "general_strict_AW_naturality_claimed": False},
        "top_generator_comparison": {"difference_pullback_gamma_minus_degree_gamma": top_difference,
                                     "native_integer_primitive": top_primitive},
        "law_filler_transport": law_transport,
        "class_filler_transport": {"source_class_difference": source_class_difference,
            "source_tree_filler": canonical_source, "target_routes": transported,
            "transport_formula": "P(H) - Q(a,b) + k*T_degree",
            "transported_route_difference": route_difference,
            "target_route_difference_periods": target["proof_route_comparison"]["periods"],
            "transported_route_difference_periods": route_reduction["periods"],
            "expected_A_transpose_target_residual": expected_residual,
            "zero_period_remainder_potential": route_reduction["potential_at_vertices"],
            "route_difference_is_coboundary": not any(route_reduction["periods"]),
            "native_zero_cochain_comparison_exists_iff_zero_periods": True},
        "rank_coordinates": {"ambient_real_dimension": 2, "geometric_map_linear_rank": rank,
            "chain_ranks_by_degree": [size*size, 3*size*size, 2*size*size],
            "cohomology_ranks_by_degree": [1, 2, 1], "binary_law_arity": 2,
            "native_comparison_primitive_degree": 1, "primitive_comparison_potential_degree": 0,
            "proof_route_count": 2, "atlas_relative_address_rank_identified": False},
        "authority": "written native geometric and integral chain proof; bounded exact computational companion",
        "all_arity_A_infinity_map": False, "arbitrary_triangulation_functor": False,
        "generic_Cech_form_or_algebraic_cycle_adapter": False, "formally_verified": False,
        "standing_hard_gate_discharged": False, "automatic_promotions": 0}
    if result["cohomological_law_transport"]["source_a_b"] != degree*class_coefficient:
        raise ArithmeticError("native transported cup differs from degree law")
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze


def certificate():
    modes = {mode: analyze(fixture(mode)) for mode in MODES}
    controls = []
    for matrix in ([[1, 0], [0, 1]], [[0, 1], [1, 0]], [[2, 1], [0, 1]],
                   [[1, 1], [0, 0]], [[0, 0], [0, 0]], [[-2, 1], [1, 2]]):
        for size in range(3, 6):
            result = analyze(fixture("torus-map", size, size, matrix))["analysis"]["result"]
            controls.append({"matrix": matrix, "size": size, "degree": determinant(matrix),
                "is_covering": result["geometric_map"]["is_covering"],
                "native_chain_map_checks": True, "cup_degree_law_checks": True,
                "transported_route_difference_periods": result["class_filler_transport"]["transported_route_difference_periods"]})
    return {"schema": "Theory335NativeTorusMapEvidence-v1", "baseline": BASELINE,
        "modes": modes, "bounded_matrix_grid_controls": controls,
        "general_proof_authority": "companion mathematical proof separate from finite execution",
        "bounds": {"square_grid": [3, 5], "matrix_entries": [-2, 2], "target_edge_inputs": [-64, 64]},
        "automatic_promotions": 0}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
