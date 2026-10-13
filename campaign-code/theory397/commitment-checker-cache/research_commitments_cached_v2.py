#!/usr/bin/env python3
"""Optional invocation-local wrapper; original checks decide all evidence pins.

No persistent cache, source edits, automatic promotion, or default-route change.
Successful contained references share an original check by stable content identity.
External qualifications always execute the original code, including witness checks.
"""
from __future__ import annotations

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
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
CHECKER = ROOT / "apoly/research_commitments.py"
EXPECTED_CHECKER_SHA256 = "fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb"


class EvidenceStabilityError(ValueError):
    """An observed dependency changed during this invocation; discard results."""


def metadata(path):
    s = path.lstat()
    base = (s.st_dev, s.st_ino, s.st_mode)
    # Directory contents may change independently; directory identity may not.
    if stat.S_ISDIR(s.st_mode):
        return base
    return base + (s.st_size, s.st_mtime_ns, s.st_ctime_ns)


def trail(path):
    """Watch every traversed symlink and directory identity, including '..'."""
    path = Path(path)
    if not path.is_absolute():
        path = Path.cwd() / path
    at = Path(path.anchor)
    out = []
    for part in ("", *path.parts[1:]):
        at = at / part
        try:
            m = metadata(at)
            link = str(at.readlink()) if stat.S_ISLNK(m[2]) else None
            out.append((str(at), m, link))
        except FileNotFoundError:
            out.append((str(at), None, None))
    return tuple(out)


@dataclass(frozen=True)
class Snapshot:
    kind: str
    root: str
    literal: str
    target: str
    trails: tuple
    git_blob: str | None = None


@dataclass
class Entry:
    root: Path
    ref: dict
    snapshot: Snapshot


