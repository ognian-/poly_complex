"""Integral graded AW cover homotopy and a native secondary tower filler.

All tensor columns are sparse signed integer maps on actual native simplex
bases. The unrestricted proof is theory339-overlap.md; the strict literal
receiver is bounded and does not authorize atlas promotion.
"""
from argparse import ArgumentParser
from copy import deepcopy
from functools import lru_cache
from itertools import permutations
import json

import theory334_overlap as torus
import theory337_overlap as signed
import theory338_overlap as parent

BASELINE = "0bf3b5e4c062cf6dea2a504aee0be67dadee5f11"
SCHEMA = "NativeGradedCoverInput-v1"
OUTPUT_INTERFACE = "NativeGradedCoverHomotopy"
MODES = ("graded-projection", "closed11-compatibility", "secondary-tower")
digest = signed.digest


def add(*chains):
    values = {}
    for chain, multiplier in chains:
        for pair, value in chain.items():
            values[pair] = values.get(pair, 0) + multiplier*value
    return {pair: value for pair, value in values.items() if value}


def tensor_boundary(chain):
    values = {}
    for (left, right), value in chain.items():
        for axis, face in enumerate((left, right)):
            if len(face) == 1:
                continue
            sign = 1 if axis == 0 else (-1)**(len(left)-1)
            for i in range(len(face)):
                pair = (face[:i]+face[i+1:], right) if axis == 0 else (left, face[:i]+face[i+1:])
                values[pair] = values.get(pair, 0) + sign*(-1)**i*value
    return add((values, 1))


def cone(vertex, cell):
    """Oriented simplex cone; repeated vertices give zero, not a fake cell."""
    if vertex in cell:
        return None, 0
    entered = (vertex,)+cell
    return tuple(sorted(entered)), torus.permutation_sign(entered)


def tensor_cone(chain, left_vertex, right_vertex):
    """h=c_left tensor Id + eta epsilon tensor c_right.

    The second summand is supported only on left degree zero, so its Koszul
    sign is +1. This gives dh+hd=Id-(eta epsilon) tensor (eta epsilon).
    """
    values = {}
    for (left, right), value in chain.items():
        cell, sign = cone(left_vertex, left)
        if sign:
            pair = (cell, right)
            values[pair] = values.get(pair, 0)+sign*value
        if len(left) == 1:
            cell, sign = cone(right_vertex, right)
            if sign:
                pair = ((left_vertex,), cell)
                values[pair] = values.get(pair, 0)+sign*value
    return add((values, 1))


def diagonal(simplex, ordering=None):
    """AW in an entered vertex ordering, on the ordinary oriented basis."""
    ordered = simplex if ordering is None else tuple(ordering)
    sign = torus.permutation_sign(ordered)
    values = {}
    for i in range(len(ordered)):
        left, right = ordered[:i+1], ordered[i:]
        pair = (tuple(sorted(left)), tuple(sorted(right)))
        coefficient = sign*torus.permutation_sign(left)*torus.permutation_sign(right)
        values[pair] = values.get(pair, 0)+coefficient
    return add((values, 1))


def order_homotopy(simplex, vertex_images):
    """Recursive acyclic-carrier construction with each face's own anchor."""
    @lru_cache(None)
    def build(cell):
        if len(cell) == 1:
            return {}
        order = tuple(sorted(cell, key=lambda v: vertex_images[v]))
        difference = add((diagonal(cell), 1), (diagonal(cell, order), -1))
        previous = add(*[(build(cell[:i]+cell[i+1:]), (-1)**i) for i in range(len(cell))])
        cycle = add((difference, 1), (previous, -1))
        if tensor_boundary(cycle):
            raise ArithmeticError("order-change carrier input is not a cycle")
        result = tensor_cone(cycle, order[0], order[0])
        if tensor_boundary(result) != cycle:
            raise ArithmeticError("integral tensor-simplex cone does not fill the carrier cycle")
        return result
    if tuple(sorted(simplex)) != tuple(simplex) or len({vertex_images[v] for v in simplex}) != len(simplex):
        raise ValueError("distinct ordered simplex and injective images required")
    return build(tuple(simplex))


def map_first(chain, vertex_images):
    values = {}
    for (left, right), value in chain.items():
        image = tuple(vertex_images[v] for v in left)
        if len(set(image)) != len(image):
            raise ValueError("native projection must not collapse a simplex")
        pair = (tuple(sorted(image)), right)
        values[pair] = values.get(pair, 0)+torus.permutation_sign(image)*value
    return add((values, 1))


