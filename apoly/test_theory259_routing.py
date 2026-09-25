from copy import deepcopy
import unittest
from theory259_routing import FORMS,cue_score,fuse

class RoutingTests(unittest.TestCase):
    def test_distinctive_cues_not_generic_residuals(self):
        for kind,row in FORMS.items():
            self.assertEqual(cue_score('a residual interface boundary question',{'cue_groups':row[4]}),0)
        self.assertGreater(cue_score('integer linear matrix equation over Z',{'cue_groups':FORMS['integral_affine_lift'][4]}),0)
    def test_foreign_numerical_words_do_not_force_receiver(self):
        self.assertEqual(cue_score('six factorizations and four candidates',{'cue_groups':FORMS['integral_affine_lift'][4]}),0)
    def test_family_dedup_retains_all_routes(self):
        c={'id':'a','atlas_ids':['old-a'],'family':'same','cue_score':1,'descriptor_id':'a'}
        d={**c,'id':'b','descriptor_id':'b'}
        p={'portfolio':[c,d],'alternatives':[]}
        f=fuse({'metadata':{'portfolio':[{'id':'old-a'}]}},p)
        self.assertEqual(len(f['portfolio']),1);self.assertEqual(len(f['deduplicated_routes']),2)
        self.assertEqual(f['guard_updates'],{})
    def test_same_source_file_not_enough_for_dedup(self):
        f=fuse({'metadata':{'portfolio':[{'id':'x','source':{'path':'same'}},{'id':'y','source':{'path':'same'}}]}},{'portfolio':[],'alternatives':[]})
        self.assertEqual(len(f['portfolio']),2)
    def test_cap_preserves_alternatives(self):
        p={'portfolio':[{'id':str(i),'atlas_ids':[],'descriptor_id':str(i),'family':str(i),'cue_score':1} for i in range(8)],'alternatives':[]}
        f=fuse({},p,4);self.assertEqual(len(f['portfolio']),4);self.assertEqual(len(f['alternatives']),4)

if __name__=='__main__':unittest.main()
