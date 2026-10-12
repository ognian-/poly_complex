"""Run the pinned, unedited commitment verifier with a run-local digest cache.

This is an I/O adapter, not a second implementation of its acceptance rules.
Success is buffered until every observed file has been freshly rehashed and
every check_ref has been replayed through the original guard body.
"""
from __future__ import annotations

import contextlib
from dataclasses import dataclass
import hashlib
import io
import json
from os.path import abspath
from pathlib import Path
import stat
import sys
import types


REPOSITORY = Path(__file__).resolve().parents[3]
SOURCE = REPOSITORY / "apoly/research_commitments.py"
SOURCE_SHA256 = "fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb"
SOURCE_BYTES = 16529


@dataclass(frozen=True)
class DigestToken:
    hexadecimal: str

    def hexdigest(self):
        return self.hexadecimal


def fingerprint(path):
    """Follow the path just as ordinary open does; retain its resolved target."""
    resolved = Path(path).resolve(strict=True)
    value = Path(path).stat()
    if not stat.S_ISREG(value.st_mode):
        raise ValueError("digest cache requires a regular file: " + str(path))
    return (str(resolved), value.st_dev, value.st_ino, value.st_mode,
            value.st_size, value.st_mtime_ns, value.st_ctime_ns)


def file_digest(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def address_snapshot(root, ref):
    """Remember addresses without opening any possibly external evidence."""
    root = Path(root).resolve()
    literal = Path(abspath(root / ref["path"]))
    links = []
    if literal.is_relative_to(root):
        for path in [literal, *literal.parents]:
            if path == root:
                break
            if path.is_symlink():
                value = path.lstat()
                links.append((str(path), value.st_dev, value.st_ino,
                              value.st_mtime_ns, value.st_ctime_ns, str(path.readlink())))
    return (str(root), str((root / ref["path"]).resolve()), tuple(links))


class RunCache:
    def __init__(self):
        self.entries = {}
        self.reference_depth = 0
        self.hits = 0
        self.initial_hashes = 0
        self.final_hashes = 0

    def digest(self, path):
        # Keep the literal spelling: replacing an alias with another target
        # must invalidate that alias even if both targets contain equal bytes.
        key = str(path)
        before = fingerprint(path)
        prior = self.entries.get(key)
        if prior is not None:
            if prior[0] != before:
                raise ValueError("file changed during cached verification: " + key)
            self.hits += 1
            return DigestToken(prior[1])
        result = file_digest(path)
        after = fingerprint(path)
        if before != after:
            raise ValueError("file changed while hashing: " + key)
        self.entries[key] = (after, result)
        self.initial_hashes += 1
        return DigestToken(result)

    def read(self, path, reader):
        # Non-evidence reads (ledger, scopes, pointers and qualifications)
        # return the original bytes/text and are never replaced by a token.
        self.digest(path)
        before = fingerprint(path)
        result = reader()
        if before != fingerprint(path):
            raise ValueError("file changed during ordinary read: " + str(path))
        return result

    def finish(self):
        # Rehash, rather than merely stat, every file observed by this run.
        for name, (expected_stat, expected_digest) in self.entries.items():
            if fingerprint(name) != expected_stat:
                raise ValueError("file changed before final rehash: " + name)
            actual = file_digest(name)
            self.final_hashes += 1
            if actual != expected_digest or fingerprint(name) != expected_stat:
                raise ValueError("file changed at final rehash: " + name)
        # A file changed while another file was being rehashed also fails.
        for name, (expected_stat, _) in self.entries.items():
            if fingerprint(name) != expected_stat:
                raise ValueError("file changed during final sweep: " + name)

    def summary(self):
        return {"distinct_read_paths": len(self.entries), "digest_cache_hits": self.hits,
                "initial_hashes": self.initial_hashes, "final_hashes": self.final_hashes,
                "authority": "administrative verifier I/O only; no mathematical promotion",
                "automatic_promotions": 0}


def load_original(source=SOURCE):
    raw = Path(source).read_bytes()
    if len(raw) != SOURCE_BYTES or hashlib.sha256(raw).hexdigest() != SOURCE_SHA256:
        raise ValueError("original commitment verifier source pin changed")
    module = types.ModuleType("_pinned_research_commitments")
    module.__file__ = str(source)
    # Execute exactly the verified bytes; an intervening source replacement
    # cannot select different code through importlib's bytecode machinery.
    exec(compile(raw, str(source), "exec"), module.__dict__)
    return module


def execute(argv, *, root=None, cached=True, before_finish=None, source=SOURCE):
    """Return (original stdout, administrative counters).

    root/cached/before_finish/source are Python-only fixture/review hooks. The
    executable CLI forwards all arguments to the original parser unchanged.
    The before_finish hook is used solely for hostile temporary-file tests.
    """
    module = load_original(source)
    actual_root = Path(root) if root is not None else module.ROOT
    cache = RunCache()
    original_check_ref = module.check_ref
    references = {}
    addresses = {}

    class ObservedPath(type(Path())):
        def read_bytes(self):
            if cache.reference_depth:
                return cache.digest(self)
            return cache.read(self, lambda: super(ObservedPath, self).read_bytes())

        def read_text(self, *args, **kwargs):
            return cache.read(self, lambda: super(ObservedPath, self).read_text(*args, **kwargs))

    def checked_ref(root_path, ref):
        # Store the entire reference, not just path/hash: qualification matching
        # in the original implementation compares the complete dictionary.
        frozen_ref = json.loads(json.dumps(ref))
        key = (str(root_path), json.dumps(frozen_ref, sort_keys=True))
        address = address_snapshot(root_path, ref)
        if key in addresses and addresses[key] != address:
            raise ValueError("evidence address changed during cached verification: " + ref["path"])
        addresses[key] = address
        references[key] = (str(root_path), frozen_ref)
        cache.reference_depth += 1
        try:
            result = original_check_ref(ObservedPath(root_path), ref)
            if address_snapshot(root_path, ref) != address:
                raise ValueError("evidence address changed during verification: " + ref["path"])
            return result
        finally:
            cache.reference_depth -= 1

    if cached:
        module.ROOT = ObservedPath(actual_root)
        module.check_ref = checked_ref
        module.sha256 = lambda raw=b"", *args, **kwargs: (
            raw if isinstance(raw, DigestToken) else hashlib.sha256(raw, *args, **kwargs))
    else:
        module.ROOT = actual_root
    output = io.StringIO()
    previous_argv = sys.argv
    try:
        sys.argv = [str(source), *argv]
        with contextlib.redirect_stdout(output):
            module.main()
            if before_finish is not None:
                before_finish()
            if cached:
                # The original containment, qualification, witness and commit
                # guards run again. git show and qualification JSON stay live.
                for ref_root, ref in list(references.values()):
                    checked_ref(ref_root, ref)
                cache.finish()
                for key, (ref_root, ref) in references.items():
                    if address_snapshot(ref_root, ref) != addresses[key]:
                        raise ValueError("evidence address changed during final sweep: " + ref["path"])
                load_original(source)
    finally:
        sys.argv = previous_argv
    return output.getvalue(), cache.summary()


def main():
    output, _ = execute(sys.argv[1:])
    # No PASS output can escape before final revalidation succeeds.
    sys.stdout.write(output)


if __name__ == "__main__":
    main()
