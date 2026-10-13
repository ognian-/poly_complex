#!/usr/bin/env python3
"""Bounded differential/hostile checks; no complete-ledger projection or closure."""
from __future__ import annotations

from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import time

import research_commitments_cached_v2 as wrapper

HERE = Path(__file__).resolve().parent


def pin(path, raw, **extras):
    return dict(path=path, sha256=sha256(raw).hexdigest(), **extras)


def outcome(fn):
    try:
        result = fn()
        return ["return", result]
    except Exception as exc:
        return [type(exc).__name__, str(exc)]


def controls():
    results = []
    original_help = subprocess.run(["python3", str(wrapper.CHECKER), "--help"], capture_output=True)
    cached_help = subprocess.run(["python3", str(Path(wrapper.__file__)), "--help"], capture_output=True)
    assert (original_help.returncode, original_help.stdout, original_help.stderr) == (cached_help.returncode, cached_help.stdout, cached_help.stderr)
    results.append(dict(name="CLI help stdout and exit semantics", exact_equal=True, exit_code=cached_help.returncode))
    with tempfile.TemporaryDirectory(prefix="fixtures-", dir=HERE) as d:
        root = Path(d)
        (root / "payload").write_bytes(b"ABCDEF")
        (root / "other").write_bytes(b"ABCDEF")
        ref = pin("payload", b"ABCDEF", bytes=6)
        module, _ = wrapper.load_checker()

        def static(name, r, expected_ok):
            original = outcome(lambda: module.check_ref(root, r))
            cache = wrapper.EvidenceCache(module)
            def run():
                with cache.installed():
                    cache.check_ref(root, r)
                    cache.check_ref(root, r)
                    cache.finish()
            cached = outcome(run)
            assert original == cached, (name, original, cached)
            assert (original[0] == "return") == expected_ok
            results.append(dict(name=name, original=original, cached=cached, exact_equal=True))

        static("duplicate exact pins", ref, True)
        static("wrong digest", {**ref, "sha256": "0" * 64}, False)
        static("full-file bytes despite shorter prefix length", {**ref, "bytes": 2}, True)
        static("prefix digest is rejected", pin("payload", b"AB", bytes=2), False)
        static("local bytes metadata not validated upstream", {**ref, "bytes": "ignored"}, True)
        static("local pointer metadata not validated upstream", {**ref, "json_pointer": "/absent"}, True)
        for i, r in enumerate(({}, {"path": "payload"}, None,
                               {"path": 7, "sha256": "x"}, {**ref, "sha256": None},
                               {**ref, "commit": 7})):
            static("malformed reference " + str(i), r, False)
        static("missing path", {**ref, "path": "missing"}, False)

        cache = wrapper.EvidenceCache(module)
        with cache.installed():
            cache.check_ref(root, ref)
            cache.check_ref(root, {**ref, "json_pointer": "/different"})
            cache.finish()
        assert cache.stats["original_calls"] == 1 and cache.stats["shared_content_hits"] == 1
        results.append(dict(name="different full pins share checked bytes", stats=cache.stats))

        wrong_root = root / "wrong-root"
        wrong_root.mkdir()
        (wrong_root / "payload").write_bytes(b"UVWXYZ")
        cache = wrapper.EvidenceCache(module)
        with cache.installed():
            cache.check_ref(root, ref)
            actual = outcome(lambda: cache.check_ref(wrong_root, ref))
        expected = outcome(lambda: module.check_ref(wrong_root, ref))
        assert actual == expected and actual[0] != "return"
        results.append(dict(name="wrong source root", original=expected, cached=actual, exact_equal=True))

        def drift(name, mutate, target_ref=ref, at_finish=False):
            cache = wrapper.EvidenceCache(module)
            with cache.installed():
                cache.check_ref(root, target_ref)
                mutate()
                actual = outcome(cache.finish if at_finish else lambda: cache.check_ref(root, target_ref))
            assert actual[0] == "EvidenceStabilityError", (name, actual)
            results.append(dict(name=name, cached=actual, fail_closed=True))

        old = (root / "payload").stat()
        def same_size():
            (root / "payload").write_bytes(b"UVWXYZ")
            os.utime(root / "payload", ns=(old.st_atime_ns, old.st_mtime_ns))
        drift("same-size mutation with restored mtime", same_size)
        (root / "payload").write_bytes(b"ABCDEF")
        drift("deletion", lambda: (root / "payload").unlink())
        (root / "payload").write_bytes(b"ABCDEF")
        drift("mutation after final cache use", same_size, at_finish=True)
        (root / "payload").write_bytes(b"ABCDEF")
        (root / "alias").symlink_to("payload")
        alias = {**ref, "path": "alias"}
        def retarget():
            (root / "alias").unlink()
            (root / "alias").symlink_to("other")
        drift("symlink changed to identical bytes", retarget, alias)
        (root / "alias").unlink()
        (root / "alias").symlink_to("payload")
        def escape():
            (root / "alias").unlink()
            (root / "alias").symlink_to("../outside")
        drift("symlink escapes repository", escape, alias)
        (root / "alias").unlink()
        (root / "alias").symlink_to("payload")
        cache = wrapper.EvidenceCache(module)
        with cache.installed():
            cache.check_ref(root, ref)
            (root / "payload").write_bytes(b"UVWXYZ")
            actual = outcome(lambda: cache.check_ref(root, alias))
        assert actual[0] == "EvidenceStabilityError"
        results.append(dict(name="changed shared target through new alias", cached=actual, fail_closed=True))
        (root / "payload").write_bytes(b"ABCDEF")

        external = {**ref, "path": "../not-read-outside"}
        qpath = root / module.EVIDENCE_ADDRESS_QUALIFICATIONS
        qpath.parent.mkdir()
        registry = dict(schema="ResearchEvidenceAddressQualifications-v1", adjudicated_by="root",
                        automatic_promotions=0,
                        entries=[dict(original_evidence_ref=external, repository_witness=ref)])
        def write_registry(value):
            qpath.write_text(json.dumps(value, sort_keys=True))
        write_registry(registry)
        static("qualified source and contained witness", external, True)
        static("unqualified original source root", {**external, "path": "../../other-source"}, False)
        drift("qualification adjudicator drift", lambda: write_registry({**registry, "adjudicated_by": "other"}), external)
        write_registry(registry)
        drift("qualified witness same-size mutation", same_size, external)
        (root / "payload").write_bytes(b"ABCDEF")
        write_registry(registry)
        drift("qualification registry deleted before finish", qpath.unlink, external, at_finish=True)
        write_registry({**registry, "entries": registry["entries"] * 2})
        static("duplicate external qualification pins", external, False)

        # Changes to an earlier file during a later final rehash must still fail.
        cache = wrapper.EvidenceCache(module)
        original = cache.original
        auditing = False
        def mutate_earlier(r, p):
            value = original(r, p)
            if auditing and p["path"] == "other":
                (root / "payload").write_bytes(b"UVWXYZ")
            return value
        with cache.installed():
            cache.check_ref(root, ref)
            cache.check_ref(root, {**ref, "path": "other"})
            cache.original = mutate_earlier
            auditing = True
            actual = outcome(cache.finish)
            cache.original = original
        assert actual[0] == "EvidenceStabilityError"
        results.append(dict(name="earlier dependency changes during final rehash", cached=actual, fail_closed=True))
        (root / "payload").write_bytes(b"ABCDEF")

        cache = wrapper.EvidenceCache(module)
        old_main = module.main
        def fake_main():
            module.check_ref(root, ref)
            print('{"status":"PASS"}')
            (root / "payload").write_bytes(b"UVWXYZ")
        module.main = fake_main
        emitted = io.StringIO()
        with redirect_stdout(emitted):
            actual = outcome(lambda: wrapper.buffered_main(module, [], cache))
        module.main = old_main
        assert actual[0] == "EvidenceStabilityError" and emitted.getvalue() == ""
        results.append(dict(name="stdout withheld on failed final audit", cached=actual, emitted=""))

    # Read-only actual git histories; no refs or repository configuration mutated.
    module, _ = wrapper.load_checker()
    path = "apoly/research_commitments.py"
    refs = []
    for revision in ("HEAD", "HEAD^"):
        raw = subprocess.check_output(["git", "show", revision + ":" + path], cwd=wrapper.ROOT)
        refs.append(pin(path, raw, commit=revision))
    cache = wrapper.EvidenceCache(module)
    expected = [outcome(lambda r=r: module.check_ref(wrapper.ROOT, r)) for r in refs]
    with cache.installed():
        actual = [outcome(lambda r=r: cache.check_ref(wrapper.ROOT, r)) for r in refs]
        cache.finish()
    assert expected == actual
    results.append(dict(name="changed git commit reference", original=expected, cached=actual, exact_equal=True))
    cache = wrapper.EvidenceCache(module)
    with cache.installed():
        cache.check_ref(wrapper.ROOT, refs[0])
        real_check_output = subprocess.check_output
        def changed_resolution(command, **kwargs):
            if command[:3] == ["git", "rev-parse", "--verify"]:
                return b"0" * 40 + b"\n"
            return real_check_output(command, **kwargs)
        subprocess.check_output = changed_resolution
        try:
            actual = outcome(cache.finish)
        finally:
            subprocess.check_output = real_check_output
    assert actual[0] == "EvidenceStabilityError"
    results.append(dict(name="simulated symbolic git revision drift", cached=actual, fail_closed=True))
    return results


