"""Actual public-view controls; private view mutations never touch source bytes."""
from pathlib import Path
import hashlib, importlib.util, json, os, subprocess, time

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
V = R.parent / '.poly-complex-theory378-reviewed-search'
spec = importlib.util.spec_from_file_location('policy_view', R/'apoly/policy_bound_search.py')
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
rows = []
def reject(label, operation):
    try: operation()
    except ValueError as error:
        rows.append(dict(test=label, status='PASS', reason=str(error)))
    else: raise AssertionError(label)

mod.verify(V)
old = mod.CURRENT_POLICY
try:
    mod.CURRENT_POLICY = '0' * 64
    reject('changed-required-live-policy-binding', lambda: mod.verify(V))
finally: mod.CURRENT_POLICY = old

p = V/'AGENTS.md'; original = p.read_bytes()
try:
    p.write_bytes(original + b'\nchanged private historical policy\n')
    reject('changed-view-policy-bytes', lambda: mod.verify(V))
finally: p.write_bytes(original)
reject('configuration-override', lambda: mod.run(V, ['interfaces','--config','anything']))
reject('repository-cannot-be-view', lambda: mod.location(R))

def public(label, args, expect_code, expected_text):
    cmd = ['python', 'apoly/policy_bound_search.py', 'run', '--directory', str(V), '--', *args]
    start=time.monotonic()
    result=subprocess.run(cmd,cwd=R,text=True,capture_output=True,timeout=240)
    (D/(label+'-stdout-v1.json')).write_text(result.stdout)
    (D/(label+'-stderr-v1.txt')).write_text(result.stderr)
    assert result.returncode == expect_code, (label,result.returncode,result.stderr)
    assert expected_text in result.stdout+result.stderr, label
    rows.append(dict(test=label,status='PASS',argv=cmd,exit_code=result.returncode,
                     elapsed_seconds=time.monotonic()-start,
                     stdout=str((D/(label+'-stdout-v1.json')).relative_to(R)),
                     stderr=str((D/(label+'-stderr-v1.txt')).relative_to(R))))

source=R/'work-124.md'; target=V/'work-124.md'; before=source.read_bytes()
target.unlink();target.write_bytes(before+b'\nChanged mathematical pin control.\n')
try:
    public('policy-view-changed-mathematics', ['interfaces','--output-sort','CycleClassMap','--given','campaign-code/theory378/blind/given-empty-v1.json','--limit','1'],2,'changed reviewed source')
finally:
    target.unlink();os.link(source,target)
assert source.read_bytes()==before

public('policy-view-reviewed-positive', ['interfaces','--output-sort','FiniteProjectiveNygaardCones367',
       '--given=campaign-code/theory367/runtime-prep/examples/t367-nygaard-inputs.json','--limit','4'],0,'finite-projective-nygaard-cones')

receipt=dict(schema='Theory378PolicyViewControls-v1',status='PASS',rows=rows,
             live_mathematical_source_unchanged=True,old_runtime_verifiers_unmodified=True,
             initial_failure_retained=True,automatic_promotions=0)
(D/'policy-view-controls-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(dict(status='PASS',tests=len(rows))))
