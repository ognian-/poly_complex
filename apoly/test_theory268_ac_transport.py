"""Post-run theorem challenges, separate from the frozen search comparison."""
from dataclasses import asdict
import itertools
import unittest
import theory264_ac_receiver as ac
import theory267_ac_graph as graph
import theory268_ac_transport as t


def naturality_checks():
    count=0;different=[]
    for source in graph.states_at_cap(2):
        for move in range(14):
            p=ac.replay(source,(move,));cs=t.swap(source);ct=t.swap(p.target)
            sigma_p=ac.replay(cs.target,(t.relabel_move(move,(1,0)),))
            left=ac.compose(cs,sigma_p);right=ac.compose(p,ct)
            assert left.target==right.target
            assert left.work==cs.work+p.work-sum(map(len,source))
            assert right.work==p.work+ct.work-sum(map(len,p.target))
            if (left.atomic_length,left.peak_total_length,left.work)!=(right.atomic_length,right.peak_total_length,right.work):
                different.append({'source':source,'native_move':move,'left':asdict(left),'right':asdict(right)})
            count+=1
    return {'checked_squares':count,'cost_unequal_squares':len(different),'first_cost_unequal':different[0]}


class TransportChallenges(unittest.TestCase):
    def test_paid_naturality_squares(self):
        result=naturality_checks()
        self.assertEqual(result['checked_squares'],686)
        self.assertGreater(result['cost_unequal_squares'],0)

    def test_rank_three_all_row_permutations(self):
        states=[((1,3),(2,-3),(3,1)),((1,),(1,),(3,))]
        moves=[i for i,m in enumerate(ac.move_table(ac.STABLE))
            if m.kind in ('invert','multiply','conjugate') and m.i<3
            and (m.j is None or m.j<3) and (m.letter is None or abs(m.letter)<=3)]
        self.assertEqual(len(moves),33)
        for source in states:
            for permutation in itertools.permutations(range(3)):
                for move in moves:
                    self.assertEqual(t.permute(ac.apply(source,move,ac.STABLE),permutation),
                        ac.apply(t.permute(source,permutation),t.relabel_move(move,permutation,ac.STABLE),ac.STABLE))

    def test_fixed_points_are_not_free_two_sheeted_fibres(self):
        source=((1,),(1,))
        self.assertEqual(source,t.swapped(source))
        self.assertEqual(t.fibre(source),0)
        self.assertEqual(t.swap(source).atomic_length,0)
        edges=t.representative_edges(source,(0,2))
        self.assertEqual(t.lift(source,edges)['certificate'],asdict(ac.replay(source,(0,2))))


if __name__=='__main__':unittest.main()
