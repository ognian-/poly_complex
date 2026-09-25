import unittest
from copy import deepcopy
from theory260_publication import refine_axis,specs

class PublicationTests(unittest.TestCase):
    def test_missing_field_axis_is_explicitly_added(self):
        r={'values':[[-19,3],[-17,7]],'axes':[{'name':'curvature','labels':[-19,-17]}]}
        before=deepcopy(r['values'])
        refine_axis(r,{'axis':1,'reviewed_labels':['curvature','multiplicity']})
        self.assertEqual(r['axes'][1],{'name':'field','labels':['curvature','multiplicity']})
        self.assertEqual(r['values'],before)
    def test_existing_field_axis_clarified(self):
        r={'values':[[0,1]],'axes':[{'name':'class','labels':[0]},{'name':'field','labels':['multiplicity']}]}
        refine_axis(r,{'axis':1,'reviewed_labels':['overlap','multiplicity']})
        self.assertEqual(len(r['axes']),2)
        self.assertEqual(r['axes'][1]['labels'],['overlap','multiplicity'])
    def test_unsupported_shape_not_repaired(self):
        for r in ({'values':[[0,1,2]],'axes':[{}]}, {'values':[[0,1]],'axes':[]}):
            with self.assertRaises(ValueError):refine_axis(r,{'axis':1,'reviewed_labels':['x','y']})
    def test_distinct_specs_and_authority(self):
        s=specs();self.assertEqual(len(s),32);self.assertEqual(len({r['slug'] for r in s}),32)
        self.assertEqual(sum(r['native_api'] is not None for r in s),26)
        self.assertEqual(next(r for r in s if r['slug']=='enriched-comparison')['authority'],'source-scoped only')

if __name__=='__main__':unittest.main()
