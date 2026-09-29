import copy
import unittest
import theory317_hodge as h


class NativeFieldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.positive=h.example_packet()
        cls.negative=h.example_packet("mixed-native-degree1-degree2")

    def test_positive_actual_maps(self):
        r=h.receive_packet(self.positive)
        self.assertEqual((r["base_degree"],r["extension_degree"]),(8,16))
        self.assertEqual(r["base_realizable_subspace_rank"],2)
        self.assertEqual(r["class_gram"],[[4096,0],[0,4096]])

    def test_native_obstruction(self):
        r=h.receive_packet(self.negative)
        self.assertEqual((r["base_degree"],r["extension_degree"]),(16,32))
        self.assertEqual(r["base_realizable_subspace_rank"],0)
        self.assertEqual(r["trace_class"],["0","0"])
        self.assertEqual(r["class_gram"],[[8192,0],[0,8192]])
        self.assertFalse(r["generator_descent_asserted"])

    def test_rebase(self):
        p=h.minimal_field_packet(self.negative)
        r=h.receive_packet(p)
        self.assertEqual(r["base_realizable_subspace_rank"],2)
        self.assertEqual(r["relative_galois_degree"],1)

    def test_zero_class(self):
        p=copy.deepcopy(self.negative);p["combination"]=["0","0"]
        self.assertTrue(h.receive_packet(p)["requested_class_realizable_over_base"])

    def test_guards(self):
        cases=[]
        for key,value in (("receiver","normalized-elliptic-N2222-common-field-descent"),
                          ("coefficient","C"),("left_c",["0"]),
                          ("left_combined_root",["0"]),("combination",[True,"0"]),
                          ("automorphism_images",[])):
            p=copy.deepcopy(self.positive);p[key]=value;cases.append(p)
        p=copy.deepcopy(self.positive);p["proved"]=True;cases.append(p)
        for p in cases:
            with self.subTest(fields=list(p)):
                with self.assertRaises((ValueError,TypeError)):h.receive_packet(p)

    def test_copy_isolation(self):
        p=h.example_packet();r=h.receive_packet(p);r["input"]["combination"][0]="99"
        self.assertEqual(p["combination"],["1","0"])
        p["combination"][0]="33";self.assertEqual(h.example_packet()["combination"],["1","0"])


if __name__=="__main__":unittest.main()
