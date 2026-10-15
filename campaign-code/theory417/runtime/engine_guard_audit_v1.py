"""Receiver-bound AST rejection and a fresh copied-dependency ABA falsifier."""
from common417_v1 import *
import copy,time
from dataclasses import replace
from concurrent.futures import ThreadPoolExecutor
import native_suite_v2 as suite
from theory261_search import step,ref

def main():
    C=suite.C;rows=[]
    def rejected(name,action):
        try:action()
        except Exception as exc:rows.append(dict(case=name,rejected=True,error=type(exc).__name__,reason=str(exc)))
        else:raise AssertionError('accepted '+name)
    for name,mutate in [
        ('unknown-receiver',lambda g:g['alternatives'][0].update(rule='unknown-native417')),
        ('extra-ast-field',lambda g:g['alternatives'][0].update(oracle=True)),
        ('wrong-arity',lambda g:g['alternatives'][0].update(inputs=[])),
        ('wrong-target-sort',lambda g:g.update(output_type='RecordedIntegerProduct415'))]:
        g=suite.goal();mutate(g);eng=C.engine(suite.given());rejected(name,lambda:eng.plan(g,max_steps=2))
    g=suite.goal();node={'rule':C.RULE_NAMES[0],'inputs':[]};node['inputs']=[node];g['alternatives']=[node]
    rejected('cyclic-expression',lambda:C.engine(suite.given()).plan(g,max_steps=2))
    rejected('boolean-planner-budget',lambda:C.engine(suite.given()).plan(suite.goal(),max_steps=True))
    objects=suite.given();objects.append(copy.deepcopy(objects[0]));rejected('duplicate-raw-occurrence',lambda:C.engine(objects))
    eng=C.engine(suite.given());plan=eng.plan(suite.goal(),max_steps=2)
    altered=copy.deepcopy(plan);altered['digest']='0'*64
    rejected('plan-digest-change',lambda:eng.execute(altered,goal=suite.goal(),reviewer='runtime',evidence='guard',checker_budget=2))
    wrong=suite.goal();wrong['label']='different-expected-goal'
    rejected('separate-goal-change',lambda:eng.execute(plan,goal=wrong,reviewer='runtime',evidence='guard',checker_budget=2))
    old=eng._rules[C.RULE_NAMES[0]];eng._rules[C.RULE_NAMES[0]]=replace(old,contract_id='changed')
    rejected('receiver-contract-change',eng._verify);eng._rules[C.RULE_NAMES[0]]=old;eng._verify()
    # Add a fresh local fixture dependency. Its live changes cannot touch the
    # frozen external sources or mathematical evidence files.
    path=D/'dependency-fixtures/aba-current417.txt';path.write_text('frozen current417 fixture A\n')
    orig=path.read_bytes();eng._pins[str(path.relative_to(ROOT))]=sha256(orig).hexdigest();eng._verify()
    path.write_text('changed current417 fixture B\n');rejected('observed-live-dependency-change',eng._verify)
    path.write_bytes(orig);eng._verify()
    aba=dict(changed_dependency_observed_and_rejected=True,after_restoration_verifier_accepts=True,
        permanent_history_rejection=False,atomicity_claim=False,fixture=pin(path),
        falsifier='The current verifier checks live snapshots. Even after observing B and rejecting, restoration to A passes; no permanent mutation-history latch exists.')
    timings=[]
    for _ in range(3):
        start=time.perf_counter();eng._verify();timings.append(time.perf_counter()-start)
    def once(_):
        e=C.engine(suite.given());p=e.plan(suite.goal(),max_steps=2)
        return e.execute(p,goal=suite.goal(),reviewer='fresh-concurrent-runtime',evidence='engine_guard_audit_v1.py',checker_budget=1)
    with ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(once,range(2)))
    assert results[0]==results[1] and results[0]['status']=='budget-stop' and results[0]['checker_calls']==1
    concurrent=put('concurrent-independent-engines-v1.json.gz',dict(results=results,workers=2,shared_verification_cache=False,
        exact_output_agreement=True,speedup_claim=False,scope='Two separately instantiated native engines; each validates and executes its own actual continuation.',automatic_promotions=0))
    put('engine-guard-audit-v1.json',dict(schema='Theory417EngineGuardAudit-v1',status='PASS',checks=rows,ABA=aba,
        current_profile=dict(verification_wall_seconds=timings,dependency_files=len(eng._pins),pinned_bytes_per_verify=sum((ROOT/p).stat().st_size for p in eng._pins)),
        concurrency=concurrent,proof_equivalent_cache_implemented=False,generic_AST_interpreter_implemented=False,automatic_promotions=0))
    print('PASS',len(rows),'engine guards; observed ABA restoration remains accepted, concurrency agrees without shared cache')

if __name__=='__main__':main()
