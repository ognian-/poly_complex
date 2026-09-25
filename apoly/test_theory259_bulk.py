"""Third-tranche controls: sample, source role, strict emitter and payloads."""
import ast
from collections import Counter
from copy import deepcopy
import gzip
import json
import unittest
from theory257_adjudication import ROOT, digest, file_sha
from theory258_bulk_histories import eligible_history, eligible_canonical
from theory258_bulk_native_strict import StrictNativeRouteEmitter, invalidate_targets
from theory257_route_history_kernels import RESIDUAL
from theory259_bulk_selection import choose, selected, MANIFEST, exclusion
from theory259_bulk_review import complete, OUT, EXCEPTIONS, SUMMARY
from theory259_bulk_tail import ThirdTail, OUTPUT as TAIL


class SamplingTests(unittest.TestCase):
    def setUp(self):
        self.rows=[{"record_id":f"n{i}","collection":"nodes","stratum":"old"} for i in range(10)]
        self.quotas=[{"collection":"nodes","era":"old","population":10,"selected":3}]
        self.excluded={("nodes","n0"),("nodes","n1")}

    def test_order_independent_and_exact_conditional_quota(self):
        left=choose(self.rows,self.quotas,self.excluded)
        self.assertEqual(left,choose(list(reversed(self.rows)),self.quotas,self.excluded))
        self.assertEqual(left[1][0]["conditional_inclusion_fraction"],[3,8])
        self.assertFalse({("nodes",r["record_id"]) for r in left[0]}&self.excluded)

    def test_unknown_exclusion_duplicate_global_id_capacity_fail_closed(self):
        for rows,quota,excluded in ((self.rows+[{**self.rows[0],"collection":"edges"}],self.quotas,self.excluded),
                (self.rows,self.quotas,self.excluded|{("nodes","missing")}),
                (self.rows,[{**self.quotas[0],"selected":9}],self.excluded)):
            with self.assertRaises(ValueError):choose(rows,quota,excluded)

    def test_prospective_role_does_not_affect_selection(self):
        changed=[{**r,"assistant_family_hint":"hard","status":"proved"} for r in self.rows]
        self.assertEqual([r["record_id"] for r in choose(self.rows,self.quotas,self.excluded)[0]],
                         [r["record_id"] for r in choose(changed,self.quotas,self.excluded)[0]])


class AuthorityTests(unittest.TestCase):
    def test_every_complete_role_preserves_payload_and_does_not_promote(self):
        p={"id":"x","opaque":[1,{"coefficient":"Z","guard":"native filler due"}]}
        row={"record_id":"x","collection":"nodes","stratum":"old","payload":p,"payload_sha256":digest(p)}
        verdict={"record_id":"x","record_role_verified":True,"mathematical_claim_verified":False,
            "automatic_promotions":0,"retained_claim":{"scope":"declaration"},"support_sources":[{"path":"native"}],"retained_debt":["receiver due"]}
        result=complete(row,verdict,"test")
        self.assertEqual(result["selected_payload"],p)
        for key,value in (("mathematical_claim_verified",True),("automatic_promotions",1),
                          ("support_sources",[]),("record_role_verified",False),
                          ("payload_sha256","wrong")):
            with self.assertRaises(ValueError):complete(row,{**verdict,key:value},"test")

    def test_old_mathematical_kernels_excluded_before_invocation(self):
        class Always:
            def matches(self,row):return True
        self.assertFalse(eligible_history(Always(),{"payload":{"evidence":RESIDUAL}}))
        self.assertFalse(eligible_canonical(Always(),{"payload":{"role":"native-gauge-orbit"}}))


class StrictEmitterTests(unittest.TestCase):
    def fixture(self):
        e=object.__new__(StrictNativeRouteEmitter)
        e._strict_started=True;e.errors=[];e.rows={"prior":{}};e.prefix="RWO";e.route_helper=None
        return e

    def test_unknown_assignment_or_control_discards_all_partial_rows(self):
        for source in ("value=unknown()", "if unknown():\n value=1", "for value in unknown():\n pass"):
            e=self.fixture()
            with self.assertRaises(ValueError):e.walk(ast.parse(source).body,{"value":7},[])
            self.assertEqual(e.rows,{})

    def test_unknown_prelude_invalidates_stale_scalar_and_container_targets(self):
        env={"x":1,"d":{"a":1},"i":2}
        invalidate_targets(ast.parse("if unknown():\n x=2\n d['a']=3\n for i in unknown():\n  pass").body[0],env)
        self.assertEqual(env,{})


class FrozenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=selected();cls.byid={r["record_id"]:r for r in cls.rows}

    def test_frozen_disjoint_union_and_26_strata(self):
        old,_=exclusion();keys={(r["collection"],r["record_id"]) for r in self.rows}
        self.assertEqual(len(keys),27987);self.assertEqual(len(old),55974);self.assertFalse(keys&old)
        self.assertEqual(len({(r["collection"],r["stratum"]) for r in self.rows}),26)
        m=json.loads((ROOT/MANIFEST).read_text());self.assertEqual(len(m["calibration_ids"]),208)

    def test_partition_preserves_every_source_payload(self):
        if not (ROOT/OUT).exists():self.skipTest("first role packet not frozen yet")
        seen=set()
        for r in map(json.loads,gzip.open(ROOT/OUT,"rt")):
            self.assertNotIn(r["record_id"],seen);seen.add(r["record_id"])
            source=self.byid[r["record_id"]]
            self.assertEqual(r["selected_payload"],source["payload"])
            self.assertEqual(r["payload_sha256"],digest(r["selected_payload"]))
            self.assertIs(r["mathematical_claim_verified"],False)
            self.assertIs(r["fresh_mathematical_result"],False)
        exceptions=json.loads((ROOT/EXCEPTIONS).read_text())["records"]
        for r in exceptions:
            self.assertNotIn(r["record_id"],seen);seen.add(r["record_id"])
            self.assertEqual(r["selected_payload"],self.byid[r["record_id"]]["payload"])
        self.assertEqual(len(seen),27440)
        self.assertEqual(Counter(r["collection"] for r in self.rows if r["record_id"] not in seen),{"residual_signatures":500,"coordinates":47})

    def test_completed_tail_exact_partition_and_specific_debts(self):
        tail={r["record_id"]:r for r in map(json.loads,gzip.open(ROOT/TAIL,"rt"))}
        exceptions={r["record_id"] for r in json.loads((ROOT/EXCEPTIONS).read_text())["records"]}
        self.assertEqual(set(tail),exceptions);self.assertEqual(len(tail),63)
        self.assertIs(tail["P6872"]["retained_claim"]["well_formed_input_arity"],False)
        self.assertIs(tail["P6872"]["retained_claim"]["executable_binding_admissible"],False)
        self.assertNotIn("rank",tail["t158-h-curved"]["selected_payload"])
        self.assertIs(tail["t228-e-client-halo-registry"]["retained_claim"]["evidence_path_exists"],False)
        for row in tail.values():
            self.assertEqual(row["selected_payload"],self.byid[row["record_id"]]["payload"])
            self.assertIs(row["mathematical_claim_verified"],False)

    def test_changed_tail_operand_and_outside_id_rejected(self):
        ids={r["record_id"] for r in json.loads((ROOT/EXCEPTIONS).read_text())["records"]}
        engine=ThirdTail([self.byid[rid] for rid in ids])
        for rid in ("t196-cell-morphism-CM06","P6872","t168-nerve-cube-search-f0-0"):
            row=deepcopy(self.byid[rid]);row["payload"]["status"]="forged-proof"
            row["payload_sha256"]=digest(row["payload"])
            with self.assertRaises(ValueError):engine.adjudicate(row)
        outside=next(r for r in self.rows if r["record_id"] not in ids)
        with self.assertRaises(ValueError):engine.adjudicate(outside)

    def test_all_four_address_rejections_have_actual_Work_claims(self):
        packet=json.loads((ROOT/"adjudication/theory259/bulk-address-corrections-v1.json").read_text())
        self.assertEqual(len(packet["records"]),4)
        for row in packet["records"]:
            claim=row["retained_claim"]
            self.assertIsInstance(claim["addressed_work"],int)
            self.assertNotEqual(claim["addressed_work"],claim["actual_receipt_work"])
            self.assertIs(claim["receipt_identity_compatible"],False)
            self.assertIs(claim["underlying_mathematical_theorem_disproved"],False)
        mismatch=next(r for r in packet["records"] if r["record_id"]=="P13492")
        self.assertIs(mismatch["retained_claim"]["addressed_work_links_selected_receipt"],False)

    def test_all_500_residuals_keep_literal_semantics_without_vanishing_proof(self):
        path=ROOT/"adjudication/theory259/bulk-residual-review-v1.jsonl.gz"
        rows={r["record_id"]:r for r in map(json.loads,gzip.open(path,"rt"))}
        self.assertEqual(set(rows),{r["record_id"] for r in self.rows if r["collection"]=="residual_signatures"})
        self.assertEqual(len(rows),500)
        for rid,r in rows.items():
            p=self.byid[rid]["payload"];literal=r["literal_record_semantics"]
            self.assertEqual(r["selected_payload"],p)
            self.assertEqual(literal["historical_zero_means_field"],p["zero_means"])
            self.assertEqual(literal["named_loss_or_obligation_field"],p["kernel"])
            self.assertIs(literal["actual_carrier_map_and_witness_supplied"],False)
            self.assertIs(r["mathematical_claim_verified"],False)
            self.assertIs(r["retained_claim_fields"]["zero_field_is_not_formal_vanishing_equivalence"],True)
        for rid,count in (("T165-SIDECAR-REJECT-EdgeWithoutEndpoints",62),
                          ("T165-SIDECAR-REJECT-OutOfBoundIncidenceCardinality",3053)):
            binding=rows[rid]["native_declaration_bindings"][0]["native_literal"]
            self.assertEqual(binding["count"],count);self.assertEqual(binding["bounds"],[3,12])
        for rid in ("T220-RESIDUAL-BENCHMARK-2","T220-RESIDUAL-BENCHMARK-4","T221-RESIDUAL-BENCHMARK-4"):
            self.assertIsInstance(rows[rid]["selected_payload"]["kernel"],list)

    def test_residual_scope_and_forged_native_semantics_reject(self):
        from theory259_bulk_residuals import ResidualReview
        rid="T165-SIDECAR-REJECT-EdgeWithoutEndpoints"
        source=self.byid[rid];engine=ResidualReview([source])
        outside=next(r for r in self.rows if r["record_id"]!=rid)
        with self.assertRaises(ValueError):engine.adjudicate(outside)
        changed=deepcopy(source);changed["payload"]["zero_means"]="unconditional theorem"
        changed["payload_sha256"]=digest(changed["payload"])
        with self.assertRaises(ValueError):engine.adjudicate(changed)

    def test_frozen_strict_audit_partition_and_calibration_denominators(self):
        audit=json.loads((ROOT/"adjudication/theory259/bulk-native-strict-audit-v1.json").read_text())
        self.assertEqual(audit["selected"],2177)
        self.assertEqual(sum(r["selected"] for r in audit["factories"].values()),2177)
        self.assertEqual(sum(r["direct_declarations"] for r in audit["factories"].values()),19)
        self.assertIs(audit["strict_emitter_used_from_outset"],True)
        self.assertIs(audit["all_source_pins_unchanged"],True)
        self.assertIs(audit["historical_mathematical_generators_replayed"],False)
        self.assertEqual(audit["code_sha256"],file_sha(ROOT/"apoly/theory259_bulk_finalize.py"))
        partition=json.loads((ROOT/"adjudication/theory259/bulk-final-partition-v1.json").read_text())
        self.assertEqual(partition["reviewed_records_in_this_lane"],27940)
        self.assertEqual(partition["source_identity_rejections"],4)
        self.assertEqual(partition["reviewed_records_in_this_lane"]+partition["coordinates_separate_lane"],27987)
        calibration=json.loads((ROOT/"adjudication/theory259/bulk-calibration-partial-v1.json").read_text())
        self.assertEqual((calibration["selected"],calibration["source_roles_complete"],calibration["pending_coordinate_roles"]),(208,192,16))
        self.assertEqual({r["record_id"] for r in calibration["records"]},set(json.loads((ROOT/MANIFEST).read_text())["calibration_ids"]))
        self.assertEqual(calibration["independent_mathematical_proofs"],0)
        completed=json.loads((ROOT/"adjudication/theory259/bulk-calibration-v1.json").read_text())
        self.assertEqual((completed["selected"],completed["source_roles_complete"],completed["pending_coordinate_roles"]),(208,208,0))
        self.assertEqual(sum(r["collection"]=="coordinates" for r in completed["records"]),16)
        for row in completed["records"]:
            self.assertIs(row["review_complete"],True)
            self.assertTrue(row["retained_claim"]);self.assertTrue(row["retained_debt"])
            self.assertEqual(row["selected_payload"],self.byid[row["record_id"]]["payload"])


if __name__=="__main__":unittest.main()
