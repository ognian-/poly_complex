"""Execute the pre-frozen declaration census and four bounded advisory queries."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import os
import signal
import subprocess
import time

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]

def write(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

def main():
    frozen_path = OUT / 'question-frozen-v1.json'
    frozen_raw = frozen_path.read_bytes()
    frozen = json.loads(frozen_raw)
    assert not (OUT / 'probe-results-v1.json').exists()
    pins = json.loads((OUT / 'input-pins-v1.json').read_text())['pins']
    for pin in pins:
        assert hashlib.sha256((ROOT / pin['path']).read_bytes()).hexdigest() == pin['sha256'], pin['path']
    start = time.monotonic()
    def grammar(path):
        manifest = json.loads((ROOT / path).read_text())
        if 'parent_manifest' in manifest:
            rows = grammar(manifest['parent_manifest'])
        else:
            source = manifest['parent']
            rows = [dict(source=source, ordinal=i, declaration=d) for i,d in enumerate(json.loads((ROOT / source).read_text())['productions'])]
        source = manifest['delta_path']
        for line in (ROOT / source).read_text().splitlines():
            d = json.loads(line)
            rows.append(dict(source=source, ordinal=d['ordinal'], declaration=d['payload']))
        return rows
    rows = grammar(frozen['native_data']['grammar'])
    declaration_clients = []
    for p in frozen['probes']:
        tokens = sorted(set(p['required_input_sorts'] + [p['target']] + [o['expected_type'] for o in p['obligations']]))
        hits = {}
        for token in tokens:
            hits[token] = [dict(row, matched_fields=(['input_sorts'] if token in row['declaration'].get('input_sorts', []) else []) + (['output_sort'] if row['declaration'].get('output_sort') == token else []))
                           for row in rows
                           if row['declaration'].get('output_sort') == token or token in row['declaration'].get('input_sorts', [])]
        declaration_clients.append(dict(client=p['client'], tokens=hits))
    elapsed = time.monotonic() - start
    assert elapsed < frozen['declaration_budget_seconds']
    write(OUT / 'declaration-probes-v1.json', dict(schema='Theory395ExactDeclarationProbe-v1',
        frozen_question_sha256=hashlib.sha256(frozen_raw).hexdigest(), grammar=frozen['native_data']['grammar'],
        declaration_count=len(rows), elapsed_seconds=elapsed, clients=declaration_clients,
        admitted_separate_extension=dict(input_sort='EulerRequest388', output_sorts=['SharedEulerFactors388', 'BetaInterval388', 'DirichletInterval388'],
            standing_literal_sort_matches=[], source='apoly/theory389_interval_native.py', cast_to_standing_clients=False),
        qualification='Exact declaration occurrence is not native binding or a supplied producer. Absence is relative to this pinned grammar and literal spelling.',
        automatic_promotions=0))
    raw = OUT / 'raw'
    raw.mkdir(exist_ok=True)
    results = []
    for p in frozen['probes']:
        prefix = raw / p['client']
        write(Path(str(prefix) + '-input-v1.json'), p)
        started = dt.datetime.now(dt.timezone.utc).isoformat()
        start = time.monotonic()
        proc = subprocess.Popen(p['command'], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
        timed_out = False
        try:
            stdout, stderr = proc.communicate(timeout=p['budget_seconds'])
        except subprocess.TimeoutExpired:
            timed_out = True
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                stdout, stderr = proc.communicate(timeout=2)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                stdout, stderr = proc.communicate()
        Path(str(prefix) + '-stdout-v1.txt').write_bytes(stdout)
        Path(str(prefix) + '-stderr-v1.txt').write_bytes(stderr)
        result = dict(client=p['client'], command=p['command'], started_at_utc=started,
                      elapsed_seconds=time.monotonic()-start, returncode=proc.returncode,
                      timed_out=timed_out, outcome_class='bounded-runtime-stop' if timed_out else 'completed' if proc.returncode==0 else 'runtime-rejection',
                      stdout_bytes=len(stdout), stderr_bytes=len(stderr), stdout_sha256=hashlib.sha256(stdout).hexdigest(),
                      stderr_sha256=hashlib.sha256(stderr).hexdigest(), automatic_promotions=0)
        write(Path(str(prefix) + '-status-v1.json'), result)
        results.append(result)
        print(json.dumps(result), flush=True)
    write(OUT / 'probe-results-v1.json', dict(schema='Theory395BlindProbeResults-v1',
        frozen_question_sha256=hashlib.sha256(frozen_raw).hexdigest(), results=results, automatic_promotions=0))

if __name__ == '__main__':
    main()
