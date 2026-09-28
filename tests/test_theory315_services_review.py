"""Independent isolated API guards, NOT a real runtime-closure validation.

verify() is patched only inside these tests to reach input/receiver boundaries
while the campaign runtime manifest is intentionally pending. Production code
is not patched, and no test result licenses bypassing the final frozen closure.
"""
import sys
from pathlib import Path
import unittest
from unittest.mock import patch
from copy import deepcopy
from fractions import Fraction as Q

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"apoly"))
import theory315_services as s
import theory315_hom as hom
import theory315_transfer as transfer
from theory313_hom import HomMap


class LiteralServiceReview(unittest.TestCase):
    def setUp(self):
        self.guard_patch=patch.object(s,"verify",return_value=None)
        self.guard_patch.start()
        self.addCleanup(self.guard_patch.stop)

    def hom_packet(self):
        return {"coefficient":"Q","receiver":"actual-S-T-varying-linear-Hom",
                "f1":hom.old.encode(hom.dilation_linear(2,3)),"theta":{},"gauges":{},"through":5}

    def transfer_packet(self):
        return {"coefficient":"Q","receiver":"filtered-same-object-interval",
                "phi":["0","0","1"],"max_power":2,"weights":[0,2,4],"hodge":[0,1,2],
                "word":[3,5,2],"path_object":"Q[x]/(x^3);degree(x)=2",
                "cone_object":"Q[x]/(x^3);degree(x)=2"}

    def metric_packet(self):
        return {"coefficient":"Z","receiver":"positive-three-state-integral-lattice",
                "covector":[2,3,5],"boundary":7}

    def rdic_packet(self):
        return {"coefficient":"C","receiver":"central-supported-octonionic-module","trace_parameter":"1/3"}

    def test_full_linear_map_decode_including_off_diagonal_contractible_gauge(self):
        d=hom.native_pair()
        gauge=HomMap(1,-1,{((d["v"],),d["a"]):Q(1)})
        f1=hom.old.identity().plus(hom.old.contraction().delta(gauge))
        packet=self.hom_packet();packet["f1"]=hom.old.encode(f1)
        result=s.hom(packet)
        self.assertEqual(result["schema"],"NativeVaryingLinearHomAnalysis-v1")
        self.assertTrue(result["positive_comparison"])
        self.assertEqual(result["components"]["1"],hom.old.encode(f1))
        self.assertEqual(result["solved_through"],5)

    def test_native_cohomology_labels_are_not_silently_interchangeable(self):
        packet=self.hom_packet()
        packet["theta"]={"2":[{"inputs":["a","a"],"output":"u","coefficient":"1"}]}
        with self.assertRaises(ValueError):s.hom(packet)
        packet=self.hom_packet();packet["f1"][0]["inputs"]=[0]
        with self.assertRaises(ValueError):s.hom(packet)
        packet=self.hom_packet();packet["f1"].append(deepcopy(packet["f1"][0]))
        with self.assertRaises(ValueError):s.hom(packet)

    def test_hom_retains_true_early_obstruction_and_partial_lower_family(self):
        packet=self.hom_packet();packet["f1"]=hom.old.encode(hom.product_hostile())
        result=s.hom(packet)
        self.assertFalse(result["positive_comparison"])
        self.assertEqual(result["first_obstructed_arity"],2)
        self.assertEqual(result["solved_through"],1)
        self.assertEqual(set(result["components"]),{"1"})
        self.assertTrue(result["obstructions"]["2"])

    def test_hom_types_coefficients_and_sparse_budget(self):
        for key,value in (("coefficient","C"),("receiver","identity-only-Hom"),("through",True),("through",6)):
            packet=self.hom_packet();packet[key]=value
            with self.assertRaises(ValueError):s.hom(packet)
        for bad in (True,1.0,"1.0","1e3","2/2"):
            packet=self.hom_packet();packet["f1"][0]["coefficient"]=bad
            with self.assertRaises(ValueError):s.hom(packet)
        packet=self.hom_packet();packet["gauges"]={"5":[{}]*5001}
        with self.assertRaises(ValueError):s.hom(packet)
        packet=self.hom_packet();packet["constructed"]=True
        with self.assertRaises(ValueError):s.hom(packet)

    def test_filtered_inclusion_retains_coefficient_power_and_scalar_degree(self):
        packet=self.transfer_packet();result=s.transfer(packet)
        self.assertEqual(result["operation"][8],"1/12")
        self.assertEqual(result["path_inclusion"]["coefficient_power"],2)
        # Full path degree is coefficient degree4 plus this scalar form degree.
        self.assertEqual(result["path_inclusion"]["form_degree"],0)
        self.assertEqual(result["path_inclusion"]["total_degree"],4)
        self.assertEqual(result["input"]["weights"],[0,2,4])
        self.assertEqual(result["input"]["hodge"],[0,1,2])
        packet["weights"][0]=99
        self.assertEqual(result["input"]["weights"],[0,2,4])
        packet=self.transfer_packet()
        self.assertTrue(result["filtration_checked"])
        packet["word"]=[6,5,2];zero=s.transfer(packet)
        self.assertTrue(zero["path_inclusion"]["zero_in_truncated_A"])
        self.assertTrue(all(x=="0" for x in zero["operation"]))

    def test_filtered_words_filtrations_and_coefficients_reject_aliases(self):
        for key,value in (("word",[True]),("word",[9]),("word",[0]*6),
                          ("weights",[0,2,5]),("hodge",[0,1,1]),
                          ("cone_object","same-dimension-different-algebra"),
                          ("phi",["0","1"]+["0"]*8),("max_power",True)):
            packet=self.transfer_packet();packet[key]=value
            with self.assertRaises(ValueError):s.transfer(packet)

    def test_derived_metric_reconstruction_and_no_nested_cache_alias(self):
        first=s.metric_family(self.metric_packet())
        changed=deepcopy(first);changed["family"]["residues"][0]["minimizers"][0][0]+=1
        with self.assertRaises(ValueError):s.metric_minimum(changed)
        first["family"]["determinant"]=99
        fresh=s.metric_family(self.metric_packet())
        self.assertIn(fresh["family"]["determinant"],(-1,1))
        self.assertEqual(s.metric_minimum(fresh)["boundary"],7)
        for replacement in (False,0.0):
            changed=deepcopy(fresh);changed["automatic_promotions"]=replacement
            with self.assertRaises(ValueError):s.metric_minimum(changed)
        changed=deepcopy(fresh);changed["family"]["anchor"]=tuple(changed["family"]["anchor"])
        with self.assertRaises(ValueError):s.metric_minimum(changed)

    def test_derived_rdic_reconstruction_and_no_tensor_cache_alias(self):
        first=s.rdic(self.rdic_packet())
        first["tensor"]["structure_constants"][0][3]=999
        with self.assertRaises(ValueError):s.rdic_residual(first)
        fresh=s.rdic(self.rdic_packet())
        self.assertEqual(fresh["tensor"]["structure_constants"][0][3],1)
        self.assertEqual(s.rdic_residual(fresh)["compressed_product_scale"],"91/125")
        for value in (False,0.0):
            changed=deepcopy(fresh);changed["automatic_promotions"]=value
            with self.assertRaises(ValueError):s.rdic_residual(changed)
        changed=deepcopy(fresh);changed["tensor"]["Leibniz_matrix_shape"]=(512,64)
        with self.assertRaises(ValueError):s.rdic_residual(changed)

    def test_hodge_preserves_actual_channels_and_detaches_cached_normalization(self):
        from theory315_hodge import example_packet
        packet=example_packet();first=s.hodge(packet)
        changed=deepcopy(packet);changed["left_channel"]="minus"
        second=s.hodge(changed)
        self.assertNotEqual(first["input_sha256"],second["input_sha256"])
        self.assertEqual(first["channels"],["plus","minus"])
        first["normalization"]["native_gram"][0][0]=0
        self.assertEqual(s.hodge(packet)["normalization"]["native_gram"][0][0],12288)
        with self.assertRaises(ValueError):s.hodge(second)

    def test_geometry_schema_does_not_accept_forged_coefficient_or_result(self):
        packet={"schema":"Theory315RelativeChainInput-v1","model":"theory314-derived-ball",
                "parameters":[0,2,3,5],"relative_subcomplex":"boundary",
                "chain":{"kind":"explicit","terms":[]}}
        with self.assertRaises(ValueError):s.geometry({**packet,"coefficient":"Q"})
        with self.assertRaises(ValueError):s.geometry({**packet,"parameters":[False,2,3,5]})

    def test_fixed_finite_and_spectral_literal_guards(self):
        finite={"coefficient":"Q","receiver":"normalized-Ju-to-Ei-kernel-map-system","degree_bound":True}
        with self.assertRaises(ValueError):s.finite(finite)
        spectral={"coefficient":"Q","receiver":"Grushin-Friedrichs-cylinder","fourier_mode":-2,"hermite_index":3}
        self.assertEqual(s.filtered(spectral)["eigenvalue"],14)
        for key,value in (("fourier_mode",0),("fourier_mode",True),("fourier_mode",2**32),
                          ("hermite_index",False),("hermite_index",-1),("hermite_index",33)):
            with self.assertRaises(ValueError):s.filtered({**spectral,key:value})

    def test_short_exponent_is_rejected_before_fraction_expansion(self):
        import theory315_rdic as rdic
        # Instrument the parser boundary, not any valid mathematical computation.
        # If Fraction is called on these malformed inputs, fail before allocating.
        for module,fn in ((s,s.rational),(rdic,rdic.rational_trace)):
            with patch.object(module,"Q",side_effect=AssertionError("Fraction reached before grammar rejection")):
                for bad in ("1e10000","1E-10000","1_000","+1"," 1","1/0"):
                    with self.assertRaises(ValueError):fn(bad)
        self.assertEqual(s.rational("-3/7"),Q(-3,7))
        self.assertEqual(rdic.rational_trace("1/3"),Q(1,3))

    def test_declared_interfaces_do_not_admit_derived_packets_as_raw(self):
        import theory315_interfaces as interfaces
        from theory261_search import ObjectRegistry
        from theory258_constructors import GuardError
        derived={"NativePrimitiveIntegralFamily","NativeOctonionicTraceModule"}
        raw={sort for _,sort,_,_ in interfaces.SPECS if sort not in derived}
        for sort in derived:
            with self.assertRaises(GuardError):
                ObjectRegistry([{"id":"forged","type":sort,"value":{}}],extra_raw_types=raw)
        malformed=self.metric_packet();malformed["covector"]=(2,3,5)
        with self.assertRaises(GuardError):
            ObjectRegistry([{"id":"tuple","type":"PrimitiveIntegralPortInput","value":malformed}],extra_raw_types=raw)
        rule=next(r for r in interfaces.RULES if r.name=="varying-linear-Hom")
        self.assertEqual(rule.output,"NativeVaryingLinearHomAnalysis")
        composed={i.name for i in interfaces.INTERFACES}
        self.assertIn("primitive-port-to-minimum",composed)
        self.assertIn("octonionic-trace-to-residual",composed)


if __name__=="__main__":unittest.main()
