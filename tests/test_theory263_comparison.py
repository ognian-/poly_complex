import unittest
from copy import deepcopy
from theory263_comparison import construct,fixture,search,Incoming,Outgoing,check_legs
from theory262_equipment import NaturalTransformation,search_transformation
from theory260_equipment import (discrete_category,discrete_profunctor,coend_compose,
    GuardError,c2_action_groupoid,identity_profunctor,profunctor_from_functions)
from theory260_planner import prof

class PrescribedTest(unittest.TestCase):
    def test_swap_both_routes(self):
        for mode in ('forward','backward'):
            r=construct(fixture(mode=mode));self.assertEqual(r['status'],'constructed')
            self.assertEqual(r['incoming_count'],1)
    def test_conflict_both_routes(self):
        for mode in ('forward','backward'):
            r=construct(fixture(mode=mode,conflict=True));self.assertEqual(r['status'],'obstructed')
            self.assertEqual(r['candidates_tested'],0);self.assertTrue(r['constraint_conflict'])
    def test_unconstrained_constant_is_wrong(self):
        f=fixture();H,Z,X=[prof(f[k]) for k in ('H','Z','X')];P=coend_compose(X,H).profunctor
        alpha=search_transformation(P,Z)['witness'];U=prof(f['incoming'][0]['U'])
        leg=Incoming(NaturalTransformation(U,P,{(0,0,0):0,(0,0,1):1}),
                     NaturalTransformation(U,Z,{(0,0,0):1,(0,0,1):0}))
        with self.assertRaises(GuardError):check_legs(alpha,[leg])
    def test_outgoing(self):
        f=fixture();f['incoming']=[]
        f['outgoing']=[{'V':f['Z'],'right':[1,0],'target':[0,1]}]
        for mode in ('forward','backward'):
            f['mode']=mode;self.assertEqual(construct(f)['status'],'constructed')
    def test_nonbijective_and_bijection_guard(self):
        f=fixture();f['Z']=f['H'];f['incoming']=[]
        self.assertEqual(construct(f)['status'],'constructed')
        f['bijective']=True;self.assertEqual(construct(f)['status'],'obstructed')
    def test_zero_budget(self):
        for mode in ('forward','backward'):
            f=fixture(mode=mode);f['budget']=0
            self.assertEqual(construct(f)['status'],'budget-stop')
    def test_wrong_component_arity(self):
        f=fixture();f['incoming'][0]['left']=[0]
        with self.assertRaises(GuardError):construct(f)
    def test_unknown_mode(self):
        f=fixture();f['mode']='guess'
        with self.assertRaises(GuardError):construct(f)
    def test_budget_includes_residual(self):
        r=construct(fixture(mode='backward'))
        self.assertGreaterEqual(r['candidates_tested'],r['residual_candidates'])
    def test_wrong_outgoing_target(self):
        f=fixture();f['outgoing']=[{'V':f['H'],'right':[0,0],'target':[1,1]}]
        with self.assertRaises(GuardError):construct(f)
    def test_nontrivial_category_pointwise_nonempty_naturality_obstruction(self):
        # A singleton with trivial C2 action has no equivariant map to a free
        # orbit, although every component point has two admissible values.
        pt=discrete_category((0,));c2=c2_action_groupoid((0,),{0:0})
        X=profunctor_from_functions(pt,c2,{(0,0):(0,)},
            lambda f,b,x:x,lambda a,g,x:x)
        Z=profunctor_from_functions(pt,c2,{(0,0):(0,1)},
            lambda f,b,x:x,lambda a,g,x:(x+g[1])%2)
        H=identity_profunctor(c2)
        P=coend_compose(X,H).profunctor
        # A named outgoing square still admits both pointwise choices.
        leg=Outgoing(NaturalTransformation(Z,X,{(0,0,x):0 for x in (0,1)}),
            NaturalTransformation(P,X,{(0,0,x):0 for x in P.fibers[0,0]}))
        for mode in ('forward','backward'):
            r=search(H,Z,X,outgoing=[leg],mode=mode,budget=32)
            self.assertEqual(r['status'],'obstructed')
            self.assertFalse(r['pointwise_conflicts'])
            self.assertTrue(all(r['allowed_values'].values()))
            self.assertEqual(len(r['tested']),2)
            self.assertTrue(all(not t['accepted'] and 'naturality' in t['failure']
                                for t in r['tested']))
            stopped=search(H,Z,X,outgoing=[leg],mode=mode,
                           budget=1 if mode=='forward' else 4)
            self.assertEqual(stopped['status'],'budget-stop')

if __name__=='__main__':unittest.main()
