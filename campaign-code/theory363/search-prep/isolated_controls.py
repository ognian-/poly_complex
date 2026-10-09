"""Isolated prototype controls; creates/mutates only files beneath this directory."""
from hashlib import sha256
import json
import os
from pathlib import Path
import stat


import sys
from tempfile import TemporaryDirectory
BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
FIXTURE_OWNER = TemporaryDirectory(prefix='theory363-snapshot-controls-')
FIXTURES = Path(FIXTURE_OWNER.name)
from verified_pin_snapshot import FilesystemThreatGuard, SnapshotRejected, VerifiedPinSnapshot
GUARD = FilesystemThreatGuard('isolated ordinary local Linux fixture filesystem', True, True, True, True)
checks = []


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def case(name, payload=b'original exact bytes\n', cls=VerifiedPinSnapshot):
    directory = FIXTURES / name
    directory.mkdir(exist_ok=True)
    path = directory / 'source.bin'
    path.write_bytes(payload)
    expected = {str(path): digest(path)}
    calls = {'authorization': 0, 'runtime': 0}

    def authorize():
        calls['authorization'] += 1
        assert digest(path) == expected[str(path)]

    def runtime():
        calls['runtime'] += 1

    snapshot = cls(expected, authorization=authorize, runtime_invariants=runtime, filesystem_guard=GUARD)
    return path, snapshot, expected, calls


def pass_check(name, **details):
    checks.append(dict(name=name, status='PASS', **details))


def reject(name, snapshot, expected, contains=None):
    try:
        snapshot.check(expected_pin_map=expected)
    except SnapshotRejected as error:
        assert contains is None or contains in str(error), (name, str(error))
        pass_check(name, rejection=str(error))
    else:
        raise AssertionError('hostile accepted: ' + name)
    # Failure must not silently heal after a later call.
    try:
        snapshot.check(expected_pin_map=expected)
    except SnapshotRejected as error:
        assert 'complete reinitialization required' in str(error)
    else:
        raise AssertionError('failed snapshot was silently reused')


path, snapshot, expected, calls = case('unchanged')
for _ in range(3):
    snapshot.check(expected_pin_map=expected)
assert calls['authorization'] == 2
assert snapshot.statistics['initial_sha_reads'] == 1
assert snapshot.statistics['changed_signature_sha_reads'] == 0
pass_check('initial full authorization twice and full SHA mandatory; later unchanged calls metadata-only',
           statistics=snapshot.statistics.copy(), initial_authorization_calls=calls['authorization'])

path, snapshot, expected, _ = case('same-size-same-mtime')
before = path.stat()
path.write_bytes(b'changed! exact bytes\n')
assert path.stat().st_size == before.st_size
os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
after = path.stat()
assert after.st_mtime_ns == before.st_mtime_ns and after.st_ctime_ns != before.st_ctime_ns
reject('same-size same-mtime changed bytes detected through ctime and SHA', snapshot, expected,
       'changed expected source bytes')

path, snapshot, expected, _ = case('identical-inode-replacement')
inode = path.stat().st_ino
replacement = path.with_name('replacement.bin')
replacement.write_bytes(path.read_bytes())
os.replace(replacement, path)
assert path.stat().st_ino != inode
snapshot.check(expected_pin_map=expected)
assert snapshot.statistics['changed_signature_sha_reads'] == 1
pass_check('new inode with identical bytes receives full stable SHA before snapshot refresh', statistics=snapshot.statistics.copy())

path, snapshot, expected, _ = case('different-inode-replacement')
replacement = path.with_name('replacement.bin')
replacement.write_bytes(b'replaced exact bytes\n')
os.replace(replacement, path)
reject('new inode with different bytes rejected', snapshot, expected, 'changed expected source bytes')

path, snapshot, expected, _ = case('mode-change')
os.chmod(path, stat.S_IMODE(path.stat().st_mode) ^ stat.S_IXUSR)
snapshot.check(expected_pin_map=expected)
assert snapshot.statistics['changed_signature_sha_reads'] == 1
pass_check('mode change with identical bytes receives full stable SHA', statistics=snapshot.statistics.copy())

path, snapshot, expected, _ = case('deletion')
path.unlink()
reject('deleted pin rejected and snapshot poisoned', snapshot, expected, 'missing or inaccessible')

