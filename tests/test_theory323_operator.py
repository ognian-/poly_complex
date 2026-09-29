"""Maintained CLI boundaries; small fixtures do not replay historical campaigns."""
from copy import deepcopy
from dataclasses import dataclass
import io
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory323_search as cli

CONFIG={'backend':'theory267_live_search','data':{'atlas':'atlas-deltas/theory267/atlas/manifest-v3.json',
    'grammar':'atlas-deltas/theory267/grammar-manifest.json','coordinates':'theory267-coordinate-delta.json',
    'registry':'adjudication/theory267/operational-records-v1.jsonl.gz'}}
REQUEST={'interface':'rational-homology','inputs':['C']}
GIVEN=[{'id':'C','type':'RationalChain','value':{'coefficient':'Q','ranks':[1],'boundaries':[]}}]
GOAL={'output_type':'RationalHomology','alternatives':[{'rule':'rational-chain-contraction','inputs':[{'object':'C'}]}],
    'accepted_statuses':['constructed','obstructed'],'label':'rational-homology'}


class FakeLive:
    instances=[]
    def __init__(self,**kwargs):
        self.kwargs=kwargs;self.closed=False;self.runs=[];self.proposals=[]
        self.source=SimpleNamespace(query=self.query)
        self.instances.append(self)
    def verify(self):pass
    def query(self,q,limit=4):return {'question':q,'limit':limit,'retrieval_only':True}
    def propose(self,q,max_steps=4):
        self.proposals.append(q)
        return {'translation':{'status':'bound','goal':deepcopy(GOAL)},'construction_plan':{'unexecuted':True}}
    def run(self,envelope,**kwargs):
        self.runs.append(kwargs)
        if kwargs['goal']!=GOAL:raise ValueError('independent goal differs')
        return {'status':'constructed','checker_calls':1}
    def close(self):self.closed=True


