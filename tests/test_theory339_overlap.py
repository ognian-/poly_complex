"""Independent AW, total-boundary, differential-input and tower attacks."""
from copy import deepcopy
from itertools import permutations, product
import json
import random
import unittest

import theory334_overlap as torus
import theory337_overlap as signed
import theory338_overlap as parent
import theory339_overlap as h


def combine(*terms):
    out = {}
    for chain, scalar in terms:
        for pair, value in chain.items():
            out[pair] = out.get(pair, 0)+scalar*value
    return {pair: value for pair, value in out.items() if value}


def boundary(chain):
    out = {}
    for (a, b), value in chain.items():
        if len(a) > 1:
            for i in range(len(a)):
                pair = (a[:i]+a[i+1:], b)
                out[pair] = out.get(pair, 0)+(-1)**i*value
        if len(b) > 1:
            for i in range(len(b)):
                pair = (a, b[:i]+b[i+1:])
                out[pair] = out.get(pair, 0)+(-1)**(len(a)-1+i)*value
    return combine((out, 1))


def sign(sequence):
    return -1 if sum(u > v for i, u in enumerate(sequence) for v in sequence[i+1:]) % 2 else 1


def aw(simplex, order=None):
    order = simplex if order is None else order
    out = {}
    for i in range(len(order)):
        a, b = order[:i+1], order[i:]
        pair = (tuple(sorted(a)), tuple(sorted(b)))
        out[pair] = out.get(pair, 0)+sign(order)*sign(a)*sign(b)
    return combine((out, 1))


def delta(model, degree, cochain):
    if degree == 2:
        return []
    levels = torus.cells(model)
    table = dict(zip(levels[degree], cochain))
    return [sum((-1)**i*table[cell[:i]+cell[i+1:]] for i in range(len(cell)))
            for cell in levels[degree+1]]


def cup(model, p, a, q, b):
    if p+q > 2:
        return []
    aa, bb = (dict(zip(torus.cells(model)[d], values)) for d, values in ((p, a), (q, b)))
    return [aa[cell[:p+1]]*bb[cell[p:]] for cell in torus.cells(model)[p+q]]


def pull(columns, values):
    return [sum(value*values[index] for index, value in column) for column in columns]


def independent_transfer(geometry, degree):
    """Enumerate target integer lifts rather than invert source-cell maps."""
    source, target = geometry["source"], geometry["target"]
    width, height = geometry["target_width"], geometry["target_height"]
    sw, sh = geometry["source_width"], geometry["source_height"]
    cells = torus.cells(source)[degree]
    index = {cell: i for i, cell in enumerate(cells)}
    columns = []
    for cell in torus.cells(target)[degree]:
        if degree == 0:
            lifts = [target["vertices_grid"][cell[0]]]
        elif degree == 1:
            edge = next(edge for edge in target["edges"] if tuple(edge["vertices"]) == cell)
            first = target["vertices_grid"][cell[0]]
            lifts = [first, [x+d for x, d in zip(first, edge["lift_displacement_grid"])]]
        else:
            lifts = next(t["ordered_lifted_grid"] for t in target["triangles"] if tuple(t["vertices"]) == cell)
        column = []
        for j in range(geometry["sheets_y"]):
            for i in range(geometry["sheets_x"]):
                vertices = [((y+j*height) % sh)*sw+(x+i*width) % sw for x, y in lifts]
                column.append([index[tuple(sorted(vertices))], sign(vertices)])
        columns.append(sorted(column))
    return columns


def evaluate_map(columns, model, p, a, q, b, source, shift):
    degree = p+q-shift
    if not 0 <= degree <= 2:
        return []
    if not 0 <= p <= 2 or not 0 <= q <= 2:
        return [0]*len(torus.cells(model)[degree])
    aa, bb = dict(zip(torus.cells(model)[p], a)), dict(zip(torus.cells(source)[q], b))
    return [sum(coefficient*aa.get(left, 0)*bb.get(right, 0)
                for (left, right), coefficient in columns[cell].items()) for cell in torus.cells(model)[degree]]


