"""Hostile source-role boundary tests, not finite mathematics replay."""
import ast,gzip,json,unittest
from collections import Counter
from theory257_adjudication import ROOT,digest
from theory258_bulk_native_memory import expression
from theory258_bulk_native_strict import StrictNativeRouteEmitter,invalidate_targets
from theory258_bulk_address_corrections import addressed_claim,CASES
from theory258_bulk_selection import selected,prior_selection


def fixture():
    e=object.__new__(StrictNativeRouteEmitter)
    e._strict_started=True;e.errors=[];e.rows={};e.prefix="RWO";e.route_helper=None
    return e


class StrictEmitterTests(unittest.TestCase):
    def test_unknown_data_assignment_never_reuses_stale_binding(self):
        e=fixture();env={"value":7}
        with self.assertRaises(ValueError):
            e.walk(ast.parse("value = unknown()\nproof_routes.append({'id':'RWO-1','role':'x','status':'x','works':[value]})").body,env,[])
        self.assertEqual(e.rows,{})

    def test_unknown_condition_rejects_emission_and_clears_prior_rows(self):
        e=fixture();e.rows["RWO-old"]={}
        with self.assertRaises(ValueError):
            e.walk(ast.parse("if unknown():\n proof_routes.append({'id':'RWO-1','role':'x','status':'x','works':[1]})").body,{},[])
        self.assertEqual(e.rows,{})

    def test_prelude_invalidation_removes_unknown_targets(self):
        env={"x":4,"d":{"a":4},"i":7}
        invalidate_targets(ast.parse("if unknown():\n x=8\n d['a']=9\n for i in unknown():\n  pass").body[0],env)
        self.assertEqual(env,{})

    def test_known_false_branch_does_not_emit(self):
        e=fixture();e.walk(ast.parse("if False:\n proof_routes.append({'id':'RWO-1','role':'x','status':'x','works':[1]})").body,{},[])
        self.assertEqual(e.rows,{})

    def test_arbitrary_call_and_invalid_map_are_rejected(self):
        for code in ("unknown(1)","map(int,[1])"):
            with self.assertRaises((ValueError,KeyError)):expression(ast.parse(code,mode="eval").body,{})


class FrozenPacketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.rows=selected();cls.byid={r['record_id']:r for r in cls.rows}

    def test_selection_disjoint_and_seven_collections_26_strata(self):
        _,old=prior_selection();keys={(r['collection'],r['record_id']) for r in self.rows}
        self.assertEqual(len(keys),27987);self.assertFalse(keys&old)
        self.assertEqual(len({r['collection'] for r in self.rows}),7)
        self.assertEqual(len({(r['collection'],r['stratum']) for r in self.rows}),26)

    def test_five_main_packets_disjoint_and_exact_frozen_payloads(self):
        names=['bulk-role-review-v1','bulk-history-review-v1','bulk-higher-review-v1','bulk-native-memory-v1','bulk-tail-review-v1']
        seen=set()
        for name in names:
            for line in gzip.open(ROOT/f'adjudication/theory258/{name}.jsonl.gz','rt'):
                r=json.loads(line);self.assertNotIn(r['record_id'],seen);seen.add(r['record_id'])
                self.assertEqual(r['payload_sha256'],self.byid[r['record_id']]['payload_sha256'])
                self.assertIs(r['mathematical_claim_verified'],False)
                self.assertIs(r['fresh_mathematical_result'],False)
        self.assertEqual(len(seen),27440)
        self.assertEqual(Counter(r['collection'] for r in self.rows if r['record_id'] not in seen),{'residual_signatures':500,'coordinates':47})

    def test_arity_defects_retained_not_promoted(self):
        tails={r['record_id']:r for r in map(json.loads,gzip.open(ROOT/'adjudication/theory258/bulk-tail-review-v1.jsonl.gz','rt'))}
        for rid in ('P6873','P6874'):
            p=self.byid[rid]['payload'];r=tails[rid]
            self.assertEqual(p['arity'],len(p['input_sorts'])+1)
            self.assertIs(r['retained_claim']['well_formed_input_arity'],False)
            self.assertIs(r['retained_claim']['executable_binding_admissible'],False)

    def test_addressed_uppercase_work_and_repair_are_not_null(self):
        packet=json.loads((ROOT/'adjudication/theory258/bulk-address-corrections-v1.json').read_text())
        for r in packet['records']:
            c=r['retained_claim'];self.assertEqual(c['addressed_work'],CASES[r['record_id']][0])
            self.assertNotEqual(c['addressed_work'],c['actual_receipt_work'])
            self.assertIs(c['receipt_identity_compatible'],False)
            self.assertIs(c['underlying_mathematical_theorem_disproved'],False)

    def test_copied_work_header_or_missing_exact_link_rejected(self):
        with self.assertRaises(ValueError):addressed_claim('# Work 13014 -- x\nClaim 182.230 (evidence/x.json)',12854,'evidence/x.json')
        with self.assertRaises(ValueError):addressed_claim('# Work 12854 -- x\nClaim 182.70',12854,'evidence/x.json')

if __name__=='__main__':unittest.main()
