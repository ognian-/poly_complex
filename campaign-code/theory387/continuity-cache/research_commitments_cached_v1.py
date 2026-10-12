#!/usr/bin/env python3
"""Campaign-local memoization of unchanged local evidence hashes.

The upstream project, validate_scope, closure_check and main remain unchanged.
Only contained, non-commit check_ref calls are memoized within one invocation.
Each cached reference is checked by upstream at first use and again at finish.
The original stdout is withheld until that final audit succeeds.
"""
from __future__ import annotations
import argparse
import contextlib
import copy
from dataclasses import dataclass
from hashlib import sha256
import importlib.util
import io
import json
from os.path import abspath
from pathlib import Path
import stat
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
CHECKER = ROOT / 'apoly/research_commitments.py'
EXPECTED_CHECKER_SHA256 = 'fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb'

class EvidenceStabilityError(ValueError):
    """Evidence changed during a single cached validation invocation."""

@dataclass(frozen=True)
class Snapshot:
    root_resolved: str
    literal_path: str
    resolved_path: str
    metadata: tuple[int, int, int, int, int]

@dataclass(frozen=True)
class Entry:
    root_address: Path
    reference: dict
    snapshot: Snapshot

def metadata(path):
    s = path.stat()
    return (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns)

def local_snapshot(root_address, reference):
    """Return None for delegation; never stat/read an outside target."""
    root = root_address.resolve()
    literal = Path(abspath(root / reference['path']))
    target = (root / reference['path']).resolve()
    if not (literal.is_relative_to(root) and target.is_relative_to(root)):
        return None
    try:
        s = target.stat()
    except OSError:
        return None
    if not stat.S_ISREG(s.st_mode):
        return None
    return Snapshot(str(root), str(literal), str(target),
                    (s.st_dev, s.st_ino, s.st_size, s.st_mtime_ns, s.st_ctime_ns))

class LocalEvidenceCache:
    """No persistent cache; no trusting a digest without upstream validation."""
    def __init__(self, module):
        self.module = module
        self.original_check_ref = module.check_ref
        self.entries = {}
        self.delegate_depth = 0
        self.finished = False
        self.stats = dict(check_ref_calls=0, cache_hits=0, first_validations=0,
                          finish_validations=0, delegated_calls=0,
                          first_local_bytes=0, finish_local_bytes=0)

    def _delegate(self, root, ref):
        self.stats['delegated_calls'] += 1
        self.delegate_depth += 1
        try:
            return self.original_check_ref(root, ref)
        finally:
            self.delegate_depth -= 1

    def check_ref(self, root, ref):
        if self.finished:
            raise EvidenceStabilityError('cache used after final stability audit')
        self.stats['check_ref_calls'] += 1
        if (self.delegate_depth or not isinstance(ref, dict) or ref.get('commit')
                or not isinstance(ref.get('path'), str)
                or not isinstance(ref.get('sha256'), str)):
            return self._delegate(root, ref)
        root_address = Path(abspath(root))
        before = local_snapshot(root_address, ref)
        if before is None:
            return self._delegate(root, ref)
        key = (str(root_address), before.literal_path, ref['sha256'])
        cached = self.entries.get(key)
        if cached is not None:
            if before != cached.snapshot:
                raise EvidenceStabilityError('cached evidence changed: ' + ref['path'])
            self.stats['cache_hits'] += 1
            return None
        # Execute every original local reference check on its first use.
        self.original_check_ref(root, ref)
        after = local_snapshot(root_address, ref)
        if after != before:
            raise EvidenceStabilityError('evidence changed during validation: ' + ref['path'])
        self.entries[key] = Entry(root_address, copy.deepcopy(ref), before)
        self.stats['first_validations'] += 1
        self.stats['first_local_bytes'] += before.metadata[2]
        return None

    def finish(self):
        if self.finished:
            raise EvidenceStabilityError('duplicate final stability audit')
        for key in sorted(self.entries):
            entry = self.entries[key]
            if local_snapshot(entry.root_address, entry.reference) != entry.snapshot:
                raise EvidenceStabilityError('cached evidence changed before finish: '
                                             + entry.reference['path'])
            # Rehash using the actual upstream function, not the memoized wrapper.
            self.original_check_ref(entry.root_address, entry.reference)
            if local_snapshot(entry.root_address, entry.reference) != entry.snapshot:
                raise EvidenceStabilityError('evidence changed during finish: '
                                             + entry.reference['path'])
            self.stats['finish_validations'] += 1
            self.stats['finish_local_bytes'] += entry.snapshot.metadata[2]
        # A later rehash must not hide an earlier entry changing mid-audit.
        for entry in self.entries.values():
            if local_snapshot(entry.root_address, entry.reference) != entry.snapshot:
                raise EvidenceStabilityError('cached evidence changed during final sweep: '
                                             + entry.reference['path'])
        self.finished = True

    @contextlib.contextmanager
    def installed(self):
        if self.module.check_ref is not self.original_check_ref:
            raise EvidenceStabilityError('checker check_ref was replaced before installation')
        self.module.check_ref = self.check_ref
        try:
            yield self
        finally:
            self.module.check_ref = self.original_check_ref


