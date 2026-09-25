import unittest
from copy import deepcopy
from theory262_search import engine
from theory262_filtered import sample_linear,three_term_input,wire
from theory262_completed_roos import fixture
from theory260_equipment import discrete_category,discrete_profunctor
from theory260_planner import prof_json

class SearchTest(unittest.TestCase):
    def run_case(self,given,interface,names):
        e=engine(given);g=e.bind(interface,names)
        return e.search(g,reviewer='test',evidence='explicit-input',checker_budget=3)
    def test_filtered_native(self):
        r=self.run_case([{'id':'L','type':'FilteredSPCInput','value':sample_linear()}],'filtered-spc',['L'])
        self.assertEqual(r['status'],'constructed');self.assertEqual(r['result']['quotient_value'],[['1']]*6)
    def test_hpl_and_complete(self):
        for sort,value,iface in [('FilteredHPLInput',three_term_input(3)[0],'filtered-hpl'),
                                 ('StationaryCompleteRoosInput',fixture(),'completed-roos')]:
            r=self.run_case([{'id':'O','type':sort,'value':value}],iface,['O'])
            self.assertEqual(r['status'],'constructed')
    def test_comparison_and_family(self):
        p=discrete_category((0,))
        given=[{'id':s,'type':'FiniteProfunctor','value':prof_json(discrete_profunctor(p,p,{(0,0):tuple(range(n))}))}
               for s,n in [('H',1),('Z',2),('X',3)]]
        for iface,names in [('forward-comparison',['H','Z','X']),('backward-comparison',['H','Z','X']),('residual-families',['H','Z'])]:
            r=self.run_case(given,iface,names);self.assertEqual(r['status'],'constructed')
    def test_wrong_gain_not_a_solution(self):
        p=sample_linear();p['gain']=0
        r=self.run_case([{'id':'L','type':'FilteredSPCInput','value':p}],'filtered-spc',['L'])
        self.assertIsNone(r['certificate']);self.assertEqual(r['events'][0]['result']['status'],'rejected')
    def test_unknown_and_ambiguous_objects(self):
        given=[{'id':s,'type':'FilteredSPCInput','names':['same'],'value':sample_linear()} for s in ('a','b')]
        e=engine(given)
        self.assertEqual(e.translate('Compile the filtered equation same.')['status'],'ambiguous-input')
        self.assertEqual(e.translate('Compile the filtered equation absent.')['status'],'unresolved-input')

if __name__=='__main__':unittest.main()
