"""Prospective Theory420 blind halo; only pinned pre420 inputs, no promotions."""
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
import json
import os
from pathlib import Path
import shlex
import subprocess
import time

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
VIEW = ROOT.parent / 'poly_complex-theory420-blind-policy-view-v1'
CONFIG = 'theory419-search-current-v1.json'
WRAPPER = 'apoly/policy_bound_search_417.py'
BASELINE = '191b700b93f7664efd79846b702bb1d4b70f29a7'
CLIENTS = {
    'classical-hodge': ('CycleClassMap', 't419-root-octic-77'),
    'categorical-kahler': ('SameObjectComparison', 't419-geometry-81'),
    'discrete-lie': ('EquivariantChainMap', 't419-integral-history-73'),
    'condensed-perfectoid': ('TensorLimitExchange', 't419-analytic-26'),
}

def now():
    return datetime.now(timezone.utc).isoformat()

def write(name, obj):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise ValueError('Append-only artifact already exists: ' + str(path))
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + '\n')

def pin(path):
    path = Path(path)
    if path.is_absolute():
        path = path.relative_to(ROOT)
    raw = (ROOT / path).read_bytes()
    return dict(path=str(path), bytes=len(raw), sha256=sha256(raw).hexdigest())

def run(name, argv):
    started, tick = now(), time.monotonic()
    proc = subprocess.run(argv, cwd=ROOT, text=True, capture_output=True,
                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE='1'), timeout=240)
    stdout = OUT / 'runs' / (name + '.stdout.json')
    stderr = OUT / 'runs' / (name + '.stderr.txt')
    stdout.write_text(proc.stdout)
    stderr.write_text(proc.stderr)
    receipt = dict(name=name, argv=argv, literal_command=shlex.join(argv),
                   cwd=str(ROOT), started_utc=started, finished_utc=now(),
                   elapsed_seconds=round(time.monotonic()-tick, 3),
                   returncode=proc.returncode, stdout=pin(stdout), stderr=pin(stderr),
                   mathematical_checker_calls=0, automatic_promotions=0)
    write('runs/' + name + '.receipt.json', receipt)
    print(json.dumps({k:receipt[k] for k in ('name','returncode','elapsed_seconds')}), flush=True)
    return receipt

