"""Filesystem-guarded source-pin snapshot; full initial authorization is mandatory.

This is NOT a cryptographic replacement for SHA256 on arbitrary filesystems.
Its explicit guard requires trustworthy change metadata and no adversarial
concurrent writer during a guarded operation. Initial authorization and every
initial content digest remain mandatory. Changed signatures rehash stable file
descriptors; expected digests never change. No historical module is patched.
"""
from collections import deque
from dataclasses import dataclass
from hashlib import sha256
import os
from pathlib import Path
import re
import stat
from threading import RLock
from types import MappingProxyType
from typing import Callable, Mapping


class SnapshotRejected(ValueError):
    pass


@dataclass(frozen=True)
class FilesystemThreatGuard:
    identity: str
    trustworthy_local_metadata: bool
    every_relevant_mutation_changes_signature: bool
    no_adversarial_concurrent_writer_during_operation: bool
    trusted_process_and_kernel: bool

    def require(self):
        if not self.identity or any(type(value) is not bool or value is not True for value in (
                self.trustworthy_local_metadata,
                self.every_relevant_mutation_changes_signature,
                self.no_adversarial_concurrent_writer_during_operation,
                self.trusted_process_and_kernel)):
            raise SnapshotRejected('explicit reliable-filesystem threat guard required')


def signature(info):
    # Include all six requested fields and ownership/link count as extra guards.
    return (info.st_dev, info.st_ino, info.st_size, info.st_mode,
            info.st_mtime_ns, info.st_ctime_ns, info.st_uid, info.st_gid, info.st_nlink)


@dataclass(frozen=True)
class RouteNode:
    path: str
    signature: tuple
    link_text: str | None


@dataclass(frozen=True)
class Binding:
    requested_path: str
    resolved_path: str
    route: tuple[RouteNode, ...]
    file_signature: tuple


def traced_binding(path, cache=None):
    """Trace every symlink hop, including links inside link targets.

    Cache lifetime is one metadata batch only. No metadata survives through
    this cache between calls. Directory signatures are deliberately retained:
    an ancestor rename/replace or transient route mutation must be visible.
    """
    cache = {} if cache is None else cache
    pending = deque(Path(path).parts[1:])
    current = Path('/')
    route = []
    hops = 0

    def node(candidate):
        key = str(candidate)
        if key in cache:
            return cache[key]
        before = os.lstat(candidate)
        link = os.readlink(candidate) if stat.S_ISLNK(before.st_mode) else None
        after = os.lstat(candidate)
        if signature(before) != signature(after):
            raise SnapshotRejected('unstable route metadata: ' + key)
        value = RouteNode(key, signature(after), link)
        cache[key] = value
        return value

    route.append(node(current))
    while pending:
        component = pending.popleft()
        if component == '.':
            continue
        if component == '..':
            current = current.parent
            route.append(node(current))
            continue
        candidate = current / component
        observed = node(candidate)
        route.append(observed)
        if observed.link_text is not None:
            hops += 1
            if hops > 40:
                raise SnapshotRejected('symlink depth or cycle')
            target = Path(observed.link_text)
            if target.is_absolute():
                current = Path('/')
                route.append(node(current))
                pieces = target.parts[1:]
            else:
                pieces = target.parts
            pending.extendleft(reversed(pieces))
        else:
            if pending and not stat.S_ISDIR(observed.signature[3]):
                raise SnapshotRejected('non-directory route component: ' + str(candidate))
            current = candidate
    final = node(current)
    if not stat.S_ISREG(final.signature[3]):
        raise SnapshotRejected('regular physical pin required: ' + str(current))
    return Binding(str(path), str(current), tuple(route), final.signature)


