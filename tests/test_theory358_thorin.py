from fractions import Fraction as Q
import unittest
import theory358_thorin as t


class Thorin(unittest.TestCase):
    def test_actual_positive_integral_bounds(self):
        c=t.receive_packet(t.fixture())["analysis"]["result"]["construction"]
        for key in ["Psi_interval","Psi_prime_interval"]:
            lo,hi=map(Q,c[key]);self.assertTrue(0<lo<hi<2)
        self.assertEqual(len(c["Thorin_atoms"]),64)
        self.assertTrue(all(0<Q(a["mass_interval"][0])<=Q(a["mass_interval"][1])
                            for a in c["Thorin_atoms"]))
        self.assertFalse(c["law_atomic_masses_supplied"])

    def test_higher_resource_gives_tighter_clock(self):
        p=t.fixture();a=t.receive_packet(p)["analysis"]["result"]["construction"]
        p.update(cells=128,near_zero="1/128")
        b=t.receive_packet(p)["analysis"]["result"]["construction"]
        self.assertLess(Q(b["Psi_interval"][1])-Q(b["Psi_interval"][0]),
                        Q(a["Psi_interval"][1])-Q(a["Psi_interval"][0]))

    def test_singular_wrong_measure_and_authority_rejected(self):
        for key,value in [("a","0"),("cells",True),("near_zero","9"),
                          ("automatic_promotions",True),("measure","law atoms")]:
            p=t.fixture();p[key]=value
            with self.assertRaises(ValueError):t.receive_packet(p)


if __name__=="__main__":unittest.main()