def transfer_second(chain, geometry):
    target, source = torus.cells(geometry["target"]), torus.cells(geometry["source"])
    indices = [{cell: i for i, cell in enumerate(level)} for level in target]
    values = {}
    for (left, right), value in chain.items():
        degree = len(right)-1
        for index, sign in geometry["transfer_columns"][degree][indices[degree][right]]:
            pair = (left, source[degree][index])
            values[pair] = values.get(pair, 0)+sign*value
    return add((values, 1))


def column_boundary(columns, simplex):
    if len(simplex) == 1:
        return {}
    return add(*[(columns[simplex[:i]+simplex[i+1:]], (-1)**i) for i in range(len(simplex))])


def cover_homotopy(geometry):
    """Construct L:C(base)->C(base) tensor C(source), dL+Ld=D."""
    target, source = torus.cells(geometry["target"]), torus.cells(geometry["source"])
    columns, defects = {}, {}
    for degree, level in enumerate(target):
        for index, simplex in enumerate(level):
            lifted_h, ordinary = [], []
            for source_index, sign in geometry["transfer_columns"][degree][index]:
                sigma = source[degree][source_index]
                lifted_h.append((map_first(order_homotopy(sigma, geometry["vertex_images"]), geometry["vertex_images"]), sign))
                ordinary.append((map_first(diagonal(sigma), geometry["vertex_images"]), sign))
            columns[simplex] = add(*lifted_h)
            defects[simplex] = add((add(*ordinary), 1), (transfer_second(diagonal(simplex), geometry), -1))
            if add((tensor_boundary(columns[simplex]), 1), (column_boundary(columns, simplex), 1)) != defects[simplex]:
                raise ArithmeticError("graded signed-cover projection homotopy identity failed")
    return {"columns": columns, "defects": defects}


def tower_homotopy(geometry):
    """Retain R=L_h-L_path and construct J with dJ-Jd=R; no strictness assumed."""
    f, g, h = (geometry[key] for key in ("lower", "upper", "composite"))
    F, G, H = (cover_homotopy(entered) for entered in (f, g, h))
    base, middle = torus.cells(h["target"]), torus.cells(f["source"])
    path, residual, secondary = {}, {}, {}
    for degree, level in enumerate(base):
        for index, simplex in enumerate(level):
            upper = add(*[(map_first(G["columns"][middle[degree][j]], f["vertex_images"]), sign)
                         for j, sign in f["transfer_columns"][degree][index]])
            path[simplex] = add((upper, 1), (transfer_second(F["columns"][simplex], g), 1))
            residual[simplex] = add((H["columns"][simplex], 1), (path[simplex], -1))
            if degree < 2 and residual[simplex]:
                raise ArithmeticError("canonical edge homotopy failed its strict tower law")
            if add((tensor_boundary(residual[simplex]), 1), (column_boundary(residual, simplex), 1)):
                raise ArithmeticError("native tower residual is not a degree-one cycle map")
            # R_0=R_1=0 and R_2 has only bidegrees(1,2),(2,1).
            # The right cone term is therefore zero; choose any right anchor.
            secondary[simplex] = tensor_cone(residual[simplex], simplex[0], 0) if degree == 2 else {}
            if add((tensor_boundary(secondary[simplex]), 1), (column_boundary(secondary, simplex), -1)) != residual[simplex]:
                raise ArithmeticError("secondary native tensor carrier identity dJ-Jd=R failed")
    return {"lower": F, "upper": G, "composite": H, "path": path,
            "residual": residual, "secondary": secondary}


def cochain_pair(columns, model, p, a, q, b, source_model, shift):
    degree = p+q-shift
    if not 0 <= degree <= 2:
        return []
    levels, sources = torus.cells(model), torus.cells(source_model)
    if not 0 <= p <= 2 or not 0 <= q <= 2:
        return [0]*len(levels[degree])
    aa, bb = dict(zip(levels[p], a)), dict(zip(sources[q], b))
    return [sum(value*aa.get(left, 0)*bb.get(right, 0)
                for (left, right), value in columns[cell].items()) for cell in levels[degree]]


