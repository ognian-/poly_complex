"""Freeze Theory315 before new proofs; explicitly validate prospective goals."""
import json
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha

def build():
    config=json.loads((ROOT/'search-current.json').read_text())
    paths=['AGENTS.md','SETUP.md','benchmark-halo-protocol.md','corpus-observatory.md',
           'atlas-trajectory-synthesis-protocol.md','mechanism-discovery-protocol.md',
           'search-manual.md','search-current.json','global-relation-complex-roadmap.md',
           'theory314-successor-seed.md','theory314-closure.json','theory314-runtime-dependencies.json',
           'theory314-conditioned-halo.json','theory314-policy.json','theory315-plan.md',
           'apoly/theory315_baseline.py',*config['data'].values()]
    install('theory315-baseline.json',json_data({'schema':'Theory315Baseline-v1',
      'commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in paths],
      'current_config':config,'first_work':40280,'last_work':40319,
      'inherited_hard_obligations':15,'automatic_promotions':0}))
    questions=[('H','explicit isogeny degree three kernel rational map non Tate cycle'),
      ('W','relative Thom cup one chain homotopy algebraic boundary'),
      ('A','higher Hom varying linear component filtered contraction obstruction'),
      ('M','primitive integral covector saturated kernel basis boundary minimum'),
      ('F','Grushin Heisenberg operator domain measure spectral gap'),
      ('R','octonion multiplication tensor trace module associator projection fold')]
    install('theory315-search-questions.json',json_data({'schema':'Theory315FrozenQueries-v1',
      'configuration':config['data'],'per_arm_limit':2,
      'questions':[{'id':k,'text':v} for k,v in questions],'automatic_promotions':0}))
    from theory261_search import _goal
    from theory314_interfaces import engine
    runner=engine([])
    cases=[('metric','PrimitiveIntegralPortInput',{'coefficient':'Z','receiver':'positive-three-state-integral-lattice',
               'covector':[2,3,5],'boundary':7},'primitive-integral-family','primitive-integral-minimum','NativePrimitiveIntegralMinimum'),
      ('rdic','OctonionicTraceInput',{'coefficient':'C','receiver':'central-supported-octonionic-module',
               'trace_parameter':'1/3'},'octonionic-trace-module','octonionic-multiplication-residual','NativeOctonionicMultiplicationResidual')]
    rows=[]
    for name,sort,value,first,last,out in cases:
        goal={'label':'prospective-'+name,'output_type':out,'accepted_statuses':['constructed'],
          'alternatives':[{'rule':last,'inputs':[{'rule':first,'inputs':[{'object':'supplied'}]}]}]}
        assert _goal(goal)==goal
        assert first not in runner._rules and last not in runner._rules
        try: runner.plan(goal,max_steps=2,max_nodes=24,max_candidates=3)
        except ValueError as exc:
            assert str(exc)=='unknown expression receiver',str(exc)
            outcome={'status':'undeclared-required-constructor','error':str(exc)}
        else: raise AssertionError('unexpected predecessor constructor')
        rows.append({'id':name,'given':[{'id':'supplied','type':sort,'value':value}],
          'goal':goal,'bounds':{'max_steps':2,'max_nodes':24,'max_candidates':3,'checker_budget':2},
          'goal_schema_validated':True,'inherited_plan':outcome,'raw_sort_not_registered':sort not in runner.registry.raw_types,
          'first_origin':'manual prospective receiver question; before new mathematical construction and implementation',
          'missing_rules':[first,last]})
    install('theory315-prospective-questions.json',json_data({'schema':'Theory315Prospective-v1',
      'baseline':{'path':'theory315-baseline.json','sha256':file_sha(ROOT/'theory315-baseline.json')},
      'questions':rows,'predecessor_rules':len(runner._rules),'automatic_promotions':0}))
    print('PASS baseline; two schema-valid prospective constructor deficits, before new proofs')

if __name__=='__main__':build()
