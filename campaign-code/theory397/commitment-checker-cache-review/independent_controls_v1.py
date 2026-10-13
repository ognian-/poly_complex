#!/usr/bin/env python3
"""Independent, bounded engineering checks; no canonical corpus-wide replay."""
from contextlib import redirect_stdout, redirect_stderr
from hashlib import sha256
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = HERE.parent / "commitment-checker-cache/research_commitments_cached_v2.py"
spec = importlib.util.spec_from_file_location("independent_cache_candidate", SOURCE)
w = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = w
spec.loader.exec_module(w)
module, _ = w.load_checker()
original = module.check_ref
rows = []


def result(fn):
    try:
        return {"returned": fn()}
    except BaseException as exc:
        return {"exception": type(exc).__name__, "message": str(exc)}


def pin(path, data=b"abcdef", **kw):
    return dict(path=path, sha256=sha256(data).hexdigest(), **kw)


def same(name, root, refs, success):
    expected = [result(lambda r=r: original(root, r)) for r in refs]
    cache = w.EvidenceCache(module)
    with cache.installed():
        got = [result(lambda r=r: module.check_ref(root, r)) for r in refs]
        cache.finish()
    assert got == expected, (name, expected, got)
    assert all(("returned" in x) == ok for x, ok in zip(got, success))
    rows.append(dict(name=name, original=expected, cached=got, exact_equal=True,
                     stats=cache.stats))