class SearchManualTests(unittest.TestCase):
    def setUp(self):FakeLive.instances=[]
    def invoke(self,argv,inputs=None):
        stdout,stderr=io.StringIO(),io.StringIO()
        backend=SimpleNamespace(AtlasObjectBoundSearch=FakeLive,CURRENT=CONFIG['data'])
        files={'request':REQUEST,'given':GIVEN,'goal':GOAL,**(inputs or {})}
        with patch.object(cli,'load_config',return_value=(CONFIG,{'path':'fixture','sha256':'fixture'})),\
             patch.object(cli,'load_backend',return_value=backend),\
             patch.object(cli,'read_json',side_effect=lambda path:deepcopy(files[path])),\
             patch('sys.stdout',stdout),patch('sys.stderr',stderr):
            status=cli.main(argv)
        return status,json.loads(stdout.getvalue() or stderr.getvalue())

    def test_planning_default_no_catalogue_or_execution(self):
        status,result=self.invoke(['native','--request','request','--given','given'])
        self.assertEqual(status,0);live=FakeLive.instances[0]
        self.assertEqual(live.runs,[]);self.assertFalse(live.kwargs['use_catalogue'])
        self.assertEqual(live.kwargs['given'],GIVEN);self.assertTrue(live.closed)
        self.assertEqual(result['result']['mode'],'planning-only')

    def test_execution_requires_all_external_authority_fields(self):
        base=['native','--request','request','--given','given','--execute']
        for extras in [[],['--reviewer','test','--evidence','fixture','--checker-budget','1']]:
            status,result=self.invoke(base+extras)
            self.assertEqual(status,2);self.assertEqual(result['status'],'rejected')
            self.assertFalse(FakeLive.instances)
        status,result=self.invoke(base+['--reviewer','test','--evidence','fixture','--checker-budget','1','--goal','goal'])
        self.assertEqual(status,0);self.assertEqual(FakeLive.instances[0].runs[0]['goal'],GOAL)
        self.assertEqual(result['result']['result']['status'],'constructed')

    def test_wrong_independent_goal_closes_without_success(self):
        bad={**GOAL,'label':'wrong'}
        status,result=self.invoke(['native','--request','request','--given','given','--execute',
            '--reviewer','test','--evidence','fixture','--checker-budget','1','--goal','goal'],{'goal':bad})
        self.assertEqual(status,2);self.assertTrue(FakeLive.instances[-1].closed)

    def test_query_does_not_native_propose(self):
        status,result=self.invoke(['query','arbitrary Hodge cycle','--limit','2'])
        self.assertEqual(status,0);self.assertEqual(FakeLive.instances[0].proposals,[])
        self.assertEqual(result['result']['limit'],2)

    def test_hostile_request_and_budgets(self):
        for request in ['unstructured question',{'interface':'x','inputs':[],'execute':True}]:
            status,_=self.invoke(['native','--request','request','--given','given'],{'request':request})
            self.assertEqual(status,2)
        status,_=self.invoke(['query','x','--limit','0']);self.assertEqual(status,2)
        status,_=self.invoke(['native','--request','request','--given','given','--checker-budget','1']);self.assertEqual(status,2)

    def test_current_chart_manifest_and_close(self):
        from theory323_source_index import ManagedChartDriver as CoherentAdaptiveAtlasSearchDriver
        args=cli.parser().parse_args(['chart','--request','chart'])
        with patch.object(cli,'read_json',return_value={'name':'fixture','channels':[],'beam_width':2}),\
             patch('theory323_source_index.ManagedChartDriver',autospec=True) as driver:
            driver.return_value.run.return_value={'proposal':True}
            self.assertEqual(cli.chart(args,CONFIG),{'proposal':True})
            self.assertEqual(driver.call_args.args[1],CONFIG['data']['atlas'])
            driver.return_value.close.assert_called_once()
        for q in [{'name':'x','unknown':1},{'name':'x','beam_width':-1},{'name':'x','relaxable_axes':['authority']},
                  {'name':'x','horn_first':'false'},{'name':'x','adaptive_axes':['invented']}]:
            with self.assertRaises(ValueError):cli.validate_chart(q)

    def test_coordinate_matching_keeps_types_and_errata(self):
        @dataclass
        class Handle:record_id:str
        rows=[{'id':'q','coordinate_type':'Rank','coefficient':'Q','values':[1]},
              {'id':'z','coordinate_type':'Rank','coefficient':'Z','values':[1]}]
        source=SimpleNamespace(global_index=SimpleNamespace(coordinates=rows,handle=lambda rid:Handle(rid)),
            metadata=SimpleNamespace(rows={'q':{'source_interpretation_warning':{'decision':'retained'}}}),
            reviewed=SimpleNamespace(rows={'q':{'text':'rational rank only'}}))
        args=cli.parser().parse_args(['coordinates','--coordinate-type','Rank','--coefficient','Q'])
        result=cli.coordinates(args,SimpleNamespace(source=source))
        self.assertEqual([r['declaration']['id'] for r in result['matches']],['q'])
        self.assertIn('source_interpretation_warning',result['matches'][0]['active_annotations'])

    def test_adapter_costs_are_not_coerced_or_negative(self):
        row={'name':'a','axis':'receiver','source':'A','target':'B','guard':'native input due','residual':'comparison debt'}
        cli.validate_adapters({'adapters':[row]})
        for cost in (-1,True,1.5,'2'):
            with self.assertRaises(ValueError):cli.validate_adapters({'adapters':[{**row,'cost':cost}]})
        with self.assertRaises(ValueError):cli.validate_adapters({'adapters':[{**row,'unknown':'x'}]})
        with self.assertRaises(ValueError):cli.validate_adapters({'adapters':[row],'commuting_squares':[['a','missing']]})

    def test_grammar_is_declaration_not_executor(self):
        @dataclass
        class Handle:record_id:str
        row={'id':'Pfixture','name':'Example','arity':2,'input_sorts':['A'],'output_sort':'B','semantic_executable':True}
        args=cli.parser().parse_args(['grammar','--input-sort','A'])
        with patch('theory253_global_index.grammar_chain',return_value=([row],{'Pfixture':Handle('Pfixture')})):
            hit=cli.grammar(args,CONFIG)['matches'][0]
        self.assertFalse(hit['declared_arity_matches_inputs'])
        self.assertFalse(hit['execution_binding_admitted_by_this_command'])
        args.limit=0
        with self.assertRaises(ValueError):cli.dispatch(args,CONFIG)

    def test_config_rejects_import_and_path_escape(self):
        for config in [{**CONFIG,'backend':'os'},{**CONFIG,'backend':'../evil'},
            {**CONFIG,'data':{**CONFIG['data'],'atlas':'../outside.json'}}]:
            with patch.object(cli,'read_json',return_value=config):
                with self.assertRaises(ValueError):cli.load_config('fixture')

    def test_missing_backend_dependency_is_reported(self):
        stderr=io.StringIO()
        with patch.object(cli,'load_config',return_value=(CONFIG,{'path':'fixture','sha256':'fixture'})),\
             patch.object(cli,'load_backend',side_effect=ModuleNotFoundError('No module named sympy')),\
             patch('sys.stderr',stderr):
            self.assertEqual(cli.main(['info']),2)
        self.assertIn('sympy',json.loads(stderr.getvalue())['reason'])


if __name__=='__main__':unittest.main()
