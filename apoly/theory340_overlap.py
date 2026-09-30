"""Chosen secondary AW coherence on actual three-stage signed cover towers.

The all-parameter argument is theory340-overlap.md.  This literal receiver
reconstructs bounded integral carriers and retains nonzero primary residuals;
it does not use global torus homology or authorize any promotion.
"""
from argparse import ArgumentParser
from copy import deepcopy
from functools import lru_cache
import json

import theory334_overlap as torus
import theory337_overlap as signed
import theory338_overlap as covers
import theory339_overlap as primary

BASELINE = "e1264655d5101306ff0989996aa358b5b85b6a3a"
FOUNDATION = "69d4a6e45c3285c1c25c1517c38530988c5bf085"
BLIND_SHA256 = "04a566db635762c21750a38717a5a26fc872df721a9fedc608234f3297a60679"
SCHEMA = "NativeSecondaryCoverInput"
OUTPUT_INTERFACE = "NativeSecondaryCoverCoherence"
MODES = ("three-stage-associator", "signed-sheet-coherence", "identity-stage-control")
PARAMETERS = ("width", "height", "first_x", "first_y", "second_x", "second_y", "third_x", "third_y")
digest = signed.digest


@lru_cache(None)
def _tower(width, height, first_x, first_y, second_x, second_y, third_x, third_y):
    """All six covers are independently built, not renamed composite arrays."""
    f = covers.rectangular_cover(width, height, first_x, first_y)
    g = covers.rectangular_cover(width*first_x, height*first_y, second_x, second_y)
    h = covers.rectangular_cover(width*first_x*second_x, height*first_y*second_y, third_x, third_y)
    fg = covers.rectangular_cover(width, height, first_x*second_x, first_y*second_y)
    gh = covers.rectangular_cover(width*first_x, height*first_y, second_x*third_x, second_y*third_y)
    fgh = covers.rectangular_cover(width, height, first_x*second_x*third_x, first_y*second_y*third_y)
    geometry = {"f": f, "g": g, "h": h, "fg": fg, "gh": gh, "fgh": fgh}
    for left, right, composite in ((f, g, fg), (g, h, gh), (f, gh, fgh), (fg, h, fgh)):
        if left["source"] != right["target"] or right["source"] != composite["source"]:
            raise ArithmeticError("three-stage carriers do not agree")
        for degree in range(3):
            if signed.compose_columns(left["projection_columns"][degree], right["projection_columns"][degree]) != composite["projection_columns"][degree]:
                raise ArithmeticError("three-stage signed projection composition failed")
            if signed.compose_columns(right["transfer_columns"][degree], left["transfer_columns"][degree]) != composite["transfer_columns"][degree]:
                raise ArithmeticError("three-stage signed transfer composition failed")
    return geometry


def tower(width=3, height=4, first_x=2, first_y=1, second_x=1, second_y=2, third_x=2, third_y=1):
    """Return caller-owned actual models; the unrestricted constructor has no finite bound."""
    values = (width, height, first_x, first_y, second_x, second_y, third_x, third_y)
    if any(type(value) is not int for value in values) or min(values[:2]) < 3 or min(values[2:]) < 1:
        raise ValueError("actual mesh axes at least three and literal positive sheet counts required")
    return deepcopy(_tower(width, height, first_x, first_y, second_x, second_y, third_x, third_y))


def action_left(columns, geometry):
    """A_f Q=(f_* tensor Id) Q T_f.  Both structural maps have degree zero."""
    source_levels, target_levels = torus.cells(geometry["source"]), torus.cells(geometry["target"])
    result = {}
    for degree, level in enumerate(target_levels):
        for index, simplex in enumerate(level):
            result[simplex] = primary.add(*[
                (primary.map_first(columns[source_levels[degree][j]], geometry["vertex_images"]), coefficient)
                for j, coefficient in geometry["transfer_columns"][degree][index]])
    return result


def action_right(columns, geometry):
    """B_h Q=(Id tensor T_h)Q, with literal signed right-simplex lifts."""
    return {simplex: primary.transfer_second(column, geometry) for simplex, column in columns.items()}