def load_checker():
    before = metadata(CHECKER)
    code = CHECKER.read_bytes()
    if sha256(code).hexdigest() != EXPECTED_CHECKER_SHA256:
        raise EvidenceStabilityError('upstream checker differs from the reviewed version')
    if metadata(CHECKER) != before:
        raise EvidenceStabilityError('upstream checker changed while being loaded')
    # Compile the exact verified bytes, avoiding an unchecked pyc/import race.
    spec = importlib.util.spec_from_loader('_theory387_original_commitments', loader=None)
    module = importlib.util.module_from_spec(spec)
    module.__file__ = str(CHECKER)
    exec(compile(code, str(CHECKER), 'exec'), module.__dict__)
    return module, before


def buffered_main(module, argv, cache):
    """Return upstream stdout only after the final reference audit succeeds."""
    output = io.StringIO()
    original_argv = sys.argv
    try:
        sys.argv = [str(CHECKER), *argv]
        with cache.installed(), contextlib.redirect_stdout(output):
            module.main()
            cache.finish()
        return output.getvalue()
    finally:
        sys.argv = original_argv


def main():
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--cache-report', type=Path)
    options, forwarded = parser.parse_known_args()
    if not forwarded or forwarded[0] not in ('validate', 'closure'):
        raise ValueError('Use validate or closure with original checker options; '
                         'project is unchanged and called by those commands.')
    start = time.monotonic()
    module, checker_snapshot = load_checker()
    cache = LocalEvidenceCache(module)
    report = dict(schema='Theory387CommitmentValidationCacheReceipt-v1',
                  original_checker=str(CHECKER.relative_to(ROOT)),
                  original_checker_sha256=EXPECTED_CHECKER_SHA256,
                  original_arguments=forwarded, status='failed',
                  original_stdout_authorized=False, automatic_promotions=0,
                  authority='Original commitment validator with invocation-local '
                            'evidence hashing cache; no mathematical promotion.')
    output = None
    try:
        output = buffered_main(module, forwarded, cache)
        if (metadata(CHECKER) != checker_snapshot or
                sha256(CHECKER.read_bytes()).hexdigest() != EXPECTED_CHECKER_SHA256 or
                metadata(CHECKER) != checker_snapshot):
            raise EvidenceStabilityError('upstream checker changed during invocation')
        report.update(status='completed', original_stdout_authorized=True,
                      original_stdout_sha256=sha256(output.encode()).hexdigest())
    except BaseException as exc:
        report['error_type'] = type(exc).__name__
        report['error'] = str(exc)
        raise
    finally:
        report.update(cache.stats)
        report['cached_reference_count'] = len(cache.entries)
        report['final_stability_audit_completed'] = cache.finished
        report['elapsed_seconds'] = time.monotonic() - start
        if options.cache_report:
            options.cache_report.write_text(json.dumps(report, indent=2, sort_keys=True)+'\n')
    # Never emit upstream PASS before both evidence and checker stability audits.
    if output is not None:
        sys.stdout.write(output)

if __name__ == '__main__':
    main()
