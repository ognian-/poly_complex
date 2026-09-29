import unittest
import theory317_transfer as t


class FilteredGeometryTests(unittest.TestCase):
    def test_midpoint_curvature(self):
        r=t.receive_packet(t.example_packet())
        self.assertEqual(r["lambda"],"1/2")
        self.assertEqual(r["theta_eta_squared_minus_omega_eta"],[{"indices":[0,1,2,3],"coefficient":"-1/2"}])
        self.assertFalse(r["strict_real_filtered_map_exists"])

    def test_other_actual_fibre_points(self):
        for rho in ("0","2","100","1/2"):
            self.assertTrue(t.receive_packet(t.example_packet(rho))["theta_eta_squared_minus_omega_eta"])

    def test_packet_hostiles(self):
        for rho in (True,0,0.5,"01","2/2","-1","101","1/0"):
            with self.assertRaises(ValueError):t.receive_packet(t.example_packet(rho))
        p=t.example_packet();p["asserted_filtered"]=True
        with self.assertRaises(ValueError):t.receive_packet(p)

    def test_receiver_and_coefficient(self):
        for key in ("receiver","coefficient","generator","requested_map"):
            p=t.example_packet();p[key]="wrong"
            with self.assertRaises(ValueError):t.receive_packet(p)

    def test_copy(self):
        p=t.example_packet();r=t.receive_packet(p);r["input"]["fiber_norm_squared"]="0"
        self.assertEqual(p["fiber_norm_squared"],"1")

    def test_singular_hom_nonzero(self):
        for a,b in (("x^2","x"),("x","x^2")):
            r=t.receive_hom_packet(t.example_hom_packet(a,b))
            self.assertEqual(r["p2"],[{"basis":"v","coefficient":"1"}])
            self.assertEqual(r["arity_two_pair_checks"],36)

    def test_singular_hom_scope(self):
        r=t.receive_hom_packet(t.example_hom_packet("y","x^2"))
        self.assertEqual(r["p2"],[])
        self.assertEqual(r["nonmultiplicativity"]["p_product"],"v")
        self.assertFalse(r["strict_inverse_exists"])
        self.assertFalse(r["same_as_native_ST_receiver"])

    def test_singular_hom_guards(self):
        for key,value in (("left",True),("right","v"),("coefficient","C"),("receiver","native-ST")):
            p=t.example_hom_packet();p[key]=value
            with self.assertRaises(ValueError):t.receive_hom_packet(p)
        p=t.example_hom_packet();p["certificate"]={}
        with self.assertRaises(ValueError):t.receive_hom_packet(p)


if __name__=="__main__":unittest.main()
