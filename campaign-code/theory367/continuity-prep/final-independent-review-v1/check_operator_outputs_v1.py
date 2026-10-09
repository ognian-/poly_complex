"""Read-only independent comparison of the completed operator refinement.

Never initializes a Source and never replays any old checker.  Reads actual
frozen external expected bodies and goals; all writes stay in this child.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from hashlib import sha256
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OP = ROOT/'campaign-code/theory367/runtime-prep/operator-v1'

def read(p):
    p=Path(p)
    return json.loads((p if p.is_absolute() else ROOT/p).read_text())

def pin(p):
    p=Path(p); p=p if p.is_absolute() else ROOT/p
    b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())

def identical(a,b):
    # bool/int and float/int must not alias, even inside lists or dictionaries.
    if type(a) is not type(b):return False
    if isinstance(a,dict):return a.keys()==b.keys() and all(identical(a[k],b[k]) for k in a)
    if isinstance(a,list):return len(a)==len(b) and all(identical(x,y) for x,y in zip(a,b))
    return a==b

def check_ref(r):
    assert pin(r['path'])==r, r['path']

def check_positive(item,execution,goal):
    assert execution['status']=='constructed'
    assert execution['checker_calls']==1 and execution['certificate'] is not None
    assert execution['automatic_promotions']==0 and identical(execution['goal'],goal)
    body=execution['result']['analysis']['result']
    field='computation' if item['kind']=='positive367' else 'arithmetic'
    assert identical(body[field],read(item['expected'])),item['id']
    assert body['analytic_proofs_executed'] is False

def main():
    target=HERE/'operator-output-review-v1.json'; assert not target.exists()
    original=read(OP/'freeze.json'); refinement=read(OP/'execution-refinement-freeze-v1.json')
    for manifest in [original,refinement]:
        for r in manifest['pins']:check_ref(r)
    cases=read(OP/'refined-independent-cases-v1.json')
    by_id={x['id']:x for x in cases}
    assert len(by_id)==len(cases)==42
    assert set(by_id)=={x['id'] for x in original['cases']}
    direct=read(OP/'direct-native-refinement-receipt-v1.json')
    cli=read(OP/'actual-cli-refinement-receipt-v1.json')
    partial=read(OP/'partial-receipt-v1.json')
    final=read(OP/'execution-refinement-receipt-v1.json')
    for x in [direct['freeze'],direct['owner_seal'],direct['genuine_issued_envelope'],direct['live_zero_budget'],direct['live_wrong_goal'],cli['freeze']]:check_ref(x)
    assert len(direct['cases'])==38
    positives=guards=0
    for row in direct['cases']:
        check_ref(row['stdout']);check_ref(row['stderr'])
        item=by_id[row['id']];out=read(row['stdout']['path'])
        assert identical(out['translation']['goal'],item['goal'])
        execution=out['execution']
        if item['kind'].startswith('positive'):
            check_positive(item,execution,item['goal']);positives+=1
        else:
            assert execution['certificate'] is None and execution['result'] is None
            assert execution['checker_calls']==1 and execution['automatic_promotions']==0
            desired='budget-stop' if item['kind']=='local-budget' else 'rejected'
            actual=execution['status'] if desired=='budget-stop' else execution['events'][0]['result']['status']
            assert actual==desired;guards+=1
    assert (positives,guards)==(14,24)
    cli_positive_ids=[]
    for row in [*partial['completed'],*cli['cases']]:
        check_ref(row['stdout']);check_ref(row['stderr'])
        item=by_id[row['id']]
        if item['kind'].startswith('positive'):
            original_goal=read(item['original_goal_path'])
            out=read(row['stdout']['path'])
            assert out['atlas_mutated'] is False and out['automatic_promotions']==0
            check_positive(item,out['result']['result'],original_goal)
            assert out['result']['mode']=='explicit-native-execution'
            cli_positive_ids.append(item['id'])
        elif item['kind']=='planning':
            out=read(row['stdout']['path'])
            assert out['result']['mode']=='planning-only'
            assert out['atlas_mutated'] is False and out['automatic_promotions']==0
            assert row['native_checker_calls']==0 and row['certificate'] is False
        else:
            assert item['id']=='missing-independent-live-goal' and row['returncode']==2
            assert row['native_checker_calls']==0 and row['stdout']['bytes']==0
            assert '--execute requires independently supplied --goal JSON' in (ROOT/row['stderr']['path']).read_text()
    assert len(cli_positive_ids)==8
    zero=read(direct['live_zero_budget']['path']);wrong=read(direct['live_wrong_goal']['path'])
    assert zero['status']=='budget-stop' and zero['checker_calls']==0 and zero['certificate'] is None and zero['result'] is None
    assert wrong['status']=='rejected' and wrong['native_checker_calls']==0 and wrong['certificate'] is False
    assert identical(wrong['independently_supplied_goal'],read(OP/'refined-wrong-independent-live-goal-v1.json'))
    actual_ids={x['id'] for x in direct['cases']}|{'planning-default','missing-independent-live-goal','zero-checker-budget','wrong-independent-live-goal'}
    assert actual_ids==set(by_id)
    assert {x['id'] for x in final['original42case_coverage']}==set(by_id)
    assert final['installed_or_global_or_default_dependency_files_mutated'] is False
    assert final['old366_backend_replayed'] is False
    receipt=dict(schema='Theory367IndependentActualOperatorOutputReview-v1',status='PASS',
        reviewed_outputs='actual supplied output bytes and complete externally frozen expected result/goal bodies',
        original_behaviors_covered=42,direct_native_positives=positives,direct_native_hostiles=guards,
        actual_CLI_positives=8,CLI_interface_families=['clock','moment','nygaard','history'],
        distinct_live_global_budget_and_wrong_goal_controls=2,planning_default_checker_calls=0,
        missing_goal_CLI_checker_calls=0,all_supplied_expected_comparisons_type_sensitive=True,
        dependency_and_output_pins_verified=True,Source_initialized=False,old_checker_replayed=False,
        actual_42_independent_CLI_runs_claimed=False,analytic_geometric_or_universal_proofs_verified=False,
        automatic_promotions=0,
        evidence=[pin(OP/f) for f in ['freeze.json','execution-refinement-freeze-v1.json','direct-native-refinement-receipt-v1.json','actual-cli-refinement-receipt-v1.json','partial-receipt-v1.json','execution-refinement-receipt-v1.json']],
        independent_script=pin(Path(__file__)))
    target.write_text(json.dumps(receipt,indent=2)+'\n')
    print('PASS42actualbehaviors: 14 complete direct native positives, 24 hostiles, 8 CLI positives, planning/missing-goal/live-budget/live-wrong-goal guards; no Source replay')

if __name__=='__main__':main()
