from copy import deepcopy
import unittest
from theory259_incidence import construct

def diamond():
    return {'order':[[1,1,1,1],[0,1,0,1],[0,0,1,1],[0,0,0,1]],'partition':[0,1,1,2]}

def rewrite():
    return {'interface':{'vertices':2,'edges':[]},'left':{'vertices':3,'edges':[[0,1],[1,2]]},
      'right':{'vertices':2,'edges':[[0,1]]},'host':{'vertices':4,'edges':[[0,1],[1,2],[2,3]]},
      'interface_to_left':{'vertices':[0,2],'edges':[]},'interface_to_right':{'vertices':[0,1],'edges':[]},
      'match':{'vertices':[0,1,2],'edges':[0,1]},'boundary':[0,3]}

class IncidenceTests(unittest.TestCase):
    def test_diamond(self):
        r=construct('incidence_fold',diamond());self.assertEqual(r['status'],'constructed')
        self.assertEqual(r['restricted_zeta'],[[1,0,0],[1,1,0],[1,2,1]])
        self.assertEqual(r['restricted_moebius'],[[1,0,0],[-1,1,0],[1,-2,1]])
    def test_block_order_irrelevant(self):
        p=diamond();p['partition']=[2,1,1,0];self.assertEqual(construct('incidence_fold',p)['status'],'constructed')
    def test_nonconstant(self):
        p=diamond();p['partition']=[0,0,1,1];r=construct('incidence_fold',p)
        self.assertEqual(r['status'],'obstructed');self.assertNotEqual(*r['obstruction']['downset_counts'])
    def test_bad_orders_and_booleans(self):
        p=diamond();p['order'][1][0]=1;self.assertEqual(construct('incidence_fold',p)['status'],'rejected')
        p=diamond();p['partition'][0]=False;self.assertEqual(construct('incidence_fold',p)['status'],'rejected')
    def test_empty(self):
        r=construct('incidence_fold',{'order':[],'partition':[]});self.assertEqual(r['restricted_moebius'],[])
    def test_trace_torus(self):
        r=construct('partial_trace_chains',{'states':1,'actions':[[0],[0],[0]],'independent':[[0,1],[0,2],[1,2]],'max_cells':20})
        self.assertEqual(r['chain']['ranks'],[1,3,3,1]);self.assertEqual(r['rational_homology_ranks'],[1,3,3,1])
    def test_partial_trace_strip(self):
        r=construct('partial_trace_chains',{'states':2,'actions':[[0,1],[1,None]],'independent':[[0,1]],'max_cells':20})
        self.assertEqual(r['chain']['ranks'],[2,3,1]);self.assertEqual(r['rational_homology_ranks'],[1,1,0])
    def test_trace_domain_hostile(self):
        r=construct('partial_trace_chains',{'states':2,'actions':[[0,None],[1,None]],'independent':[[0,1]],'max_cells':20})
        self.assertEqual(r['status'],'obstructed');self.assertEqual(r['obstruction']['kind'],'domain-mismatch')
    def test_trace_budget(self):
        r=construct('partial_trace_chains',{'states':1,'actions':[[0],[0]],'independent':[[0,1]],'max_cells':2})
        self.assertEqual(r['status'],'budget-stop')
    def test_path_rewrite(self):
        r=construct('monic_graph_dpo',rewrite());self.assertEqual(r['status'],'constructed')
        self.assertEqual(r['result'],{'vertices':3,'edges':[[1,2],[0,1]]});self.assertEqual(r['result_boundary'],[0,2])
    def test_dangling(self):
        p=rewrite();p['host']['edges'].append([1,3]);r=construct('monic_graph_dpo',p)
        self.assertEqual(r['obstruction']['kind'],'dangling')
    def test_boundary_deletion(self):
        p=rewrite();p['boundary']=[1];self.assertEqual(construct('monic_graph_dpo',p)['obstruction']['kind'],'exposed-interface-deletion')
    def test_nonmonic(self):
        p=rewrite();p['match']['vertices']=[0,1,0];self.assertEqual(construct('monic_graph_dpo',p)['status'],'rejected')
    def test_parallel_edges_retained(self):
        p=rewrite();p['right']['edges']=[[0,1],[0,1]];r=construct('monic_graph_dpo',p)
        self.assertEqual(r['result']['edges'],[[1,2],[0,1],[0,1]])
    def test_interface_edges_glued_once(self):
        g={'vertices':2,'edges':[[0,1]]};i={'vertices':[0,1],'edges':[0]}
        p={'interface':g,'left':g,'right':g,'host':g,'interface_to_left':i,'interface_to_right':i,'match':i,'boundary':[0,1]}
        r=construct('monic_graph_dpo',p);self.assertEqual(r['result'],g)

if __name__=='__main__':unittest.main()