class VerifiedPinSnapshot:
    """Content-bound snapshot with mandatory full initialization.

    authorization is the real old complete Parent/manifest/backend verifier in
    a future integration. runtime_invariants must preserve closed state, pin
    map identity, native registry/contracts and other non-filesystem guards.
    A failed verification poisons this instance; full initialization of a new
    instance is required after repair. Pin-set expansion is not automatic.
    """
    def __init__(self, expected: Mapping[str, str], *,
                 authorization: Callable[[], None],
                 runtime_invariants: Callable[[], None],
                 filesystem_guard: FilesystemThreatGuard):
        filesystem_guard.require()
        if not callable(authorization) or not callable(runtime_invariants):
            raise SnapshotRejected('full authorization and runtime guards required')
        copied = {}
        for path, digest in expected.items():
            if type(path) is not str or not Path(path).is_absolute():
                raise SnapshotRejected('explicit absolute physical pin path required')
            if type(digest) is not str or re.fullmatch('[0-9a-f]{64}', digest) is None:
                raise SnapshotRejected('exact SHA256 pin required')
            copied[path] = digest
        if not copied:
            raise SnapshotRejected('nonempty explicit pin set required')
        self.expected = MappingProxyType(copied)
        self.filesystem_guard = filesystem_guard
        self._runtime_invariants = runtime_invariants
        self._lock = RLock()
        self._poisoned = False
        self._sealed = False
        self.statistics = dict(initial_sha_reads=0, changed_signature_sha_reads=0,
                               unchanged_checks=0, metadata_batches=0)
        self._guard_call(authorization)
        self._guard_call(runtime_invariants)
        entries = {path: self._stable_hash(path, digest, initial=True)
                   for path, digest in self.expected.items()}
        self._guard_call(authorization)
        self._guard_call(runtime_invariants)
        final = self._batch()
        if final != entries:
            raise SnapshotRejected('pin route changed across full initial authorization')
        self._entries = MappingProxyType(entries)
        self._sealed = True

    @staticmethod
    def _guard_call(callback):
        if callback() is False:
            raise SnapshotRejected('authorization/runtime guard explicitly rejected')

    def _after_chunk(self, path, chunk_index):
        """No-op; isolated hostile fixtures subclass this seam to inject races."""

    def _stable_hash(self, path, expected, *, initial=False):
        before = traced_binding(path)
        # Nonblocking open plus a descriptor type check also prevents a raced
        # regular-file-to-FIFO substitution from blocking before rejection.
        descriptor = os.open(before.resolved_path, os.O_RDONLY | os.O_NOFOLLOW
                             | os.O_CLOEXEC | os.O_NONBLOCK)
        try:
            fd_before = signature(os.fstat(descriptor))
            if not stat.S_ISREG(fd_before[3]):
                raise SnapshotRejected('regular physical descriptor required: ' + path)
            if fd_before != before.file_signature:
                raise SnapshotRejected('file replaced before descriptor binding: ' + path)
            result = sha256()
            index = 0
            while True:
                chunk = os.read(descriptor, 65536)
                if not chunk:
                    break
                result.update(chunk)
                self._after_chunk(path, index)
                index += 1
            fd_after = signature(os.fstat(descriptor))
            after = traced_binding(path)
            if fd_before != fd_after or before != after:
                raise SnapshotRejected('file or route changed during stable SHA: ' + path)
            if result.hexdigest() != expected:
                raise SnapshotRejected('changed expected source bytes: ' + path)
        finally:
            os.close(descriptor)
        key = 'initial_sha_reads' if initial else 'changed_signature_sha_reads'
        self.statistics[key] += 1
        return after

    def _batch(self):
        cache = {}
        self.statistics['metadata_batches'] += 1
        return {path: traced_binding(path, cache) for path in self.expected}

    def check(self, *, expected_pin_map: Mapping[str, str]):
        with self._lock:
            if self._poisoned or not self._sealed:
                raise SnapshotRejected('snapshot unavailable; complete reinitialization required')
            try:
                self.filesystem_guard.require()
                if dict(expected_pin_map) != dict(self.expected):
                    raise SnapshotRejected('pin set changed; full reviewed reseal required')
                self._guard_call(self._runtime_invariants)
                before = self._batch()
                after = self._batch()
                if before != after:
                    raise SnapshotRejected('route changed during metadata check')
                updated = dict(self._entries)
                changed = [path for path in self.expected if after[path] != updated[path]]
                for path in changed:
                    replacement = self._stable_hash(path, self.expected[path])
                    if replacement.resolved_path != updated[path].resolved_path:
                        raise SnapshotRejected('symlink physical target changed: ' + path)
                    updated[path] = replacement
                # Freeze updates only after the whole pin set remains coherent.
                if self._batch() != updated:
                    raise SnapshotRejected('route changed before snapshot refresh')
                self._guard_call(self._runtime_invariants)
                if dict(expected_pin_map) != dict(self.expected):
                    raise SnapshotRejected('pin set changed during verification')
                self._entries = MappingProxyType(updated)
                if not changed:
                    self.statistics['unchanged_checks'] += 1
            except BaseException as error:
                self._poisoned = True
                if isinstance(error, SnapshotRejected):
                    raise
                if not isinstance(error, Exception):
                    raise
                category = 'missing or inaccessible pin/route' if isinstance(error, OSError) else 'runtime invariant rejected'
                raise SnapshotRejected(category + ': ' + str(error)) from error

