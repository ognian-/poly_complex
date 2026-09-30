"""Independent signs, integer simplex lifts, local carriers and Hom equations."""
from copy import deepcopy
from itertools import product
import json
import unittest

import theory334_overlap as torus
import theory339_overlap as primary
import theory340_overlap as native


def add(*terms):
    result = {}
    for chain, scalar in terms:
        for pair, value in chain.items():
            result[pair] = result.get(pair, 0)+scalar*value
    return {pair: value for pair, value in result.items() if value}


def sign(sequence):
    inversions = sum(a > b for i, a in enumerate(sequence) for b in sequence[i+1:])
    return -1 if inversions % 2 else 1


def boundary(chain):
    result = {}
    for (left, right), value in chain.items():
        for axis, face in enumerate((left, right)):
            if len(face) == 1:
                continue
            for i in range(len(face)):
                pair = (left[:i]+left[i+1:], right) if axis == 0 else (left, right[:i]+right[i+1:])
                coefficient = (-1)**(i+(len(left)-1 if axis else 0))*value
                result[pair] = result.get(pair, 0)+coefficient
    return add((result, 1))


def cone(chain, a, b):
    result = {}
    for (left, right), value in chain.items():
        if a not in left:
            pair = (tuple(sorted((a,)+left)), right)
            result[pair] = result.get(pair, 0)+sign((a,)+left)*value
        if len(left) == 1 and b not in right:
            pair = ((a,), tuple(sorted((b,)+right)))
            result[pair] = result.get(pair, 0)+sign((b,)+right)*value
    return add((result, 1))


def aw(cell, order):
    result = {}
    for i in range(len(order)):
        left, right = order[:i+1], order[i:]
        pair = (tuple(sorted(left)), tuple(sorted(right)))
        result[pair] = result.get(pair, 0)+sign(order)*sign(left)*sign(right)
    return add((result, 1))


def local_H(cell, images):
    if len(cell) == 1:
        return {}
    ordered = tuple(sorted(cell, key=images.__getitem__))
    face_term = add(*[(local_H(cell[:i]+cell[i+1:], images), (-1)**i) for i in range(len(cell))])
    cycle = add((aw(cell, cell), 1), (aw(cell, ordered), -1), (face_term, -1))
    return cone(cycle, ordered[0], ordered[0])


def images(geometry):
    width, height = geometry["target_width"], geometry["target_height"]
    return [(y % height)*width+x % width for x, y in geometry["source"]["vertices_grid"]]


def actual_lifts(geometry, cell):
    """Enumerate integer lifts from target geometry, not inverse source maps."""
    target = geometry["target"]
    if len(cell) == 1:
        lifted = [target["vertices_grid"][cell[0]]]
    elif len(cell) == 2:
        edge = next(edge for edge in target["edges"] if tuple(edge["vertices"]) == cell)
        a = target["vertices_grid"][cell[0]]
        lifted = [a, [x+d for x, d in zip(a, edge["lift_displacement_grid"])]]
    else:
        lifted = next(triangle["ordered_lifted_grid"] for triangle in target["triangles"]
                      if tuple(triangle["vertices"]) == cell)
    width, height = geometry["target_width"], geometry["target_height"]
    sw, sh = geometry["source_width"], geometry["source_height"]
    result = []
    for j, i in product(range(geometry["sheets_y"]), range(geometry["sheets_x"])):
        entered = tuple(((y+j*height) % sh)*sw+(x+i*width) % sw for x, y in lifted)
        result.append((tuple(sorted(entered)), sign(entered)))
    return result


def map_first(chain, geometry):
    table = images(geometry)
    result = {}
    for (left, right), value in chain.items():
        entered = tuple(table[v] for v in left)
        pair = (tuple(sorted(entered)), right)
        result[pair] = result.get(pair, 0)+sign(entered)*value
    return add((result, 1))


def A(columns, geometry):
    return {cell: add(*[(map_first(columns[lift], geometry), coefficient)
                       for lift, coefficient in actual_lifts(geometry, cell)])
            for level in torus.cells(geometry["target"]) for cell in level}


