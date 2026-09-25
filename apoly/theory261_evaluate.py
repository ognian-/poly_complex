"""Key-blind paired runs; answer-key adjudication is a separate operation."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory258_constructors import GuardError
from theory260_planner import plan as old_plan,execute as old_execute
from theory261_extensions import engine
from theory261_search import ref,step

def old_expression(candidate):
    expressions={}
    for s in candidate['steps']:
        expressions[s['id']]=step(s['rule'],*(expressions.get(i,ref(i)) for i in s['inputs']))
    return expressions.get(candidate['id'],ref(candidate['id']))

def run():
    freeze=json.loads((ROOT/'theory261-search-freeze-v2.json').read_text())
    for p,h in freeze['sources'].items():assert file_sha(ROOT/p)==h
    qpath='theory261-heldout-questions.json';questions=json.loads((ROOT/qpath).read_text())['questions']
    results=[]
    for q in questions:
        start=perf_counter();e=engine(q['given']);translated=e.translate(q['question'])
        bound=translated.get('goal');new=None
        if bound:
            new=e.search(bound,reviewer='Theory261 key-blind executor',evidence=qpath+'#'+q['id'],checker_budget=4,max_steps=4)
        old={'attempts':[],'checker_calls':0}
        # Sort oracle benefits the old arm; object/expression oracle does not.
        text=q['question'] if isinstance(q['question'],str) else json.dumps(q['question'],sort_keys=True)
        supplied=[{k:r[k] for k in ('id','type','value')} for r in q['given']]
        try:
            p=old_plan(text,supplied,goal=bound['output_type'] if bound else None,max_steps=4,limit=4)
            old['plan']=p
            for c in p['portfolio']:
                left=4-old['checker_calls']
                if not left:break
                r=old_execute(p,c['id'],reviewer='Theory261 key-blind comparator',evidence=qpath+'#'+q['id'],checker_budget=left)
                old['checker_calls']+=r['checker_calls']
                old['attempts'].append({'expression':old_expression(c),'execution':r})
        except GuardError as exc:
            old['input_or_plan_stop']=str(exc)
        results.append({'id':q['id'],'family':q['family'],'translation':translated,'new':new,'parent':old,
                        'seconds':perf_counter()-start})
    out={'schema':'Theory261KeyBlindRuns-v1','questions_sha256':file_sha(ROOT/qpath),
      'strategy_freeze_sha256':file_sha(ROOT/'theory261-search-freeze-v2.json'),
      'key_opened_by_executor':False,'primitive_checker_cap_each_arm':4,
      'old_arm_has_new_output_sort_oracle':True,'new_receivers_reported_separately':True,
      'results':results,'automatic_promotions':0}
    install('theory261-heldout-runs.json',json_data(out))
    print([(r['id'],r['translation']['status'],r['new']['status'] if r['new'] else None,
            r['new']['checker_calls'] if r['new'] else 0,r['parent']['checker_calls']) for r in results])

if __name__=='__main__':run()
