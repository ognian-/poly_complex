"""Exact positives and hostiles for Theory292's actual Hodge/native receiver."""
from pathlib import Path
import sys
import unittest
import sympy as s

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from apoly import theory292_hodge as h
from apoly import theory292_hodge_cycles as c


class OrthogonalComplement(unittest.TestCase):
    def test_actual_geometric_involution(self):
        self.assertTrue(h.geometric_involution_audit()["actual_F_invariant"])

    def test_idempotent_and_actual_GM(self):
        pi = h.projector()
        self.assertEqual(pi**2,pi)
        self.assertEqual(pi.rank(),2)
        self.assertEqual(h.cancel_matrix(h.connection()*pi-pi*h.connection()),s.zeros(24))

    def test_induced_rank22_connection(self):
        embedding,labels,matrix = h.complement_connection()
        self.assertEqual(len(labels),22)
        self.assertEqual(embedding.rank(),22)
        self.assertEqual(h.projector()*embedding,s.zeros(24,22))
        self.assertEqual(h.cancel_matrix(h.connection()*embedding-embedding*matrix),s.zeros(24,22))

    def test_coordinate_deletion_is_not_complement(self):
        selected = [i for i in range(24) if i not in (9,13)]
        wrong = s.eye(24)[:,selected]
        self.assertNotEqual(h.projector()*wrong,s.zeros(24,22))
        self.assertNotEqual((h.connection()*wrong)[[9,13],:],s.zeros(2,22))

    def test_geometric_plane_monodromy_and_Gram(self):
        monodromy = s.Matrix([[0,-1],[1,0]])
        self.assertEqual(monodromy.T*(32*s.eye(2))*monodromy,32*s.eye(2))
        self.assertEqual(monodromy**4,s.eye(2))
        self.assertEqual(monodromy**2,-s.eye(2))
        self.assertEqual((monodromy-s.eye(2)).det(),2)
        # A=-256*i*(h_plus+h_minus), B=256*(h_plus-h_minus).
        actual=s.Matrix([[-256*s.I,256],[-256*s.I,-256]])
        self.assertEqual(s.diag(s.I,-s.I)*actual,actual*monodromy)


class HodgeLimit(unittest.TestCase):
    def test_actual_full_and_complement_flags(self):
        flags=h.limiting_flags()
        self.assertEqual([sum(b["flags"][p]["basis"].cols for b in flags) for p in (3,2)],[6,18])
        self.assertEqual([sum(b["flags"][p]["complement_basis"].cols for b in flags) for p in (3,2)],[6,16])
        for block in flags:
            f3,f2=(block["flags"][p]["basis"] for p in (3,2))
            self.assertEqual(s.Matrix.hstack(f2,f3).rank(),f2.cols)
            pi=block["limiting_plane_projector"]
            self.assertEqual(pi*f3,s.zeros(pi.rows,f3.cols))
            self.assertEqual(s.Matrix.hstack(f2,pi).rank(),f2.cols)

    def test_exact_named_limit_subspaces(self):
        actual={tuple(b["character"]):b for b in h.limiting_flags()}
        expected={(0,2,2):([0],[0,1]),(0,2,6):([],[0]),
            (1,1,2):([1,2],[0,1,2,3]),(1,1,6):([0],[0,1,2]),
            (2,0,2):([0],[0,1]),(2,0,6):([],[0]),
            (3,3,2):([1],[1,2,3]),(3,3,6):([],[0,1])}
        for character,(f3,f2) in expected.items():
            block=actual[character]
            n=len(block["indices"])
            for p,rows in ((3,f3),(2,f2)):
                self.assertEqual(block["flags"][p]["basis"],s.eye(n)[:,rows])

    def test_holomorphic_gauge_conjugation_vanishes(self):
        for block in h.limiting_flags():
            weights=block["ramified_weights_z4"]
            self.assertGreaterEqual(min(4+a-b for a in weights for b in weights),1)

    def test_columnwise_limit_loses_saturation(self):
        z=h.Z
        frame=s.Matrix([[1,1],[z,z+z**2],[0,z**2]])
        self.assertEqual(s.Matrix.hstack(frame[:,0].subs(z,0),frame[:,1].subs(z,0)).rank(),1)
        self.assertEqual(h.grassmann_limit(frame)["basis"].rank(),2)

    def test_same_residue_does_not_determine_Hodge_flag(self):
        z=h.Z
        weights=s.diag(1,z)
        self.assertNotEqual(h.grassmann_limit(weights[:,[0]])["basis"],
                            h.grassmann_limit(weights[:,[1]])["basis"])


class FlatHodgeObstruction(unittest.TestCase):
    def test_exact_differential_annihilator(self):
        data=h.flat_f2_obstruction()
        self.assertEqual(sum(b["flat_F2_rank"] for b in data),10)
        for block in data:
            annihilator=block["stable_annihilator"]
            matrix=h.connection().extract(block["indices"],block["indices"])
            self.assertEqual(h.cancel_matrix(annihilator.diff(h.T)-annihilator*matrix
                -block["stable_derivative_coordinates"]*annihilator),s.zeros(*annihilator.shape))
            for stage in block["rank_stages"]:
                self.assertNotEqual(stage["nonzero_minor"],0)

    def test_real_structure_is_not_coefficient_conjugation(self):
        data=h.flat_f2_obstruction()
        rank={b["character"]:b["flat_F2_rank"] for b in data}
        candidates=[b for b in data if b["flat_F2_rank"] and rank[b["Betti_conjugate_character"]]]
        self.assertEqual(sum(b["flat_F2_rank"] for b in candidates),2)
        self.assertNotEqual(sum(rank.values()),2)
        self.assertEqual({b["character"] for b in candidates},{(3,3,2),(1,1,6)})

    def test_surviving_kernels_equal_actual_native_lines(self):
        for block in h.flat_f2_obstruction():
            if block["character"] in ((3,3,2),(1,1,6)):
                kernel=block["flat_F2_kernel_basis"]
                self.assertEqual(kernel,s.Matrix([0,-1,1,0]))
                pi=h.projector().extract(block["indices"],block["indices"])
                self.assertEqual(pi*kernel,kernel)


class NativeFactorFoundry(unittest.TestCase):
    def test_actual_phase_intersections(self):
        data=c.phase_intersections()
        self.assertEqual(data["actual_projected_intersections"].rank(),2)
        self.assertEqual(data["actual_projected_intersections"],32*s.Matrix(
            [[1,0,-1,0],[0,1,0,-1],[-1,0,1,0],[0,-1,0,1]]))
        self.assertEqual(data["complement_independent_rank"],0)

    def test_other_cross_pairing_is_not_new(self):
        self.assertEqual(c.crossed_swap_audit()["projected_class"],"-A on matched cover branch")

    def test_actual_surface_self_intersection(self):
        self.assertEqual(c.native_self_intersection()["unprojected_self_intersection"],320)

    def test_tilted_scheme_containment_obstruction(self):
        data=c.tilted_obstruction()
        self.assertEqual(data["factor_degrees"],[2,2,4])
        self.assertFalse(data["contained_in_octic_for_any_lambda"])
        self.assertNotEqual(data["ambient_remainder"],0)
        self.assertNotEqual(data["coefficient_x0_squared_after_lambda_zero"],0)


if __name__=="__main__":
    unittest.main(verbosity=2)
