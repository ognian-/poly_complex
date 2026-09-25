"""Fourth-tranche independent conservation and hostile source-role controls."""
import ast
from collections import Counter
from copy import deepcopy
import gzip
import json
import unittest
from theory257_adjudication import ROOT, digest, file_sha
from theory260_bulk_selection import choose, selected, exclusion, MANIFEST, RECORDS
from theory260_bulk_review import complete, OUT, EXCEPTIONS, SUMMARY


class SelectionControls(unittest.TestCase):
    def setUp(self):
        self.rows = [{"record_id": str(i), "collection": "nodes", "stratum": "old"} for i in range(9)]
        self.quotas = [{"collection": "nodes", "era": "old", "population": 9, "selected": 3}]
        self.excluded = {("nodes", str(i)) for i in range(3)}

    def test_deterministic_order_independent_conditional_selection(self):
        a = choose(self.rows, self.quotas, self.excluded)
        self.assertEqual(a, choose(list(reversed(self.rows)), self.quotas, self.excluded))
        self.assertEqual(a[1][0]["conditional_inclusion_fraction"], [3, 6])
        self.assertFalse({("nodes", r["record_id"]) for r in a[0]} & self.excluded)

    def test_role_labels_do_not_select_favorable_cases(self):
        changed = [{**r, "assistant_family_hint": "proved-easy", "status": "accepted"} for r in self.rows]
        ids = lambda rows: [r["record_id"] for r in choose(rows, self.quotas, self.excluded)[0]]
        self.assertEqual(ids(self.rows), ids(changed))

    def test_duplicates_unknown_exclusions_and_capacity_fail_closed(self):
        for rows, quotas, old in (
            (self.rows + [{**self.rows[0], "collection": "edges"}], self.quotas, self.excluded),
            (self.rows, self.quotas, self.excluded | {("nodes", "missing")}),
            (self.rows, [{**self.quotas[0], "selected": 7}], self.excluded)):
            with self.assertRaises(ValueError):
                choose(rows, quotas, old)


class AuthorityControls(unittest.TestCase):
    def test_completion_retains_full_payload_and_refuses_authority_cast(self):
        payload = {"id": "x", "guard": ["Q", "branch", {"opaque": [1, 2]}]}
        row = {"record_id": "x", "payload": payload, "payload_sha256": digest(payload),
               "collection": "nodes", "stratum": "old"}
        verdict = {"record_id": "x", "record_role_verified": True, "mathematical_claim_verified": False,
            "automatic_promotions": 0, "support_sources": [{"path": "source"}],
            "retained_claim": "declaration", "retained_debt": ["native instance due"]}
        self.assertEqual(complete(row, verdict, "test")["selected_payload"], payload)
        for key, value in (("mathematical_claim_verified", True), ("automatic_promotions", 1),
                           ("support_sources", []), ("retained_debt", []), ("payload_sha256", "wrong")):
            with self.assertRaises(ValueError):
                complete(row, {**verdict, key: value}, "test")
        rejection = {**verdict, "record_role_verified": False, "disposition": "reviewed-role-rejection"}
        self.assertIs(complete(row, rejection, "test")["record_role_verified"], False)

    def test_strict_unknown_control_clears_partial_output(self):
        from theory258_bulk_native_strict import StrictNativeRouteEmitter, invalidate_targets
        for code in ("x = unknown()", "if unknown():\n x = 1", "for x in unknown():\n pass"):
            e = object.__new__(StrictNativeRouteEmitter)
            e._strict_started = True; e.errors = []; e.rows = {"old": {}}; e.prefix = "RWO"; e.route_helper = None
            with self.assertRaises(ValueError):
                e.walk(ast.parse(code).body, {"x": 10}, [])
            self.assertEqual(e.rows, {})
        env = {"x": 1, "a": {"k": 2}}
        invalidate_targets(ast.parse("if unknown():\n x = 2\n a['k'] = 3").body[0], env)
        self.assertEqual(env, {})

    def test_unchanged_mathematical_checkers_excluded_before_invocation(self):
        from theory258_bulk_histories import eligible_history, eligible_canonical
        from theory257_route_history_kernels import RESIDUAL
        class Always:
            def matches(self, row): return True
        self.assertFalse(eligible_history(Always(), {"payload": {"evidence": RESIDUAL}}))
        self.assertFalse(eligible_canonical(Always(), {"payload": {"role": "native-gauge-orbit"}}))


class FrozenControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = selected(); cls.byid = {r["record_id"]: r for r in cls.rows}

    def test_exact_fourth_disjoint_census_and_26_quotas(self):
        prior, pins = exclusion()
        keys = {(r["collection"], r["record_id"]) for r in self.rows}
        self.assertEqual((len(keys), len(prior), len(keys | prior)), (27987, 83961, 111948))
        self.assertFalse(keys & prior)
        manifest = json.loads((ROOT / MANIFEST).read_text())
        self.assertEqual(file_sha(ROOT / RECORDS), manifest["selected_records_sha256"])
        self.assertEqual(len(manifest["calibration_ids"]), 208)
        self.assertEqual(len({(r["collection"], r["stratum"]) for r in self.rows}), 26)
        actual = Counter((r["collection"], r["stratum"]) for r in self.rows)
        self.assertEqual(actual, Counter({(q["collection"], q["era"]): q["selected"] for q in manifest["strata"]}))
        self.assertEqual(manifest["mathematically_adjudicated_at_preparation"], 0)

    def test_primary_partition_retains_every_selected_record(self):
        if not (ROOT / OUT).exists(): self.skipTest("primary packet not yet frozen")
        done = list(map(json.loads, gzip.open(ROOT / OUT, "rt")))
        left = json.loads((ROOT / EXCEPTIONS).read_text())["records"]
        self.assertEqual(len(done) + len(left), 27440)
        self.assertEqual(len({r["record_id"] for r in done + left}), 27440)
        for record in done + left:
            self.assertEqual(record["selected_payload"], self.byid[record["record_id"]]["payload"])
            self.assertIs(record["mathematical_claim_verified"], False)
        for record in done:
            self.assertEqual(record["payload_sha256"], digest(record["selected_payload"]))
            self.assertIs(record["fresh_mathematical_result"], False)
            self.assertEqual(record["main_adjudication_status"], "pending")

    def test_residual_complete_with_literal_legacy_schema(self):
        path = ROOT / "adjudication/theory260/bulk-residual-review-v1.jsonl.gz"
        out = {r["record_id"]: r for r in map(json.loads, gzip.open(path, "rt"))}
        self.assertEqual(set(out), {r["record_id"] for r in self.rows if r["collection"] == "residual_signatures"})
        self.assertEqual(len(out), 500)
        for rid, record in out.items():
            p = self.byid[rid]["payload"]
            self.assertEqual(record["selected_payload"], p)
            self.assertIs(record["mathematical_claim_verified"], False)
            literal = record["literal_record_semantics"]
            self.assertIs(literal["actual_carrier_map_and_witness_supplied"], False)
            self.assertEqual(literal["historical_zero_means_field"], p.get("zero_means"))
        legacy = out["t155-residual-center"]
        self.assertIs(legacy["retained_claim"]["invented_standard_fields"], False)
        self.assertNotIn("kernel", legacy["selected_payload"])
        self.assertEqual(out["T165-SIDECAR-REJECT-PartialKernel"]["native_declaration_bindings"][0]["native_literal"]["count"], 87)
        for rid in ("T220-RESIDUAL-BENCHMARK-5", "T221-RESIDUAL-BENCHMARK-1"):
            self.assertIsInstance(out[rid]["selected_payload"]["kernel"], list)

    def test_residual_mutation_and_outside_allocation_rejected(self):
        from theory260_bulk_residuals import ResidualReview
        for rid in ("t155-residual-center", "T157-SCOPE-06", "T168-OPEN-HODGE-ARITHMETIC"):
            row = self.byid[rid]; engine = ResidualReview([row])
            changed = deepcopy(row); changed["payload"]["status"] = "proved-unconditional"
            changed["payload_sha256"] = digest(changed["payload"])
            with self.assertRaises(ValueError): engine.adjudicate(changed)
            outside = next(r for r in self.rows if r["record_id"] != rid)
            with self.assertRaises(ValueError): engine.adjudicate(outside)

    def test_fifty_tail_records_exactly_close_primary_queue_without_schema_repair(self):
        path = ROOT / "adjudication/theory260/bulk-tail-review-v1.jsonl.gz"
        out = {r["record_id"]: r for r in map(json.loads, gzip.open(path, "rt"))}
        expected = {r["record_id"] for r in json.loads((ROOT / EXCEPTIONS).read_text())["records"]}
        self.assertEqual(set(out), expected); self.assertEqual(len(out), 50)
        for rid, record in out.items():
            self.assertEqual(record["selected_payload"], self.byid[rid]["payload"])
            self.assertIs(record["mathematical_claim_verified"], False)
        for rid in ("P6877", "P6879", "P6884"):
            self.assertIs(out[rid]["retained_claim"]["well_formed_input_arity"], False)
            self.assertIs(out[rid]["retained_claim"]["executable_binding_admissible"], False)
        for rid in ("t155-h-strong", "t158-h-benchmarks", "t155-modular-parity"):
            self.assertNotIn("rank", out[rid]["selected_payload"])
        self.assertIn("t + (-1) = t - 1", out["ATLAS:T127:lean:015"]["retained_claim"]["actual_formal_statement"])
        self.assertIsInstance(out["t228-benchmark-categorical-kahler"]["selected_payload"]["features"][0], list)

    def test_tail_is_allocation_bound_and_forged_payload_rejects(self):
        from theory260_bulk_tail import FourthTail
        ids = {r["record_id"] for r in json.loads((ROOT / EXCEPTIONS).read_text())["records"]}
        engine = FourthTail([self.byid[rid] for rid in ids])
        for rid in ("P6240", "t170-boundary-dilation-5", "ATLAS:T127:lean:015"):
            row = deepcopy(self.byid[rid]); row["payload"]["status"] = "unconditional-theorem"
            row["payload_sha256"] = digest(row["payload"])
            with self.assertRaises(ValueError): engine.adjudicate(row)
        with self.assertRaises(ValueError):
            engine.adjudicate(next(r for r in self.rows if r["record_id"] not in ids))

    def test_rejected_binding_remains_counted_not_repaired_or_refuted(self):
        packet = json.loads((ROOT / "adjudication/theory260/bulk-address-corrections-v1.json").read_text())
        self.assertEqual(len(packet["records"]), 1)
        record = packet["records"][0]; claim = record["retained_claim"]
        self.assertEqual(record["record_id"], "t196-e-work-16774")
        self.assertEqual((claim["addressed_work"], claim["addressed_claim"], claim["actual_receipt_work"], claim["actual_receipt_claim"]),
                         (16774, "196.6", 16793, "196.25"))
        self.assertIs(claim["receipt_identity_compatible"], False)
        self.assertIs(claim["underlying_mathematical_theorem_disproved"], False)
        self.assertEqual(record["selected_payload"], self.byid[record["record_id"]]["payload"])

    def test_frozen_audit_and_family_code_pins(self):
        audit = json.loads((ROOT / "adjudication/theory260/bulk-native-strict-audit-v1.json").read_text())
        self.assertEqual(audit["selected"], 2146)
        self.assertEqual(sum(r["selected"] for r in audit["factories"].values()), 2146)
        self.assertIs(audit["all_source_pins_unchanged"], True)
        self.assertIs(audit["strict_emitter_used_from_outset"], True)
        self.assertIs(audit["historical_mathematical_generators_replayed"], False)
        self.assertIs(audit["native_emitters_reexecuted_by_this_audit"], False)
        for path, pin in audit["frozen_primary_code_pins"].items():
            self.assertEqual(file_sha(ROOT / path), pin)
        partition = json.loads((ROOT / "adjudication/theory260/bulk-final-partition-v1.json").read_text())
        self.assertEqual(partition["reviewed_records_in_this_lane"], 27940)
        self.assertEqual(partition["source_identity_rejections"], 1)
        self.assertEqual(partition["role_supported_without_rejection"], 27939)
        self.assertEqual(partition["reviewed_records_in_this_lane"] + partition["coordinates_separate_lane"], 27987)


if __name__ == "__main__": unittest.main()