def cochain_comparison(geometry, maps, p, a, q, b):
    source, target = geometry["source"], geometry["target"]
    da, db = torus.differential(target, p, a), torus.differential(source, q, b)
    defect = cochain_pair(maps["defects"], target, p, a, q, b, source, 0)
    K = cochain_pair(maps["columns"], target, p, a, q, b, source, 1)
    dK = torus.differential(target, p+q-1, K) if 0 <= p+q-1 <= 2 else [0]*len(defect)
    first = cochain_pair(maps["columns"], target, p+1, da, q, b, source, 1)
    second = cochain_pair(maps["columns"], target, p, a, q+1, db, source, 1)
    rhs = [u+v+(-1)**p*w for u, v, w in zip(dK, first, second)]
    if rhs != defect:
        raise ArithmeticError("nonclosed graded cochain identity lost a differential term or sign")
    return {"defect": defect, "K": K, "dK": dK, "K_da_b": first,
            "K_a_db": second, "koszul_sign": (-1)**p,
            "differential_terms_nonzero": bool(any(first) or any(second)),
            "full_nonclosed_projection_identity": True}


def encode_columns(columns):
    return [[list(cell), [[list(left), list(right), value] for (left, right), value in sorted(chain.items())]]
            for cell, chain in sorted(columns.items(), key=lambda item: (len(item[0]), item[0]))]


def map_summary(columns):
    data = encode_columns(columns)
    return {"sha256": digest(data), "basis_columns": len(data),
            "nonzero_columns": sum(bool(chain) for _, chain in data),
            "signed_entries": sum(len(chain) for _, chain in data),
            "max_absolute_coefficient": max([abs(v) for _, chain in data for _, _, v in chain]+[0])}


def fixture(mode="graded-projection", width=3, height=4, lower_x=2, lower_y=1, upper_x=1, upper_y=2):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown graded cover homotopy mode")
    for value in (width, height):
        torus.integer(value, 3, 4)
    for value in (lower_x, lower_y, upper_x, upper_y):
        torus.integer(value, 1, 2)
    geometry = parent.tower(width, height, lower_x, lower_y, upper_x, upper_y)
    f, h = geometry["lower"], geometry["composite"]
    p, q = (1, 2) if mode == "secondary-tower" else (1, 1)
    a = [((7*i+3) % 13)-6 for i in range(len(torus.cells(h["target"])[p]))]
    b = [((5*i+2) % 11)-5 for i in range(len(torus.cells(h["source"])[q]))]
    if mode == "closed11-compatibility":
        old = parent.fixture(width=width, height=height, lower_x=lower_x, lower_y=lower_y, upper_x=upper_x, upper_y=upper_y)
        a, b = old["cochain_a"], old["cochain_b"]
    return {"schema": SCHEMA, "baseline": BASELINE, "receiver": OUTPUT_INTERFACE, "mode": mode,
            "width": width, "height": height, "lower_x": lower_x, "lower_y": lower_y,
            "upper_x": upper_x, "upper_y": upper_y, "coefficient": "Z", "p": p, "q": q,
            "base_model": h["target"], "intermediate_model": f["source"], "source_model": h["source"],
            "cochain_a": a, "cochain_b": b,
            "orientation": "all-three-carriers-dx-wedge-dy",
            "cover_rule": "actual-lattice-inclusions-with-independent-row-major-ordered-meshes",
            "homotopy_rule": "recursive-tensor-simplex-cone-at-least-target-image-vertex",
            "secondary_rule": "retain-R=direct-minus-path-and-J-with-dJ-Jd=R",
            "authority": "written native graded signed-cover proof plus bounded exact companion",
            "automatic_promotions": 0}


