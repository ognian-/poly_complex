from copy import deepcopy
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from theory269_source_annotations import apply_clarifications

class AnnotationTests(unittest.TestCase):
    def test_additive_interpretation_and_distinct_receivers(self):
        p=Path(__file__).resolve().parents[1]/'theory269-source-clarifications.json'
        packet=json.loads(p.read_text())
        rows={'coord-t269-AC-fresh':{'values':[16,6,4078,17,64]},'t269-policy':{'text':'historical wording'},'other':{'value':1}}
        s=SimpleNamespace(metadata=SimpleNamespace(rows=deepcopy(rows)),reviewed=SimpleNamespace(rows={}))
        apply_clarifications(s,packet)
        self.assertEqual(s.metadata.rows['coord-t269-AC-fresh']['values'],rows['coord-t269-AC-fresh']['values'])
        self.assertEqual(s.metadata.rows['coord-t269-AC-fresh']['coordinate_binding_supplement']['online_quota_per_case'],384)
        self.assertEqual(s.metadata.rows['t269-policy']['text'],'historical wording')
        self.assertEqual(s.metadata.rows['other'],rows['other']);self.assertEqual(s.reviewed.rows,{})
        self.assertIn('same exact heat',s.metadata.rows['t269-policy']['source_interpretation_warning']['reason'])
    def test_no_duplicate_or_promotion(self):
        p={'schema':'Theory269SourceInterpretationSupplement-v1','automatic_promotions':1,'clarifications':[]}
        with self.assertRaises(ValueError):apply_clarifications(None,p)

if __name__=='__main__':unittest.main()
