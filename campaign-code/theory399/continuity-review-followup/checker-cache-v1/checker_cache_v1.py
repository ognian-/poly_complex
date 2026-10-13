"""Versioned byte-digest adapter for the unchanged commitment checker.

Every original reference guard still executes. Only repeated local byte hashing
is shared, within a stat-guarded epoch sealed by a final unique-file reread.
Original stdout is withheld until sealing succeeds. No mathematical authority.
"""
from __future__ import annotations

import argparse
import ast
import contextlib
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import types

REPOSITORY = Path(__file__).resolve().parents[4]
ORIGINAL = REPOSITORY / 'apoly/research_commitments.py'
ORIGINAL_SHA256 = 'fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb'
CHUNK = 1024 * 1024
MAX_FILES = 10_000
MAX_BINDINGS = 20_000
MAX_GIT_SPECS = 4_096
MAX_SEMANTIC_READ = 512_000_000


def need(condition, message):
    if not condition:
        raise ValueError(message)


def file_pin(path):
    path = Path(path)
    raw = path.read_bytes()
    display = str(path.relative_to(REPOSITORY)) if path.is_relative_to(REPOSITORY) else str(path)
    return dict(path=display, bytes=len(raw), sha256=sha256(raw).hexdigest())


def original_source():
    raw = ORIGINAL.read_bytes()
    need(sha256(raw).hexdigest() == ORIGINAL_SHA256, 'Pinned original checker changed')
    return raw.decode('utf-8')


def fingerprint(value):
    return (value.st_dev, value.st_ino, value.st_size, value.st_mtime_ns,
            value.st_ctime_ns, value.st_mode)


