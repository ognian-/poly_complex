"""Addressed rectangular torus covers, signed transfer and native AW defects.

This is a separate source mesh, not a widened Theory334 input receiver.
Sparse cell-column maps retain every covering sheet and ordering sign.
The general proof is in theory337-overlap.md; literal execution is bounded.
"""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from fractions import Fraction
import json

import theory334_overlap as torus

BASELINE = "9e06002200d13e8e014ff57dd8d13ed7409696e6"
SCHEMA = "NativeRectangularTorusTransferInput-v1"
OUTPUT_INTERFACE = "NativeRectangularTorusTransfer"
MODES = ("chain-transfer", "projection-formula", "normalized-trace")


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def rectangular_mesh(width, height):
    """Independent actual diagonal mesh; no modification of Theory334 bounds."""
    if type(width) is not int or type(height) is not int or min(width, height) < 3:
        raise ValueError("literal rectangular mesh dimensions at least three required")
    vertices = [[i, j] for j in range(height) for i in range(width)]
    vertex = lambda x, y: (y % height)*width+x % width
    triangles, displacements = [], {}
    for j in range(height):
        for i in range(width):
            a, b, c, d = [i, j], [i+1, j], [i+1, j+1], [i, j+1]
            for half, lifts in enumerate(((a, b, c), (a, c, d))):
                oriented = [vertex(*v) for v in lifts]
                ordered = sorted(oriented)
                positions = dict(zip(oriented, lifts))
                for u, v in ((ordered[0], ordered[1]), (ordered[0], ordered[2]),
                             (ordered[1], ordered[2])):
                    displacement = [positions[v][k]-positions[u][k] for k in range(2)]
                    if (u, v) in displacements and displacements[u, v] != displacement:
                        raise ArithmeticError("inconsistent retained rectangular edge lift")
                    displacements[u, v] = displacement
                triangles.append({"cell": [i, j], "half": half,
                    "oriented_vertices": oriented, "vertices": ordered,
                    "ordered_lifted_grid": [positions[v] for v in ordered],
                    "orientation": torus.permutation_sign(oriented)})
    edges = []
    for (u, v), displacement in sorted(displacements.items()):
        difference = [displacement[k]-vertices[v][k]+vertices[u][k] for k in range(2)]
        if difference[0] % width or difference[1] % height:
            raise ArithmeticError("nonintegral rectangular deck winding")
        edges.append({"vertices": [u, v], "lift_displacement_grid": displacement,
                      "winding": [difference[0]//width, difference[1]//height]})
    index = {tuple(e["vertices"]): k for k, e in enumerate(edges)}
    for triangle in triangles:
        u, v, w = triangle["vertices"]
        triangle["boundary"] = [[index[v, w], 1], [index[u, w], -1], [index[u, v], 1]]
    return {"vertices_grid": vertices, "edges": edges, "triangles": triangles,
            "fundamental_chain": [t["orientation"] for t in triangles]}


def boundary_columns(model, degree):
    if degree == 1:
        return [[[e["vertices"][0], -1], [e["vertices"][1], 1]] for e in model["edges"]]
    if degree == 2:
        return deepcopy([t["boundary"] for t in model["triangles"]])
    raise ValueError("native boundary degree must be one or two")


def canonical_column(values):
    return [[i, value] for i, value in sorted(values.items()) if value]


def compose_columns(left, right):
    """Sparse columns for left after right, retaining integer cancellation."""
    columns = []
    for column in right:
        values = {}
        for middle, coefficient in column:
            for target, value in left[middle]:
                values[target] = values.get(target, 0)+coefficient*value
        columns.append(canonical_column(values))
    return columns


def cell_map(source, target, vertex_images):
    indices = [{cell: i for i, cell in enumerate(level)} for level in torus.cells(target)]
    maps = []
    for level in torus.cells(source):
        columns = []
        for cell in level:
            image = [vertex_images[v] for v in cell]
            if len(set(image)) != len(image):
                raise ValueError("a cover must not collapse a native simplex")
            ordered = tuple(sorted(image))
            if ordered not in indices[len(cell)-1]:
                raise ValueError("supplied map does not send a retained simplex to a simplex")
            columns.append([[indices[len(cell)-1][ordered], torus.permutation_sign(image)]])
        maps.append(columns)
    return maps


def cochain_pullback(columns, cochain):
    return [sum(coefficient*cochain[target] for target, coefficient in column) for column in columns]


def chain_apply(columns, values, target_dimension):
    result = [0]*target_dimension
    for value, column in zip(values, columns):
        for target, coefficient in column:
            result[target] += coefficient*value
    return result


def cover(size, sheets_x, sheets_y):
    """Construct the genuine R2/(pN,qN) -> R2/(N,N) cover and all sheet maps."""
    if any(type(v) is not int or v < 1 for v in (size, sheets_x, sheets_y)) or size < 3:
        raise ValueError("literal positive sheet counts and grid at least three required")
    width, height, degree = sheets_x*size, sheets_y*size, sheets_x*sheets_y
    source, target = rectangular_mesh(width, height), rectangular_mesh(size, size)
    image_vertices = [(y % size)*size+x % size for x, y in source["vertices_grid"]]
    projection = cell_map(source, target, image_vertices)
    transfer = []
    sheet_receipts = []
    source_cells, target_cells = torus.cells(source), torus.cells(target)
    for dimension, maps in enumerate(projection):
        columns = [[] for _ in target_cells[dimension]]
        receipts = [[] for _ in target_cells[dimension]]
        for source_cell, column in enumerate(maps):
            target_cell, sign = column[0]
            columns[target_cell].append([source_cell, sign])
            # Address a lift by the source preimage of the least target vertex.
            minimum = target_cells[dimension][target_cell][0]
            root = next(v for v in source_cells[dimension][source_cell] if image_vertices[v] == minimum)
            x, y = source["vertices_grid"][root]
            receipts[target_cell].append({"source_cell": source_cell,
                "sheet": [x//size, y//size], "ordering_sign": sign,
                "source_vertices": list(source_cells[dimension][source_cell])})
        if any(len(column) != degree for column in columns):
            raise ArithmeticError("native cell does not have exactly the addressed covering sheets")
        expected_sheets = {(i, j) for j in range(sheets_y) for i in range(sheets_x)}
        if any({tuple(r["sheet"]) for r in row} != expected_sheets for row in receipts):
            raise ArithmeticError("sheet address collision or missing sheet")
        transfer.append(columns)
        sheet_receipts.append(receipts)
    decks = []
    for j in range(sheets_y):
        for i in range(sheets_x):
            translated = [((y+j*size) % height)*width+(x+i*size) % width
                          for x, y in source["vertices_grid"]]
            decks.append({"sheet": [i, j], "cell_columns": cell_map(source, source, translated)})
    for dimension in (1, 2):
        ds, dt = boundary_columns(source, dimension), boundary_columns(target, dimension)
        if compose_columns(dt, projection[dimension]) != compose_columns(projection[dimension-1], ds):
            raise ArithmeticError("signed native covering projection is not a chain map")
        if compose_columns(ds, transfer[dimension]) != compose_columns(transfer[dimension-1], dt):
            raise ArithmeticError("signed sheet transfer is not a chain map")
    for dimension in range(3):
        identity = [[[i, degree]] for i in range(len(target_cells[dimension]))]
        if compose_columns(projection[dimension], transfer[dimension]) != identity:
            raise ArithmeticError("p_* T differs from covering degree times identity")
        deck_sum = []
        for i in range(len(source_cells[dimension])):
            values = {}
            for deck in decks:
                for target_cell, sign in deck["cell_columns"][dimension][i]:
                    values[target_cell] = values.get(target_cell, 0)+sign
            deck_sum.append(canonical_column(values))
        if compose_columns(transfer[dimension], projection[dimension]) != deck_sum:
            raise ArithmeticError("T p_* differs from the genuine signed deck sum")
    if chain_apply(projection[2], source["fundamental_chain"], len(target["triangles"])) != [
            degree*v for v in target["fundamental_chain"]]:
        raise ArithmeticError("covering fundamental degree has wrong orientation")
    return {"size": size, "sheets_x": sheets_x, "sheets_y": sheets_y,
            "source_width": width, "source_height": height, "degree": degree,
            "source": source, "target": target, "vertex_images": image_vertices,
            "projection_columns": projection, "transfer_columns": transfer,
            "sheet_receipts": sheet_receipts, "deck_maps": decks}


def transfer_cochain(geometry, degree, values):
    return cochain_pullback(geometry["transfer_columns"][degree], values)


def pullback_cochain(geometry, degree, values):
    return cochain_pullback(geometry["projection_columns"][degree], values)


def induced_order_cup(geometry, first, second):
    """Native 1,1 product using target-induced simplex order, with its sign."""
    source, images = geometry["source"], geometry["vertex_images"]
    values = []
    for triangle in source["triangles"]:
        reordered = sorted(triangle["vertices"], key=lambda v: images[v])
        sign = torus.permutation_sign(reordered)
        e, se = torus.oriented_edge(source, reordered[0], reordered[1])
        f, sf = torus.oriented_edge(source, reordered[1], reordered[2])
        values.append(sign*se*first[e]*sf*second[f])
    return values


def projection_comparison(geometry, a, b):
    """Explicit integral edge-local filler of the closed degree-one formula."""
    source, target = geometry["source"], geometry["target"]
    if any(torus.differential(target, 1, a)) or any(torus.differential(source, 1, b)):
        raise ValueError("projection formula receiver requires closed integral one-cochains")
    pulled_a = pullback_cochain(geometry, 1, a)
    transferred_b = transfer_cochain(geometry, 1, b)
    ordinary = torus.cup(source, 1, pulled_a, 1, b)
    induced = induced_order_cup(geometry, pulled_a, b)
    images = geometry["vertex_images"]
    local = [-pulled_a[e]*b[e] if images[v[0]] > images[v[1]] else 0
             for e, entered in enumerate(source["edges"]) for v in [entered["vertices"]]]
    local_defect = [u-v for u, v in zip(ordinary, induced)]
    if torus.differential(source, 1, local) != local_defect:
        raise ArithmeticError("native change-of-order edge filler failed")
    left = transfer_cochain(geometry, 2, ordinary)
    right = torus.cup(target, 1, a, 1, transferred_b)
    if transfer_cochain(geometry, 2, induced) != right:
        raise ArithmeticError("target-induced sheet projection formula is not strict")
    defect = [u-v for u, v in zip(left, right)]
    filler = transfer_cochain(geometry, 1, local)
    if torus.differential(target, 1, filler) != defect:
        raise ArithmeticError("native projection formula has wrong integral filler")
    return {"pulled_a": pulled_a, "transferred_b": transferred_b,
            "source_ordinary_cup": ordinary, "source_target_induced_cup": induced,
            "source_ordering_defect": local_defect, "source_edge_local_filler": local,
            "transfer_of_ordinary_cup": left, "cup_with_transfer": right,
            "target_defect": defect, "target_integral_filler": filler,
            "defect_fundamental_period": torus.evaluate(target, defect),
            "strict_ordinary_AW_projection_formula": not any(defect),
            "native_filler_differential_equals_defect": True,
            "all_degree_nonclosed_projection_homotopy": False}


def normalized_trace(geometry, degree, values):
    return [Fraction(v, geometry["degree"]) for v in transfer_cochain(geometry, degree, values)]


def _fraction_values(values):
    return [[v.numerator, v.denominator] for v in values]


def fixture(mode="projection-formula", size=3, sheets_x=2, sheets_y=2):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal rectangular cover mode")
    torus.integer(size, 3, 5)
    torus.integer(sheets_x, 1, 3)
    torus.integer(sheets_y, 1, 3)
    geometry = cover(size, sheets_x, sheets_y)
    source, target = geometry["source"], geometry["target"]
    da = torus.differential(target, 0, [i-j for i, j in target["vertices_grid"]])
    db = torus.differential(source, 0, [i+2*j for i, j in source["vertices_grid"]])
    a = [2*e["winding"][0]-e["winding"][1]+v for e, v in zip(target["edges"], da)]
    b = [e["winding"][0]+2*e["winding"][1]+v for e, v in zip(source["edges"], db)]
    return {"schema": SCHEMA, "baseline": BASELINE, "mode": mode,
            "receiver": OUTPUT_INTERFACE, "coefficient": "Z", "trace_coefficient": "Q",
            "size": size, "sheets_x": sheets_x, "sheets_y": sheets_y,
            "source_model": source, "target_model": target, "cochain_a": a, "cochain_b": b,
            "orientation": "source-and-target-dx-wedge-dy",
            "cover_definition": "R2/(pN Z cross qN Z) -> R2/(N Z cross N Z), [x,y] -> [x,y]",
            "sheet_rule": "least-target-vertex-preimage-address-(floor(x/N),floor(y/N))",
            "transfer_rule": "sum-all-oriented-native-simplex-lifts-with-ordering-sign",
            "ordering": "independent-global-row-major-vertex-front-back-AW",
            "projection_filler_rule": "transfer(-edge-order-reversal-indicator*pstar(a)(e)*b(e))",
            "normalization_rule": "rational-transfer-divided-by-pq",
            "authority": "written native sheet/incidence and local ordering proof plus bounded exact companion",
            "automatic_promotions": 0}


def _summary(values):
    return {"digest": digest(values), "entries": len(values),
            "nonzero": sum(bool(v) for v in values), "l1": sum(abs(v) for v in values)}


def analyze(packet):
    torus.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal native rectangular cover packet required")
    expected = fixture(packet.get("mode"), packet.get("size"), packet.get("sheets_x"), packet.get("sheets_y"))
    variable = {"cochain_a", "cochain_b"}
    if set(packet) != set(expected) or any(packet[k] != value for k, value in expected.items() if k not in variable):
        raise ValueError("changed covering sheets, native carrier, signed incidence, ordering or authority")
    packet = deepcopy(packet)
    geometry = cover(packet["size"], packet["sheets_x"], packet["sheets_y"])
    source, target = geometry["source"], geometry["target"]
    for name, model in (("cochain_a", target), ("cochain_b", source)):
        if type(packet[name]) is not list or len(packet[name]) != len(model["edges"]):
            raise ValueError("one literal native integral value per entered edge required")
        for value in packet[name]:
            torus.integer(value, -64, 64)
        if any(torus.differential(model, 1, packet[name])):
            raise ValueError("entered native one-cochain is not closed")
    comparison = projection_comparison(geometry, packet["cochain_a"], packet["cochain_b"])
    # A native delta-vertex cochain is an unconditional integral denominator witness.
    delta_vertex = [int(i == 0) for i in range(len(source["vertices_grid"]))]
    trace_probe = normalized_trace(geometry, 0, delta_vertex)
    fractional = next((i for i, value in enumerate(trace_probe) if value.denominator != 1), None)
    periods_b = torus.periods(source, geometry["source_width"], geometry["source_height"], packet["cochain_b"])
    periods_tb = torus.periods(target, packet["size"], packet["size"], comparison["transferred_b"])
    expected_periods = [packet["sheets_y"]*periods_b[0], packet["sheets_x"]*periods_b[1]]
    if periods_tb != expected_periods:
        raise ArithmeticError("native transfer periods do not match oriented sheet traversal")
    periods_a = torus.periods(target, packet["size"], packet["size"], packet["cochain_a"])
    pulled_periods_a = torus.periods(source, geometry["source_width"], geometry["source_height"], comparison["pulled_a"])
    if pulled_periods_a != [packet["sheets_x"]*periods_a[0], packet["sheets_y"]*periods_a[1]]:
        raise ArithmeticError("genuine cover pullback has wrong native period multipliers")
    closed_trace_obstruction = None
    if geometry["degree"] != 1:
        axis = 0 if packet["sheets_x"] > 1 else 1
        winding = [e["winding"][axis] for e in source["edges"]]
        rational = normalized_trace(geometry, 1, winding)
        rational_periods = torus.periods(target, packet["size"], packet["size"], rational)
        closed_trace_obstruction = {"source_closed_probe": "source-winding-alpha" if axis == 0 else "source-winding-beta",
            "target_period_axis": axis, "normalized_trace_period": [rational_periods[axis].numerator, rational_periods[axis].denominator],
            "no_integral_representative_even_after_exact_change": True}
    signed_counts = [sum(sign < 0 for column in level for _, sign in column)
                     for level in geometry["transfer_columns"]]
    first_negative = next(({"degree": degree, "target_cell": cell, "lift": receipt}
        for degree, rows in enumerate(geometry["sheet_receipts"]) for cell, row in enumerate(rows)
        for receipt in row if receipt["ordering_sign"] < 0), None)
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"],
        "cover": {"size": packet["size"], "source_dimensions": [geometry["source_width"], geometry["source_height"]],
            "target_dimensions": [packet["size"], packet["size"]], "degree": geometry["degree"],
            "deck_group": [packet["sheets_x"], packet["sheets_y"]],
            "source_cell_counts": list(map(len, torus.cells(source))), "target_cell_counts": list(map(len, torus.cells(target))),
            "source_model_digest": digest(source), "target_model_digest": digest(target),
            "projection_columns_digest": digest(geometry["projection_columns"]),
            "transfer_columns_digest": digest(geometry["transfer_columns"]),
            "sheet_receipts_digest": digest(geometry["sheet_receipts"]),
            "deck_maps_digest": digest(geometry["deck_maps"]),
            "negative_ordering_sign_counts": signed_counts, "first_negative_sheet_lift": first_negative,
            "projection_and_transfer_chain_maps": True, "pstar_T_equals_degree_Id_all_degrees": True,
            "T_pstar_equals_signed_deck_sum_all_degrees": True, "actual_cover_not_same_grid_representative": True},
        "integral_projection": {"target_defect": comparison["target_defect"],
            "target_integral_filler": comparison["target_integral_filler"],
            "transfer_of_ordinary_cup": comparison["transfer_of_ordinary_cup"],
            "cup_with_transfer": comparison["cup_with_transfer"],
            "source_ordering_defect": _summary(comparison["source_ordering_defect"]),
            "source_edge_local_filler": _summary(comparison["source_edge_local_filler"]),
            "defect_fundamental_period": comparison["defect_fundamental_period"],
            "strict_ordinary_AW_projection_formula": comparison["strict_ordinary_AW_projection_formula"],
            "native_filler_differential_equals_defect": True,
            "target_a_periods": periods_a, "pullback_a_periods": pulled_periods_a,
            "pullback_period_rule": "(r,s) -> (p*r,q*s)",
            "source_b_periods": periods_b, "transfer_b_periods": periods_tb,
            "transfer_period_rule": "(u,v) -> (q*u,p*v)",
            "all_degree_nonclosed_projection_homotopy": False},
        "rational_trace": {"denominator": geometry["degree"],
            "trace_b": _fraction_values(normalized_trace(geometry, 1, packet["cochain_b"])),
            "trace_pstar_equals_Id_all_degrees": True, "pstar_trace_equals_deck_average_all_degrees": True,
            "trace_projection_filler": _fraction_values([Fraction(v, geometry["degree"]) for v in comparison["target_integral_filler"]]),
            "trace_b_periods": _fraction_values([Fraction(v, geometry["degree"]) for v in periods_tb]),
            "integral_normalized_trace_on_all_cochains": geometry["degree"] == 1,
            "closed_integral_denominator_obstruction": closed_trace_obstruction,
            "integral_denominator_obstruction": None if fractional is None else {
                "source_probe": "delta at source vertex zero", "target_vertex": fractional,
                "normalized_trace_value": [trace_probe[fractional].numerator, trace_probe[fractional].denominator]}},
        "authority": "written genuine covering-sheet/incidence and edge-local projection proof plus bounded exact companion",
        "formally_verified": False, "generic_Gysin_or_algebraic_cycle_adapter": False,
        "standing_hard_gate_discharged": False, "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze
execute = analyze


def certificate():
    controls = []
    for size, p, q in ((3, 1, 1), (3, 2, 1), (3, 1, 2), (3, 2, 2),
                       (4, 3, 1), (4, 1, 3), (5, 2, 3), (5, 3, 2)):
        result = analyze(fixture("projection-formula", size, p, q))["analysis"]["result"]
        controls.append({"parameters": [size, p, q], "degree": p*q,
            "source_cell_counts": result["cover"]["source_cell_counts"],
            "signed_chain_transfer": result["cover"]["projection_and_transfer_chain_maps"],
            "pstar_T_equals_degree_Id": result["cover"]["pstar_T_equals_degree_Id_all_degrees"],
            "T_pstar_equals_deck_sum": result["cover"]["T_pstar_equals_signed_deck_sum_all_degrees"],
            "ordinary_AW_defect_nonzero": any(result["integral_projection"]["target_defect"]),
            "native_projection_filler": result["integral_projection"]["native_filler_differential_equals_defect"],
            "integral_trace_obstructed": not result["rational_trace"]["integral_normalized_trace_on_all_cochains"]})
    return {"schema": "Theory337NativeRectangularCoverEvidence-v1", "baseline": BASELINE,
        "mode_summaries": {mode: analyze(fixture(mode))["analysis"]["result"] for mode in MODES},
        "rectangular_controls": controls,
        "bounds": {"target_square_grid": [3, 5], "each_sheet_axis": [1, 3], "entered_edge_values": [-64, 64]},
        "proof_authority": "general written proof separate from bounded exact execution",
        "automatic_promotions": 0}


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