directory = FIXTURES / 'symlink-retarget'
directory.mkdir(exist_ok=True)
one, two = directory / 'one.bin', directory / 'two.bin'
one.write_bytes(b'same versioned source\n')
two.write_bytes(one.read_bytes())
link = directory / 'source-link'
link.symlink_to(one.name)
expected = {str(link): digest(one)}
snapshot = VerifiedPinSnapshot(expected, authorization=lambda: None,
                               runtime_invariants=lambda: None, filesystem_guard=GUARD)
link.unlink()
link.symlink_to(two.name)
reject('symlink target change rejected even for identical bytes', snapshot, expected,
       'symlink physical target changed')

directory = FIXTURES / 'nested-symlink-retarget'
directory.mkdir(exist_ok=True)
one, two = directory / 'one.bin', directory / 'two.bin'
one.write_bytes(b'same nested target\n')
two.write_bytes(one.read_bytes())
inner, outer = directory / 'inner', directory / 'outer'
inner.symlink_to(one.name)
outer.symlink_to(inner.name)
expected = {str(outer): digest(one)}
snapshot = VerifiedPinSnapshot(expected, authorization=lambda: None,
                               runtime_invariants=lambda: None, filesystem_guard=GUARD)
inner.unlink()
inner.symlink_to(two.name)
reject('nested symlink target change is included in route guard', snapshot, expected,
       'symlink physical target changed')


class ByteRace(VerifiedPinSnapshot):
    armed = False

    def _after_chunk(self, path, chunk_index):
        if self.armed and chunk_index == 0:
            self.armed = False
            observed = Path(path).stat()
            Path(path).write_bytes(b'B' * observed.st_size)
            os.utime(path, ns=(observed.st_atime_ns, observed.st_mtime_ns))


path, snapshot, expected, _ = case('byte-read-race', b'A' * 131072, ByteRace)
os.chmod(path, stat.S_IMODE(path.stat().st_mode) ^ stat.S_IXUSR)
snapshot.armed = True
reject('same-size same-mtime write during open-descriptor SHA rejected', snapshot, expected,
       'changed during stable SHA')


class SwapRace(VerifiedPinSnapshot):
    armed = False

    def _after_chunk(self, path, chunk_index):
        if self.armed and chunk_index == 0:
            self.armed = False
            target = Path(path)
            replacement = target.with_name('race-replacement.bin')
            replacement.write_bytes(b'C' * target.stat().st_size)
            os.replace(replacement, target)


path, snapshot, expected, _ = case('inode-read-race', b'A' * 131072, SwapRace)
os.chmod(path, stat.S_IMODE(path.stat().st_mode) ^ stat.S_IXUSR)
snapshot.armed = True
reject('path inode swap during open-descriptor SHA rejected', snapshot, expected,
       'changed during stable SHA')

path, snapshot, expected, _ = case('pin-set-expansion')
reject('pin set cannot silently expand or rewrite expected digest', snapshot,
       dict(expected, **{str(path.with_name('unreviewed.bin')): '0' * 64}), 'pin set changed')

directory = FIXTURES / 'activation-boundary'
directory.mkdir(exist_ok=True)
data, manifest_path, backend = directory / 'data.bin', directory / 'manifest.json', directory / 'backend.py'
data.write_bytes(b'exact current fixture data\n')
draft = "EXTENSION_SHA='PENDING'\nFLAG = 1\n"
manifest = dict(pins=[dict(path=str(data), sha256=digest(data))], automatic_promotions=0,
                new_native_rules=0, reviewed_unactivated_backend=dict(path=str(backend),
                    sha256=sha256(draft.encode()).hexdigest()))
manifest_path.write_text(json.dumps(manifest, sort_keys=True) + '\n')
manifest_digest = digest(manifest_path)
backend.write_text(draft.replace("EXTENSION_SHA='PENDING'", "EXTENSION_SHA='" + manifest_digest + "'"))
expected = {str(p): digest(p) for p in [data, manifest_path, backend]}
authorization_calls = []


def full_activation_authorization():
    authorization_calls.append(True)
    assert digest(manifest_path) == manifest_digest
    current = json.loads(manifest_path.read_text())
    assert type(current['automatic_promotions']) is int and current['automatic_promotions'] == 0
    assert type(current['new_native_rules']) is int and current['new_native_rules'] == 0
    for ref in current['pins']:
        assert digest(Path(ref['path'])) == ref['sha256']
    active = "EXTENSION_SHA='" + manifest_digest + "'"
    source = backend.read_text()
    assert source.count(active) == 1
    assert sha256(source.replace(active, "EXTENSION_SHA='PENDING'", 1).encode()).hexdigest() == current['reviewed_unactivated_backend']['sha256']