class SnapshotCache:
    """Bounded digest/identity metadata; evidence byte bodies are never cached."""

    def __init__(self):
        self.files = {}
        self.bindings = {}
        self.git_specs = {}
        self.reference_calls = 0
        self.local_digest_calls = 0
        self.local_digest_hits = 0
        self.semantic_reads = 0
        self.git_calls = 0
        self.initial_hashed_bytes = 0
        self.semantic_hashed_bytes = 0
        self.final_hashed_bytes = 0
        self.sealed = False

    def note_binding(self, literal, resolved=None):
        need(not self.sealed, 'Snapshot already sealed')
        literal = Path(os.path.abspath(os.fspath(literal)))
        actual = literal.resolve() if resolved is None else Path(resolved)
        key, value = str(literal), str(actual)
        if key in self.bindings:
            need(self.bindings[key] == value, 'Changed path resolution: ' + key)
        else:
            need(len(self.bindings) < MAX_BINDINGS, 'Snapshot path-binding bound exceeded')
            self.bindings[key] = value
        return actual

    def _path(self, path):
        return self.note_binding(path)

    def _stat(self, path):
        value = path.stat()
        need(stat.S_ISREG(value.st_mode), 'Snapshot requires a regular file: ' + str(path))
        return fingerprint(value)

    def _before(self, path):
        identity = self._stat(path)
        old = self.files.get(str(path))
        if old is not None:
            need(old['identity'] == identity, 'Changed snapshot file identity: ' + str(path))
        return identity

    def _read_and_hash(self, path, *, retain=False):
        identity = self._before(path)
        if retain:
            need(identity[2] <= MAX_SEMANTIC_READ, 'Semantic-read memory bound exceeded')
        hasher = sha256()
        pieces = [] if retain else None
        with path.open('rb') as stream:
            need(fingerprint(os.fstat(stream.fileno())) == identity,
                 'File replaced before snapshot read: ' + str(path))
            while True:
                piece = stream.read(CHUNK)
                if not piece:
                    break
                hasher.update(piece)
                if pieces is not None:
                    pieces.append(piece)
            need(fingerprint(os.fstat(stream.fileno())) == identity,
                 'File changed during snapshot read: ' + str(path))
        need(self._stat(path) == identity, 'File replaced during snapshot read: ' + str(path))
        need(path.resolve() == path, 'Resolved file path changed: ' + str(path))
        digest = hasher.hexdigest()
        old = self.files.get(str(path))
        if old is not None:
            need(old['sha256'] == digest, 'Changed snapshot bytes: ' + str(path))
        else:
            need(len(self.files) < MAX_FILES, 'Snapshot file-count bound exceeded')
            self.files[str(path)] = dict(identity=identity, sha256=digest)
        return digest, identity[2], b''.join(pieces) if pieces is not None else None

    def local_digest(self, path):
        self.local_digest_calls += 1
        path = self._path(path)
        self._before(path)
        old = self.files.get(str(path))
        if old is not None:
            self.local_digest_hits += 1
            return old['sha256']
        digest, size, _ = self._read_and_hash(path)
        self.initial_hashed_bytes += size
        return digest

    def semantic_read(self, path):
        self.semantic_reads += 1
        path = self._path(path)
        _, size, raw = self._read_and_hash(path, retain=True)
        self.semantic_hashed_bytes += size
        return raw

    def note_git(self, root, commit, path, digest):
        # The original git-show command has already run; no Git call is cached.
        self.git_calls += 1
        key = (str(Path(root).resolve()), commit, path)
        if key in self.git_specs:
            need(self.git_specs[key] == digest, 'Git reference changed within snapshot')
        else:
            need(len(self.git_specs) < MAX_GIT_SPECS, 'Snapshot Git-reference bound exceeded')
            self.git_specs[key] = digest

    def _check_bindings_and_stats(self):
        for literal, resolved in self.bindings.items():
            need(str(Path(literal).resolve()) == resolved, 'Changed path resolution: ' + literal)
        for path, record in self.files.items():
            need(self._stat(Path(path)) == record['identity'], 'Changed snapshot file identity: ' + path)

    def seal(self):
        need(not self.sealed, 'Snapshot already sealed')
        self._check_bindings_and_stats()
        for path in list(self.files):
            _, size, _ = self._read_and_hash(Path(path))
            self.final_hashed_bytes += size
        # Commit names may be mutable. Re-run each exact original command once.
        for (root, commit, path), expected in self.git_specs.items():
            raw = subprocess.check_output(['git', 'show', commit + ':' + path], cwd=root)
            need(sha256(raw).hexdigest() == expected, 'Git reference changed before final seal')
        self._check_bindings_and_stats()
        original_source()
        self.sealed = True
        return dict(schema='CommitmentCheckerByteSnapshot-v1', status='SEALED',
                    automatic_promotions=0, reference_decisions_cached=False,
                    reference_calls=self.reference_calls,
                    local_digest_calls=self.local_digest_calls,
                    local_digest_hits=self.local_digest_hits,
                    semantic_reads=self.semantic_reads,
                    unique_files=len(self.files), path_bindings=len(self.bindings),
                    git_calls_uncached=self.git_calls, unique_git_specs=len(self.git_specs),
                    initial_hashed_bytes=self.initial_hashed_bytes,
                    semantic_hashed_bytes=self.semantic_hashed_bytes,
                    final_hashed_bytes=self.final_hashed_bytes,
                    byte_bodies_retained_in_cache=0,
                    original_checker=file_pin(ORIGINAL),
                    snapshot_observations=[dict(observed_path=p, content_sha256=r['sha256'], size_bytes=r['identity'][2],
                                stat_identity=dict(zip(('dev','ino','size','mtime_ns','ctime_ns','mode'),r['identity'])))
                           for p,r in sorted(self.files.items())],
                    git_observations=[dict(observed_root=k[0], commit_spec=k[1], observed_path=k[2], content_sha256=v)
                                    for k,v in sorted(self.git_specs.items())])


def tracking_path_class(cache):
    class SnapshotPath(type(Path())):
        def read_bytes(self):
            return cache.semantic_read(self)

        def read_text(self, encoding=None, errors=None, newline=None):
            raw = cache.semantic_read(self)
            with io.TextIOWrapper(io.BytesIO(raw), encoding=io.text_encoding(encoding),
                                  errors=errors, newline=newline) as stream:
                return stream.read()
    return SnapshotPath


