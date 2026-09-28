"""Pre-development queries and literal prospective missing-producer probe."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory296_source import DirectQuestionSearch

def build():
    deck=json.loads((ROOT/'theory314-search-questions.json').read_text())
    engine=DirectQuestionSearch(deck['configuration'])
    rows=[]
    try:
        for q in deck['questions']:
            result=engine.query(q['text'],limit=deck['per_arm_limit'])
            rows.append({'id':q['id'],'result':result})
            print(q['id'],[(arm,[p['id'] for p in result[arm]['portfolio']])
                           for arm in ('metadata','reviewed_roles')],flush=True)
    finally:
        engine.close()
    install('theory314-source-probes.json',json_data({
        'schema':'Theory314SourceProbes-v1','questions':rows,
        'deck_sha256':file_sha(ROOT/'theory314-search-questions.json'),
        'source_only':True,'automatic_promotions':0}))
    from theory313_interfaces import engine as native_engine
    packet=json.loads((ROOT/'theory314-prospective-question.json').read_text())
    runner=native_engine([])
    missing=[r for r in ('coupled-boundary-family','integral-boundary-minimum') if r not in runner._rules]
    assert len(missing)==2
    try:
        runner.plan(packet['goal'],max_steps=2,max_nodes=24,max_candidates=3)
    except ValueError as e:
        outcome={'status':'undeclared-required-constructor','error':str(e)}
    else:
        raise AssertionError('unexpected predecessor constructor')
    install('theory314-prospective-baseline.json',json_data({
        'schema':'Theory314ProspectiveBaseline-v1','question_sha256':file_sha(ROOT/'theory314-prospective-question.json'),
        'missing_rules':missing,'missing_raw_sort':'IntegralBoundaryDatum',
        'predecessor_rule_count':len(runner._rules),'plan_outcome':outcome,
        'interpretation':'named family and consumer absent from pinned engine, not a mathematical obstruction',
        'automatic_promotions':0}))

if __name__=='__main__':
    build()
