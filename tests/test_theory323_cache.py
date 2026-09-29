import hashlib
import json
import multiprocessing
import os
from pathlib import Path
import sqlite3
import tempfile
import threading
import time
import unittest
from unittest.mock import patch

from federated_atlas import COLLECTIONS, FederatedAtlas
from theory323_cache import (BUILDING, DATABASE, ENTRY_LOCK, ENTRY_OWNER, ROOT_LOCK,
                             CachePressureError, CacheSafetyError, ManagedAtlasCache,
                             ManagedPersistentFederatedAtlas)


def fixture(root, name='one', *, payload=None):
    base = root / (name + '-base.json')
    rows = {collection: [] for collection in COLLECTIONS}
    rows['nodes'] = [payload or {'id': 'node-' + name, 'name': 'rational chain ' + name,
                                'features': ['rational', 'chain'], 'fiber': {'coefficient': 'Q'}}]
    base.write_text(json.dumps(rows))
    deltas = {}
    for collection in COLLECTIONS:
        segment = root / (name + '-' + collection + '.jsonl')
        segment.write_bytes(b'')
        deltas[collection] = {'path': segment.name, 'file_sha256': hashlib.sha256(b'').hexdigest(),
                              'record_count': 0}
    manifest = {'parent': base.name, 'parent_file_sha256': hashlib.sha256(base.read_bytes()).hexdigest(),
                'deltas': deltas, 'collections': {c: {'delta_length': 0} for c in COLLECTIONS},
                'top_level_overlay': {'global_counts': {c: len(rows[c]) for c in COLLECTIONS}}}
    path = root / (name + '-manifest.json')
    path.write_text(json.dumps(manifest))
    return path.name


def concurrent_open(root, cache_root, manifest, queue, started=None):
    try:
        manager = ManagedAtlasCache(cache_root, max_bytes=2_000_000, max_snapshots=2)
        original = FederatedAtlas._build

        def slow_build(atlas):
            if started is not None:
                started.set()
                time.sleep(0.15)
            original(atlas)

        with patch.object(FederatedAtlas, '_build', slow_build):
            with manager.open_atlas(root, manifest) as atlas:
                queue.put(('ok', atlas.cache_reused, str(atlas.cache_path), atlas.ids()))
    except BaseException as error:
        queue.put(('error', type(error).__name__, str(error)))


class ManagedCacheTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.cache_root = self.root / 'derived-cache'
        self.manifest = fixture(self.root)

    def manager(self, **kwargs):
        return ManagedAtlasCache(self.cache_root, **kwargs)

    def open(self, manager, manifest=None):
        atlas = manager.open_atlas(self.root, manifest or self.manifest)
        self.addCleanup(atlas.close)
        return atlas

    def test_direct_disk_projection_matches_exact_in_memory_reference_and_reuses(self):
        manager = self.manager()
        old = FederatedAtlas(self.root, self.manifest)
        self.addCleanup(old.connection.close)
        connections = []
        connect = sqlite3.connect

        def spy(database, *args, **kwargs):
            connections.append(str(database))
            return connect(database, *args, **kwargs)

        with patch('theory323_cache.sqlite3.connect', spy):
            first = self.open(manager)
        self.assertTrue(all(name != ':memory:' for name in connections))
        for table in ('records', 'features', 'guards', 'endpoints', 'incidence', 'route_steps', 'residuals'):
            self.assertEqual(list(first.connection.execute('select * from ' + table)),
                             list(old.connection.execute('select * from ' + table)))
        self.assertEqual(first.load(first.handle('node-one')), old.load(old.handle('node-one')))
        second = self.open(manager)
        self.assertFalse(first.cache_reused)
        self.assertTrue(second.cache_reused)
        self.assertEqual(first.cache_path, second.cache_path)
        self.assertEqual(first.cache_path.parent.name, first.root_digest)
        with self.assertRaises(sqlite3.OperationalError):
            second.connection.execute('CREATE TABLE forbidden(x)')
        self.assertEqual(len(manager._inventory()[0]), 1)
        self.assertFalse((first.cache_path.parent / BUILDING).exists())

    def test_live_shared_lease_blocks_eviction_and_close_releases(self):
        manager = self.manager(max_snapshots=1)
        first = self.open(manager)
        second_reader = self.open(manager)
        other = fixture(self.root, 'two')
        with self.assertRaises(CachePressureError):
            self.open(manager, other)
        first.connection.close()
        with self.assertRaises(CachePressureError):
            self.open(manager, other)
        second_reader.connection.close()
        second_reader.connection.close()
        replacement = self.open(manager, other)
        self.assertFalse(first.cache_path.exists())
        self.assertTrue(replacement.cache_path.exists())
        self.assertEqual(len(manager._inventory()[0]), 1)

    def test_lru_pruning_is_exact_and_preserves_active_older_snapshot(self):
        manager = self.manager(max_snapshots=2)
        first = self.open(manager)
        second = self.open(manager, fixture(self.root, 'two'))
        second.close()
        third = self.open(manager, fixture(self.root, 'three'))
        self.assertTrue(first.cache_path.exists())
        self.assertFalse(second.cache_path.exists())
        self.assertTrue(third.cache_path.exists())

    def test_concurrent_process_build_has_one_winner_and_same_path(self):
        self.manager(max_bytes=2_000_000, max_snapshots=2)
        context = multiprocessing.get_context('fork')
        queue, started = context.Queue(), context.Event()
        first = context.Process(target=concurrent_open,
            args=(self.root, self.cache_root, self.manifest, queue, started))
        second = context.Process(target=concurrent_open,
            args=(self.root, self.cache_root, self.manifest, queue))
        first.start()
        self.assertTrue(started.wait(5))
        second.start()
        answers = [queue.get(timeout=10), queue.get(timeout=10)]
        for process in (first, second):
            process.join(10)
            if process.is_alive():
                process.terminate()
            self.assertEqual(process.exitcode, 0)
        self.assertEqual([answer[0] for answer in answers], ['ok', 'ok'])
        self.assertEqual(sorted(answer[1] for answer in answers), [False, True])
        self.assertEqual(answers[0][2:], answers[1][2:])

    def test_aborted_build_removes_partial_output_and_releases_locks(self):
        manager = self.manager()
        with patch.object(FederatedAtlas, '_build', side_effect=KeyboardInterrupt('fixture abort')):
            with self.assertRaises(KeyboardInterrupt):
                self.open(manager)
        entries, size = manager._inventory()
        self.assertEqual(len(entries), 1)
        self.assertFalse((entries[0] / BUILDING).exists())
        self.assertFalse((entries[0] / DATABASE).exists())
        result = self.open(manager)
        self.assertEqual(result.ids(), ['node-one'])

    def test_hard_budget_includes_building_file_and_fails_cleanly(self):
        manager = self.manager(max_bytes=32_768)
        with self.assertRaises(CachePressureError):
            self.open(manager)
        _, size = manager._inventory()
        self.assertLessEqual(size, manager.max_bytes)
        self.assertFalse(any(p.name in (BUILDING, DATABASE) for p in self.cache_root.glob('*/*')))

    def test_pressure_retry_evicts_inactive_snapshot_before_rebuilding(self):
        manager = self.manager(max_bytes=220_000, max_snapshots=3)
        first = self.open(manager)
        first.close()
        second = self.open(manager, fixture(self.root, 'two'))
        self.assertFalse(first.cache_path.exists())
        self.assertLessEqual(manager._inventory()[1], manager.max_bytes)
        self.assertEqual(second.ids(), ['node-two'])

    def test_mutated_delta_rejected_on_reuse_without_altering_owned_projection(self):
        manager = self.manager()
        first = self.open(manager)
        first.close()
        before = hashlib.sha256(first.cache_path.read_bytes()).hexdigest()
        (self.root / 'one-nodes.jsonl').write_text('{}\n')
        with self.assertRaisesRegex(ValueError, 'pinned atlas source changed'):
            self.open(manager)
        self.assertEqual(hashlib.sha256(first.cache_path.read_bytes()).hexdigest(), before)

    def test_manifest_changed_midbuild_rejected_and_next_manifest_is_distinct(self):
        manager = self.manager()
        original = FederatedAtlas._build

        def mutate(atlas):
            original(atlas)
            path = self.root / self.manifest
            path.write_text(path.read_text() + '\n')

        with patch.object(FederatedAtlas, '_build', mutate):
            with self.assertRaisesRegex(ValueError, 'pinned atlas source changed'):
                self.open(manager)
        result = self.open(manager)
        self.assertEqual(result.root_digest, hashlib.sha256((self.root / self.manifest).read_bytes()).hexdigest())

    def test_base_changed_before_inherited_builder_cannot_replace_frozen_pin(self):
        manager = self.manager(max_snapshots=1)
        original = FederatedAtlas._build
        path = self.root / 'one-base.json'
        frozen = path.read_bytes()

        def mutate(atlas):
            rows = json.loads(path.read_bytes())
            rows['nodes'][0]['name'] = 'changed after pin verification'
            path.write_text(json.dumps(rows))
            original(atlas)

        with patch.object(FederatedAtlas, '_build', mutate):
            with self.assertRaisesRegex(ValueError, 'pinned atlas source changed: one-base.json'):
                self.open(manager)
        self.assertFalse(any(p.name in (BUILDING, DATABASE) for p in self.cache_root.glob('*/*')))
        path.write_bytes(frozen)
        replacement = self.open(manager, fixture(self.root, 'two'))
        self.assertEqual(replacement.ids(), ['node-two'])

    def test_base_changed_after_chain_check_is_rejected_before_build(self):
        manager = self.manager()
        from theory323_cache import manifest_chain

        def mutate_after_chain(root, latest):
            result = manifest_chain(root, latest)
            path = self.root / 'one-base.json'
            path.write_text(path.read_text() + '\n')
            return result

        with patch('theory323_cache.manifest_chain', mutate_after_chain), \
                patch.object(FederatedAtlas, '_build') as build:
            with self.assertRaisesRegex(ValueError, 'pinned atlas source changed: one-base.json'):
                self.open(manager)
        build.assert_not_called()

    def test_invalid_cached_database_rebuilds_only_after_lease_closes(self):
        manager = self.manager()
        first = self.open(manager)
        # Never alter an open immutable database: patch the validator to emulate
        # discovering invalid metadata while a reader still owns a lease.
        with patch.object(ManagedPersistentFederatedAtlas, '_valid_database', return_value=False):
            with self.assertRaisesRegex(CachePressureError, 'active readers'):
                self.open(manager)
        first.close()
        first.cache_path.write_bytes(b'corrupt derived projection')
        replacement = self.open(manager)
        self.assertFalse(replacement.cache_reused)
        self.assertEqual(replacement.ids(), ['node-one'])

    def test_unowned_root_collision_and_unknown_child_are_never_deleted(self):
        self.cache_root.mkdir()
        valuable = self.cache_root / 'valuable.txt'
        valuable.write_text('retain')
        with self.assertRaises(CacheSafetyError):
            self.manager()
        self.assertEqual(valuable.read_text(), 'retain')
        other = ManagedAtlasCache(self.root / 'other-cache')
        unknown = other.root / 'unknown'
        unknown.mkdir()
        with self.assertRaises(CacheSafetyError):
            other.prune()
        self.assertTrue(unknown.is_dir())

    def test_digest_entry_collision_and_unknown_files_are_not_deleted(self):
        manager = self.manager()
        digest = hashlib.sha256((self.root / self.manifest).read_bytes()).hexdigest()
        collision = manager.root / digest
        collision.mkdir()
        valuable = collision / 'canonical.json'
        valuable.write_text('do not remove')
        with self.assertRaises(CacheSafetyError):
            self.open(manager)
        self.assertEqual(valuable.read_text(), 'do not remove')

    def test_symlink_and_hardlink_files_are_rejected_not_followed(self):
        manager = self.manager()
        result = self.open(manager)
        result.close()
        result.cache_path.unlink()
        valuable = self.root / 'valuable.sqlite'
        valuable.write_text('not derived')
        result.cache_path.symlink_to(valuable)
        with self.assertRaises(CacheSafetyError):
            manager.prune()
        self.assertEqual(valuable.read_text(), 'not derived')
        result.cache_path.unlink()
        os.link(valuable, result.cache_path)
        with self.assertRaises(CacheSafetyError):
            manager.prune()
        self.assertEqual(valuable.read_text(), 'not derived')

    def test_root_validation_policy_collision_and_symlink_ancestor(self):
        for unsafe in ('relative/cache', '/', '/tmp', self.root / '..' / 'escape'):
            with self.assertRaises(CacheSafetyError):
                ManagedAtlasCache(unsafe)
        self.manager()
        with self.assertRaisesRegex(CacheSafetyError, 'budget policy mismatch'):
            self.manager(max_snapshots=1)
        link = self.root / 'link'
        link.symlink_to(self.cache_root, target_is_directory=True)
        with self.assertRaises(CacheSafetyError):
            ManagedAtlasCache(link / 'nested')

    def test_bounded_admission_lock_timeout(self):
        import fcntl
        manager = self.manager(lock_timeout=0)
        with (manager.root / ROOT_LOCK).open('r+') as stream:
            fcntl.flock(stream, fcntl.LOCK_EX)
            with self.assertRaisesRegex(CachePressureError, 'lock busy'):
                self.open(manager)

    def test_wrong_thread_close_does_not_release_live_reader_lease(self):
        manager = self.manager(max_snapshots=1)
        atlas = self.open(manager)
        errors = []

        def close_wrong_thread():
            try:
                atlas.close()
            except sqlite3.ProgrammingError as error:
                errors.append(str(error))

        worker = threading.Thread(target=close_wrong_thread)
        worker.start()
        worker.join(5)
        self.assertEqual(len(errors), 1)
        self.assertEqual(atlas.ids(), ['node-one'])
        with self.assertRaises(CachePressureError):
            self.open(manager, fixture(self.root, 'two'))

    def test_constructor_failure_after_lease_transfer_closes_connection(self):
        manager = self.manager(max_snapshots=1)
        with patch.object(ManagedPersistentFederatedAtlas, '_meta', side_effect=ValueError('fixture')):
            with self.assertRaisesRegex(ValueError, 'fixture'):
                self.open(manager)
        replacement = self.open(manager, fixture(self.root, 'two'))
        self.assertEqual(replacement.ids(), ['node-two'])


if __name__ == '__main__':
    unittest.main()
