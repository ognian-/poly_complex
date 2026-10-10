"""Equal-map metadata comparison plus standalone inherited-check fixtures."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from types import MappingProxyType
import json
import os
import platform
import sys
import time

HERE = Path(__file__).absolute().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))
from verified_pin_snapshot import (
    FilesystemThreatGuard, SnapshotRejected, VerifiedPinSnapshot,
)
from batch_plan_v1 import (
    BatchPlannedSnapshot, metadata_only_original, metadata_only_candidate,
)


def file_pin(path):
    return {'path': str(path.relative_to(ROOT)), 'bytes': path.stat().st_size,
            'sha256': sha256(path.read_bytes()).hexdigest()}


def digest_json(value):
    return sha256(json.dumps(value, sort_keys=True, separators=(',', ':'))
                  .encode()).hexdigest()


def must_reject(function):
    try:
        function()
    except SnapshotRejected as error:
        return str(error)
    raise AssertionError('expected SnapshotRejected')


GUARD = FilesystemThreatGuard(
    'isolated temporary reliable local filesystem, no adversarial writers',
    True, True, True, True,
)


def fixtures(klass):
    output = []
    with TemporaryDirectory(prefix='t368-batch-hostiles-', dir='/tmp') as folder:
        base = Path(folder)
        case_number = 0

        def fresh(callback=lambda: None, data=b'original'):
            nonlocal case_number
            case_number += 1
            directory = base / str(case_number)
            directory.mkdir()
            path = directory / 'pin'
            path.write_bytes(data)
            expected = {str(path): sha256(data).hexdigest()}
            snap = klass(expected, authorization=lambda: None,
                         runtime_invariants=callback, filesystem_guard=GUARD)
            return path, expected, snap

        path, pins, snap = fresh()
        snap.check(expected_pin_map=pins)
        output.append({'case': 'unchanged-check', 'passed': True,
                       'statistics': dict(snap.statistics)})

        path, pins, snap = fresh()
        path.write_bytes(b'original')
        snap.check(expected_pin_map=pins)
        assert snap.statistics['changed_signature_sha_reads'] == 1
        output.append({'case': 'stable-same-bytes-rewrite', 'passed': True,
                       'outcome': 'rehash accepted, as inherited',
                       'statistics': dict(snap.statistics)})

        path, pins, snap = fresh()
        path.write_bytes(b'changed!')
        first = must_reject(lambda: snap.check(expected_pin_map=pins))
        path.write_bytes(b'original')
        restored = must_reject(lambda: snap.check(expected_pin_map=pins))
        assert snap._poisoned
        output.append({'case': 'changed-bytes-and-restoration', 'passed': True,
                       'first': first, 'restored': restored})

        path, pins, snap = fresh()
        path.unlink()
        first = must_reject(lambda: snap.check(expected_pin_map=pins))
        path.write_bytes(b'original')
        restored = must_reject(lambda: snap.check(expected_pin_map=pins))
        output.append({'case': 'missing-pin-and-restoration', 'passed': True,
                       'first': first, 'restored': restored})

        path, pins, snap = fresh()
        changed_map = {str(path): '0' * 64}
        first = must_reject(lambda: snap.check(expected_pin_map=changed_map))
        restored = must_reject(lambda: snap.check(expected_pin_map=pins))
        output.append({'case': 'pin-map-and-restoration', 'passed': True,
                       'first': first, 'restored': restored})

        for kind in ('rows', 'postings', 'POLICY', 'callable'):
            state = {kind: 'sealed'}
            callback = lambda: state[kind] == 'sealed'
            path, pins, snap = fresh(callback=callback)
            state[kind] = 'mutated'
            first = must_reject(lambda: snap.check(expected_pin_map=pins))
            state[kind] = 'sealed'
            restored = must_reject(lambda: snap.check(expected_pin_map=pins))
            output.append({'case': 'inherited-runtime-callback-' + kind,
                           'passed': True, 'first': first, 'restored': restored,
                           'limit': 'callback preservation, not live owner guard test'})

        path, pins, snap = fresh()
        ancestor = path.parent
        old = ancestor.with_name(ancestor.name + '-previous')
        ancestor.rename(old)
        ancestor.mkdir()
        path.write_bytes(b'original')
        snap.check(expected_pin_map=pins)
        assert snap.statistics['changed_signature_sha_reads'] == 1
        output.append({'case': 'stable-ancestor-replacement-same-path-bytes',
                       'passed': True, 'outcome': 'stable rehash accepted, as inherited'})

        for absolute in (False, True):
            path, _, _ = fresh()
            target2 = path.with_name('other')
            target2.write_bytes(b'original')
            link = path.with_name('link')
            link.symlink_to(str(path) if absolute else path.name)
            pins = {str(link): sha256(b'original').hexdigest()}
            snap = klass(pins, authorization=lambda: None,
                         runtime_invariants=lambda: None, filesystem_guard=GUARD)
            snap.check(expected_pin_map=pins)
            link.unlink()
            link.symlink_to(str(target2) if absolute else target2.name)
            first = must_reject(lambda: snap.check(expected_pin_map=pins))
            link.unlink()
            link.symlink_to(str(path) if absolute else path.name)
            restored = must_reject(lambda: snap.check(expected_pin_map=pins))
            output.append({'case': 'symlink-physical-target-and-restoration-' + str(absolute),
                           'passed': True, 'first': first, 'restored': restored})

        path, _, _ = fresh()
        parent_link = path.parent.with_name(path.parent.name + '-link')
        parent_link.symlink_to(path.parent.name)
        wanted = str(parent_link / 'pin')
        pins = {wanted: sha256(b'original').hexdigest()}
        snap = klass(pins, authorization=lambda: None,
                     runtime_invariants=lambda: None, filesystem_guard=GUARD)
        snap.check(expected_pin_map=pins)
        output.append({'case': 'symlink-ancestor-fallback', 'passed': True})

        path, _, _ = fresh()
        nested = path.parent / 'sub'
        nested.mkdir()
        wanted = str(nested) + '/../pin'
        pins = {wanted: sha256(b'original').hexdigest()}
        snap = klass(pins, authorization=lambda: None,
                     runtime_invariants=lambda: None, filesystem_guard=GUARD)
        snap.check(expected_pin_map=pins)
        route = snap._entries[wanted].route
        assert route[-3].path == str(path.parent / 'sub')
        assert route[-2].path == str(path.parent)
        assert sum(node.path == str(path.parent) for node in route) == 2
        output.append({'case': 'dotdot-repeated-route', 'passed': True,
                       'requested_path_unchanged': snap._entries[wanted].requested_path == wanted})

        if klass is BatchPlannedSnapshot:
            path, pins, snap = fresh()
            from batch_plan_v1 import lexical_plan
            snap._lexical_plan = lexical_plan(pins)
            first = must_reject(lambda: snap.check(expected_pin_map=pins))
            snap._lexical_plan = snap._sealed_lexical_plan
            restored = must_reject(lambda: snap.check(expected_pin_map=pins))
            output.append({'case': 'plan-object-replacement-and-restoration',
                           'passed': True, 'first': first, 'restored': restored})

        for mode in ('write', 'FIFO'):
            path, pins, _ = fresh(data=b'x' * 140000)
            class Racing(klass):
                armed = False
                def _after_chunk(self, requested_path, chunk_index):
                    if self.armed and chunk_index == 0:
                        self.armed = False
                        if mode == 'write':
                            path.write_bytes(b'y' * 140000)
                        else:
                            path.unlink()
                            os.mkfifo(path)
            snap = Racing(pins, authorization=lambda: None,
                          runtime_invariants=lambda: None, filesystem_guard=GUARD)
            # Force the unchanged inherited check down its changed-hash path.
            path.write_bytes(b'x' * 140000)
            snap.armed = True
            first = must_reject(lambda: snap.check(expected_pin_map=pins))
            path.unlink()
            path.write_bytes(b'x' * 140000)
            restored = must_reject(lambda: snap.check(expected_pin_map=pins))
            output.append({'case': 'during-stable-hash-' + mode, 'passed': True,
                           'first': first, 'restored': restored,
                           'limit': 'FIFO substituted after open, descriptor seam unchanged'})
    return output


def binding_fixture_comparison():
    with TemporaryDirectory(prefix='t368-route-equality-', dir='/tmp') as folder:
        base = Path(folder)
        (base / 'sub').mkdir()
        (base / 'pin').write_bytes(b'p')
        (base / 'direct').symlink_to('pin')
        (base / 'absolute').symlink_to(base / 'pin')
        (base / 'ancestor').symlink_to('sub')
        pins = {str(base / 'pin'): '0' * 64,
                str(base) + '/sub/../pin': '0' * 64,
                str(base / 'direct'): '0' * 64,
                str(base / 'absolute'): '0' * 64,
                str(base) + '/ancestor/../pin': '0' * 64,
                '//' + str(base).lstrip('/') + '/pin': '0' * 64}
        old, new = metadata_only_original(pins), metadata_only_candidate(pins)
        assert old._batch() == new._batch()
        return {'pins': len(pins), 'equal': True,
                'includes': ['relative and absolute symlink', 'ancestor symlink plus ..',
                             'double slash request', 'repeated ancestor']}


def run():
    profile_map = ROOT / 'campaign-code/theory368/profile/live-owner-pins-v2.json'
    raw = json.loads(profile_map.read_text())
    pins = {}
    for path, digest in raw.items():
        key = str(Path(path) if Path(path).is_absolute() else ROOT / path)
        if key in pins and pins[key] != digest:
            raise AssertionError('conflicting physical source occurrence: ' + path)
        pins[key] = digest
    original = metadata_only_original(pins)
    candidate = metadata_only_candidate(pins)
    trials = []
    # Pair directions alternate to reduce fixed ordering/cache bias.
    for index in range(4):
        row = {'trial': index + 1, 'order': ['original', 'candidate'] if index % 2 == 0
               else ['candidate', 'original']}
        outputs = {}
        for name in row['order']:
            owner = original if name == 'original' else candidate
            cpu, wall = time.process_time(), time.perf_counter()
            outputs[name] = owner._batch()
            row[name] = {'wall_seconds': time.perf_counter() - wall,
                         'cpu_seconds': time.process_time() - cpu}
        assert outputs['original'] == outputs['candidate']
        row['exact_bindings_equal'] = True
        trials.append(row)
    fixture_equality = binding_fixture_comparison()
    originals = fixtures(VerifiedPinSnapshot)
    candidates = fixtures(BatchPlannedSnapshot)
    assert len(candidates) == len(originals) + 1
    return {
        'schema': 'Theory368IndependentBatchReuseReceipt-v2',
        'status': 'PASS', 'automatic_promotions': 0,
        'python': sys.version, 'platform': platform.platform(),
        'input_pin': file_pin(profile_map),
        'code_pins': [file_pin(Path(__file__)), file_pin(HERE / 'batch_plan_v1.py'),
                      file_pin(ROOT / 'apoly/verified_pin_snapshot.py'),
                      file_pin(HERE / 'independent-goals-v1.json')],
        'physical_pin_count': len(pins),
        'lexical_unique_nodes': len(candidate._lexical_plan.unique_nodes),
        'equal_budget': {'original_batches': original.statistics['metadata_batches'],
                         'candidate_batches': candidate.statistics['metadata_batches'],
                         'unique_lstat_per_batch_without_symlink':
                         2 * len(candidate._lexical_plan.unique_nodes)},
        'trials': trials,
        'binding_fixture_comparison': fixture_equality,
        'original_hostiles': originals, 'candidate_hostiles': candidates,
        'limits': ['No live Source owner instantiated or installed.',
                   'Pure metadata batch comparators are uninitialized, unauthorised objects.',
                   'Full mandatory initialization and inherited stable hashing tested only on isolated fixtures.',
                   'Runtime fixture callbacks demonstrate preservation, not actual live row/posting/POLICY/callable guard coverage.',
                   'Metadata speed is not full-query speed.',
                   'Reliable-local-metadata/no adversarial concurrent writer guard remains necessary.'],
    }


if __name__ == '__main__':
    result = run()
    (HERE / 'comparison-and-hostiles-receipt-v2.json').write_text(
        json.dumps(result, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'pins': result['physical_pin_count'],
                      'trials': result['trials'],
                      'fixture_counts': [len(result['original_hostiles']),
                                         len(result['candidate_hostiles'])]}))
