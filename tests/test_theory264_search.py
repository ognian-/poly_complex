import sys
from pathlib import Path
import unittest
from copy import deepcopy
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'apoly'))
from theory264_search import engine, resolve_statistic, family_portfolio
from theory264_ac_receiver import ORDINARY
from theory264_plane_cover import FAMILY


def given():
    return [{'id':'measure','type':'PositiveFeatureMeasure','value':{
        'carrier_id':'three-points','support_ids':['a','b','c'],'masses':[1,1,1],'features':[[0],[1],[2]]}},
        {'id':'statistic','type':'FiniteStatistic','value':{
        'carrier_id':'three-points','support_ids':['a','b','c'],'labels':[0,0,1]}}]


def run(search, interface, names):
    return search.search(search.bind(interface,names), reviewer='Theory264 test', evidence='exact supplied fixture', checker_budget=1)


class NativeSearchTests(unittest.TestCase):
    def rejected(self, result):
        self.assertEqual(result['status'], 'no-certificate')
        self.assertEqual(result['events'][-1]['result']['status'], 'rejected')

    def test_actual_pair_and_missing_resolver(self):
        e=engine(given()); self.assertEqual(resolve_statistic(e,'measure')['choices'],['statistic'])
        r=run(e,'statistical-fold',['measure','statistic']); self.assertEqual(r['status'],'constructed')
        self.assertEqual(resolve_statistic(engine(given()[:1]),'measure')['status'],'missing-input')

    def test_ambiguous_coinput_not_arbitrary_choice(self):
        records=given(); other=deepcopy(records[1]); other['id']='alternative'; records.append(other)
        self.assertEqual(resolve_statistic(engine(records),'measure')['status'],'ambiguous-input')

    def test_wrong_order_and_nonpositive_guard(self):
        records=given(); records[1]['value']['support_ids']=['b','a','c']; e=engine(records)
        self.assertEqual(resolve_statistic(e,'measure')['status'],'missing-input')
        self.rejected(run(e,'statistical-fold',['measure','statistic']))
        records=given();records[0]['value']['masses'][0]=-1
        self.rejected(run(engine(records),'statistical-fold',['measure','statistic']))

    def test_ac_exact_packet_and_bad_shortcut(self):
        obj={'id':'ac','type':'ACReplayInput','value':{'source':[[1,2],[2]],'moves':[3], 'spec':ORDINARY,'target':[[1],[2]]}}
        self.assertEqual(run(engine([obj]),'ac-replay',['ac'])['status'],'constructed')
        obj['value']['moves']=[]
        self.rejected(run(engine([obj]),'ac-replay',['ac']))

    def test_plane_scheme_guard(self):
        obj={'id':'cover','type':'PlaneCoverTransportInput','value':{
            'unit_exponent':1,'central_t':2,'reduced_source':False,'family':FAMILY}}
        self.assertEqual(run(engine([obj]),'plane-cover-transport',['cover'])['status'],'constructed')
        obj['value']['reduced_source']=True
        self.rejected(run(engine([obj]),'plane-cover-transport',['cover']))

    def test_diversity_retains_alternatives(self):
        rows=[{'id':i} for i in ['h1','h2','h3','m1','c1']]
        p=family_portfolio(rows,dict.fromkeys(['h1','h2','h3'],'one-history'),3)
        self.assertEqual([r['id'] for r in p['selected']],['h1','m1','c1'])
        self.assertEqual([r['id'] for r in p['deferred']],['h2','h3'])


if __name__=='__main__':unittest.main()
