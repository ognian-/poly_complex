"""Archive exact execution evidence and install a compact, hash-bound index.

Only an unpublished, unpinned oversized native receipt may be migrated. No
execution or mathematical record is dropped: the deterministic gzip archive
contains the original bytes, and per-execution/result hashes bind the index.
"""
import argparse
import gzip
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def compact(n):
    name = f'theory{n}-native-probes.json'
    path = ROOT / name; raw = path.read_bytes(); old = json.loads(raw)
    assert len(raw) >= 100_000_000 and 'full_execution_archive' not in old
    archive_name = name + '.gz'; archive_path = ROOT / archive_name
    assert not archive_path.exists()
    packed = gzip.compress(raw, compresslevel=9, mtime=0)
    assert gzip.decompress(packed) == raw and len(packed) < 100_000_000
    archive_path.write_bytes(packed)
    out = {k: v for k, v in old.items() if k != 'executions'}
    out['full_execution_archive'] = dict(path=archive_name, sha256=sha256(packed).hexdigest(),
        bytes=len(packed), uncompressed_bytes=len(raw), uncompressed_sha256=sha256(raw).hexdigest(),
        encoding='deterministic gzip of the exact original receipt bytes',
        original_producer=old['producer'], mathematical_content_changed=False)
    out['executions'] = []
    for i, row in enumerate(old['executions']):
        result = row['result']; envelope = row['envelope']
        out['executions'].append(dict(family=row['family'], mode=row['mode'], checker_budget=row['checker_budget'],
            envelope={'translation': envelope['translation']},
            result={k: result[k] for k in ('status','checker_calls','automatic_promotions') if k in result},
            full_receipt_reference=dict(archive=archive_name, execution_index=i,
                canonical_execution_sha256=digest(row), canonical_result_sha256=digest(result),
                canonical_envelope_sha256=digest(envelope))))
    producer = str(Path(__file__).relative_to(ROOT))
    out['storage_migration'] = dict(reason='original unpublished receipt exceeds individual GitHub100MB limit',
        authority='storage index; no execution replay, promotion or mathematical change',
        producer={'path': producer, 'sha256': sha256(Path(__file__).read_bytes()).hexdigest()})
    index = (json.dumps(out, sort_keys=True, indent=2) + '\n').encode()
    assert len(index) < 100_000_000
    path.write_bytes(index)
    # Reconstruction independently checks every indexed envelope and result.
    recovered = json.loads(gzip.decompress(archive_path.read_bytes()))
    for row in out['executions']:
        ref = row['full_receipt_reference']; original = recovered['executions'][ref['execution_index']]
        assert digest(original) == ref['canonical_execution_sha256']
        assert original['envelope']['translation'] == row['envelope']['translation']
        for key,value in row['result'].items(): assert original['result'][key] == value
    print('PASS exact archive', len(raw), '->', len(packed), 'bytes; compact index', len(index), 'bytes')


if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('theory', type=int); compact(p.parse_args().theory)
