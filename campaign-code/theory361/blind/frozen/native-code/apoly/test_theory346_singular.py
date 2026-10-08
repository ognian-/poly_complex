"""Independent orbit, chain, capacity and hostile checks for the new receiver."""
from copy import deepcopy
from fractions import Fraction as F
from math import comb
import unittest

import theory346_singular as target


class SingularTests(unittest.TestCase):
    def test_shells_by_independent_two_square_convolution(self):
        cap = 32
        two = [0]*(cap+1)
        for a in range(-6,7):
            for b in range(-6,7):
                if a*a+b*b <= cap:
                    two[a*a+b*b] += 1
        expected = [sum(two[i]*two[n-i] for i in range(n+1)) for n in range(cap+1)]
        for row in target.invariant_shells(cap):
            n = row["norm_squared"]
            self.assertEqual(2*row["orbit_count"], expected[n])
            reps = {tuple(k) for k in row["representatives"]}
            self.assertEqual(len(reps), row["orbit_count"])
            self.assertTrue(all(tuple(-x for x in k) not in reps for k in reps))
        self.assertEqual(expected[1:9], [8,24,32,24,48,96,64,24])

    def test_native_exterior_complex_and_dirac_counts(self):
        # For each frequency d is wedge by k. Contraction gives {i_k,k wedge}=|k|^2.
        k = (1,2,-1,1)
        def wedge(mask):
            return {mask|(1<<i): (-1)**((mask&((1<<i)-1)).bit_count())*k[i]
                    for i in range(4) if not mask&(1<<i)}
        def contract(mask):
            return {mask^(1<<i): (-1)**((mask&((1<<i)-1)).bit_count())*k[i]
                    for i in range(4) if mask&(1<<i)}
        def compose(first, second, mask):
            result = {}
            for middle, value in first(mask).items():
                for end, next_value in second(middle).items():
                    result[end] = result.get(end,0)+value*next_value
            return {m:v for m,v in result.items() if v}
        for mask in range(16):
            self.assertEqual(compose(wedge,wedge,mask), {})
            left, right = compose(wedge,contract,mask), compose(contract,wedge,mask)
            total = {m:left.get(m,0)+right.get(m,0) for m in set(left)|set(right)}
            self.assertEqual({m:v for m,v in total.items() if v}, {mask:sum(x*x for x in k)})
        packet = target.analysis(target.fixture())
        self.assertEqual(packet["ordinary_harmonic_dimensions"], [1,0,6,0,1])
        for row, signed in zip(packet["shells"],packet["Dirac_multiplicity_per_sign_per_shell"]):
            self.assertEqual(sum(row["ordinary_q_form_multiplicities"]), 2*signed["multiplicity"])

    def test_exact_units_trace_and_homothety(self):
        spec = target.fixture()
        spec["coefficient"]["dimension"] = 3
        packet = target.analysis(spec)
        self.assertEqual(packet["quotient_volume"], "1/2")
        self.assertEqual(packet["homothety"]["eigenvalue_ratio"], "1/4")
        self.assertEqual(packet["homothety"]["volume_ratio"], "16")
        self.assertEqual(packet["ordinary_harmonic_dimensions"], [3,0,18,0,3])
        self.assertEqual(packet["full_form_resolution_hostile"]["A1_resolution_harmonic_dimension"],66)
        self.assertFalse(packet["full_form_resolution_hostile"]["resolution_metric_approximation_constructed"])
        for row in packet["shells"]:
            self.assertEqual(F(row["real_positive_Laplacian_pi_squared_coefficient"]),
                             2*F(row["complex_positive_Laplacian_pi_squared_coefficient"]))
        self.assertEqual(sum(r["ordinary_zero_mass"] for r in packet["heat"]["ordinary_form_traces"]),24)
        received = target.receive_packet(spec)
        self.assertTrue(received["accepted"])
        self.assertEqual(received["analysis"]["input"],spec)
        self.assertEqual(received["analysis"]["result"]["output_sort"],target.OUTPUT_SORT)
        self.assertEqual(received["automatic_promotions"],0)

    def test_capacity_bounds_and_actual_trial_dimension(self):
        shells = target.invariant_shells(4)
        # Independent exact early shell counts give 1+4+12+16+12=45 scalar states.
        for denominator in (128,256):
            eps = F(1,denominator)
            bound = target.capacity_and_perforation(shells,F(1),eps)
            self.assertEqual(bound["trial_dimension"],45)
            self.assertEqual(bound["cutoff_energy_rational_upper"],4096*eps**2)
            self.assertEqual(bound["support_measure_rational_upper"],1024*eps**4)
            self.assertGreater(bound["trial_Gram_eigenvalue_lower"],0)
            self.assertLess(bound["scalar_Dirichlet_ground_interval"][1],F(1))
        small = target.capacity_and_perforation(shells,F(1),F(1,256))
        large = target.capacity_and_perforation(shells,F(1),F(1,128))
        self.assertLess(small["scalar_Dirichlet_ground_interval"][1],large["scalar_Dirichlet_ground_interval"][1])

    def test_exponentials_against_independent_rational_series(self):
        # For x>=0, reciprocal positive-series partial sums enclose exp(-x)
        # from above; bounding their tail geometrically gives a lower enclosure.
        for x in (F(0),F(1,3),F(1),F(3),F(12),F(25)):
            term, partial = F(1), F(1)
            for n in range(1,101):
                term *= x/n
                partial += term
            next_term = term*x/101
            tail = next_term/(1-x/102)
            reference_low, reference_high = 1/(partial+tail),1/partial
            low, high = target.exp_minus_interval(x,20)
            self.assertLessEqual(low,reference_high)
            self.assertGreaterEqual(high,reference_low)
            self.assertLessEqual(low,high)

    def test_heat_tail_is_infinite_remainder_not_truncation(self):
        shells = target.invariant_shells(4)
        cert = target.heat_certificate(shells,F(1),F(1,8),20,1)
        self.assertFalse(cert["finite_prefix_is_full_trace"])
        self.assertGreater(cert["sign_orbit_tail_upper"],0)
        # Independently enumerate extra shells, using 4*pi^2>36 to dominate.
        extra = sum(row["orbit_count"]*target.exp_minus_interval(F(9,2)*row["norm_squared"],20)[0]
                    for row in target.invariant_shells(32) if row["norm_squared"]>4)
        self.assertLessEqual(extra,cert["sign_orbit_tail_upper"])
        for row in cert["ordinary_form_traces"]:
            self.assertEqual(row["ordinary_zero_mass"],comb(4,row["degree"]) if row["degree"]%2 == 0 else 0)

    def test_density_mass_loss_and_guarded_holder(self):
        hostile = target.density_hostile()
        self.assertEqual(hostile["lost_mass"],F(1,2))
        self.assertEqual([r["value"] for r in hostile["density_L2_squared"]],
                         [F(5,4),F(7,4),F(11,4),F(19,4)])
        bound = target.no_mass_loss_r2(F(1,65536),F(2),F(3))
        self.assertEqual(bound["product_mass_upper"],F(9,128))
        self.assertFalse(bound["approximation_family_validated"])

    def test_reject_changed_receiver_or_unguarded_promotion(self):
        alterations = [
            ("metric","real_dimension",1), ("metric","complex_dimension",3),
            ("quotient","action","translation"), ("quotient","fixed_points",8),
            ("coefficient","kind","normalized-module-trace"),
            ("request","shell_cap",33), ("request","shell_cap",True),
            ("request","cutoff_radius","1/4"), ("request","cutoff_radius","1/16"),
            ("request","heat_time","01"), ("request","heat_time","1/1000000000"),
            ("metric","length","2/2"),
        ]
        for obj,key,value in alterations:
            spec = deepcopy(target.fixture())
            spec[obj][key] = value
            with self.subTest(obj=obj,key=key,value=value),self.assertRaises(ValueError):
                target.analysis(spec)
        spec = target.fixture()
        spec["request"]["entropy_controlled_approximation"] = True
        with self.assertRaises(ValueError):
            target.analysis(spec)


if __name__ == "__main__":
    unittest.main()
