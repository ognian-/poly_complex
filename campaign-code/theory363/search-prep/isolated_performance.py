"""Equal140-check isolated pin-verification comparison; no live query claim."""
from hashlib import sha256
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
from verified_pin_snapshot import FilesystemThreatGuard, VerifiedPinSnapshot


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


with TemporaryDirectory(prefix='theory363-pin-performance-') as directory:
    directory = Path(directory)
    payload = b'fixed exact source fixture bytes\n' * 32768
    paths = [directory / str(index) for index in range(64)]
    for path in paths:
        path.write_bytes(payload)
    pins = {str(path): sha(path) for path in paths}
    counts = dict(authorization=0)

    def complete_authorization():
        counts['authorization'] += 1
        for path, expected in pins.items():
            assert sha(Path(path)) == expected

    initial = perf_counter()
    snapshot = VerifiedPinSnapshot(
        pins, authorization=complete_authorization,
        runtime_invariants=lambda: None,
        filesystem_guard=FilesystemThreatGuard('isolated local fixture assumption', True, True, True, True))
    cold = perf_counter() - initial
    # Identical frozen pin set and number of checks; no cache clearing or
    # competing algorithms. Complete hashes run first with warm fixture bytes.
    repeats = 140
    start = perf_counter()
    for _ in range(repeats):
        complete_authorization()
    full_seconds = perf_counter() - start
    start = perf_counter()
    for _ in range(repeats):
        snapshot.check(expected_pin_map=pins)
    metadata_seconds = perf_counter() - start
    assert snapshot.statistics['initial_sha_reads'] == len(pins)
    assert snapshot.statistics['changed_signature_sha_reads'] == 0
    assert snapshot.statistics['unchanged_checks'] == repeats
    receipt = dict(
        schema='Theory363IsolatedPinVerificationTiming-v1', status='PASS',
        pins=len(pins), bytes_per_pin=len(payload), checks_per_profile=repeats,
        complete_sha_seconds=full_seconds, conditional_metadata_seconds=metadata_seconds,
        full_over_metadata_ratio=full_seconds / metadata_seconds,
        cold_snapshot_seconds_including_two_full_authorizations=cold,
        statistics=snapshot.statistics, complete_initial_authorization_calls=2,
        measured_native_verifier_acceleration=False, measured_actual_repository_queries=0,
        measured_eager_index_cost=False, automatic_promotions=0,
        code=dict(path='apoly/verified_pin_snapshot.py', sha256=sha(ROOT/'apoly/verified_pin_snapshot.py')),
        authority='isolated software fixture timing; conditional filesystem profile only',
        conclusion_scope='The unchanged-pin metadata mechanism avoids repeated fixture byte reads. LiveSource/CLI performance and complete outputs remain a root postactivation gate.')
target = BASE / 'isolated-performance-receipt-v1.json'
target.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps({key: receipt[key] for key in (
    'status', 'checks_per_profile', 'complete_sha_seconds',
    'conditional_metadata_seconds', 'full_over_metadata_ratio')}))