def load_original(root):
    source = original_source()
    module = types.ModuleType('_pinned_commitment_checker')
    module.__file__ = str(ORIGINAL)
    exec(compile(source, str(ORIGINAL), 'exec'), module.__dict__)
    module.ROOT = Path(root).resolve()
    return module


def build_checker(root, *, cached=True):
    module = load_original(root)
    if not cached:
        return module, None
    cache = SnapshotCache()
    tracking_path = tracking_path_class(cache)
    module.Path = tracking_path
    module.ROOT = tracking_path(root).resolve()
    module._snapshot = cache
    source = original_source()
    node = next(n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == 'check_ref')
    original = ast.get_source_segment(source, node)
    anchor = '    path = (root_path / ref["path"]).resolve()\n'
    need(original.count(anchor) == 1, 'Original path-resolution anchor changed')
    adapted = original.replace(anchor, anchor + '    _snapshot.reference_calls += 1\n    _snapshot.note_binding(root_path / ref["path"], path)\n')
    old = '''    if ref.get("commit"):
        raw = subprocess.check_output(["git", "show", ref["commit"] + ":" + ref["path"]], cwd=root)
    else:
        require(path.is_file(), "missing evidence: " + ref["path"])
        raw = path.read_bytes()
    require(sha256(raw).hexdigest() == ref["sha256"], "changed evidence: " + ref["path"])'''
    new = '''    if ref.get("commit"):
        raw = subprocess.check_output(["git", "show", ref["commit"] + ":" + ref["path"]], cwd=root)
        actual_digest = sha256(raw).hexdigest()
        _snapshot.note_git(root, ref["commit"], ref["path"], actual_digest)
    else:
        require(path.is_file(), "missing evidence: " + ref["path"])
        actual_digest = _snapshot.local_digest(path)
    require(actual_digest == ref["sha256"], "changed evidence: " + ref["path"])'''
    need(adapted.count(old) == 1, 'Original byte-check anchor changed')
    adapted = adapted.replace(old, new)
    exec(compile(adapted, str(ORIGINAL)+':snapshot-byte-adapter', 'exec'), module.__dict__)
    original_guards = module.check_ref

    def check_ref(root, ref):
        # Keep direct library calls on the same tracked path implementation as main.
        return original_guards(tracking_path(root), ref)
    module.check_ref = check_ref
    return module, cache


def run_pinned(root, argv, *, cached=True, before_seal=None):
    implementation = file_pin(__file__)
    module, cache = build_checker(root, cached=cached)
    output = io.StringIO()
    previous_argv = sys.argv
    try:
        sys.argv = [str(ORIGINAL), *argv]
        with contextlib.redirect_stdout(output):
            try:
                module.main()
            except SystemExit as error:
                if error.code not in (None, 0):
                    raise
    finally:
        sys.argv = previous_argv
    if before_seal is not None:
        before_seal()
    report = cache.seal() if cache is not None else None
    need(file_pin(__file__) == implementation, 'Wrapper implementation changed during execution')
    original_source()
    if report is not None:
        report.update(wrapper=implementation, argv=list(argv), root=str(Path(root).resolve()),
                      original_stdout_sha256=sha256(output.getvalue().encode()).hexdigest(),
                      successful_stdout_released_only_after_seal=True)
    return output.getvalue(), report


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--cache-receipt')
    options, original_argv = parser.parse_known_args()
    output, report = run_pinned(REPOSITORY, original_argv)
    if options.cache_receipt:
        receipt = Path(options.cache_receipt)
        if not receipt.is_absolute():
            receipt = REPOSITORY / receipt
        need(receipt.resolve().is_relative_to(REPOSITORY) and not receipt.is_symlink(),
             'Receipt must be a contained new repository file')
        need(receipt.parent.is_dir() and receipt.parent.resolve() == receipt.parent,
             'Receipt directory must exist and contain no symlink')
        with receipt.open('x', encoding='utf-8') as stream:
            stream.write(json.dumps(report, sort_keys=True, indent=2)+'\n')
    sys.stdout.write(output)


if __name__ == '__main__':
    main()