with tempfile.TemporaryDirectory(dir=HERE, prefix="independent-fixture-") as td:
    base = Path(td)
    root = base / "repo"
    root.mkdir()
    (root / "payload").write_bytes(b"abcdef")
    (root / "alias").symlink_to("payload")
    (root / "child").mkdir()
    p = pin("payload")
    same("shared target preserves wrong-hash rejection", root,
         [p, pin("alias"), {**p, "sha256": "f" * 64}], [True, True, False])
    same("ignored metadata cannot replace whole-file hash", root,
         [p, {**p, "bytes": 1, "json_pointer": "/not-present"}, pin("payload", b"a", bytes=1)],
         [True, True, False])
    same("lexically different contained addresses", root,
         [p, pin("child/../payload"), pin(str(root / "payload"))], [True] * 3)
    same("malformed JSON refs preserve canonical errors", root,
         [None, {}, {"path": "payload"}, {**p, "path": 0}, {**p, "commit": 1}], [False] * 5)
    other = base / "other"
    other.mkdir()
    (other / "payload").write_bytes(b"UVWXYZ")
    c = w.EvidenceCache(module)
    with c.installed():
        c.check_ref(root, p)
        got = result(lambda: c.check_ref(other, p))
        c.finish()
    exp = result(lambda: original(other, p))
    assert got == exp and "exception" in got
    rows.append(dict(name="root separation", original=exp, cached=got, exact_equal=True))

    qpath = root / module.EVIDENCE_ADDRESS_QUALIFICATIONS
    qpath.parent.mkdir()
    external = pin("../never-read-source", bytes=6, json_pointer="/kept")
    registry = dict(schema="ResearchEvidenceAddressQualifications-v1", adjudicated_by="root",
                    automatic_promotions=0,
                    entries=[dict(original_evidence_ref=external, repository_witness=pin("payload", bytes=6))])
    def writeq(value):
        qpath.write_text(json.dumps(value))
    writeq(registry)
    same("literal external qualification cannot borrow matching bytes", root,
         [external, external, {**external, "json_pointer": "/changed"}], [True, True, False])
    same("external bytes bool differs from integer guard", root,
         [{**external, "bytes": True}], [False])
    bad = {**registry, "entries": registry["entries"] * 2}
    writeq(bad)
    same("ambiguous qualification rejected", root, [external], [False])
    writeq({**registry, "automatic_promotions": False})
    same("qualification boolean zero rejected", root, [external], [False])
    writeq(registry)
    qbytes = qpath.read_bytes()
    qpath.unlink()
    outside_registry = base / "outside-registry"
    outside_registry.write_bytes(qbytes)
    qpath.symlink_to(outside_registry)
    same("qualification registry escape rejected", root, [external], [False])
    qpath.unlink()
    writeq(registry)

    def drift(name, mutation, ref=p, final=True):
        cache = w.EvidenceCache(module)
        with cache.installed():
            cache.check_ref(root, ref)
            mutation()
            got = result(cache.finish if final else lambda: cache.check_ref(root, ref))
        assert got.get("exception") == "EvidenceStabilityError", (name, got)
        rows.append(dict(name=name, result=got, fail_closed=True))
    oldstat = (root / "payload").stat()
    def mutation():
        (root / "payload").write_bytes(b"UVWXYZ")
        os.utime(root / "payload", ns=(oldstat.st_atime_ns, oldstat.st_mtime_ns))
    drift("same size and restored mtime fail final audit", mutation)
    (root / "payload").write_bytes(b"abcdef")
    drift("deleted target fails final audit", lambda: (root / "payload").unlink())
    (root / "payload").write_bytes(b"abcdef")
    def retarget():
        (root / "alias").unlink()
        (root / "alias").symlink_to(other / "payload")
    drift("cached symlink retarget fails", retarget, pin("alias"))
    (root / "alias").unlink()
    (root / "alias").symlink_to("payload")
    drift("qualified witness mutation fails final audit", mutation, external)
    (root / "payload").write_bytes(b"abcdef")
    drift("registry byte mutation fails final audit", lambda: qpath.write_bytes(qbytes + b" "), external)
    writeq(registry)

    # Deliberately suppress the metadata detector in this fixture: final bytes
    # must still be checked by the canonical hashing function, independently.
    cache = w.EvidenceCache(module)
    with cache.installed():
        cache.check_ref(root, p)
        remembered = cache.try_snapshot(root, p)
        cache.try_snapshot = lambda _root, _ref: remembered
        (root / "payload").write_bytes(b"UVWXYZ")
        got = result(cache.finish)
    assert got == {"exception": "ValueError", "message": "changed evidence: payload"}
    rows.append(dict(name="canonical final digest rejects mutation despite suppressed metadata detector",
                     result=got, final_canonical_hash_demonstrated=True))
    (root / "payload").write_bytes(b"abcdef")

    # Use an isolated repository only; do not modify the mathematical repository.
    gitroot = base / "git-fixture"
    gitroot.mkdir()
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=gitroot, stderr=subprocess.DEVNULL).decode().strip()
    git("init", "-q")
    git("config", "user.name", "Independent cache control")
    git("config", "user.email", "fixture@example.invalid")
    (gitroot / "payload").write_bytes(b"abcdef")
    git("add", "payload")
    git("commit", "-qm", "fixture A")
    first = git("rev-parse", "HEAD")
    (gitroot / "payload").write_bytes(b"UVWXYZ")
    git("add", "payload")
    git("commit", "-qm", "fixture B")
    second = git("rev-parse", "HEAD")
    same("immutable Git revisions distinguish bytes", gitroot,
         [pin("payload", commit=first), pin("payload", b"UVWXYZ", commit=second),
          pin("payload", commit=second)], [True, True, False])
    git("update-ref", "refs/heads/watched", first)
    cache = w.EvidenceCache(module)
    with cache.installed():
        cache.check_ref(gitroot, pin("payload", commit="watched"))
        git("update-ref", "refs/heads/watched", second)
        got = result(cache.finish)
    assert got.get("exception") == "EvidenceStabilityError"
    rows.append(dict(name="real symbolic Git revision movement", result=got, fail_closed=True))

    # Real canonical project implementation on a bounded actual corpus prefix.
    ledger = ROOT / "discovery-frontier/commitments-v1.jsonl"
    with ledger.open() as stream:
        events = [json.loads(next(stream)) for _ in range(4)]
    expected = module.project(events, ROOT)
    cache = w.EvidenceCache(module)
    with cache.installed():
        actual = module.project(events, ROOT)
        cache.finish()
    assert actual == expected
    rows.append(dict(name="actual first four registrations project identically",
                     first_sequence=1, last_sequence=4, exact_equal=True,
                     projected_ids=sorted(actual), stats=cache.stats,
                     event_prefix_sha256=sha256(json.dumps(events, sort_keys=True).encode()).hexdigest()))

    # Canonical CLI on a small valid fixture, without a full-ledger read.
    event = dict(schema="ResearchCommitmentEvent-v1", automatic_promotions=0,
                 sequence=1, event="register", commitment_id="fixture-question",
                 question="Exact question", next_action="Exact next action",
                 completion_test="Whole predicate", lines=["fixture"], origin=[p],
                 status="pending", dependencies=[], watch_lines=["fixture"], watch_inputs=["payload"])
    (root / module.EVENTS).parent.mkdir(exist_ok=True)
    (root / module.EVENTS).write_text(json.dumps(event) + "\n")
    (root / "scope.json").write_text("{}")
    oldroot, oldargv = module.ROOT, sys.argv
    module.ROOT = root
    sys.argv = [str(w.CHECKER), "list", "--scope", "scope.json"]
    expected_output = io.StringIO()
    try:
        with redirect_stdout(expected_output):
            module.main()
        cache = w.EvidenceCache(module)
        actual_output = w.buffered_main(module, sys.argv[1:], cache)
    finally:
        module.ROOT, sys.argv = oldroot, oldargv
    assert actual_output == expected_output.getvalue()
    rows.append(dict(name="canonical list CLI fixture output unchanged", exact_equal=True,
                     stdout_sha256=sha256(actual_output.encode()).hexdigest()))

    oldmain = module.main
    def bad_main():
        module.check_ref(root, p)
        print('{"status": "PASS"}')
        (root / "payload").write_bytes(b"UVWXYZ")
    module.main = bad_main
    emitted = io.StringIO()
    try:
        with redirect_stdout(emitted):
            got = result(lambda: w.buffered_main(module, [], w.EvidenceCache(module)))
    finally:
        module.main = oldmain
    assert got.get("exception") == "EvidenceStabilityError" and not emitted.getvalue()
    rows.append(dict(name="failed final audit withholds apparent PASS", result=got, stdout=""))