def main():
    assert subprocess.check_output(['git','rev-parse','HEAD'], cwd=ROOT, text=True).strip() == BASELINE
    (OUT/'runs').mkdir(exist_ok=True)
    paths = ['AGENTS.md','benchmark-halo-protocol.md',CONFIG,'theory419-search-manual-v1.md',
             WRAPPER,'apoly/current_atlas_search_417.py','apoly/theory368_search.py',
             'atlas-deltas/theory419/atlas/manifest.json','atlas-deltas/theory419/grammar-manifest.json',
             'atlas-deltas/theory419/atlas/nodes.jsonl','atlas-deltas/theory419/grammar.jsonl',
             'halo-deltas/theory419/manifest.json','benchmark-clients/manifest-v31.json',
             'campaign-code/theory420/blind-halo/run_blind_v1.py']
    paths += ['benchmark-clients/'+c+'-v31.json' for c in CLIENTS]
    config=json.loads((ROOT/CONFIG).read_text())
    paths += list(config['data'].values())
    for key in ['native_composition_extension','native_recorder_extension','native_recorder_continuation_extension','native_principal_product_extension']:
        if key in config and 'admission' in config[key]:
            paths.append(config[key]['admission']['path'])
    pins=[pin(p) for p in dict.fromkeys(paths)]
    for p in [CONFIG,'theory419-search-manual-v1.md','benchmark-clients/manifest-v31.json']+['benchmark-clients/'+c+'-v31.json' for c in CLIENTS]:
        target=OUT/'snapshots'/p.replace('/','__')
        target.parent.mkdir(exist_ok=True)
        target.write_bytes((ROOT/p).read_bytes())
    write('empty-explicit-inputs-v1.json', [])
    given=str((OUT/'empty-explicit-inputs-v1.json').relative_to(ROOT))
    prefix=['python3','-B',WRAPPER,'run','--directory',str(VIEW),'--']
    prepare=['python3','-B',WRAPPER,'prepare','--directory',str(VIEW),'--config',CONFIG]
    commands=[dict(name='prepare',argv=prepare),dict(name='info',argv=prefix+['info'])]
    questions=[]
    for client,(sort,record) in CLIENTS.items():
        questions.append(dict(client_id=client, question='Does the pinned receiver expose '+sort+' with the client guards?',
            proposal='Compare an exact reviewed baseline record with an exact output declaration and an explicit-input interface sentinel.',
            reviewed_record=record, output_sort=sort,
            falsifier='A same-object guarded native output with an exact discharge certificate would refute an unchanged-open recommendation.'))
        commands += [dict(name=client+'-reviewed',argv=prefix+['query',record,'--reviewed-only','--limit','1']),
                     dict(name=client+'-grammar',argv=prefix+['grammar','--output-sort',sort,'--limit','4']),
                     dict(name=client+'-interfaces',argv=prefix+['interfaces','--output-sort',sort,'--given',given,'--limit','4'])]
    commands += [dict(name='orthogonal-exact-record',argv=prefix+['query','t419-analytic-12','--reviewed-only','--limit','1']),
                 dict(name='orthogonal-reopening-query',argv=prefix+['query','endpoint evaluation graph completion original L2 cable action','--reviewed-only','--limit','2'])]
    write('prospective-ledger-v1.json',dict(schema='Theory420BlindProspectiveLedger-v1',
        baseline_commit=BASELINE, frozen_utc=now(), configuration=CONFIG, policy_view=str(VIEW),
        questions=questions, commands=commands, pins=pins, automatic_promotions=0, corpus_reads=0,
        blind_boundary='No Theory420 plans, successor scope, current goal, source suggestions, or poly-assist corpus contents read. Prior419 runner inspected only for interface mechanics.',
        preparation_boundary='The required wrapper mechanically hardlinks current repository files; filename copying is not mathematical exposure. All queried authority is the pinned pre420 configuration.',
        bounds=dict(reviewed_limit_per_client=1, declaration_limit_per_client=4, interface_limit_per_client=4,
                    explicit_given_count=0,catalogue=False, max_command_seconds=240,
                    native_plan_depth=0, mathematical_checker_calls=0),
        orthogonal_probe=dict(question='Can bounded endpoint data on an augmented completion close an original L2 extension obligation?',
            proposal='Independently reconstruct the scalar endpoint-evaluation separator using f_n(x)=max(1-n*x,0) on [0,1].',
            exact_cases=list(range(1,33)), symbolic_formula='integral_0^1 f_n(x)^2 dx=1/(3*n), f_n(0)=1 for every integer n>=1',
            falsifier='Uniform original L2 operator bound, or a proved restriction excluding the spike family, is required to reopen the original receiver.',
            conclusion_boundary='This scalar example is an independent receiver guard, not a proof about the actual324-edge cable action.'),
        non_claims=['No benchmark discharge from reviewed retrieval','No native impossibility from missing declarations or empty supplied inputs',
                    'No statistical ranking gain','No replay of prior mathematical computation','No source implementation credit for administrative search']))
    write('prospective-seal-v1.json',dict(schema='Theory420BlindProspectiveSeal-v1', sealed_utc=now(),
          ledger=pin(OUT/'prospective-ledger-v1.json'),automatic_promotions=0,corpus_reads=0))
    results=[]
    for command in commands:
        receipt=run(command['name'],command['argv'])
        results.append(receipt)
        if command['name']=='prepare' and receipt['returncode']:
            raise SystemExit('Policy view preparation rejected; preserve failure and inspect.')
    started=now()
    exact=[]
    for n in range(1,33):
        integral=Fraction(1,n)-Fraction(1,n)+Fraction(1,3*n)
        assert integral == Fraction(1,3*n)
        exact.append(dict(n=n,norm_squared=str(integral),endpoint_value=1,
                          squared_norm_to_output_ratio=3*n))
    write('orthogonal-exact-guard-v1.json',dict(schema='Theory420EndpointReceiverGuard-v1',
        started_utc=started,finished_utc=now(),receiver='Evaluation E:C([0,1]) subset L2([0,1])->R, E(f)=f(0)',
        derivation=['For n>=1, f_n=max(1-n*x,0) vanishes outside[0,1/n].',
                    'Integrate1-2*n*x+n^2*x^2 from0 to1/n to obtain1/(3*n).',
                    'Therefore f_n tends to0 in L2 while E(f_n)=1. The graph closure contains(0,1), so E is not closable on this dense domain.',
                    'The norm squared ||f||_2^2+|E(f)|^2 makes E bounded but changes the completion; the same sequence has norm squared1+1/(3*n).'],
        exact_cases=exact,authority='independently reconstructed scalar argument plus rational arithmetic receipt',
        native_composable=False,actual_cable_theorem=False,automatic_promotions=0,
        residual='Need the original receiver/domain comparison before any changed-completion bound can discharge an original L2 obligation.'))
    write('execution-index-v1.json',dict(schema='Theory420BlindExecutionIndex-v1',completed_utc=now(),
        receipts=results,all_passed=all(x['returncode']==0 for x in results),automatic_promotions=0))

if __name__=='__main__':
    main()
