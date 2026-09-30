"""Independent target-lift tower reconstruction and signed AW/gauge attacks."""
from copy import deepcopy
from fractions import Fraction
from itertools import product
import json
import unittest

import theory334_overlap as torus
import theory337_overlap as old
import theory338_overlap as h


def sign(vertices):
    return -1 if sum(u > v for i, u in enumerate(vertices) for v in vertices[i+1:]) % 2 else 1


def apply(columns, chain, count):
    result = [0]*count
    for value, column in zip(chain, columns):
        for index, coefficient in column:
            result[index] += value*coefficient
    return result


def boundary(model, degree, chain):
    cells = torus.cells(model)
    output = [0]*len(cells[degree-1])
    index = {cell: i for i, cell in enumerate(cells[degree-1])}
    for value, cell in zip(chain, cells[degree]):
        for j in range(len(cell)):
            output[index[cell[:j]+cell[j+1:]]] += (-1)**j*value
    return output


def differential(model, degree, cochain):
    cells = torus.cells(model)
    index = {cell: i for i, cell in enumerate(cells[degree])}
    return [sum((-1)**j*cochain[index[cell[:j]+cell[j+1:]]]
                for j in range(len(cell))) for cell in cells[degree+1]]


def cup(model, first, second):
    index = {tuple(e["vertices"]): i for i, e in enumerate(model["edges"])}
    return [first[index[u, v]]*second[index[v, w]] for u, v, w in torus.cells(model)[2]]


def independent_transfer(geometry, degree):
    """Enumerate geometric target lifts, independently of source-cell inversion."""
    source, target = geometry["source"], geometry["target"]
    width, height = geometry["target_width"], geometry["target_height"]
    sw, sh = geometry["source_width"], geometry["source_height"]
    index = {cell: i for i, cell in enumerate(torus.cells(source)[degree])}
    columns = []
    for cell in torus.cells(target)[degree]:
        if degree == 0:
            lifts = [target["vertices_grid"][cell[0]]]
        elif degree == 1:
            edge = next(e for e in target["edges"] if tuple(e["vertices"]) == cell)
            start = target["vertices_grid"][cell[0]]
            lifts = [start, [x+d for x, d in zip(start, edge["lift_displacement_grid"])]]
        else:
            lifts = next(t["ordered_lifted_grid"] for t in target["triangles"] if tuple(t["vertices"]) == cell)
        column = []
        for j in range(geometry["sheets_y"]):
            for i in range(geometry["sheets_x"]):
                vertices = [((y+j*height) % sh)*sw+(x+i*width) % sw for x, y in lifts]
                column.append([index[tuple(sorted(vertices))], sign(vertices)])
        columns.append(sorted(column))
    return columns


def pull(columns, values):
    return [sum(coefficient*values[index] for index, coefficient in column) for column in columns]


def independent_filler(geometry, a, b):
    images = geometry["vertex_images"]
    target_index = {tuple(e["vertices"]): i for i, e in enumerate(geometry["target"]["edges"])}
    local = []
    for value, edge in zip(b, geometry["source"]["edges"]):
        u, v = [images[x] for x in edge["vertices"]]
        a_value = (1 if u < v else -1)*a[target_index[min(u, v), max(u, v)]]
        local.append(-a_value*value if u > v else 0)
    return pull(independent_transfer(geometry, 1), local)