def B(columns, geometry):
    result = {}
    for cell, column in columns.items():
        terms = []
        for (left, right), value in column.items():
            terms += [({(left, lift): value*coefficient}, 1)
                      for lift, coefficient in actual_lifts(geometry, right)]
        result[cell] = add(*terms)
    return result


def L(geometry):
    table = images(geometry)
    return {cell: add(*[(map_first(local_H(lift, table), geometry), coefficient)
                       for lift, coefficient in actual_lifts(geometry, cell)])
            for level in torus.cells(geometry["target"]) for cell in level}


def sum_columns(*terms):
    return {cell: add(*[(columns[cell], coefficient) for columns, coefficient in terms])
            for cell in terms[0][0]}


def RJ(left, right, composite):
    residual = sum_columns((L(composite), 1), (A(L(right), left), -1), (B(L(left), right), -1))
    secondary = {cell: cone(column, cell[0], 0) if len(cell) == 3 else {}
                 for cell, column in residual.items()}
    return residual, secondary


def input_boundary(columns, cell):
    return add(*[(columns[cell[:i]+cell[i+1:]], (-1)**i) for i in range(len(cell))]) if len(cell) > 1 else {}


def hom_boundary(columns, degree):
    return {cell: add((boundary(column), 1), (input_boundary(columns, cell), -(-1)**degree))
            for cell, column in columns.items()}


def coboundary(model, degree, values):
    if degree == 2:
        return []
    table = dict(zip(torus.cells(model)[degree], values))
    return [sum((-1)**i*table[cell[:i]+cell[i+1:]] for i in range(len(cell)))
            for cell in torus.cells(model)[degree+1]]


def pair(columns, base, p, a, q, b, source, shift):
    n = p+q-shift
    if n not in (0, 1, 2):
        return []
    if p not in (0, 1, 2) or q not in (0, 1, 2):
        return [0]*len(torus.cells(base)[n])
    aa, bb = dict(zip(torus.cells(base)[p], a)), dict(zip(torus.cells(source)[q], b))
    return [sum(value*aa.get(left, 0)*bb.get(right, 0) for (left, right), value in columns[cell].items())
            for cell in torus.cells(base)[n]]