def benchmark():
    """Actual ledger addresses, bounded to 12 selected refs and <=1.1GB original IO."""
    ledger = wrapper.ROOT / "discovery-frontier/commitments-v1.jsonl"
    raw = ledger.read_bytes()
    events = [json.loads(line) for line in raw.splitlines() if line.strip()]
    counts, identities = Counter(), Counter()
    target = "campaign-code/theory396/root/complete-receiver-coverage-v1.json"
    selected, locations = [], []
    for event in events:
        for field in ("origin", "evidence"):
            for index, ref in enumerate(event.get(field, [])):
                counts[json.dumps(ref, sort_keys=True)] += 1
                identities[(str((wrapper.ROOT / ref["path"]).resolve()),
                            ref.get("commit"), ref["sha256"])] += 1
                if ref["path"] == target and len(selected) < 12:
                    selected.append(ref)
                    locations.append(dict(sequence=event["sequence"], field=field, index=index))
    assert len(selected) == 12
    # Keep encountered duplicate pins: this is an actual ordered ledger subsequence.
    module, _ = wrapper.load_checker()
    start = time.perf_counter()
    expected = [outcome(lambda r=r: module.check_ref(wrapper.ROOT, r)) for r in selected]
    original_seconds = time.perf_counter() - start
    cache = wrapper.EvidenceCache(module)
    start = time.perf_counter()
    with cache.installed():
        actual = [outcome(lambda r=r: cache.check_ref(wrapper.ROOT, r)) for r in selected]
        cache.finish()
    cached_seconds = time.perf_counter() - start
    assert expected == actual and all(x == ["return", None] for x in actual)
    assert sha256(ledger.read_bytes()).hexdigest() == sha256(raw).hexdigest()
    size = (wrapper.ROOT / target).stat().st_size
    return dict(ledger=dict(path=str(ledger.relative_to(wrapper.ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest()),
                events=len(events), direct_references=sum(counts.values()),
                distinct_full_pins=len(counts), distinct_resolved_commit_sha256=len(identities),
                selection="first 12 ledger references to theory396 complete receiver coverage",
                locations=locations, selected_refs=selected, exact_outcomes_equal=True,
                original_outcomes=expected, cached_outcomes=actual, cache_stats=cache.stats,
                original_full_file_bytes=12 * size,
                cached_full_file_bytes=cache.stats["first_file_bytes"] + cache.stats["final_file_bytes"],
                original_seconds=original_seconds, cached_seconds=cached_seconds,
                observed_speedup=original_seconds / cached_seconds,
                limit="One bounded repeated-file subsequence; warm filesystem caches; not full closure/validation.")


if __name__ == "__main__":
    receipt = dict(schema="Theory397OptionalCommitmentCacheControls-v2", automatic_promotions=0,
                   authority="candidate engineering evidence only; root review required",
                   checker_sha256=wrapper.EXPECTED_CHECKER_SHA256,
                   baseline_commit=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=wrapper.ROOT).decode().strip(),
                   controls=controls(), corpus_benchmark=benchmark())
    (HERE / "controls-and-benchmark-v2.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
    print(json.dumps(dict(status="PASS", controls=len(receipt["controls"]),
                         speedup=receipt["corpus_benchmark"]["observed_speedup"]), sort_keys=True))
