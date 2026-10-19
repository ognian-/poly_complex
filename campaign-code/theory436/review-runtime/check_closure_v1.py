"""Independent actual436 closure conservation and hostile-credit review."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import argparse,json,sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory436/continuity'))
import detour_gate_v1 as gate

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--stage',default='campaign-code/theory436/continuity/staged-v1/staging-manifest.json')
    args=parser.parse_args()
    staging=json.loads((ROOT/args.stage).read_bytes())
    plan=json.loads(gate.read_pin(ROOT,staging['root_plan']))
    scope=json.loads(gate.read_pin(ROOT,staging['executed_scope']))
    base=ROOT/staging['staged_publication_directory']
    overlay={str(f.relative_to(base)):f.read_bytes() for f in
        (base/'discovery-frontier/commitment-segments').glob('*') if f.is_file()}
    snapshot=gate.LedgerSnapshot(ROOT,staging['proposed_manifest'],overlay=overlay)
    canonical,cache,before=gate.load_canonical()
    result=gate.check(ROOT,scope,snapshot,'closure',canonical=canonical)
    assert result['status']=='PASS'
    assert set(plan['attempts'])>=gate.ACTIVE
    assert result['deferred_without_execution_credit']==275
    assert result['inherited_watched_handoffs']==243
    assert result['full_frontier_executed'] is False
    assert result['user_paper_acceptance'] is False
    assert scope['closure']['paper_to_execution']['administration_and_writing_excluded'] is True
    rejected=[]
    mutations=[]
    x=deepcopy(scope);x['closure']['active_attempt_receipts'].pop();mutations.append(('missing-active-pass',x))
    x=deepcopy(scope);x['closure']['deferred_execution_credit']=1;mutations.append(('false-deferred-credit',x))
    x=deepcopy(scope);x['closure']['deferred_watch_changes'].pop(next(iter(x['closure']['deferred_watch_changes'])));mutations.append(('lost-watched-handoff',x))
    for label,hostile in mutations:
        try:gate.check(ROOT,hostile,snapshot,'closure',canonical=canonical)
        except (ValueError,KeyError,TypeError) as error:rejected.append(dict(label=label,reason=str(error)))
        else:raise AssertionError('Hostile closure accepted: '+label)
    snapshot.finish()
    assert cache.trail(cache.CHECKER)==before
    successor=json.loads(gate.read_pin(ROOT,staging['successor_execution_scope']))
    report=dict(schema='Theory436IndependentActualClosureReview-v1',status='PASS',
        root_plan=staging['root_plan'],staging=pin(args.stage),script=pin(str(Path(__file__).relative_to(ROOT))),
        gate_result=result,hostile_rejections=rejected,
        attempt_outcomes={k:v['outcome'] for k,v in plan['attempts'].items()},
        successor_active_ids=successor['active_commitment_ids'],
        successor_gate_required=successor['continuation_gate_required'],
        original_completion_predicates_preserved=True,mathematical_admission_performed=False,
        automatic_promotions=0)
    (HERE/'closure-review-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',attempts=result['active_attempted'],hostiles=len(rejected))))

if __name__=='__main__':main()