class EvidenceCache:
    def __init__(self, module):
        self.module = module
        self.original = module.check_ref
        self.pins = {}       # exact full JSON reference + original root address
        self.contents = {}   # successful original check by resolved content identity
        self.dependencies = {}  # unique addresses, avoiding repeated final stat walks
        self.registries = {}  # contained qualification registry bytes + identity
        self.finished = False
        self.stats = dict(calls=0, exact_pin_hits=0, shared_content_hits=0,
                          original_calls=0, qualified_calls=0, final_original_calls=0,
                          first_file_bytes=0, final_file_bytes=0)

    def snapshot(self, root, ref):
        resolved_root = root.resolve()
        raw = resolved_root / ref["path"]
        literal = Path(abspath(raw))
        target = raw.resolve()
        contained = literal.is_relative_to(resolved_root) and target.is_relative_to(resolved_root)
        paths = [root, resolved_root]
        if not contained:
            # Never open/stat the outside target: canonical qualification decides it.
            qraw = resolved_root / self.module.EVIDENCE_ADDRESS_QUALIFICATIONS
            qliteral = Path(abspath(qraw))
            qtarget = qraw.resolve()
            if not (qliteral.is_relative_to(resolved_root) and
                    qtarget.is_relative_to(resolved_root) and qtarget.is_file()):
                return None
            paths.extend((qraw, qtarget))
            kind, blob = "qualified", None
        else:
            paths.extend((raw, target))
            kind, blob = "file", None
            if ref.get("commit"):
                # Resolve symbolic revisions every time; immutable object id is the key.
                blob = subprocess.check_output(
                    ["git", "rev-parse", "--verify", ref["commit"] + ":" + ref["path"]],
                    cwd=root, stderr=subprocess.DEVNULL).decode().strip()
                kind = "git"
            elif not target.is_file():
                return None
        return Snapshot(kind, str(resolved_root), str(literal), str(target),
                        tuple(trail(p) for p in paths), blob)

    def try_snapshot(self, root, ref):
        try:
            return self.snapshot(root, ref)
        except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError):
            return None  # Let the actual checker produce its original failure.

    def original_check(self, root, ref):
        self.stats["original_calls"] += 1
        return self.original(root, ref)

    def check_ref(self, root, ref):
        if self.finished:
            raise EvidenceStabilityError("cache used after final audit")
        self.stats["calls"] += 1
        if (type(ref) is not dict or type(ref.get("path")) is not str or
                type(ref.get("sha256")) is not str or
                (ref.get("commit") and type(ref["commit"]) is not str)):
            return self.original_check(root, ref)
        try:
            frozen = json.dumps(ref, sort_keys=True, separators=(",", ":"), allow_nan=False)
        except (TypeError, ValueError):
            return self.original_check(root, ref)
        root = root if root.is_absolute() else Path.cwd() / root
        pin = (str(root), frozen)
        address = (str(root), ref["path"], ref.get("commit") or None)
        before = self.try_snapshot(root, ref)
        prior = self.dependencies.get(address)
        if prior is not None and before != prior.snapshot:
            raise EvidenceStabilityError("observed dependency changed: " + ref["path"])
        if before is None:
            return self.original_check(root, ref)
        content = (before.kind, before.root, before.target, before.git_blob, ref["sha256"])
        if before.kind == "qualified":
            self.stats["qualified_calls"] += 1
            q = Path(before.root) / self.module.EVIDENCE_ADDRESS_QUALIFICATIONS
            # Registry itself has no canonical evidence pin, so freeze its full bytes.
            digest = sha256(q.read_bytes()).hexdigest()
            previous = self.registries.get(str(q))
            if previous is not None and previous != digest:
                raise EvidenceStabilityError("qualification registry changed")
            self.original_check(root, ref)  # Every field/qualification/witness check stays upstream.
            if sha256(q.read_bytes()).hexdigest() != digest:
                raise EvidenceStabilityError("qualification registry changed during check")
            self.registries[str(q)] = digest
        elif content not in self.contents:
            self.original_check(root, ref)
            self.contents[content] = Entry(root, copy.deepcopy(ref), before)
            if before.kind == "file":
                self.stats["first_file_bytes"] += Path(before.target).stat().st_size
        else:
            # For contained refs these are exactly the upstream predicates:
            # containment/file status was checked by snapshot; this content/digest
            # pair already passed original check_ref. 'bytes' and JSON pointers
            # do not affect upstream hashing, which always reads the whole file.
            previous = self.contents[content].snapshot
            if before.trails[1] != previous.trails[1] or before.trails[-1] != previous.trails[-1]:
                raise EvidenceStabilityError("shared content dependency changed: " + ref["path"])
            self.stats["exact_pin_hits" if pin in self.pins else "shared_content_hits"] += 1
        after = self.try_snapshot(root, ref)
        if after != before:
            raise EvidenceStabilityError("dependency changed during check: " + ref["path"])
        entry = Entry(root, copy.deepcopy(ref), before)
        self.pins[pin] = (before.root, before.target, before.git_blob, ref["sha256"])
        self.dependencies.setdefault(address, entry)

    def audit_addresses(self):
        for entry in self.dependencies.values():
            if self.try_snapshot(entry.root, entry.ref) != entry.snapshot:
                raise EvidenceStabilityError("dependency changed before/during final audit: " + entry.ref["path"])

    def finish(self):
        if self.finished:
            raise EvidenceStabilityError("duplicate final audit")
        self.audit_addresses()
        for entry in self.contents.values():
            # A second canonical full-file hash, once per distinct content pin.
            # Git's object-id addressing is immutable; its revision/path is re-resolved
            # in both address sweeps, so no redundant git-show is needed here.
            if entry.snapshot.kind == "file":
                self.original(entry.root, entry.ref)
                self.stats["final_original_calls"] += 1
                self.stats["final_file_bytes"] += Path(entry.snapshot.target).stat().st_size
        for path, digest in self.registries.items():
            if sha256(Path(path).read_bytes()).hexdigest() != digest:
                raise EvidenceStabilityError("qualification registry changed at final audit")
        # Catch earlier dependencies changing while a later dependency was hashed.
        self.audit_addresses()
        self.finished = True

    @contextlib.contextmanager
    def installed(self):
        if self.module.check_ref is not self.original:
            raise EvidenceStabilityError("checker function was replaced")
        self.module.check_ref = self.check_ref
        try:
            yield self
        finally:
            self.module.check_ref = self.original


def load_checker():
    before = trail(CHECKER)
    code = CHECKER.read_bytes()
    if sha256(code).hexdigest() != EXPECTED_CHECKER_SHA256 or trail(CHECKER) != before:
        raise EvidenceStabilityError("original checker does not match reviewed source pin")
    spec = importlib.util.spec_from_loader("_theory397_original_commitments", loader=None)
    module = importlib.util.module_from_spec(spec)
    module.__file__ = str(CHECKER)
    exec(compile(code, str(CHECKER), "exec"), module.__dict__)
    return module, before


def buffered_main(module, argv, cache):
    """Withhold canonical stdout until all cached evidence passes its final audit."""
    output, old_argv = io.StringIO(), sys.argv
    try:
        sys.argv = [str(CHECKER), *argv]
        with cache.installed(), contextlib.redirect_stdout(output):
            try:
                module.main()
            except SystemExit as exc:
                # argparse --help exits before returning; release its captured
                # stdout only through the same audited successful-output route.
                if exc.code not in (None, 0):
                    raise
            cache.finish()
        return output.getvalue()
    finally:
        sys.argv = old_argv


def main():
    module, before = load_checker()
    cache = EvidenceCache(module)
    output = buffered_main(module, sys.argv[1:], cache)
    if trail(CHECKER) != before or sha256(CHECKER.read_bytes()).hexdigest() != EXPECTED_CHECKER_SHA256:
        raise EvidenceStabilityError("original checker changed during invocation")
    sys.stdout.write(output)


if __name__ == "__main__":
    main()