def combine_columns(*terms):
    cells = next(iter(terms))[0]
    return {cell: primary.add(*[(columns[cell], coefficient) for columns, coefficient in terms]) for cell in cells}


def hom_boundary(columns, degree):
    """Hom differential: partial Q - (-1)^degree Q partial."""
    return {cell: primary.add((primary.tensor_boundary(column), 1),
                             (primary.column_boundary(columns, cell), -(-1)**degree))
            for cell, column in columns.items()}


def _carrier_check(columns, direct, shift):
    """Check support in each actual tau x sigma, never across covering sheets."""
    base, source = torus.cells(direct["target"]), torus.cells(direct["source"])
    checked = 0
    for degree, level in enumerate(base):
        for index, tau in enumerate(level):
            lifts = [source[degree][j] for j, _ in direct["transfer_columns"][degree][index]]
            for (left, right), coefficient in columns[tau].items():
                if len(left)+len(right)-2 != degree+shift or not coefficient:
                    raise ArithmeticError("wrong total tensor degree or zero sparse entry")
                if not set(left) <= set(tau) or not any(set(right) <= set(sigma) for sigma in lifts):
                    raise ArithmeticError("cross-sheet or non-simplex-product carrier entry")
                if shift == 2 and degree == 2 and (left != tau or right not in lifts):
                    raise ArithmeticError("secondary top term is not a genuine full simplex lift")
                checked += 1
    return checked


def coherence(geometry):
    """Retain four R/J pairs and compare the two chosen secondary composites."""
    f, g, h, fg, gh, fgh = (geometry[name] for name in ("f", "g", "h", "fg", "gh", "fgh"))
    pairs = {}
    for name, left, right, composite in (("f_g", f, g, fg), ("g_h", g, h, gh),
                                         ("f_gh", f, gh, fgh), ("fg_h", fg, h, fgh)):
        pairs[name] = primary.tower_homotopy({"lower": left, "upper": right, "composite": composite})
        _carrier_check(pairs[name]["residual"], composite, 1)
        _carrier_check(pairs[name]["secondary"], composite, 2)
    left = combine_columns((pairs["f_gh"]["secondary"], 1),
                           (action_left(pairs["g_h"]["secondary"], f), 1))
    right = combine_columns((pairs["fg_h"]["secondary"], 1),
                            (action_right(pairs["f_g"]["secondary"], h), 1))
    omega = combine_columns((left, 1), (right, -1))
    left_R = combine_columns((pairs["f_gh"]["residual"], 1),
                             (action_left(pairs["g_h"]["residual"], f), 1))
    right_R = combine_columns((pairs["fg_h"]["residual"], 1),
                              (action_right(pairs["f_g"]["residual"], h), 1))
    if left_R != right_R or hom_boundary(left, 2) != left_R or hom_boundary(right, 2) != right_R:
        raise ArithmeticError("secondary comparison signs or Hom boundaries failed")
    if any(hom_boundary(omega, 2).values()):
        raise ArithmeticError("secondary associator is not a degree-two Hom cycle")
    support_entries = _carrier_check(left, fgh, 2)+_carrier_check(right, fgh, 2)
    # A degree-four local column is sum c_sigma tau tensor sigma.  The
    # (1,2) boundary coefficient of a fixed base edge tensor sigma is
    # +/-c_sigma.  Its injectivity is carrier-local, not a global H4 claim.
    for tau, column in omega.items():
        if len(tau) < 3 and column:
            raise ArithmeticError("secondary map unexpectedly has lower input support")
        if column:
            witness = {pair: value for pair, value in primary.tensor_boundary(column).items()
                       if len(pair[0]) == 2 and len(pair[1]) == 3}
            if not witness:
                raise ArithmeticError("local top boundary injection failed")
            raise ArithmeticError("chosen secondary associator is nonzero")
    # A carrier-supported degree-three map has no available tensor degree:
    # for input dimension n<=2, n+3>2n.  Do not invent a tertiary filler.
    tertiary = {tau: {} for tau in omega}
    return {"pairs": pairs, "left": left, "right": right, "associator": omega,
            "three_stage_primary_residual": left_R, "tertiary": tertiary,
            "common_carrier_signed_entries_checked": support_entries}


