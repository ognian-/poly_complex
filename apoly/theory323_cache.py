"""Owned, bounded, disk-backed projections; canonical atlas files are never edited.

Only cooperating local processes on a filesystem supporting POSIX flock are
supported. The byte cap counts regular-file logical bytes (not filesystem block
rounding). No historical cache directory is adopted, migrated, or cleaned.
"""
from __future__ import annotations

from contextlib import contextmanager
import fcntl
import json
import os
from pathlib import Path
import re
import sqlite3
import stat
import time
from types import MappingProxyType

from federated_atlas import FederatedAtlas, SCHEMA, manifest_chain, sha_file
from persistent_federated_atlas import CACHE_SCHEMA, PersistentFederatedAtlas


DEFAULT_CACHE_ROOT = Path('/home/ogi-agent/.cache/poly-complex/atlas-v2')
DEFAULT_MAX_BYTES = 2 * 1024 ** 3
DEFAULT_MAX_SNAPSHOTS = 3
MANAGED_SCHEMA = 'poly-complex-owned-atlas-cache/v2'
ROOT_OWNER = '.owner.json'
ROOT_LOCK = '.admission.lock'
ENTRY_OWNER = '.entry.json'
ENTRY_LOCK = '.lease'
DATABASE = 'index.sqlite'
BUILDING = 'building.sqlite'
ENTRY_FILES = {ENTRY_OWNER, ENTRY_LOCK, DATABASE, BUILDING}
DIGEST = re.compile(r'[0-9a-f]{64}')


class CacheSafetyError(ValueError):
    """An unowned, ambiguous, or unsafe path was left untouched."""


class CachePressureError(ValueError):
    """The configured cap or live readers prevent bounded admission."""


def _regular(path):
    info = path.lstat()
    if (not stat.S_ISREG(info.st_mode) or info.st_nlink != 1
            or info.st_uid != os.getuid() or info.st_mode & 0o022):
        raise CacheSafetyError('unsafe derived-cache file: ' + str(path))
    return info


def _directory(path):
    info = path.lstat()
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o022:
        raise CacheSafetyError('unsafe derived-cache directory: ' + str(path))


def _json_file(path):
    if _regular(path).st_size > 4096:
        raise CacheSafetyError('oversized ownership marker: ' + str(path))
    try:
        return json.loads(path.read_bytes())
    except (ValueError, UnicodeError) as error:
        raise CacheSafetyError('invalid ownership marker: ' + str(path)) from error


def _create(path, content=b''):
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(descriptor, 'wb') as stream:
        stream.write(content)
        stream.flush()
        os.fsync(stream.fileno())


def _encode(value):
    return (json.dumps(value, sort_keys=True, separators=(',', ':')) + '\n').encode()


def _open_lock(path):
    _regular(path)
    descriptor = os.open(path, os.O_RDWR | os.O_NOFOLLOW)
    info = os.fstat(descriptor)
    observed = path.lstat()
    if (info.st_dev, info.st_ino) != (observed.st_dev, observed.st_ino):
        os.close(descriptor)
        raise CacheSafetyError('cache lock changed while opening: ' + str(path))
    return descriptor


class _LeaseConnection(sqlite3.Connection):
    """The historical consumer API closes the connection, not the atlas."""
    _lease_fd = None

    def close(self):
        # A wrong-thread close raises before closing SQLite; retain that lease.
        super().close()
        if self._lease_fd is not None:
            os.close(self._lease_fd)
            self._lease_fd = None