def analyze(packet):
    torus.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal graded native cover packet required")
    names = ("width", "height", "lower_x", "lower_y", "upper_x", "upper_y")
    expected = fixture(packet.get("mode"), *(packet.get(name) for name in names))
    variable = {"p", "q", "cochain_a", "cochain_b"}
    if set(packet) != set(expected) or any(packet[name] != value for name, value in expected.items() if name not in variable):
        raise ValueError("changed native mesh, ordering, coefficients, signed cover or authority")
    packet = deepcopy(packet)
    p, q = (torus.integer(packet[name], 0, 2) for name in ("p", "q"))
    for name, model, degree in (("cochain_a", packet["base_model"], p), ("cochain_b", packet["source_model"], q)):
        if type(packet[name]) is not list or len(packet[name]) != len(torus.cells(model)[degree]):
            raise ValueError("one literal integral value per entered graded native cell required")
        for value in packet[name]:
            torus.integer(value, -64, 64)
    if packet["mode"] == "closed11-compatibility" and (p != 1 or q != 1 or
            any(torus.differential(packet["base_model"], p, packet["cochain_a"])) or
            any(torus.differential(packet["source_model"], q, packet["cochain_b"]))):
        raise ValueError("closed11 profile requires actual closed degree-one inputs")
    geometry = parent.tower(*(packet[name] for name in names))
    h = geometry["composite"]
    maps = tower_homotopy(geometry)
    comparison = cochain_comparison(h, maps["composite"], p, packet["cochain_a"], q, packet["cochain_b"])
    residual = cochain_pair(maps["residual"], h["target"], p, packet["cochain_a"], q, packet["cochain_b"], h["source"], 1)
    S = cochain_pair(maps["secondary"], h["target"], p, packet["cochain_a"], q, packet["cochain_b"], h["source"], 2)
    da = torus.differential(h["target"], p, packet["cochain_a"])
    db = torus.differential(h["source"], q, packet["cochain_b"])
    Sda = cochain_pair(maps["secondary"], h["target"], p+1, da, q, packet["cochain_b"], h["source"], 2)
    Sdb = cochain_pair(maps["secondary"], h["target"], p, packet["cochain_a"], q+1, db, h["source"], 2)
    dS = torus.differential(h["target"], p+q-2, S) if 0 <= p+q-2 <= 2 else [0]*len(residual)
    if [u+(-1)**p*v-w for u, v, w in zip(Sda, Sdb, dS)] != residual:
        raise ArithmeticError("secondary cochain identity lost a graded sign")
    compatibility = None
    if p == q == 1:
        compatibility = comparison["K"] == parent.local_filler(h, packet["cochain_a"], packet["cochain_b"])
        if not compatibility:
            raise ArithmeticError("new homotopy failed to preserve the parent canonical edge filler")
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"], "degrees": [p, q],
              "actual_carrier_dimensions": [[h["target_width"], h["target_height"]],
                   [geometry["lower"]["source_width"], geometry["lower"]["source_height"]],
                   [h["source_width"], h["source_height"]]],
              "graded_projection": comparison,
              "maps": {name: map_summary(maps["composite"][name]) for name in ("columns", "defects")},
              "secondary_tower": {"path": map_summary(maps["path"]), "R": map_summary(maps["residual"]),
                   "J": map_summary(maps["secondary"]), "residual_values": residual,
                   "S": S, "S_da_b": Sda, "S_a_db": Sdb, "dS": dS,
                   "strict_on_edges": True, "strict_in_all_native_degrees": not any(maps["residual"].values()),
                   "dJ_minus_Jd_equals_R": True},
              "canonical_parent_11_filler_preserved": compatibility,
              "authority": "unrestricted written native proof; bounded exact companion; independent tests separate",
              "formally_verified": False, "all_subgroup_Mackey_or_Green_functor_constructed": False,
              "standing_hard_gate_discharged": False, "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze
execute = analyze


def certificate():
    controls = []
    for args in ((3, 4, 2, 1, 1, 2), (4, 3, 1, 2, 2, 1), (3, 3, 2, 2, 2, 1),
                 (4, 4, 1, 1, 2, 2), (3, 4, 2, 1, 1, 1), (3, 3, 1, 1, 1, 1)):
        result = analyze(fixture("secondary-tower", *args))["analysis"]["result"]
        controls.append({"parameters": list(args), "homotopy": result["maps"]["columns"],
                         "R": result["secondary_tower"]["R"], "J": result["secondary_tower"]["J"],
                         "strict": result["secondary_tower"]["strict_in_all_native_degrees"]})
    permutations_checked = 0
    for count in (2, 3):
        simplex = tuple(range(count))
        for image in permutations(simplex):
            order_homotopy(simplex, image)
            permutations_checked += 1
    return {"schema": "Theory339NativeGradedCoverEvidence-v1", "baseline": BASELINE,
            "mode_summaries": {mode: analyze(fixture(mode))["analysis"]["result"] for mode in MODES},
            "tower_controls": controls, "local_edge_and_triangle_order_permutations_checked": permutations_checked,
            "bounds": {"each_base_axis": [3, 4], "each_stage_sheet_axis": [1, 2],
                       "entered_degrees": [0, 2], "entered_cell_values": [-64, 64]},
            "proof_authority": "unrestricted written native proof separate from bounded literal execution",
            "automatic_promotions": 0}


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
