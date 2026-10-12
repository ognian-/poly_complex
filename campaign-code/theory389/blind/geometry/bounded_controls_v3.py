"""Scoped checker budget amendment for Sage's shared-library address space."""
import hashlib,json,os,resource,subprocess,time
from datetime import datetime,timezone
from pathlib import Path
from freeze_and_probe import ROOT,OUT,CONFIG,save,pin,run
ADDRESS=4294967296
def bounds():
    resource.setrlimit(resource.RLIMIT_AS,(ADDRESS,ADDRESS))
    resource.setrlimit(resource.RLIMIT_CPU,(40,40))
save('checker-budget-amendment-v1.json',dict(
    schema='Theory389BlindCheckerBudgetAmendment-v1',timestamp_utc=datetime.now(timezone.utc).isoformat(),
    reason='Single-thread Sage import still failed to map libicudata under1.5GiB virtual address cap; allow4GiB for separately callable checker only.',
    address_space_bytes=ADDRESS,wall_seconds=45,cpu_seconds=40,
    environment=dict(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'),
    native_Source_initializations=0,automatic_promotions=0,
    input_freeze=pin(str((OUT/'control-input-freeze-v1.json').relative_to(ROOT))),
    implementation=pin(str(Path(__file__).relative_to(ROOT)))))
plan=json.loads((OUT/'control-input-freeze-v1.json').read_text())
for c in plan['cases']:
    assert pin(c['input']['path'])==c['input']
    argv=['python3','apoly/checked_source_service_qualified.py','--config',CONFIG,
        'execute',c['service'],'--input',c['input']['path']]
    label=c['label']+'-4gib';start=time.monotonic()
    try:
        x=subprocess.run(argv,cwd=ROOT,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',
            OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'),capture_output=True,text=True,
            timeout=45,preexec_fn=bounds)
        t=dict(argv=argv,returncode=x.returncode,stdout=x.stdout,stderr=x.stderr,budget_stop=False)
    except subprocess.TimeoutExpired as e:
        t=dict(argv=argv,returncode=None,stdout=str(e.stdout),stderr=str(e.stderr),budget_stop=True)
    t.update(label=label,elapsed_seconds=round(time.monotonic()-start,6),
        address_space_bytes=ADDRESS,wall_seconds=45,automatic_promotions=0,
        environment=dict(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1'))
    save(label+'-trace-v1.json',t)
    print(json.dumps(dict(label=label,returncode=t['returncode'],expected=c['expected_returncode'])),flush=True)
for label,query in [('reviewed-hodge-words','Hodge algebraic cycle'),
                    ('reviewed-kahler-words','Kahler response quilt')]:
    run(label,['python3','apoly/reviewed_frontier_qualified.py','--config',CONFIG,
        'query',query,'--limit','2'])