class NativeGradedCover(unittest.TestCase):
    def test_all_local_signed_permutations_and_explicit_triangle_table(self):
        table = {
            (0, 1, 2): {},
            (0, 2, 1): {((0, 1, 2), (1, 2)): 1},
            (1, 0, 2): {((0, 1), (0, 1, 2)): -1},
            (1, 2, 0): {((0, 2), (0, 1, 2)): -1, ((0, 1, 2), (1, 2)): 1},
            (2, 0, 1): {((0, 1), (0, 1, 2)): -1, ((0, 1, 2), (0, 2)): 1},
            (2, 1, 0): {((0, 2), (0, 1, 2)): -1, ((0, 1, 2), (1, 2)): 1, ((0, 1, 2), (0, 1)): 1},
        }
        for image, expected in table.items():
            simplex = (0, 1, 2)
            result = h.order_homotopy(simplex, image)
            self.assertEqual(result, expected)
            previous = combine(*[(h.order_homotopy(simplex[:i]+simplex[i+1:], image), (-1)**i) for i in range(3)])
            induced_order = tuple(sorted(simplex, key=lambda v: image[v]))
            self.assertEqual(combine((boundary(result), 1), (previous, 1)),
                             combine((aw(simplex), 1), (aw(simplex, induced_order), -1)))
        self.assertEqual(h.order_homotopy((0, 1), (1, 0)), {((0, 1), (0, 1)): -1})
        self.assertEqual(h.order_homotopy((0, 1), (0, 1)), {})

    def test_tensor_contraction_on_every_triangle_face_pair(self):
        faces = [(0,), (1,), (2,), (0, 1), (0, 2), (1, 2), (0, 1, 2)]
        for anchor in range(3):
            for left, right in product(faces, repeat=2):
                entered = {(left, right): 1}
                result = combine((boundary(h.tensor_cone(entered, anchor, anchor)), 1),
                                 (h.tensor_cone(boundary(entered), anchor, anchor), 1))
                expected = combine((entered, 1), ({((anchor,), (anchor,)): 1}, -1)) if len(left) == len(right) == 1 else entered
                self.assertEqual(result, expected)

    def test_all_nine_degrees_and_arbitrary_nonclosed_inputs_independent_AW(self):
        rng = random.Random(339)
        for args in ((3, 4, 2, 1, 1, 2), (4, 3, 1, 2, 2, 1), (3, 3, 1, 1, 1, 1)):
            geometry = parent.tower(*args)["composite"]
            source, target = geometry["source"], geometry["target"]
            maps = h.cover_homotopy(geometry)
            transfers = [independent_transfer(geometry, degree) for degree in range(3)]
            self.assertEqual(transfers, geometry["transfer_columns"])
            for p, q in product(range(3), repeat=2):
                a = [rng.randrange(-5, 6) for _ in torus.cells(target)[p]]
                b = [rng.randrange(-5, 6) for _ in torus.cells(source)[q]]
                result = h.cochain_comparison(geometry, maps, p, a, q, b)
                if p+q <= 2:
                    left = pull(transfers[p+q], cup(source, p, pull(geometry["projection_columns"][p], a), q, b))
                    right = cup(target, p, a, q, pull(transfers[q], b))
                    self.assertEqual(result["defect"], [u-v for u, v in zip(left, right)])
                K = evaluate_map(maps["columns"], target, p, a, q, b, source, 1)
                dK = delta(target, p+q-1, K) if 0 <= p+q-1 <= 2 else [0]*len(result["defect"])
                first = evaluate_map(maps["columns"], target, p+1, delta(target, p, a), q, b, source, 1)
                second = evaluate_map(maps["columns"], target, p, a, q+1, delta(source, q, b), source, 1)
                self.assertEqual([u+v+(-1)**p*w for u, v, w in zip(dK, first, second)], result["defect"])

    def test_default_nonclosed_differential_terms_are_both_necessary(self):
        result = h.analyze(h.fixture())["analysis"]["result"]["graded_projection"]
        self.assertTrue(any(result["K_da_b"]))
        self.assertTrue(any(result["K_a_db"]))
        self.assertNotEqual(result["dK"], result["defect"])
        self.assertNotEqual([u+v for u, v in zip(result["dK"], result["K_da_b"])], result["defect"])
        self.assertNotEqual([u-v for u, v in zip(result["dK"], result["K_a_db"])], result["defect"])

    def test_parent_canonical_edge_filler_is_preserved_closed_and_nonclosed(self):
        for mode in ("graded-projection", "closed11-compatibility"):
            packet = h.fixture(mode)
            result = h.analyze(packet)["analysis"]["result"]
            geometry = parent.tower()["composite"]
            self.assertEqual(result["graded_projection"]["K"], parent.local_filler(geometry, packet["cochain_a"], packet["cochain_b"]))
            self.assertTrue(result["canonical_parent_11_filler_preserved"])
            self.assertFalse(any(result["secondary_tower"]["residual_values"]))
        result = h.analyze(h.fixture("closed11-compatibility"))["analysis"]["result"]["graded_projection"]
        self.assertEqual(result["dK"], result["defect"])

    def test_actual_default_secondary_column_is_nonzero_and_has_one_native_primitive(self):
        maps = h.tower_homotopy(parent.tower())
        tau, sigma = (0, 2, 11), (20, 26, 27)
        primitive = {(tau, sigma): 1}
        self.assertEqual({cell: values for cell, values in maps["secondary"].items() if values}, {tau: primitive})
        self.assertEqual({cell: values for cell, values in maps["residual"].items() if values}, {tau: boundary(primitive)})
        self.assertEqual(len(maps["residual"][tau]), 6)
        result = h.analyze(h.fixture("secondary-tower"))["analysis"]["result"]["secondary_tower"]
        self.assertFalse(result["strict_in_all_native_degrees"])
        self.assertEqual(result["residual_values"], [0]*23+[8])
        self.assertEqual(result["S_da_b"], result["residual_values"])
        self.assertEqual(result["J"]["signed_entries"], 1)

    def test_secondary_identity_all_nine_degrees_and_identity_stage_hostiles(self):
        for args in ((3, 4, 2, 1, 1, 2), (4, 3, 1, 2, 2, 1), (3, 3, 1, 1, 1, 1), (3, 4, 2, 1, 1, 1)):
            for p, q in product(range(3), repeat=2):
                packet = h.fixture("graded-projection", *args)
                packet["p"], packet["q"] = p, q
                packet["cochain_a"] = [i % 7-3 for i in range(len(torus.cells(packet["base_model"])[p]))]
                packet["cochain_b"] = [i % 9-4 for i in range(len(torus.cells(packet["source_model"])[q]))]
                result = h.analyze(packet)["analysis"]["result"]
                self.assertTrue(result["secondary_tower"]["dJ_minus_Jd_equals_R"])
                if args[-2:] == (1, 1):
                    self.assertTrue(result["secondary_tower"]["strict_in_all_native_degrees"])

    def test_unsigned_AW_and_wrong_Koszul_sign_fail_exact_local_checks(self):
        simplex, image = (0, 1, 2), (2, 0, 1)
        result = h.order_homotopy(simplex, image)
        previous = combine(*[(h.order_homotopy(simplex[:i]+simplex[i+1:], image), (-1)**i) for i in range(3)])
        order = tuple(sorted(simplex, key=lambda v: image[v]))
        unsigned = {(tuple(sorted(order[:i+1])), tuple(sorted(order[i:]))): 1 for i in range(3)}
        self.assertNotEqual(combine((boundary(result), 1), (previous, 1)), combine((aw(simplex), 1), (unsigned, -1)))
        comp = h.analyze(h.fixture())["analysis"]["result"]["graded_projection"]
        self.assertNotEqual([u+v+w for u, v, w in zip(comp["dK"], comp["K_da_b"], comp["K_a_db"])], comp["defect"])

    def test_post_native_source_AW_nonsymmetry_and_Cech_restriction_pilot(self):
        # Inspected Dold-Kan remark: AW is not symmetric. Reconstruct only
        # this ordinary integral edge witness, not the source's THH package.
        edge = (0, 1)
        first = aw(edge)
        flipped = {(b, a): coefficient for (a, b), coefficient in first.items()}
        self.assertNotEqual(first, flipped)
        self.assertEqual(combine((first, 1), (flipped, -1)), boundary({(edge, edge): -1}))
        # Inspected Cech DG formula, A=Z, a1=a2=1: all localization
        # restrictions are identities. Front/back multiplication still differs.
        f, e = [1, 0], 1
        self.assertEqual(f[0]*e, 1)
        self.assertEqual(e*f[1], 0)
        self.assertNotEqual(f[0]*e, e*f[1])
        # On this normalized edge complex d(fg)=(df)g+f(dg).
        for f0, f1, g0, g1 in product(range(-1, 2), repeat=4):
            self.assertEqual(f1*g1-f0*g0, (f1-f0)*g1+f0*(g1-g0))

    def test_post_native_source_discrete_coend_Fubini_only(self):
        # Exact discrete-category shadow of the inspected subdivision proof.
        # No homotopy/cofibrant or spectra conclusion is inferred from sets.
        G = {"a": 0, "b": 0, "c": 1}
        Z = {"a": (2, 3), "b": (5,), "c": (7, 8)}
        X = {0: (11, 12), 1: (13,)}
        Y = {c: [(d, z) for d in G if G[d] == c for z in Z[d]] for c in X}
        left = {(c, d, z, x) for c in X for d, z in Y[c] for x in X[c]}
        right = {(d, z, x) for d in G for z in Z[d] for x in X[G[d]]}
        forward = {(d, z, x) for c, d, z, x in left}
        inverse = {(G[d], d, z, x) for d, z, x in right}
        self.assertEqual(forward, right)
        self.assertEqual(inverse, left)
        self.assertEqual(len(left), 8)

    def test_literal_guards_unknown_fields_mesh_signs_degrees_and_closed_profile(self):
        for field, value in (("p", True), ("q", 3), ("width", 2), ("upper_x", 3),
                             ("coefficient", "Q"), ("homotopy_rule", "strict-raw-AW"),
                             ("secondary_rule", "erase-residual"), ("automatic_promotions", 1)):
            packet = h.fixture()
            packet[field] = value
            with self.assertRaises(ValueError):
                h.analyze(packet)
        for mutate in (lambda p: p["source_model"]["triangles"][0].__setitem__("orientation", -1),
                       lambda p: p["intermediate_model"]["edges"][0]["winding"].__setitem__(0, 7),
                       lambda p: p["cochain_b"].__setitem__(0, 65),
                       lambda p: p.__setitem__("claimed_A_infinity_functor", 1)):
            packet = h.fixture()
            mutate(packet)
            with self.assertRaises(ValueError):
                h.analyze(packet)
        packet = h.fixture("closed11-compatibility")
        packet["cochain_a"][0] += 1
        with self.assertRaises(ValueError):
            h.analyze(packet)

    def test_json_roundtrip_alias_guards_modes_and_compact_reconstructible_certificate(self):
        for mode in h.MODES:
            packet = h.fixture(mode)
            frozen = deepcopy(packet)
            output = h.receive_packet(json.loads(json.dumps(packet)))
            output["analysis"]["input"]["base_model"]["vertices_grid"][0][0] += 1
            self.assertEqual(packet, frozen)
            self.assertLess(len(json.dumps(output["analysis"]["result"])), 12000)
        certificate = h.certificate()
        self.assertEqual(set(certificate["mode_summaries"]), set(h.MODES))
        self.assertEqual(certificate["local_edge_and_triangle_order_permutations_checked"], 8)
        self.assertEqual(certificate["automatic_promotions"], 0)
        self.assertLess(len(json.dumps(certificate)), 22000)


if __name__ == "__main__":
    unittest.main()