snapshot = VerifiedPinSnapshot(expected, authorization=full_activation_authorization,
                               runtime_invariants=lambda: None, filesystem_guard=GUARD)
snapshot.check(expected_pin_map=expected)
assert len(authorization_calls) == 2
pass_check('full initial manifest SHA, normalized activation and exact zero authority checks retained',
           initial_authorization_calls=2, full_initial_pin_sha_reads=3)
backend.write_text(backend.read_text().replace('FLAG = 1', 'FLAG = 2'))
reject('altered normalized backend bytes rejected by bound content pin', snapshot, expected,
       'changed expected source bytes')
backend.write_text(draft.replace("EXTENSION_SHA='PENDING'", "EXTENSION_SHA='" + manifest_digest + "'"))
snapshot = VerifiedPinSnapshot(expected, authorization=full_activation_authorization,
                               runtime_invariants=lambda: None, filesystem_guard=GUARD)
manifest_path.write_text(manifest_path.read_text().replace('"automatic_promotions": 0', '"automatic_promotions": 1'))
reject('altered activation manifest rejected by bound content pin', snapshot, expected,
       'changed expected source bytes')

try:
    VerifiedPinSnapshot({str(data): digest(data)}, authorization=lambda: None,
                        runtime_invariants=lambda: None,
                        filesystem_guard=FilesystemThreatGuard('unsupported filesystem', False, True, True, True))
except SnapshotRejected as error:
    pass_check('unsupported filesystem guard cannot be enabled by omission', rejection=str(error))
else:
    raise AssertionError('unsupported filesystem accepted')

receipt = dict(schema='UnactivatedVerifiedPinSnapshotIsolatedFixtures-v1', status='PASS', checks=checks,
               fixtures_only=True, paths_owned_by_tmp=True,
               authoritative_repository_artifacts_mutated=False, backend_activated=False,
               mathematical_receivers_executed=False, actual_repository_queries_executed=0,
               automatic_promotions=0,
               code=dict(path='apoly/verified_pin_snapshot.py', sha256=digest(ROOT / 'apoly/verified_pin_snapshot.py')),
               filesystem_guard=GUARD.__dict__,
               limitations=['Conditional reliable-metadata and trusted-writer/kernel guard, not arbitrary-filesystem cryptographic equivalence.',
                            'Race controls cover mutation during metadata/SHA observation; arbitrary concurrent consumer path swaps require immutable mount/read leases or verified descriptor reads.',
                            'No actual repository query, native engine, receiver or activated backend is exercised by these isolated controls.'])
owner = {'closed': False}
path, _, expected, _ = case('runtime-invariant')

def check_owner():
    if owner['closed']:
        raise ValueError('closed live instance')

snapshot = VerifiedPinSnapshot(expected, authorization=lambda: None,
                               runtime_invariants=check_owner, filesystem_guard=GUARD)
owner['closed'] = True
reject('non-file runtime invariant rejection poisons snapshot', snapshot, expected, 'runtime invariant rejected')
try:
    VerifiedPinSnapshot(expected, authorization=lambda: False,
                        runtime_invariants=lambda: None, filesystem_guard=GUARD)
except SnapshotRejected as error:
    pass_check('explicit false initial authorization rejected', rejection=str(error))
else:
    raise AssertionError('false initial authorization accepted')

class MetadataRace(VerifiedPinSnapshot):
    armed = False

    def _batch(self):
        observed = super()._batch()
        if self.armed:
            self.armed = False
            selected = Path(next(iter(self.expected)))
            selected.write_bytes(b'M' * selected.stat().st_size)
        return observed

path, snapshot, expected, _ = case('metadata-batch-race', b'A' * 16, MetadataRace)
snapshot.armed = True
reject('mutation between metadata batches rejected before cache reuse', snapshot, expected,
       'route changed during metadata check')
receipt['schema'] = 'Theory363VerifiedPinSnapshotIsolatedFixtures-v1'
receipt['predecessor'] = {'path': '/tmp/theory363-verifier-prep/isolated-fixture-receipt-v2.json',
                          'sha256': '737ea50f8a262a19e278abd6e472bcd42a593142eed7725c4a4a264ca8dcd471'}
(BASE / 'isolated-fixture-receipt-v1.json').write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps(dict(status='PASS', checks=len(checks), receipt=str(BASE / 'isolated-fixture-receipt-v1.json'))))
