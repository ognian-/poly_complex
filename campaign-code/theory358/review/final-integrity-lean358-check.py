"""Append the new selective kernel's commit/freeze integrity; do not invoke Lean."""
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[3]
PHASE_COMMIT = 'c63b0bb60'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def main():
    freeze_path = 'campaign-code/theory358/root/integral-phase-freeze.json'
    receipt_path = 'campaign-code/theory358/root/phase-test-receipt.json'
    kernel_path = 'env-lean/EnvLean/Theory358.lean'
    freeze = json.loads((ROOT/freeze_path).read_text())
    pins = {p['path']:p['sha256'] for p in freeze['pins']}
    runtime = json.loads((ROOT/'theory358-runtime-dependencies.json').read_text())
    runtime_pins = {p['path']:p['sha256'] for p in runtime['pins']}
    failures = []
    files = []
    full_commit = subprocess.check_output(['git','rev-parse',PHASE_COMMIT],cwd=ROOT,text=True).strip()
    for path in (freeze_path,kernel_path,receipt_path):
        current = (ROOT/path).read_bytes()
        old = subprocess.check_output(['git','show',full_commit+':'+path],cwd=ROOT)
        matches_commit = sha(current) == sha(old)
        matches_freeze = sha(current) == pins[path] if path in pins else None
        matches_runtime = sha(current) == runtime_pins[path] if path in runtime_pins else None
        if not matches_commit or matches_freeze is False or matches_runtime is False:
            failures.append(dict(path=path,commit_match=matches_commit,freeze_match=matches_freeze,runtime_match=matches_runtime))
        files.append(dict(path=path,sha256=sha(current),phase_commit_sha256=sha(old),matches_phase_commit=matches_commit,freeze_sha256=pins.get(path),matches_existing_freeze=matches_freeze,runtime_sha256=runtime_pins.get(path),matches_runtime_pin=matches_runtime))
    receipt = json.loads((ROOT/receipt_path).read_text())
    kernel = (ROOT/kernel_path).read_text()
    names = re.findall(r'^theorem\s+(\w+)',kernel,re.M)
    expected = ['retained_cycle_bound','sharp_radius_from_retained_cycle','centered_integer_distance']
    if names != expected or receipt['lean']['status'] != 'PASS' or receipt['automatic_promotions'] != 0:
        failures.append(dict(check='recorded three-theorem selective kernel/receipt'))
    return dict(schema='Theory358FinalIntegritySelectiveKernelSupplement-v1',authority='advisory physical integrity and retained prior Lean receipt; no new kernel execution',automatic_promotions=0,status='passed' if not failures else 'failed',failures=failures,phase_commit=full_commit,files=files,lean_receipt=receipt['lean'],theorems=['Theory358.'+n for n in names],lean_replayed=False,constructors_replayed=0,formal_scope='Reusable finite weighted cycle norm bound; radius consequence from |t| <= 8r; centered modulo-integer distance for |t| <= 1/2. Actual chains, cycle periods, transport and angular/geometric comparison remain separate premises.',initial_final_integrity_freeze=dict(path='campaign-code/theory358/review/final-integrity-freeze.json',sha256=sha((ROOT/'campaign-code/theory358/review/final-integrity-freeze.json').read_bytes())),note='The main audit already checked both new kernel and receipt as physical references of integral-phase-freeze.json. This append-only supplement explicitly compares them, and the freeze itself, to the phase commit and records the new selective formal lane.')


if __name__ == '__main__':
    result = main()
    out = ROOT/'campaign-code/theory358/review/final-integrity-lean358-supplement.json'
    if out.exists():
        raise ValueError('append-only supplement already exists')
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))