@lru_cache(None)
def _coherence(*parameters):
    return coherence(_tower(*parameters))


def fixture(mode="three-stage-associator", width=3, height=4, first_x=2, first_y=1,
            second_x=1, second_y=None, third_x=2, third_y=1):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("unknown literal secondary cover profile")
    if second_y is None:
        second_y = 1 if mode == "identity-stage-control" else 2
    values = (width, height, first_x, first_y, second_x, second_y, third_x, third_y)
    for value in values[:2]:
        torus.integer(value, 3, 4)
    for value in values[2:]:
        torus.integer(value, 1, 2)
    if mode == "identity-stage-control" and not any(values[i:i+2] == (1, 1) for i in (2, 4, 6)):
        raise ValueError("identity profile requires an actual identity covering stage")
    geometry = _tower(*values)
    models = [geometry[name]["target"] for name in ("f", "g", "h")]+[geometry["h"]["source"]]
    p, q = (1, 2) if mode == "signed-sheet-coherence" else (2, 2)
    return {"schema": SCHEMA, "baseline": BASELINE, "foundation": FOUNDATION,
            "receiver": OUTPUT_INTERFACE, "mode": mode, **dict(zip(PARAMETERS, values)),
            "coefficient": "Z", "p": p, "q": q,
            "carrier_models": deepcopy(models),
            "cochain_a": [(7*i+3) % 13-6 for i in range(len(torus.cells(models[0])[p]))],
            "cochain_b": [(5*i+2) % 11-5 for i in range(len(torus.cells(models[-1])[q]))],
            "orientation": "all-four-carriers-dx-wedge-dy",
            "cover_rule": "independent-row-major-meshes-and-actual-lattice-inclusions",
            "sheet_rule": "signed-unique-compatible-simplex-lifts-no-cross-sheet-fabrication",
            "primary_rule": "Theory339-recursive-least-target-image-cone-retain-R",
            "secondary_rule": "Theory339-J=left-simplex-cone-R-at-least-base-vertex",
            "associator_rule": "J(f,gh)+A_fJ(g,h)-J(fg,h)-B_hJ(f,g)",
            "tertiary_rule": "zero-on-actual-simplex-product-carrier-no-global-H4-inference",
            "authority": "unrestricted native written proof plus bounded exact companion",
            "automatic_promotions": 0}