class NativeSecondaryCover(unittest.TestCase):
    def test_actual_signed_transfers_reconstructed_from_target_integer_lifts(self):
        for parameters in ((3, 4, 2, 1, 1, 2, 2, 1), (4, 3, 1, 2, 2, 1, 1, 2)):
            for geometry in native.tower(*parameters).values():
                source = torus.cells(geometry["source"])
                negative = 0
                for degree, level in enumerate(torus.cells(geometry["target"])):
                    indices = {cell: i for i, cell in enumerate(source[degree])}
                    columns = [sorted([indices[cell], coefficient] for cell, coefficient in actual_lifts(geometry, tau))
                               for tau in level]
                    self.assertEqual(columns, geometry["transfer_columns"][degree])
                    negative += sum(coefficient < 0 for column in columns for _, coefficient in column)
                if geometry["degree"] > 1:
                    self.assertGreater(negative, 0)

    def test_independently_reconstructed_four_R_J_and_both_secondary_composites(self):
        for parameters in ((3, 4, 2, 1, 1, 2, 2, 1), (4, 3, 1, 2, 2, 1, 1, 2)):
            geometry = native.tower(*parameters)
            maps = native.coherence(geometry)
            independent = {}
            for name, f, g, fg in (("f_g", "f", "g", "fg"), ("g_h", "g", "h", "gh"),
                                   ("f_gh", "f", "gh", "fgh"), ("fg_h", "fg", "h", "fgh")):
                R, J = RJ(geometry[f], geometry[g], geometry[fg])
                independent[name] = (R, J)
                self.assertEqual(R, maps["pairs"][name]["residual"])
                self.assertEqual(J, maps["pairs"][name]["secondary"])
                self.assertEqual(hom_boundary(J, 2), R)
                self.assertFalse(any(hom_boundary(R, 1).values()))
            left = sum_columns((independent["f_gh"][1], 1), (A(independent["g_h"][1], geometry["f"]), 1))
            right = sum_columns((independent["fg_h"][1], 1), (B(independent["f_g"][1], geometry["h"]), 1))
            self.assertEqual(left, right)
            self.assertEqual(left, maps["left"])
            self.assertEqual(right, maps["right"])

    def test_nonzero_default_primary_residual_not_erased_by_secondary_strictness(self):
        maps = native.coherence(native.tower())
        self.assertEqual(sum(len(v) for v in maps["three_stage_primary_residual"].values()), 18)
        self.assertEqual(sum(bool(v) for v in maps["three_stage_primary_residual"].values()), 2)
        self.assertEqual(sum(len(v) for v in maps["left"].values()), 3)
        self.assertFalse(any(maps["associator"].values()))
        self.assertEqual(hom_boundary(maps["left"], 2), maps["three_stage_primary_residual"])
        self.assertTrue(any(native.analyze(native.fixture("signed-sheet-coherence"))["analysis"]["result"]
                            ["three_stage_primary_residual"]["values"]))

    def test_local_top_injection_and_global_H4_hostile_are_different_receivers(self):
        tau, sigma = (0, 1, 2), (10, 11, 12)
        top = {(tau, sigma): 7}
        db = boundary(top)
        self.assertEqual(len(db), 6)
        self.assertEqual({pair: value for pair, value in db.items() if len(pair[0]) == 2},
                         {((1, 2), sigma): 7, ((0, 2), sigma): -7, ((0, 1), sigma): 7})
        # Global torus product DOES have a nonzero top cycle.  It is not
        # confined to one tau x sigma, so it cannot justify local strictness.
        model = native.tower(3, 3, 1, 1, 1, 1, 1, 1)["fgh"]["target"]
        triangles = torus.cells(model)[2]
        fundamental = dict(zip(triangles, model["fundamental_chain"]))
        global_top = {(left, right): a*b for left, a in fundamental.items() for right, b in fundamental.items()}
        self.assertTrue(global_top)
        self.assertFalse(boundary(global_top))
        self.assertGreater(len(global_top), 1)

    def test_common_carrier_has_no_cross_sheet_secondary_or_tertiary_cell(self):
        geometry = native.tower()
        maps = native.coherence(geometry)
        for level in torus.cells(geometry["fgh"]["target"]):
            for tau in level:
                lifts = {sigma for sigma, _ in actual_lifts(geometry["fgh"], tau)}
                for name in ("left", "right"):
                    for left, right in maps[name][tau]:
                        self.assertEqual(left, tau)
                        self.assertIn(right, lifts)
                        self.assertEqual(len(tau), 3)
                self.assertFalse(maps["tertiary"][tau])
                self.assertGreater((len(tau)-1)+3, 2*(len(tau)-1))

    def test_associator_signs_and_omitted_sheet_transport_are_hostile(self):
        geometry = native.tower()
        maps = native.coherence(geometry)
        wrong_sign = sum_columns((maps["left"], 1), (maps["right"], 1))
        self.assertTrue(any(wrong_sign.values()))
        self.assertTrue(any(hom_boundary(wrong_sign, 2).values()))
        no_upper_transport = sum_columns((maps["pairs"]["fg_h"]["secondary"], 1),
                                         (maps["pairs"]["f_g"]["secondary"], 1))
        self.assertNotEqual(no_upper_transport, maps["right"])
        self.assertNotEqual(hom_boundary(no_upper_transport, 2), maps["three_stage_primary_residual"])

    def test_identity_first_middle_last_and_all_identity_stages(self):
        for parameters, stage in (((3, 4, 1, 1, 2, 1, 1, 2), "f"),
                                  ((3, 4, 2, 1, 1, 1, 1, 2), "g"),
                                  ((3, 4, 2, 1, 1, 2, 1, 1), "h"),
                                  ((3, 3, 1, 1, 1, 1, 1, 1), "f")):
            geometry = native.tower(*parameters)
            maps = native.coherence(geometry)
            self.assertEqual(geometry[stage]["degree"], 1)
            self.assertFalse(any(L(geometry[stage]).values()))
            self.assertEqual(maps["left"], maps["right"])
            for name in ({"f": ("f_g", "f_gh"), "g": ("f_g", "g_h"), "h": ("g_h", "fg_h")}[stage]):
                self.assertFalse(any(maps["pairs"][name]["residual"].values()))
                self.assertFalse(any(maps["pairs"][name]["secondary"].values()))
            result = native.analyze(native.fixture("identity-stage-control", *parameters))["analysis"]["result"]
            self.assertIn(stage, result["identity_stages"])

    def test_all_nine_cochain_degrees_and_secondary_differential_signs(self):
        geometry = native.tower()
        maps = native.coherence(geometry)
        base, source = geometry["fgh"]["target"], geometry["fgh"]["source"]
        for p, q in product(range(3), repeat=2):
            packet = native.fixture()
            packet["p"], packet["q"] = p, q
            a = packet["cochain_a"] = [i % 7-3 for i in range(len(torus.cells(base)[p]))]
            b = packet["cochain_b"] = [i % 9-4 for i in range(len(torus.cells(source)[q]))]
            result = native.analyze(packet)["analysis"]["result"]
            secondary = pair(maps["left"], base, p, a, q, b, source, 2)
            self.assertEqual(result["secondary_comparison"]["left_values"], secondary)
            self.assertEqual(result["secondary_comparison"]["right_values"], secondary)
            residual = pair(maps["three_stage_primary_residual"], base, p, a, q, b, source, 1)
            first = pair(maps["left"], base, p+1, coboundary(base, p, a), q, b, source, 2)
            second = pair(maps["left"], base, p, a, q+1, coboundary(source, q, b), source, 2)
            dS = coboundary(base, p+q-2, secondary) if p+q-2 in (0, 1, 2) else [0]*len(residual)
            self.assertEqual([u+(-1)**p*v-w for u, v, w in zip(first, second, dS)], residual)

    def test_literal_guards_models_bounds_conventions_and_unknown_claims(self):
        for field, value in (("p", True), ("q", 2.0), ("first_x", 3), ("width", 2),
                             ("coefficient", "Q"), ("automatic_promotions", 1),
                             ("tertiary_rule", "global-H4-is-zero"), ("associator_rule", "erase-R"),
                             ("all_subgroup_Mackey", 1)):
            packet = native.fixture()
            packet[field] = value
            with self.assertRaises(ValueError):
                native.analyze(packet)
        for mutate in (lambda p: p["carrier_models"][2]["triangles"][0].__setitem__("orientation", -1),
                       lambda p: p["carrier_models"][1]["edges"][0]["winding"].__setitem__(0, 17),
                       lambda p: p["cochain_a"].__setitem__(0, 65)):
            packet = native.fixture()
            mutate(packet)
            with self.assertRaises(ValueError):
                native.analyze(packet)
        with self.assertRaises(ValueError):
            native.fixture("identity-stage-control", 3, 4, 2, 1, 1, 2, 2, 1)
        # Guard before the cached constructor so bool/int key equality cannot
        # bypass the unrestricted public constructor's exact integer guard.
        native.tower(3, 3, 1, 1, 1, 1, 1, 1)
        with self.assertRaises(ValueError):
            native.tower(3, 3, True, 1, 1, 1, 1, 1)

    def test_JSON_roundtrip_caller_aliases_modes_and_compact_certificate(self):
        for mode in native.MODES:
            packet = native.fixture(mode)
            before = deepcopy(packet)
            output = native.receive_packet(json.loads(json.dumps(packet)))
            output["analysis"]["input"]["carrier_models"][0]["vertices_grid"][0][0] += 9
            self.assertEqual(packet, before)
            self.assertEqual(native.fixture(mode), before)
            self.assertLess(len(json.dumps(output["analysis"]["result"])), 15000)
        certificate = native.certificate()
        self.assertEqual(set(certificate["mode_summaries"]), set(native.MODES))
        self.assertEqual(certificate["automatic_promotions"], 0)
        self.assertLess(len(json.dumps(certificate)), 42000)


if __name__ == "__main__":
    unittest.main()
