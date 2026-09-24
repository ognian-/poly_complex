"""Positive and hostile checks for the narrow incidence applicability kernels."""
import copy
import gzip
import json
from pathlib import Path
import unittest

from theory257_incidence_kernels import IncidenceKernels, koszul_d, word_product


class IncidenceKernelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).resolve().parents[1]
        cls.rows={r['record_id']:r for r in
                  (json.loads(x) for x in gzip.open(root/'adjudication/theory257/selected-records-v1.jsonl.gz','rt'))}
        cls.k=IncidenceKernels(root)

    def test_exact_link_instance(self):
        r=self.k.adjudicate(self.rows['RW3-SUBWORD-LINK-00364'])
        self.assertTrue(r['record_role_verified'])
        self.assertEqual(r['retained_claim']['link_facets'],3)
        self.assertEqual(r['retained_claim']['unused_face_size'],16)

    def test_selected_payload_mutation_rejected(self):
        row=copy.deepcopy(self.rows['RW3-SUBWORD-LINK-00364'])
        row['payload']['witness']['index']=364
        self.assertFalse(self.k.adjudicate(row)['record_role_verified'])

    def test_generic_receipt_not_link_constructor(self):
        r=self.k.adjudicate(self.rows['RW3-RECEIPT-00013'])
        self.assertTrue(r['record_role_verified'])
        self.assertFalse(r['mathematical_claim_verified'])
        self.assertEqual(r['disposition'],'supported-source-role-only')

    def test_schema_needs_actual_inputs(self):
        r=self.k.adjudicate(self.rows['P941'])
        self.assertTrue(r['record_role_verified'])
        self.assertFalse(r['mathematical_claim_verified'])
        self.assertEqual(r['kernel_id'],'guarded-sr-kernel-declaration')

    def test_exact_ordinary_product_hostile(self):
        r=self.k.adjudicate(self.rows['RW3-STANLEY-HOSTILE-00026'])
        self.assertTrue(r['mathematical_claim_verified'])
        self.assertNotEqual(r['retained_claim']['actual_coefficient'],r['retained_claim']['product_coefficient'])

    def test_nonvacuous_and_vacuous_koszul_distinct(self):
        yes=self.k.adjudicate(self.rows['rw3-sr-h00799'])
        no=self.k.adjudicate(self.rows['rw3-sr-h00905'])
        self.assertEqual(yes['retained_claim']['actual_cell_count'],2)
        self.assertTrue(yes['retained_claim']['nonvacuous'])
        self.assertEqual(no['retained_claim']['actual_cell_count'],0)
        self.assertFalse(no['retained_claim']['nonvacuous'])

    def test_sign_flip_breaks_second_boundary(self):
        gs=((1,0,0),(0,1,0),(0,0,1))
        boundary=koszul_d({((0,0,0),(0,1,2)):1},gs)
        self.assertFalse(koszul_d(boundary,gs))
        key=next(iter(boundary));boundary[key]*=-1
        self.assertTrue(koszul_d(boundary,gs))

    def test_pipe_actual_composed_maps(self):
        r=self.k.adjudicate(self.rows['rw3-cluster-h00216'])
        self.assertTrue(r['record_role_verified'])
        self.assertGreater(r['retained_claim']['independently_composed_middle_charts'],0)

    def test_stanley_not_ordinary_schubert(self):
        r=self.k.adjudicate(self.rows['rw3-stanley-h00501'])
        self.assertEqual(r['retained_claim']['left_multiplicity'],1)
        self.assertFalse(r['retained_claim']['ordinary_product_source_flag'])

    def test_fermat_applicability_not_geometric_reproof(self):
        r=self.k.adjudicate(self.rows['T148-FERMAT-028-4-13'])
        self.assertTrue(r['record_role_verified'])
        self.assertFalse(r['mathematical_claim_verified'])
        p=copy.deepcopy(self.rows['T148-FERMAT-028-4-13']['payload'])
        p['id']='T148-FERMAT-028-6-13'
        with self.assertRaises(ValueError):self.k.fermat(p)

    def test_invalid_generator_rejected(self):
        with self.assertRaises(ValueError):word_product(4,(4,))


if __name__=='__main__':unittest.main()