class ManagedAtlasCache:
    def __init__(self, root=None, *, max_bytes=DEFAULT_MAX_BYTES,
                 max_snapshots=DEFAULT_MAX_SNAPSHOTS, lock_timeout=60.0):
        if type(max_bytes) is not int or max_bytes < 4096:
            raise ValueError('cache max_bytes must be an integer at least4096')
        if type(max_snapshots) is not int or max_snapshots < 1:
            raise ValueError('cache max_snapshots must be a positive integer')
        if type(lock_timeout) not in (int, float) or not 0 <= lock_timeout <= 3600:
            raise ValueError('cache lock_timeout must lie in [0,3600] seconds')
        self.root = Path(root if root is not None else DEFAULT_CACHE_ROOT)
        self.max_bytes, self.max_snapshots = max_bytes, max_snapshots
        self.lock_timeout = lock_timeout
        if (not self.root.is_absolute() or '..' in self.root.parts or len(self.root.parts) < 4
                or self.root in (Path.home(), Path.cwd(), Path(__file__).resolve().parents[1])):
            raise CacheSafetyError('cache requires an explicit, dedicated absolute directory')
        # Check existing ancestors without resolving (which would conceal links).
        for ancestor in reversed((self.root, *self.root.parents)):
            if ancestor.is_symlink():
                raise CacheSafetyError('symlink in cache path: ' + str(ancestor))
        self.owner = {'schema': MANAGED_SCHEMA, 'max_bytes': max_bytes,
                      'max_snapshots': max_snapshots, 'disposable_derived_only': True}
        if not self.root.exists():
            self.root.mkdir(mode=0o700, parents=True, exist_ok=True)
        _directory(self.root)
        owner = self.root / ROOT_OWNER
        if not owner.exists():
            if list(self.root.iterdir()):
                raise CacheSafetyError('refusing to adopt a nonempty unowned cache root')
            try:
                _create(owner, _encode(self.owner))
            except FileExistsError:
                pass
        if _json_file(owner) != self.owner:
            raise CacheSafetyError('cache ownership or shared budget policy mismatch')
        lock = self.root / ROOT_LOCK
        try:
            _create(lock)
        except FileExistsError:
            _regular(lock)

    @contextmanager
    def _locked(self):
        descriptor = _open_lock(self.root / ROOT_LOCK)
        try:
            deadline = time.monotonic() + self.lock_timeout
            while True:
                try:
                    fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    break
                except BlockingIOError:
                    if time.monotonic() >= deadline:
                        raise CachePressureError('cache admission/build lock busy; retry after active build')
                    time.sleep(min(0.05, max(0, deadline - time.monotonic())))
            _directory(self.root)
            if _json_file(self.root / ROOT_OWNER) != self.owner:
                raise CacheSafetyError('cache ownership policy changed')
            yield
        finally:
            os.close(descriptor)

    def _entry(self, directory):
        if DIGEST.fullmatch(directory.name) is None:
            raise CacheSafetyError('unrecognized cache directory: ' + str(directory))
        _directory(directory)
        children = list(directory.iterdir())
        if {x.name for x in children} - ENTRY_FILES:
            raise CacheSafetyError('unrecognized files inside cache entry: ' + str(directory))
        for child in children:
            _regular(child)
        expected = {'schema': MANAGED_SCHEMA, 'manifest_sha256': directory.name,
                    'derived_database': DATABASE}
        if _json_file(directory / ENTRY_OWNER) != expected or not (directory / ENTRY_LOCK).exists():
            raise CacheSafetyError('invalid cache entry ownership: ' + str(directory))
        return sum(child.stat().st_size for child in children)

    def _inventory(self):
        entries, total = [], 0
        for child in self.root.iterdir():
            if child.name in (ROOT_OWNER, ROOT_LOCK):
                total += _regular(child).st_size
            else:
                total += self._entry(child)
                entries.append(child)
        return sorted(entries, key=lambda p: (p.stat().st_mtime_ns, p.name)), total

    def _remove(self, directory):
        # Root EX lock plus entry EX lease stays held through every unlink.
        self._entry(directory)
        for name in (BUILDING, DATABASE, ENTRY_LOCK, ENTRY_OWNER):
            path = directory / name
            if path.exists():
                _regular(path)
                path.unlink()
        directory.rmdir()

    def _evict_one(self, protected=()):
        entries, _ = self._inventory()
        for directory in entries:
            if directory.name in protected:
                continue
            descriptor = _open_lock(directory / ENTRY_LOCK)
            try:
                try:
                    fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    continue
                self._remove(directory)
                return True
            finally:
                os.close(descriptor)
        return False

    def prune(self):
        """Remove only validated, inactive entries until configured limits hold."""
        removed = []
        with self._locked():
            while True:
                entries, size = self._inventory()
                if size <= self.max_bytes and len(entries) <= self.max_snapshots:
                    return {'bytes': size, 'snapshots': len(entries), 'removed': removed}
                before = {p.name for p in entries}
                if not self._evict_one():
                    raise CachePressureError('cache limits exceeded but every removable entry has a live lease')
                after = {p.name for p in self._inventory()[0]}
                removed.extend(sorted(before - after))

    def open_atlas(self, repository_root, latest):
        return ManagedPersistentFederatedAtlas(repository_root, latest, cache=self)


