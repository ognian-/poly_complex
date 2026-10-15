"""Append-only budget amendment after one expensive native sentinel."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
import json
import os
from pathlib import Path
import signal
import subprocess
import time
from run_blind_v1 import ROOT, OUT, now, pin, write, run

def main():
    ledger=json.loads((OUT/'prospective-ledger-v1.json').read_text())
    completed={x.stem.replace('.receipt',''):json.loads(x.read_text()) for x in (OUT/'runs').glob('*.receipt.json')}
    assert 'classical-hodge-interfaces' in completed
    assert not (OUT/'execution-index-v1.json').exists()
    procrows=[]
    for row in subprocess.check_output(['ps','-eo','pid=,ppid=,args='],text=True).splitlines():
        parts=row.strip().split(None,2)
        if len(parts)==3:procrows.append((int(parts[0]),int(parts[1]),parts[2]))
    mains=[pid for pid,ppid,args in procrows if args.split()[1:]==['-B','campaign-code/theory420/blind-halo/run_blind_v1.py'] and Path(args.split()[0]).name.startswith('python')]
    assert len(mains)==1, mains
    main=mains[0]
    descendants={main}
    while True:
        children={pid for pid,ppid,args in procrows if ppid in descendants}
        if children<=descendants:break
        descendants|=children
    skipped=[]
    for c in ledger['commands']:
        if c['name'].endswith('-interfaces') and c['name'] not in completed:
            active=any('interfaces' in args and c['argv'][c['argv'].index('--output-sort')+1] in args for pid,ppid,args in procrows if pid in descendants)
            skipped.append(dict(name=c['name'],argv=c['argv'],status='cost-stopped-after-start' if active else 'unexecuted-budget-amendment',
                                authority='No native result; not negative evidence',observed_processes=[dict(pid=pid,ppid=ppid,argv_text=args) for pid,ppid,args in procrows if pid in descendants and ('interfaces' in args)] if active else []))
    pending=[c for c in ledger['commands'] if c['name'] not in completed and not c['name'].endswith('-interfaces')]
    write('scheduling-amendment-v1.json',dict(schema='Theory420BlindBudgetAmendment-v1',frozen_utc=now(),
        original_ledger=pin(OUT/'prospective-ledger-v1.json'),original_runner=pin(OUT/'run_blind_v1.py'),
        authorization='Parent explicitly requested cheap sentinel budget amendment after observed140s historical Source initialization; original bytes remain immutable.',
        observation=completed['classical-hodge-interfaces'],completed_names=list(completed),
        stopped_or_unexecuted=skipped,pending_exact_commands=pending,max_workers=2,
        signal_plan=dict(scheduler_pid=main,descendant_pids=sorted(descendants-{main}),signals=['SIGSTOP scheduler','SIGTERM descendants','SIGTERM scheduler','SIGCONT scheduler to deliver termination']),
        automatic_promotions=0,corpus_reads=0))
    write('scheduling-amendment-seal-v1.json',dict(schema='Theory420BlindBudgetAmendmentSeal-v1',sealed_utc=now(),amendment=pin(OUT/'scheduling-amendment-v1.json'),driver=pin(OUT/'resume_bounded_v1.py'),automatic_promotions=0))
    os.kill(main,signal.SIGSTOP)
    actual=[]
    for pid in sorted(descendants-{main},reverse=True):
        try:os.kill(pid,signal.SIGTERM);actual.append(dict(pid=pid,signal='SIGTERM',sent=True))
        except ProcessLookupError:actual.append(dict(pid=pid,signal='SIGTERM',sent=False,reason='already exited'))
    os.kill(main,signal.SIGTERM)
    os.kill(main,signal.SIGCONT)
    write('scheduler-stop-receipt-v1.json',dict(schema='Theory420BlindSchedulerStopReceipt-v1',stopped_utc=now(),scheduler_pid=main,signals=actual,
        stop_boundary='Only unfinished empty-input native discovery was interrupted. Completed receipt bytes preserved. No conclusion inferred from the interruption.',automatic_promotions=0))
    with ThreadPoolExecutor(max_workers=2) as pool:
        results=list(pool.map(lambda c:run(c['name'],c['argv']),pending))
    exact=[]
    for n in ledger['orthogonal_probe']['exact_cases']:
        integral=Fraction(1,n)-Fraction(1,n)+Fraction(1,3*n)
        assert integral==Fraction(1,3*n)
        exact.append(dict(n=n,norm_squared=str(integral),endpoint_value=1,output_norm_squared_over_input_norm_squared=3*n))
    write('orthogonal-exact-guard-v1.json',dict(schema='Theory420EndpointReceiverGuard-v1',finished_utc=now(),
        receiver='Evaluation E:C([0,1]) subset L2([0,1])->R, E(f)=f(0)',
        derivation=['For n>=1, f_n=max(1-n*x,0) vanishes outside[0,1/n].',
                    'Integrate1-2*n*x+n^2*x^2 from0 to1/n to obtain1/(3*n).',
                    'Therefore f_n tends to0 in L2 while E(f_n)=1. The graph closure contains(0,1), so E is not closable on this dense domain.',
                    'The norm squared ||f||_2^2+|E(f)|^2 makes E bounded but changes the completion; the same sequence has norm squared1+1/(3*n).'],
        exact_cases=exact,authority='independently reconstructed scalar argument plus rational arithmetic receipt',
        native_composable=False,actual_cable_theorem=False,automatic_promotions=0,
        residual='Need the original receiver/domain comparison before any changed-completion bound can discharge an original L2 obligation.'))
    receipts=list(completed.values())+results
    write('execution-index-v1.json',dict(schema='Theory420BlindExecutionIndex-v1',completed_utc=now(),receipts=receipts,
        all_passed=all(x['returncode']==0 for x in receipts),all_original_frozen_commands_executed=False,
        stopped_or_unexecuted=skipped,scheduling_amendment=pin(OUT/'scheduling-amendment-v1.json'),automatic_promotions=0))
    print('Amended blind probes complete',flush=True)

if __name__=='__main__':main()
