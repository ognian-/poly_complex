from dataclasses import asdict,replace
import unittest
import theory264_ac_receiver as ac
import theory267_ac_graph as graph
import theory268_ac_transport as t
import theory268_ac_experiment as exp


class Theory268AC(unittest.TestCase):
    def test_general_swap_small_complete(self):
        for source in graph.states_at_cap(3):
            cert=t.swap(source)
            self.assertEqual(cert.target,t.swapped(source))
            self.assertEqual(cert.atomic_length,0 if source[0]==source[1] else 4+min(map(len,source)))
        source=((1,3),(2,-3),(3,1))
        self.assertEqual(t.swap(source,0,2,ac.STABLE).target,t.swapped(source,0,2))

    def test_fixed_frame_equivariance(self):
        for source in graph.states_at_cap(2):
            for move in range(14):
                self.assertEqual(t.swapped(ac.apply(source,move)),ac.apply(t.swapped(source),t.relabel_move(move,(1,0))))
        with self.assertRaises(ac.GuardError):t.relabel_move(14,(1,0),ac.STABLE)
        with self.assertRaises(ac.GuardError):t.relabel_move(0,(False,True))
        with self.assertRaises(ac.GuardError):t.permute(ac.TARGET,[1,0])

    def test_lift_fibre_and_paid_target(self):
        source=((2,),(1,));packet=t.lift(source,[],target=ac.TARGET)
        self.assertEqual(packet['certificate']['atomic_length'],5)
        self.assertEqual(packet['certificate']['work'],18)
        self.assertEqual(packet['certificate']['peak_total_length'],4)
        with self.assertRaises(ac.GuardError):t.lift(source,[],target=ac.TARGET,limits=ac.Limits(4,5,600))
        with self.assertRaises(ac.GuardError):t.lift(source,[],target=ac.TARGET,limits=ac.Limits(40,3,600))
        path=(2,1,3,8)
        edges=t.representative_edges(ac.TARGET,path)
        for start in [ac.TARGET,t.swapped(ac.TARGET)]:
            packet=t.lift(start,edges)
            expected=path if start==ac.TARGET else tuple(t.relabel_move(m,(1,0)) for m in path)
            self.assertEqual(packet['certificate'],asdict(ac.replay(start,expected)))
        bad=[dict(edges[0],target_fibre=1-edges[0]['target_fibre'])]
        with self.assertRaises(ac.GuardError):t.lift(ac.TARGET,bad)

    def test_cost_lies_and_coherence(self):
        cert=t.swap(ac.TARGET)
        with self.assertRaises(ac.GuardError):ac.check_certificate(replace(cert,atomic_length=0))
        source=((1,2),(2,))
        swap=t.swap(source)
        # sigma is endpoint involutive, but the chosen two paid transports are not a zero-cost identity.
        back=t.swap(swap.target)
        composite=ac.compose(swap,back)
        self.assertEqual(composite.target,source)
        self.assertGreater(composite.atomic_length,0)
        self.assertEqual(composite.work,swap.work+back.work-sum(map(len,swap.target)))

    def test_guide_synthetic_and_budget(self):
        heat,model=exp.guide(2,2)
        self.assertTrue(model['fold_literal_heat_equal'])
        for arm in ('symbolic-length','heat-literal','heat-fold'):
            result=exp.search(((2,),(1,)),arm,heat,budget=4)
            self.assertEqual(result['status'],'bounded_stop')
            self.assertEqual(result['online_native_calls'],4)
            result=exp.search(((2,),(1,)),arm,heat,budget=5)
            self.assertEqual(result['status'],'found')
            self.assertEqual(result['online_native_calls'],5)


if __name__=='__main__':unittest.main()
