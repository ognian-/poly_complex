"""Exercise the documented inherited native entry point after alias activation."""
from pathlib import Path
from hashlib import sha256
import json, subprocess, time

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent / 'public-validation'
CONFIG = 'theory428-search-current-v1.json'
MANUAL = 'theory428-search-manual-v1.md'

def pin(p):
    p = Path(p)
    if not p.is_absolute(): p = R / p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(R)), bytes=len(b), sha256=sha256(b).hexdigest())

def main():
    assert (R/'search-current.json').read_bytes() == (R/CONFIG).read_bytes()
    D.mkdir(exist_ok=True)
    assert not (D/'native-review-v1.json').exists()
    commands = [
        ['python3', '-B', 'campaign-code/theory424/review-publication-final/prepare_native_view_v1.py',
         '--directory', '../poly_complex-theory428-search-view', '--config', CONFIG],
        ['python3', 'apoly/policy_bound_search_417.py', 'run', '--directory',
         '../poly_complex-theory428-search-view', '--', 'native', '--given',
         'campaign-code/theory417/runtime/native/public-ready-given-v2.json', '--request',
         'campaign-code/theory417/runtime/native/public-ready-request-v2.json', '--goal',
         'campaign-code/theory417/runtime/native/public-ready-goal-v2.json', '--execute',
         '--reviewer', 'Theory428-public-operator', '--evidence', CONFIG,
         '--max-steps', '2', '--checker-budget', '2']]
    rows=[]
    for i, command in enumerate(commands):
        t=time.monotonic()
        proc=subprocess.run(command,cwd=R,capture_output=True,timeout=180)
        out=D/f'native-{i}.stdout'; err=D/f'native-{i}.stderr'
        assert not out.exists() and not err.exists()
        out.write_bytes(proc.stdout);err.write_bytes(proc.stderr)
        rows.append(dict(command=command,exit_code=proc.returncode,
            elapsed_seconds=time.monotonic()-t,stdout=pin(out),stderr=pin(err)))
        assert proc.returncode==0, proc.stderr.decode(errors='replace')
    actual=json.loads((D/'native-1.stdout').read_bytes())
    assert actual['current_native_admission_checked_before_and_after'] is True
    assert actual['historical_verifiers_unmodified'] is True
    assert actual['result']['result']['result']['status']=='constructed'
    assert actual['result']['result']['result']['checker_calls']==2
    assert actual['automatic_promotions']==0
    review=dict(schema='Theory428ActualNativePublicValidation-v1',status='PASS',
        current_configuration=pin(CONFIG),current_manual=pin(MANUAL),
        implementation=pin(__file__),rows=rows,automatic_promotions=0,
        scope='Actual unchanged native417 route on the reviewed minimal policy view; zero new native constructors and no historical Source support.')
    (D/'native-review-v1.json').write_text(json.dumps(review,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',review=pin(D/'native-review-v1.json'))))

if __name__=='__main__': main()
