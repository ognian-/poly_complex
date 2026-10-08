"""Actual signed rectangular cover towers and integral AW secondary coherence.

The receiver is a bounded literal companion to the unrestricted native proofs
in theory338-overlap.md. It neither constructs a Mackey functor nor promotes
search or source results. Independent meshes, sheets and signs are retained.
"""
from argparse import ArgumentParser
from copy import deepcopy
import json

import theory334_overlap as torus
import theory337_overlap as cover337

BASELINE = "3355aa3a12d488787c5e0efb7a75437ddb0d9ece"
SCHEMA = "NativeTorusCoverTowerInput-v1"
OUTPUT_INTERFACE = "NativeTorusCoverTower"
MODES = ("chain-tower", "projection-tower", "gauge-residual")
digest = cover337.digest


def rectangular_cover(width, height, sheets_x, sheets_y):
    """Actual R2/(pM,qN) -> R2/(M,N) cover, with all native signed sheets."""
    if any(type(v) is not int for v in (width, height, sheets_x, sheets_y)):
        raise ValueError("literal integer mesh dimensions and sheet counts required")
    if min(width, height) < 3 or min(sheets_x, sheets_y) < 1:
        raise ValueError("mesh axes at least three and positive sheet counts required")
    sw, sh, degree = width*sheets_x, height*sheets_y, sheets_x*sheets_y
    source = cover337.rectangular_mesh(sw, sh)
    target = cover337.rectangular_mesh(width, height)
    images = [(y % height)*width+x % width for x, y in source["vertices_grid"]]
    projection = cover337.cell_map(source, target, images)
    scells, tcells = torus.cells(source), torus.cells(target)
    transfer, receipts = [], []
    expected_addresses = {(i, j) for j in range(sheets_y) for i in range(sheets_x)}
    for k, level in enumerate(projection):
        columns = [[] for _ in tcells[k]]
        rows = [[] for _ in tcells[k]]
        for index, column in enumerate(level):
            entered, sign = column[0]
            columns[entered].append([index, sign])
            root = next(v for v in scells[k][index] if images[v] == tcells[k][entered][0])
            x, y = source["vertices_grid"][root]
            rows[entered].append({"source_cell": index, "sheet": [x//width, y//height],
                "ordering_sign": sign, "source_vertices": list(scells[k][index])})
        if any(len(column) != degree for column in columns) or any(
                {tuple(r["sheet"]) for r in row} != expected_addresses for row in rows):
            raise ArithmeticError("missing or colliding actual native covering sheet")
        transfer.append(columns)
        receipts.append(rows)
    decks = []
    for j in range(sheets_y):
        for i in range(sheets_x):
            translated = [((y+j*height) % sh)*sw+(x+i*width) % sw
                          for x, y in source["vertices_grid"]]
            decks.append({"sheet": [i, j],
                          "cell_columns": cover337.cell_map(source, source, translated)})
    for k in (1, 2):
        ds = cover337.boundary_columns(source, k)
        dt = cover337.boundary_columns(target, k)
        if cover337.compose_columns(dt, projection[k]) != cover337.compose_columns(projection[k-1], ds):
            raise ArithmeticError("native projection boundary square failed")
        if cover337.compose_columns(ds, transfer[k]) != cover337.compose_columns(transfer[k-1], dt):
            raise ArithmeticError("native signed transfer boundary square failed")
    for k in range(3):
        if cover337.compose_columns(projection[k], transfer[k]) != [
                [[i, degree]] for i in range(len(tcells[k]))]:
            raise ArithmeticError("native projection-transfer degree identity failed")
        deck_sum = []
        for i in range(len(scells[k])):
            values = {}
            for deck in decks:
                for target_cell, coefficient in deck["cell_columns"][k][i]:
                    values[target_cell] = values.get(target_cell, 0)+coefficient
            deck_sum.append(cover337.canonical_column(values))
        if cover337.compose_columns(transfer[k], projection[k]) != deck_sum:
            raise ArithmeticError("native transfer-projection signed deck identity failed")
    if cover337.chain_apply(projection[2], source["fundamental_chain"], len(target["triangles"])) != [
            degree*v for v in target["fundamental_chain"]]:
        raise ArithmeticError("native cover has incorrect oriented fundamental degree")
    return {"target_width": width, "target_height": height,
            "source_width": sw, "source_height": sh,
            "sheets_x": sheets_x, "sheets_y": sheets_y, "degree": degree,
            "source": source, "target": target, "vertex_images": images,
            "projection_columns": projection, "transfer_columns": transfer,
            "sheet_receipts": receipts, "deck_maps": decks}


def tower(width=3, height=4, lower_x=2, lower_y=1, upper_x=1, upper_y=2):
    """Build the direct cover separately from both stages, then compare maps."""
    f = rectangular_cover(width, height, lower_x, lower_y)
    g = rectangular_cover(width*lower_x, height*lower_y, upper_x, upper_y)
    h = rectangular_cover(width, height, lower_x*upper_x, lower_y*upper_y)
    if f["source"] != g["target"] or g["source"] != h["source"]:
        raise ArithmeticError("actual tower carriers do not match")
    composition_receipts = []
    for k in range(3):
        if cover337.compose_columns(f["projection_columns"][k], g["projection_columns"][k]) != h["projection_columns"][k]:
            raise ArithmeticError("actual signed cover projections fail composition")
        if cover337.compose_columns(g["transfer_columns"][k], f["transfer_columns"][k]) != h["transfer_columns"][k]:
            raise ArithmeticError("actual signed sheet transfers fail composition")
        f_receipts = {r["source_cell"]: r for row in f["sheet_receipts"][k] for r in row}
        g_receipts = {r["source_cell"]: r for row in g["sheet_receipts"][k] for r in row}
        rows = []
        for row in h["sheet_receipts"][k]:
            entries = []
            for receipt in row:
                source_cell = receipt["source_cell"]
                middle, upper_sign = g["projection_columns"][k][source_cell][0]
                target_cell, lower_sign = f["projection_columns"][k][middle][0]
                if upper_sign*lower_sign != receipt["ordering_sign"]:
                    raise ArithmeticError("composed native sheet sign failed")
                entries.append({"source_cell": source_cell, "intermediate_cell": middle,
                    "target_cell": target_cell, "upper_sign": upper_sign,
                    "lower_sign": lower_sign, "composite_sign": receipt["ordering_sign"],
                    "lower_sheet": f_receipts[middle]["sheet"],
                    "upper_sheet_at_its_own_least_vertex": g_receipts[source_cell]["sheet"],
                    "composite_sheet_at_base_least_vertex": receipt["sheet"]})
            rows.append(entries)
        composition_receipts.append(rows)
    return {"lower": f, "upper": g, "composite": h,
            "sheet_composition_receipts": composition_receipts}


def local_filler(geometry, a, b):
    """Closed-input AW filler formula; its composition algebra needs no closure."""
    if len(a) != len(geometry["target"]["edges"]) or len(b) != len(geometry["source"]["edges"]):
        raise ValueError("one cochain entry per actual edge required")
    x = cover337.pullback_cochain(geometry, 1, a)
    images = geometry["vertex_images"]
    local = [-x[i]*b[i] if images[u] > images[v] else 0
             for i, edge in enumerate(geometry["source"]["edges"]) for u, v in [edge["vertices"]]]
    return cover337.transfer_cochain(geometry, 1, local)


def secondary_comparison(geometry, a, b, lower_gauge=None, upper_gauge=None, composite_gauge=None):
    """Compare chosen fillers and retain all closed gauge periods and primitives."""
    f, g, h = (geometry[key] for key in ("lower", "upper", "composite"))
    pa = cover337.pullback_cochain(f, 1, a)
    tb = cover337.transfer_cochain(g, 1, b)
    F = cover337.projection_comparison(f, a, tb)
    G = cover337.projection_comparison(g, pa, b)
    H = cover337.projection_comparison(h, a, b)
    path = [u+v for u, v in zip(cover337.transfer_cochain(f, 1, G["target_integral_filler"]),
                               F["target_integral_filler"])]
    canonical = [u-v for u, v in zip(H["target_integral_filler"], path)]
    if any(canonical):
        raise ArithmeticError("canonical edge-local filler tower identity failed")
    defect_path = [u+v for u, v in zip(cover337.transfer_cochain(f, 2, G["target_defect"]), F["target_defect"])]
    if defect_path != H["target_defect"]:
        raise ArithmeticError("native two-stage projection defect composition failed")
    gauges = [lower_gauge, upper_gauge, composite_gauge]
    for i, model in enumerate((f["target"], g["target"], h["target"])):
        if gauges[i] is None:
            gauges[i] = [0]*len(model["edges"])
        if len(gauges[i]) != len(model["edges"]) or any(torus.differential(model, 1, gauges[i])):
            raise ValueError("secondary filler gauges must be actual closed one-cochains")
    lower_gauge, upper_gauge, composite_gauge = gauges
    adjusted = [[x+y for x, y in zip(projection["target_integral_filler"], gauge)]
                for projection, gauge in zip((F, G, H), gauges)]
    gauged_path = [u+v for u, v in zip(cover337.transfer_cochain(f, 1, adjusted[1]), adjusted[0])]
    residual = [u-v for u, v in zip(adjusted[2], gauged_path)]
    if any(torus.differential(h["target"], 1, residual)):
        raise ArithmeticError("secondary residual is not closed")
    reduction = torus.one_reduction(h["target"], h["target_width"], h["target_height"], residual)
    gauge_periods = [torus.periods(model, width, height, gauge) for model, width, height, gauge in (
        (f["target"], f["target_width"], f["target_height"], lower_gauge),
        (g["target"], g["target_width"], g["target_height"], upper_gauge),
        (h["target"], h["target_width"], h["target_height"], composite_gauge))]
    expected = [gauge_periods[2][0]-f["sheets_y"]*gauge_periods[1][0]-gauge_periods[0][0],
                gauge_periods[2][1]-f["sheets_x"]*gauge_periods[1][1]-gauge_periods[0][1]]
    if reduction["periods"] != expected:
        raise ArithmeticError("secondary residual native periods disagree with sheet traversal")
    return {"lower_projection": F, "upper_projection": G, "composite_projection": H,
        "canonical_path_filler": path, "canonical_residual": canonical,
        "canonical_filler_composition_strict": True,
        "two_stage_defect_equals_composite_defect": True,
        "adjusted_lower_filler": adjusted[0], "adjusted_upper_filler": adjusted[1],
        "adjusted_composite_filler": adjusted[2], "gauged_path_filler": gauged_path,
        "secondary_residual": residual, "secondary_residual_closed": True,
        "secondary_periods": reduction["periods"], "gauge_periods_lower_upper_composite": gauge_periods,
        "secondary_exact": not any(reduction["periods"]),
        "secondary_strict": not any(residual),
        "secondary_potential": reduction["potential_at_vertices"],
        "secondary_period_generators_plus_d_potential_equals_residual": True}


def fixture(mode="projection-tower", width=3, height=4, lower_x=2, lower_y=1, upper_x=1, upper_y=2):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal native tower mode")
    for v in (width, height):
        torus.integer(v, 3, 4)
    for v in (lower_x, lower_y, upper_x, upper_y):
        torus.integer(v, 1, 2)
    geometry = tower(width, height, lower_x, lower_y, upper_x, upper_y)
    f, g, h = (geometry[key] for key in ("lower", "upper", "composite"))
    target, source = h["target"], h["source"]
    da = torus.differential(target, 0, [i-j for i, j in target["vertices_grid"]])
    db = torus.differential(source, 0, [i+2*j for i, j in source["vertices_grid"]])
    a = [2*e["winding"][0]-e["winding"][1]+v for e, v in zip(target["edges"], da)]
    b = [e["winding"][0]+2*e["winding"][1]+v for e, v in zip(source["edges"], db)]
    return {"schema": SCHEMA, "baseline": BASELINE, "receiver": OUTPUT_INTERFACE, "mode": mode,
        "width": width, "height": height, "lower_x": lower_x, "lower_y": lower_y,
        "upper_x": upper_x, "upper_y": upper_y, "coefficient": "Z",
        "base_model": target, "intermediate_model": f["source"], "source_model": source,
        "cochain_a": a, "cochain_b": b,
        "lower_filler_gauge": [0]*len(target["edges"]),
        "upper_filler_gauge": [0]*len(g["target"]["edges"]),
        "composite_filler_gauge": [e["winding"][0] if mode == "gauge-residual" else 0 for e in target["edges"]],
        "orientation": "all-three-carriers-dx-wedge-dy",
        "cover_rule": "actual-lattice-inclusions-with-independent-row-major-ordered-meshes",
        "sheet_rule": "all-actual-native-lifts-with-ordering-sign-and-own-least-target-vertex-address",
        "filler_rule": "transfer(-edge-order-reversal-indicator*pullback(a)(e)*b(e))",
        "secondary_rule": "direct-filler-minus-two-stage-filler-retain-closed-gauge-periods",
        "authority": "written native signed-cover and edge-inversion proof plus bounded exact companion",
        "automatic_promotions": 0}


def _summary(values):
    return {"digest": digest(values), "entries": len(values),
            "nonzero": sum(bool(v) for v in values), "l1": sum(abs(v) for v in values)}


def analyze(packet):
    torus.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal native rectangular covering tower packet required")
    keys = ("width", "height", "lower_x", "lower_y", "upper_x", "upper_y")
    expected = fixture(packet.get("mode"), *(packet.get(key) for key in keys))
    variable = {"cochain_a", "cochain_b", "lower_filler_gauge", "upper_filler_gauge", "composite_filler_gauge"}
    if set(packet) != set(expected) or any(packet[k] != value for k, value in expected.items() if k not in variable):
        raise ValueError("changed actual tower carrier, signed sheet rule, coefficient, ordering or authority")
    packet = deepcopy(packet)
    geometry = tower(*(packet[key] for key in keys))
    f, g, h = (geometry[key] for key in ("lower", "upper", "composite"))
    for name, model in (("cochain_a", h["target"]), ("cochain_b", h["source"]),
                        ("lower_filler_gauge", f["target"]), ("upper_filler_gauge", g["target"]),
                        ("composite_filler_gauge", h["target"])):
        if type(packet[name]) is not list or len(packet[name]) != len(model["edges"]):
            raise ValueError("one literal integral value per actual entered edge required")
        for v in packet[name]:
            torus.integer(v, -64, 64)
        if any(torus.differential(model, 1, packet[name])):
            raise ValueError("entered projection cochain or filler gauge is not closed")
    comparison = secondary_comparison(geometry, packet["cochain_a"], packet["cochain_b"],
        packet["lower_filler_gauge"], packet["upper_filler_gauge"], packet["composite_filler_gauge"])
    period_a = torus.periods(h["target"], h["target_width"], h["target_height"], packet["cochain_a"])
    period_b = torus.periods(h["source"], h["source_width"], h["source_height"], packet["cochain_b"])
    projected_periods = torus.periods(h["source"], h["source_width"], h["source_height"],
                                     cover337.pullback_cochain(h, 1, packet["cochain_a"]))
    transferred_periods = torus.periods(h["target"], h["target_width"], h["target_height"],
                                       cover337.transfer_cochain(h, 1, packet["cochain_b"]))
    if projected_periods != [h["sheets_x"]*period_a[0], h["sheets_y"]*period_a[1]] or transferred_periods != [
            h["sheets_y"]*period_b[0], h["sheets_x"]*period_b[1]]:
        raise ArithmeticError("native composite cover periods failed")
    covers = {}
    for key in ("lower", "upper", "composite"):
        entered = geometry[key]
        covers[key] = {"source_dimensions": [entered["source_width"], entered["source_height"]],
            "target_dimensions": [entered["target_width"], entered["target_height"]],
            "degree": entered["degree"], "deck_group": [entered["sheets_x"], entered["sheets_y"]],
            "source_cell_counts": list(map(len, torus.cells(entered["source"]))),
            "target_cell_counts": list(map(len, torus.cells(entered["target"]))),
            "projection_digest": digest(entered["projection_columns"]),
            "transfer_digest": digest(entered["transfer_columns"]),
            "sheet_digest": digest(entered["sheet_receipts"]), "deck_digest": digest(entered["deck_maps"]),
            "negative_transfer_sign_counts": [sum(sign < 0 for col in level for _, sign in col)
                                               for level in entered["transfer_columns"]]}
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"], "covers": covers,
        "chain_tower": {"projection_composes_all_native_degrees": True,
            "signed_transfer_composes_all_native_degrees": True, "cochain_duals_compose_all_native_degrees": True,
            "individual_chain_squares_and_degree_and_signed_deck_identities": True,
            "composition_receipts_digest": digest(geometry["sheet_composition_receipts"]),
            "actual_three_meshes_distinct": len({(c["source_width"], c["source_height"])
                for c in (f, g)} | {(h["target_width"], h["target_height"])}) == 3,
            "source_b_periods": period_b, "transfer_b_periods": transferred_periods,
            "base_a_periods": period_a, "pullback_a_periods": projected_periods},
        "AW_coherence": {"canonical_filler_composition_strict": True,
            "canonical_residual": comparison["canonical_residual"],
            "direct_filler": comparison["composite_projection"]["target_integral_filler"],
            "two_stage_filler": comparison["canonical_path_filler"],
            "direct_defect": comparison["composite_projection"]["target_defect"],
            "two_stage_defect_equals_direct": True,
            "raw_AW_projection_strict": comparison["composite_projection"]["strict_ordinary_AW_projection_formula"],
            "intermediate_filler_summary": _summary(comparison["upper_projection"]["target_integral_filler"]),
            "full_nonclosed_AW_projection_homotopy": False},
        "secondary_coherence": {key: comparison[key] for key in (
            "secondary_residual", "secondary_residual_closed", "secondary_periods", "secondary_exact", "secondary_strict",
            "secondary_potential", "secondary_period_generators_plus_d_potential_equals_residual", "gauge_periods_lower_upper_composite")},
        "authority": "general written native proof; bounded exact companion; independent reconstruction separate",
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
        result = analyze(fixture("projection-tower", *args))["analysis"]["result"]
        controls.append({"parameters": list(args), "composite_degree": result["covers"]["composite"]["degree"],
            "signed_transfer_composes": result["chain_tower"]["signed_transfer_composes_all_native_degrees"],
            "canonical_filler_composes_strictly": result["AW_coherence"]["canonical_filler_composition_strict"],
            "raw_AW_projection_strict": result["AW_coherence"]["raw_AW_projection_strict"],
            "secondary_periods": result["secondary_coherence"]["secondary_periods"]})
    return {"schema": "Theory338NativeCoverTowerEvidence-v1", "baseline": BASELINE,
        "mode_summaries": {mode: analyze(fixture(mode))["analysis"]["result"] for mode in MODES},
        "tower_controls": controls,
        "bounds": {"each_base_axis": [3, 4], "each_stage_sheet_axis": [1, 2], "entered_edge_values": [-64, 64]},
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
