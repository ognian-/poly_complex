"""Frozen, key-blind execution on independently authored mathematical inputs.

This compares constructors, not whole-atlas retrieval recall. Source retrieval
is separately smoke-tested on the current full atlas. No answer key is opened
by this runner; main mathematical adjudication follows saved executions.
"""
import json
from datetime import datetime,timezone
from time import perf_counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory259_routing import ReceiverRouter
from theory260_planner import plan,execute

FREEZE='adjudication/theory260/implementation-freeze-v2.json'
QUESTIONS='adjudication/theory260/heldout-questions-v1.json'
OUT='adjudication/theory260/heldout-executions-v1.json'
OLD_TYPES={'LinearEquation':{'rational_affine_fibre','integral_affine_lift'},
 'ModularGraph':{'graph_modular_homology'},'FiniteAction':{'finite_action_groupoid'},
 'PosetPartition':{'incidence_fold'},'RationalChain':{'rational_chain_contraction'}}

def structured(q,steps):
    packet=plan(q['question'],q['given'],goal=q.get('goal'),max_steps=steps,limit=4)
    runs=[];left=4
    for c in packet['portfolio']:
        if not left:break
        r=execute(packet,c['id'],reviewer='Theory260 frozen structured-input experiment',
          evidence=QUESTIONS+'#'+q['id'],checker_budget=left)
        left-=r['checker_calls'];runs.append(r)
    return {'proposal':packet,'executions':runs,'review_cap':4,'checker_cap':4,'checker_calls':4-left}

def older(q):
    router=ReceiverRouter();packet=router.propose(q['question'],4);selected=None
    for c in packet['portfolio']:
        for g in q['given']:
            if c.get('native_kind') in OLD_TYPES.get(g['type'],set()):
                selected=(c,g);break
        if selected:break
    runs=[]
    if selected:
        c,g=selected
        receipt=router.instantiate(packet,c['id'],g['value'],
          reviewer='Theory260 frozen structured-input experiment',evidence=QUESTIONS+'#'+q['id'])
        runs.append(receipt)
    return {'proposal':packet,'executions':runs,'review_cap':4,'checker_cap':4,'checker_calls':len(runs),
      'native_old_policy':'one single-step probe per packet, preserved; at most four allowed in comparison',
      'binding_policy':'only exact displayed raw input types; no derived matrices manufactured for old arm'}

def run():
    freeze=json.loads((ROOT/FREEZE).read_text())
    for p,h in freeze['pins'].items():assert file_sha(ROOT/p)==h,('frozen implementation changed',p)
    protocol=json.loads((ROOT/'adjudication/theory260/evaluation-protocol-v1.json').read_text())
    assert file_sha(ROOT/'apoly/theory260_evaluate.py')==protocol['runner_sha256']
    qs=json.loads((ROOT/QUESTIONS).read_text())['questions'];assert len(qs)==20
    rows=[];start=perf_counter()
    for q in qs:
        row={'id':q['id'],'family':q['family'],'category':q['category'],'arms':{}}
        for name,fn in [('parent-single-step-router',older),('structured-one-step',lambda q:structured(q,1)),
                        ('structured-composed-up-to-four',lambda q:structured(q,4))]:
            t=perf_counter();row['arms'][name]=fn(q);row['arms'][name]['elapsed_seconds']=perf_counter()-t
            assert row['arms'][name]['checker_calls']<=4
        rows.append(row)
    result={'schema':'Theory260HeldoutExecution-v1','questions':{'path':QUESTIONS,'sha256':file_sha(ROOT/QUESTIONS)},
      'implementation_freeze':{'path':FREEZE,'sha256':file_sha(ROOT/FREEZE)},
      'evaluation_protocol':{'path':'adjudication/theory260/evaluation-protocol-v1.json',
        'sha256':file_sha(ROOT/'adjudication/theory260/evaluation-protocol-v1.json')},
      'answer_key_read':False,'rows':rows,'elapsed_seconds':perf_counter()-start,
      'completed_utc':datetime.now(timezone.utc).isoformat(),'automatic_promotions':0,
      'grading':'main manual question adequacy after saved results, not engine constructed flag',
      'scope':'independent new instances within disclosed receiver families; not full-census retrieval, new theorem discovery or whole-lineage holdout'}
    install(OUT,json_data(result))
    print({'questions':len(qs),'execution_artifact':OUT,'sha256':file_sha(ROOT/OUT),
      'checker_calls':{a:sum(r['arms'][a]['checker_calls'] for r in rows) for a in rows[0]['arms']}})

if __name__=='__main__':run()