class ManagedPersistentFederatedAtlas(PersistentFederatedAtlas):
    """Same source/metadata API; one shared digest path and close-bound lease."""
    def __init__(self, root, latest, cache_dir=None, *, cache=None):
        started = time.perf_counter()
        if cache is not None and cache_dir is not None:
            raise ValueError('supply cache or cache_dir, not both')
        self.manager = cache if cache is not None else ManagedAtlasCache(cache_dir)
        self.root, self.latest = Path(root), latest
        self.chain, self.base_path = manifest_chain(self.root, latest)
        self.root_digest = sha_file(self.root / latest)
        if self.root_digest != self.chain[-1]['sha256']:
            raise ValueError('root manifest changed while reading the chain')
        # The inherited builder writes self.sources.  Freeze expectations from
        # the manifests, not from files that it may rehash after they change.
        sources = {str(self.base_path.relative_to(self.root)):
                   self.chain[0]['data']['parent_file_sha256']}
        for entry in self.chain:
            for item in entry['data']['deltas'].values():
                if item['path'] in sources and sources[item['path']] != item['file_sha256']:
                    raise ValueError('conflicting atlas source pins: ' + item['path'])
                sources[item['path']] = item['file_sha256']
        self._pinned_sources = MappingProxyType(sources)
        pins = {entry['path']: entry['sha256'] for entry in self.chain}
        for path, expected in sources.items():
            if path in pins and pins[path] != expected:
                raise ValueError('conflicting atlas source pins: ' + path)
            pins[path] = expected
        self._source_pins = MappingProxyType(pins)
        self.sources = dict(sources)
        self.counts = {str(k): int(v) for k, v in
                       self.chain[-1]['data']['top_level_overlay']['global_counts'].items()}
        self.segment_rows = []
        self.cache_reused, self.build_seconds = False, 0.0
        directory = self.manager.root / self.root_digest
        self.cache_path = directory / DATABASE
        descriptor = None
        with self.manager._locked():
            try:
                entries, size = self.manager._inventory()
                if directory not in entries:
                    owner = _encode({'schema': MANAGED_SCHEMA, 'manifest_sha256': self.root_digest,
                                     'derived_database': DATABASE})
                    while (len(entries) >= self.manager.max_snapshots
                           or size + len(owner) + 4096 > self.manager.max_bytes):
                        if not self.manager._evict_one():
                            raise CachePressureError('cache admission cap reached; active leases or byte budget prevent a new snapshot')
                        entries, size = self.manager._inventory()
                    directory.mkdir(mode=0o700)
                    _create(directory / ENTRY_OWNER, owner)
                    _create(directory / ENTRY_LOCK)
                self.manager._entry(directory)
                descriptor = _open_lock(directory / ENTRY_LOCK)
                fcntl.flock(descriptor, fcntl.LOCK_SH)
                while (self.manager._inventory()[1] > self.manager.max_bytes
                       or len(self.manager._inventory()[0]) > self.manager.max_snapshots):
                    if not self.manager._evict_one({self.root_digest}):
                        raise CachePressureError('cache byte cap exceeded; active snapshot cannot be evicted')
                self._verify_sources()
                if self.cache_path.exists() and self._valid_database():
                    self.cache_reused = True
                else:
                    try:
                        fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
                    except BlockingIOError as error:
                        raise CachePressureError('invalid snapshot still has active readers; close them before rebuilding') from error
                    # Both names are owned derived outputs, never canonical sources.
                    for name in (DATABASE, BUILDING):
                        path = directory / name
                        if path.exists():
                            _regular(path)
                            path.unlink()
                    while True:
                        available = self.manager.max_bytes - self.manager._inventory()[1]
                        try:
                            self._build_disk(directory / BUILDING, available)
                            break
                        except CachePressureError:
                            if not self.manager._evict_one({self.root_digest}):
                                raise
                    self._verify_sources()
                    (directory / BUILDING).replace(self.cache_path)
                    if not self._valid_database():
                        raise ValueError('new disk projection failed exact metadata validation')
                    fcntl.flock(descriptor, fcntl.LOCK_SH)
                self.connection = sqlite3.connect(self.cache_path.as_uri() + '?mode=ro&immutable=1',
                                                  uri=True, factory=_LeaseConnection)
                self.connection._lease_fd = descriptor
                descriptor = None
                self.connection.execute('PRAGMA query_only=ON')
                self.connection.execute('PRAGMA temp_store=MEMORY')
                self.build_seconds = float(self._meta()['build_seconds'])
                os.utime(directory, None)
            except BaseException:
                if descriptor is not None:
                    os.close(descriptor)
                connection = getattr(self, 'connection', None)
                if connection is not None:
                    connection.close()
                raise
        self.open_seconds = time.perf_counter() - started

    def _verify_sources(self):
        for path, expected in self._source_pins.items():
            if sha_file(self.root / path) != expected:
                raise ValueError('pinned atlas source changed: ' + path)
        if self.sources != self._pinned_sources:
            raise ValueError('atlas projection source pins changed during construction')

    def _valid_database(self):
        _regular(self.cache_path)
        connection = sqlite3.connect(self.cache_path.as_uri() + '?mode=ro&immutable=1', uri=True)
        try:
            meta = self._meta_from(connection)
            roots = connection.execute('SELECT COUNT(DISTINCT root_digest),MIN(root_digest) FROM records').fetchone()
            by_collection = dict(connection.execute('SELECT collection,COUNT(*) FROM records GROUP BY collection'))
            return (meta.get('schema') == CACHE_SCHEMA
                    and meta.get('managed_schema') == MANAGED_SCHEMA
                    and meta.get('root_digest') == self.root_digest
                    and json.loads(meta.get('counts', '{}')) == self.counts
                    and json.loads(meta.get('sources', '{}')) == self.sources
                    and all(by_collection.get(key, 0) == count for key, count in self.counts.items())
                    and not set(by_collection) - set(self.counts)
                    and roots == ((1, self.root_digest) if sum(self.counts.values()) else (0, None)))
        except (sqlite3.DatabaseError, ValueError):
            return False
        finally:
            connection.close()

    def _build_disk(self, path, byte_budget):
        """No memory database, backup copy, WAL, journal, or disk temp sorter."""
        if byte_budget < 4096:
            raise CachePressureError('insufficient byte budget for an atlas projection')
        started = time.perf_counter()
        connection = sqlite3.connect(path)
        self.connection = connection
        try:
            connection.execute('PRAGMA page_size=4096')
            connection.execute('PRAGMA journal_mode=OFF')
            connection.execute('PRAGMA synchronous=OFF')
            connection.execute('PRAGMA temp_store=MEMORY')
            connection.execute('PRAGMA cache_size=-8192')
            connection.execute('PRAGMA max_page_count=' + str(byte_budget // 4096))
            connection.executescript(SCHEMA)
            self.segment_rows = []
            FederatedAtlas._build(self)
            self._verify_sources()
            elapsed = time.perf_counter() - started
            connection.execute('CREATE TABLE persistent_meta(key TEXT PRIMARY KEY,value TEXT NOT NULL)')
            values = {'schema': CACHE_SCHEMA, 'managed_schema': MANAGED_SCHEMA,
                      'root_digest': self.root_digest, 'latest': self.latest,
                      'counts': json.dumps(self.counts, sort_keys=True, separators=(',', ':')),
                      'sources': json.dumps(self.sources, sort_keys=True, separators=(',', ':')),
                      'build_seconds': f'{elapsed:.9f}',
                      'authority': 'disposable-derived-index; canonical payloads remain JSONL/base'}
            connection.executemany('INSERT INTO persistent_meta VALUES (?,?)', values.items())
            connection.commit()
        except BaseException as error:
            connection.close()
            if path.exists():
                _regular(path)
                path.unlink()
            if isinstance(error, sqlite3.DatabaseError) and getattr(error, 'sqlite_errorcode', None) == sqlite3.SQLITE_FULL:
                raise CachePressureError('atlas projection exceeds remaining hard byte budget; close active readers or use an explicitly larger dedicated cache') from error
            raise
        finally:
            connection.close()

    def cache_report(self):
        return {**super().cache_report(), 'managed_schema': MANAGED_SCHEMA,
                'root': str(self.manager.root), 'max_bytes': self.manager.max_bytes,
                'max_snapshots': self.manager.max_snapshots,
                'lease': 'shared until connection.close()', 'cold_build': 'direct disk SQLite'}

    def close(self):
        self.connection.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()


__all__ = ['ManagedAtlasCache', 'ManagedPersistentFederatedAtlas', 'CacheSafetyError',
           'CachePressureError', 'DEFAULT_CACHE_ROOT', 'DEFAULT_MAX_BYTES', 'DEFAULT_MAX_SNAPSHOTS']
