"""One bounded actual Source-owner route smoke check; no proof replay."""
from pathlib import Path
from hashlib import sha256
import gzip
import importlib.util
import json
import os
import signal
import subprocess
import sys
import time

sys.dont_write_bytecode = True
R = Path(__file__).resolve().parents[4]
D = Path(__file__).resolve().parent


def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(name, value, compressed=False):
    raw = (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
    if compressed:
        raw = gzip.compress(raw, mtime=0)
    path = D / name
    if path.exists():
        raise ValueError('One bounded invocation only; prior artifact exists: ' + name)
    path.write_bytes(raw)
    return pin(path)


def main():
    public_path = 'campaign-code/theory393/root/public-validation/review-v1.json'
    public = json.loads((R / public_path).read_bytes())
    view = public['authorized_policy_view']['directory']
    wrapper_path = 'apoly/policy_bound_search_393.py'
    spec = importlib.util.spec_from_file_location('t393_source_smoke_policy', R / wrapper_path)
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    before = wrapper.verify(view)
    config = public['current_configuration']
    assert pin(config['path']) == config
    assert before['qualified_entrypoint'] == pin('apoly/current_atlas_search_389.py')
    assert before['policy_wrapper'] == pin(wrapper_path)
    argv = ['python3', wrapper_path, 'run', '--directory', view, '--', 'query', 'chain metric', '--limit', '1']
    start = time.monotonic()
    proc = subprocess.Popen(argv, cwd=R, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                            start_new_session=True, env=dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1', PYTHONDONTWRITEBYTECODE='1'))
    timed_out = False
    try:
        stdout, stderr = proc.communicate(timeout=60)
    except subprocess.TimeoutExpired:
        timed_out = True
        os.killpg(proc.pid, signal.SIGTERM)
        try:
            stdout, stderr = proc.communicate(timeout=2)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            stdout, stderr = proc.communicate()
    elapsed = time.monotonic() - start
    after = wrapper.verify(view)
    assert before == after
    raw = freeze('actual-source-query-output-v1.json.gz', dict(command=argv, returncode=proc.returncode,
                 stdout=stdout, stderr=stderr, timeout_seconds=60, elapsed_seconds=elapsed, timed_out=timed_out), True)
    parsed = None
    try:
        parsed = json.loads(stdout)
    except json.JSONDecodeError:
        pass
    success = (not timed_out and proc.returncode == 0 and isinstance(parsed, dict)
               and parsed.get('schema') == 'PolicyBoundSearchResult-v1'
               and parsed.get('returncode') == 0 and parsed.get('view') == before
               and parsed.get('historical_verifiers_unmodified') is True)
    if success:
        answer = parsed['result']
        assert answer['command'] == 'query' and answer['configuration']['sha256'] == config['sha256']
        assert parsed['argv'][1] == 'apoly/current_atlas_search_389.py'
        assert answer['automatic_promotions'] == 0 and answer['atlas_mutated'] is False
        assert 'reviewed_frontier' in answer['result']
    receipt = freeze('review-v1.json', dict(schema='Theory393BoundedActualSourceOwnerSmoke-v1',
            status='PASS-ACTUAL-SOURCE-OWNER-ROUTE' if success else 'RESOURCE-STOP' if timed_out else 'ROUTE-ERROR',
            automatic_promotions=0, root_adjudicated=False, actual_source_owner_loaded=success,
            automatic_theorem_or_route_construction_claim=False, new_view_created=False, query='chain metric', limit=1,
            timeout_seconds=60, elapsed_seconds=elapsed, actual_calls=1, returncode=proc.returncode,
            before_and_after_view_verification=True, original_public_review=pin(public_path),
            preserved_public_seal=pin('campaign-code/theory393/review-publication/seal-v1.json'),
            current_configuration=config, wrapper=pin(wrapper_path), current_frontend=pin('apoly/current_atlas_search_389.py'),
            view_directory=view, before=before, after=after, raw_output=raw, implementation=pin(__file__),
            scope='Actual ordinary query enters the retained Source owner through the repaired declared-entrypoint wrapper; bounded routing and guard check only, no unchanged Source proof replay.',
            result_keys=sorted(parsed['result']['result']) if success else [],
            no_producer_absence_or_mathematical_obstruction_inferred=True))
    seal = freeze('seal-v1.json', dict(schema='Theory393SourceOwnerSmokeSeal-v1', review=receipt,
                  files=[pin(__file__), raw, receipt], automatic_promotions=0, root_adjudicated=False))
    print(json.dumps(dict(status='PASS-ACTUAL-SOURCE-OWNER-ROUTE' if success else 'RESOURCE-STOP' if timed_out else 'ROUTE-ERROR', review=receipt, seal=seal, seconds=elapsed)))


if __name__ == '__main__':
    main()