def analyze(packet):
    torus.literal(packet)
    if type(packet) is not dict:
        raise ValueError("literal secondary cover packet required")
    parameters = tuple(packet.get(name) for name in PARAMETERS)
    expected = fixture(packet.get("mode"), *parameters)
    variable = {"p", "q", "cochain_a", "cochain_b"}
    if set(packet) != set(expected) or any(packet[name] != value for name, value in expected.items() if name not in variable):
        raise ValueError("changed actual carrier, sheet, coefficient, choice, convention or authority")
    packet = deepcopy(packet)
    p, q = (torus.integer(packet[name], 0, 2) for name in ("p", "q"))
    base, source = packet["carrier_models"][0], packet["carrier_models"][-1]
    for name, model, degree in (("cochain_a", base, p), ("cochain_b", source, q)):
        if type(packet[name]) is not list or len(packet[name]) != len(torus.cells(model)[degree]):
            raise ValueError("one literal integral value per actual graded cell required")
        for value in packet[name]:
            torus.integer(value, -64, 64)
    geometry, maps = _tower(*parameters), _coherence(*parameters)
    a, b = packet["cochain_a"], packet["cochain_b"]
    pair = lambda columns, shift: primary.cochain_pair(columns, base, p, a, q, b, source, shift)
    dimensions = [[geometry[name]["target_width"], geometry[name]["target_height"]] for name in ("f", "g", "h")]
    dimensions.append([geometry["h"]["source_width"], geometry["h"]["source_height"]])
    identity_stages = [name for name in ("f", "g", "h") if geometry[name]["degree"] == 1]
    result = {"interface": OUTPUT_INTERFACE, "profile": packet["mode"], "degrees": [p, q],
              "actual_carrier_dimensions": dimensions,
              "cover_degrees": {name: geometry[name]["degree"] for name in geometry},
              "signed_cover_maps": {name: {"projection_sha256": digest(cover["projection_columns"]),
                   "transfer_sha256": digest(cover["transfer_columns"]), "sheet_receipts_sha256": digest(cover["sheet_receipts"])}
                   for name, cover in geometry.items()},
              "retained_pairwise_primary_and_secondary": {name: {"R": primary.map_summary(data["residual"]),
                   "J": primary.map_summary(data["secondary"])} for name, data in maps["pairs"].items()},
              "secondary_comparison": {"left": primary.map_summary(maps["left"]),
                   "right": primary.map_summary(maps["right"]), "associator": primary.map_summary(maps["associator"]),
                   "left_values": pair(maps["left"], 2), "right_values": pair(maps["right"], 2),
                   "associator_values": pair(maps["associator"], 2), "chosen_J_associator_strict": True,
                   "common_carrier_signed_entries_checked": maps["common_carrier_signed_entries_checked"],
                   "proof_receiver": "actual-tau-times-full-composite-simplex-lift",
                   "local_degree_four_boundary_injective": True, "global_torus_H4_used": False},
              "three_stage_primary_residual": {**primary.map_summary(maps["three_stage_primary_residual"]),
                   "values": pair(maps["three_stage_primary_residual"], 1),
                   "primary_strict": not any(maps["three_stage_primary_residual"].values())},
              "third_degree_residual": {"degree": 3, "map": primary.map_summary(maps["tertiary"]),
                   "values": pair(maps["tertiary"], 3), "carrier_available": False,
                   "reason": "input-n-plus-three-exceeds-actual-product-simplex-dimension-two-n",
                   "associator_to_fill": "exactly-zero-not-discarded"},
              "identity_stages": identity_stages, "strict_signed_chain_and_sheet_composition": True,
              "authority": "unrestricted native written proof; bounded exact companion; independent reconstruction separate",
              "formally_verified": False, "arbitrary_cover_or_all_subgroup_receiver": False,
              "standing_hard_gate_discharged": False, "automatic_promotions": 0}
    return {"accepted": True, "analysis": {"input": packet, "result": result},
            "standing_hard_gate_discharged": False, "automatic_promotions": 0}


receive_packet = analyze
execute = analyze


def certificate():
    controls = []
    for parameters in ((3, 4, 2, 1, 1, 2, 2, 1), (4, 3, 1, 2, 2, 1, 1, 2),
                       (3, 3, 2, 1, 2, 1, 1, 2), (3, 4, 1, 1, 2, 1, 1, 2),
                       (3, 4, 2, 1, 1, 1, 1, 2), (3, 4, 2, 1, 1, 2, 1, 1),
                       (3, 3, 1, 1, 1, 1, 1, 1)):
        result = analyze(fixture("three-stage-associator", *parameters))["analysis"]["result"]
        controls.append({"parameters": list(parameters),
                         "R": result["three_stage_primary_residual"],
                         "left": result["secondary_comparison"]["left"],
                         "right": result["secondary_comparison"]["right"],
                         "associator": result["secondary_comparison"]["associator"],
                         "identity_stages": result["identity_stages"]})
    return {"schema": "Theory340NativeSecondaryCoverEvidence-v1", "baseline": BASELINE,
            "foundation": FOUNDATION, "blind_sha256": BLIND_SHA256,
            "mode_summaries": {mode: analyze(fixture(mode))["analysis"]["result"] for mode in MODES},
            "tower_controls": controls,
            "bounds": {"each_base_axis": [3, 4], "each_stage_sheet_axis": [1, 2],
                       "entered_degrees": [0, 2], "entered_cell_values": [-64, 64]},
            "proof_authority": "all-parameter native written proof separate from bounded literal execution",
            "automatic_promotions": 0}


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(analyze(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
