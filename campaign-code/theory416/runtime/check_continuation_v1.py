"""Changed-input segmented execution and source-local reconstruction."""
from common_v1 import *
import copy
import recorder_accounted_v1 as recorder

def main():
    rows=[]
    for a,b,local in [(83,31,7000),(0,17,300),(7,9,2000)]:
        request=dict(schema='Theory416RecorderResumeRequest-v1',left=a,right=b,additional_recorder_budget=local,checkpoint=None)
        whole=recorder.execute(dict(request,additional_recorder_budget=20000000))
        checkpoint=None;pieces=[]
        for i in range(200):
            out=recorder.execute(dict(request,checkpoint=checkpoint))
            assert out['total_source_transition_calls']==out['initial_validation_source_steps']+out['final_validation_source_steps']+out['new_source_instructions']+out['speculative_budget_probe_count']
            assert out['additional_recorder_steps']==sum(out['rule_counts'])
            if checkpoint is not None:
                assert out['checkpoint']['history'][:checkpoint['source_steps']]==checkpoint['history']
                assert out['checkpoint']['recorder_steps']==checkpoint['recorder_steps']+out['additional_recorder_steps']
            pieces.append({k:v for k,v in out.items() if k not in ['checkpoint','rule_counts']})
            checkpoint=out['checkpoint']
            if out['status']=='PASS':break
        else:raise AssertionError('continuation budget did not reach halt')
        assert checkpoint==whole['checkpoint'] and out['value']==whole['value']==a*b
        rows.append(dict(left=a,right=b,local_budget=local,segments=pieces,source_steps=checkpoint['source_steps'],
                         recorder_steps=checkpoint['recorder_steps'],value=out['value'],same_full_checkpoint_as_uninterrupted=True))
        if a==0:
            put('requests/recorder-zero-complete-v1.json',dict(request,checkpoint=checkpoint))
    put('continuation-segments-v1.json',dict(schema='Theory416ContinuationSegments-v1',status='PASS',rows=rows,automatic_promotions=0,
        guard='Segmentation changes replay overhead; it does not change the source history, final tape or sum of actual recorder transitions.',
        source=pin(D/'source-read-v1.json'),scope='Three changed operand pairs; fixed binary table and initialized reachable checkpoint family.'))
    request=read(D/'requests/recorder-resume-changed-v1.json')
    bad=[]
    for field,value in [('source_steps',True),('recorder_steps',True),('head',True),('history',[]),('work',[])]:
        z=copy.deepcopy(request);z['checkpoint'][field]=value
        try:recorder.execute(z)
        except(ValueError,TypeError,KeyError)as exc:bad.append(dict(field=field,rejected=True,reason=str(exc)))
        else:raise AssertionError('malformed checkpoint admitted: '+field)
    z=copy.deepcopy(request);z['checkpoint']['work'][0][0]=False
    try:recorder.execute(z)
    except ValueError as exc:bad.append(dict(field='work boolean address',rejected=True,reason=str(exc)))
    else:raise AssertionError('boolean address admitted')
    put('checkpoint-guard-audit-v1.json',dict(schema='Theory416CheckpointGuardAudit-v1',status='PASS',cases=bad,automatic_promotions=0))
    print('PASS changed segmented continuations and strict checkpoint hostiles')

if __name__=='__main__':main()