class NativeCoverTower(unittest.TestCase):
    def test_default_actual_distinct_meshes_raw_defect_and_strict_canonical_coherence(self):
        result = h.receive_packet(h.fixture())["analysis"]["result"]
        self.assertEqual(result["interface"], "NativeTorusCoverTower")
        self.assertTrue(result["chain_tower"]["actual_three_meshes_distinct"])
        self.assertEqual(result["covers"]["lower"]["target_dimensions"], [3, 4])
        self.assertEqual(result["covers"]["lower"]["source_dimensions"], [6, 4])
        self.assertEqual(result["covers"]["upper"]["source_dimensions"], [6, 8])
        self.assertEqual(result["covers"]["composite"]["degree"], 4)
        self.assertEqual(result["AW_coherence"]["direct_defect"], [0]*18+[10, 10, 10, 10, 6, 6])
        self.assertFalse(result["AW_coherence"]["raw_AW_projection_strict"])
        self.assertEqual(result["AW_coherence"]["direct_filler"], result["AW_coherence"]["two_stage_filler"])
        self.assertEqual(result["AW_coherence"]["canonical_residual"], [0]*36)
        self.assertFalse(result["AW_coherence"]["full_nonclosed_AW_projection_homotopy"])
        self.assertFalse(result["all_subgroup_Mackey_or_Green_functor_constructed"])
        self.assertFalse(result["formally_verified"])
        self.assertEqual(result["automatic_promotions"], 0)

    def test_generic_cover_recovers_necessary_parent_geometry_without_widening_old_receiver(self):
        geometry = h.rectangular_cover(3, 3, 2, 2)
        parent = old.cover(3, 2, 2)
        for key in ("source", "target", "projection_columns", "transfer_columns", "sheet_receipts", "deck_maps"):
            self.assertEqual(geometry[key], parent[key])
        with self.assertRaises(ValueError):
            torus.triangulation(6, 8)

    def test_all_native_sheet_maps_and_composition_independently_reconstructed(self):
        for args in ((3, 4, 2, 1, 1, 2), (4, 3, 1, 2, 2, 1), (3, 3, 2, 2, 2, 1)):
            geometry = h.tower(*args)
            f, g, c = (geometry[key] for key in ("lower", "upper", "composite"))
            for degree in range(3):
                maps = [independent_transfer(entered, degree) for entered in (f, g, c)]
                for actual, entered in zip(maps, (f, g, c)):
                    self.assertEqual(actual, entered["transfer_columns"][degree])
                self.assertEqual(old.compose_columns(maps[1], maps[0]), maps[2])
                self.assertEqual(old.compose_columns(f["projection_columns"][degree], g["projection_columns"][degree]),
                                 c["projection_columns"][degree])
                for row in geometry["sheet_composition_receipts"][degree]:
                    for receipt in row:
                        self.assertEqual(receipt["composite_sign"], receipt["upper_sign"]*receipt["lower_sign"])

    def test_native_boundary_degree_and_signed_deck_identity_on_every_basis_cell(self):
        geometry = h.rectangular_cover(3, 4, 2, 2)
        source, target = geometry["source"], geometry["target"]
        scells, tcells = torus.cells(source), torus.cells(target)
        for k in range(3):
            projection = geometry["projection_columns"][k]
            transfer = independent_transfer(geometry, k)
            for j in range(len(tcells[k])):
                basis = [int(i == j) for i in range(len(tcells[k]))]
                lifted = apply(transfer, basis, len(scells[k]))
                self.assertEqual(apply(projection, lifted, len(tcells[k])), [4*v for v in basis])
                if k:
                    self.assertEqual(boundary(source, k, lifted),
                        apply(independent_transfer(geometry, k-1), boundary(target, k, basis), len(scells[k-1])))
            index = {cell: i for i, cell in enumerate(scells[k])}
            for j, cell in enumerate(scells[k]):
                basis = [int(i == j) for i in range(len(scells[k]))]
                projected = apply(projection, basis, len(tcells[k]))
                expected = [0]*len(scells[k])
                for sx, sy in product(range(2), repeat=2):
                    images = [((source["vertices_grid"][v][1]+sy*4) % 8)*6+
                              (source["vertices_grid"][v][0]+sx*3) % 6 for v in cell]
                    expected[index[tuple(sorted(images))]] += sign(images)
                self.assertEqual(apply(transfer, projected, len(scells[k])), expected)
                if k:
                    self.assertEqual(boundary(target, k, projected),
                        apply(geometry["projection_columns"][k-1], boundary(source, k, basis), len(tcells[k-1])))

    def test_missing_and_unsigned_sheets_break_actual_degree_or_boundary(self):
        geometry = h.tower()["composite"]
        unsigned = [[[i, 1] for i, _ in col] for col in geometry["transfer_columns"][1]]
        self.assertNotEqual(old.compose_columns(old.boundary_columns(geometry["source"], 1), unsigned),
                            old.compose_columns(geometry["transfer_columns"][0], old.boundary_columns(geometry["target"], 1)))
        missing = deepcopy(geometry["transfer_columns"][0])
        missing[0].pop()
        self.assertEqual(old.compose_columns(geometry["projection_columns"][0], missing)[0], [[0, 3]])
        self.assertNotEqual(old.compose_columns(geometry["projection_columns"][0], missing)[0], [[0, 4]])

    def test_edge_inversion_cocycle_all_four_sign_cases(self):
        for lower, upper in product((0, 1), repeat=2):
            upper_sign = 1-2*upper
            self.assertEqual(lower ^ upper, upper+upper_sign*lower)

    def test_filler_composes_even_without_closedness_but_receiver_does_not_claim_homotopy(self):
        geometry = h.tower(4, 3, 2, 1, 1, 2)
        f, g, c = (geometry[key] for key in ("lower", "upper", "composite"))
        a = [(i % 5)-2 for i in range(len(c["target"]["edges"]))]
        b = [(i % 7)-3 for i in range(len(c["source"]["edges"]))]
        direct = independent_filler(c, a, b)
        lower = independent_filler(f, a, pull(independent_transfer(g, 1), b))
        upper = independent_filler(g, pull(f["projection_columns"][1], a), b)
        path = [x+y for x, y in zip(pull(independent_transfer(f, 1), upper), lower)]
        self.assertEqual(direct, path)
        self.assertEqual(direct, h.local_filler(c, a, b))
        self.assertTrue(any(differential(c["target"], 1, a)))
        with self.assertRaises(ValueError):
            h.secondary_comparison(geometry, a, b)

    def test_independent_closed_AW_defects_and_arbitrary_exact_components(self):
        geometry = h.tower(3, 4, 2, 2, 2, 1)
        f, g, c = (geometry[key] for key in ("lower", "upper", "composite"))
        a = [3*e["winding"][0]-2*e["winding"][1]+v for e, v in zip(c["target"]["edges"],
             differential(c["target"], 0, [2*i-j for i, j in c["target"]["vertices_grid"]]))]
        b = [-2*e["winding"][0]+4*e["winding"][1]+v for e, v in zip(c["source"]["edges"],
             differential(c["source"], 0, [i-3*j for i, j in c["source"]["vertices_grid"]]))]
        result = h.secondary_comparison(geometry, a, b)
        for entered, first, second, key in ((f, a, pull(independent_transfer(g, 1), b), "lower_projection"),
                (g, pull(f["projection_columns"][1], a), b, "upper_projection"), (c, a, b, "composite_projection")):
            pulled = pull(entered["projection_columns"][1], first)
            left = pull(independent_transfer(entered, 2), cup(entered["source"], pulled, second))
            right = cup(entered["target"], first, pull(independent_transfer(entered, 1), second))
            defect = [x-y for x, y in zip(left, right)]
            filler = independent_filler(entered, first, second)
            self.assertEqual(defect, result[key]["target_defect"])
            self.assertEqual(differential(entered["target"], 1, filler), defect)
        self.assertEqual(result["canonical_residual"], [0]*len(c["target"]["edges"]))

    def test_nonexact_composite_and_transferred_upper_gauge_periods_are_retained(self):
        result = h.analyze(h.fixture("gauge-residual"))["analysis"]["result"]["secondary_coherence"]
        self.assertEqual(result["secondary_periods"], [1, 0])
        self.assertFalse(result["secondary_exact"])
        self.assertFalse(result["secondary_strict"])
        packet = h.fixture()
        packet["upper_filler_gauge"] = [e["winding"][1] for e in packet["intermediate_model"]["edges"]]
        result = h.analyze(packet)["analysis"]["result"]["secondary_coherence"]
        self.assertEqual(result["secondary_periods"], [0, -2])
        self.assertFalse(result["secondary_exact"])
        self.assertTrue(result["secondary_residual_closed"])

    def test_exact_nonzero_secondary_gauge_has_an_actual_native_primitive(self):
        packet = h.fixture()
        potential = [3*i-2*j for i, j in packet["base_model"]["vertices_grid"]]
        packet["composite_filler_gauge"] = differential(packet["base_model"], 0, potential)
        result = h.analyze(packet)["analysis"]["result"]["secondary_coherence"]
        self.assertEqual(result["secondary_periods"], [0, 0])
        self.assertTrue(result["secondary_exact"])
        self.assertFalse(result["secondary_strict"])
        self.assertEqual(result["secondary_potential"], potential)
        self.assertEqual(differential(packet["base_model"], 0, result["secondary_potential"]), result["secondary_residual"])

    def test_rational_normalized_tower_composes_but_integral_period_obstruction_remains(self):
        geometry = h.tower(3, 4, 2, 1, 2, 1)
        f, g, c = (geometry[key] for key in ("lower", "upper", "composite"))
        for degree in range(3):
            b = [i-4 for i in range(len(torus.cells(c["source"])[degree]))]
            direct = [Fraction(v, 4) for v in pull(independent_transfer(c, degree), b)]
            upper = [Fraction(v, 2) for v in pull(independent_transfer(g, degree), b)]
            path = [v/2 for v in pull(independent_transfer(f, degree), upper)]
            self.assertEqual(direct, path)
        alpha = [e["winding"][0] for e in c["source"]["edges"]]
        traced = [Fraction(v, 4) for v in pull(independent_transfer(c, 1), alpha)]
        self.assertEqual(torus.periods(c["target"], 3, 4, traced), [Fraction(1, 4), 0])
        # Actual composite x-deck translation has order four, not the exponent
        # two of an incorrectly split Z/2 cross Z/2 deck extension.
        translation = c["deck_maps"][1]["cell_columns"][0]
        square = old.compose_columns(translation, translation)
        self.assertNotEqual(square, [[[i, 1]] for i in range(len(c["source"]["vertices_grid"]))])
        fourth = old.compose_columns(square, square)
        self.assertEqual(fourth, [[[i, 1]] for i in range(len(c["source"]["vertices_grid"]))])

    def test_source_challenge_signed_sphere_base_kernel_not_unsigned_diagonal(self):
        # Independently reconstruct the inspected C2 local proof with trivial
        # integral coefficient action. This is not a representation-sphere
        # adapter or verification of the source's general induction theorem.
        for z in range(-4, 5):
            odd_top = [z, -z]
            even_top = [z, z]
            self.assertEqual(sum(odd_top), 0)  # kernel of fold
            self.assertEqual([even_top[0]-even_top[1], even_top[1]-even_top[0]], [0, 0])
            if z:
                self.assertNotEqual(sum(even_top), 0)  # unsigned odd map fails

    def test_literal_guards_unknown_fields_closedness_and_native_mesh_mutations(self):
        for field, value in (("width", True), ("height", 2), ("lower_x", 0), ("upper_y", 3),
                ("coefficient", "Q"), ("orientation", "unsigned"), ("sheet_rule", "vertex-quotient-only"),
                ("filler_rule", "strict-raw-AW"), ("automatic_promotions", 1)):
            packet = h.fixture()
            packet[field] = value
            with self.assertRaises(ValueError):
                h.analyze(packet)
        for mutate in (lambda p: p["intermediate_model"]["edges"][0]["winding"].__setitem__(0, 8),
                lambda p: p["source_model"]["triangles"][0].__setitem__("orientation", -1),
                lambda p: p["cochain_a"].__setitem__(0, p["cochain_a"][0]+1),
                lambda p: p["upper_filler_gauge"].__setitem__(0, 1),
                lambda p: p["cochain_b"].__setitem__(0, 65)):
            packet = h.fixture()
            mutate(packet)
            with self.assertRaises(ValueError):
                h.analyze(packet)
        packet = h.fixture()
        packet["claimed_Mackey_functor"] = 1
        with self.assertRaises(ValueError):
            h.analyze(packet)

    def test_JSON_roundtrip_alias_guards_compact_certificate_and_all_modes(self):
        for mode in h.MODES:
            packet = h.fixture(mode)
            frozen = deepcopy(packet)
            output = h.receive_packet(json.loads(json.dumps(packet)))
            output["analysis"]["input"]["intermediate_model"]["vertices_grid"][0][0] += 1
            output["analysis"]["result"]["secondary_coherence"]["secondary_residual"][0] += 1
            self.assertEqual(packet, frozen)
            self.assertLess(len(json.dumps(output["analysis"]["result"])), 10000)
        certificate = h.certificate()
        self.assertEqual(set(certificate["mode_summaries"]), set(h.MODES))
        self.assertEqual(len(certificate["tower_controls"]), 6)
        self.assertTrue(all(row["signed_transfer_composes"] and row["canonical_filler_composes_strictly"]
                            for row in certificate["tower_controls"]))
        self.assertEqual(certificate["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