# Parser-only subprocess calls never project the corpus.
for args in (["--help"], ["--invalid"], ["nonsense"]):
    canonical = subprocess.run([sys.executable, str(w.CHECKER), *args], capture_output=True)
    cached = subprocess.run([sys.executable, str(SOURCE), *args], capture_output=True)
    assert (canonical.returncode, canonical.stdout, canonical.stderr) == \
           (cached.returncode, cached.stdout, cached.stderr), (args, canonical, cached)
    rows.append(dict(name="canonical parser output/exit " + " ".join(args), exact_equal=True,
                     returncode=cached.returncode, stdout_bytes=len(cached.stdout),
                     stderr_bytes=len(cached.stderr)))

receipt = dict(schema="Theory397IndependentOptionalCacheControls-v1", status="PASS",
               authority="engineering maintenance only; no mathematical promotion",
               automatic_promotions=0, controls=rows,
               candidate=dict(path=str(SOURCE.relative_to(ROOT)), bytes=SOURCE.stat().st_size,
                              sha256=sha256(SOURCE.read_bytes()).hexdigest()),
               canonical=dict(path=str(w.CHECKER.relative_to(ROOT)),
                              sha256=sha256(w.CHECKER.read_bytes()).hexdigest()),
               full_canonical_scan_run=False)
(HERE / "independent-controls-v1.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
print(json.dumps(dict(status="PASS", controls=len(rows), candidate=receipt["candidate"])))
