#!/usr/bin/env python3
"""Independent bounded review of the one-artifact Theory398 storage repair."""
from hashlib import sha256
import ast
import importlib.util
import inspect
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = HERE.parent / "closure-extension/transition_exact_closure_v3.py"
spec = importlib.util.spec_from_file_location("independent_transition_v3", SOURCE)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
checks = []

# The repair must not change the mathematical selection or code generation.
before_ast = ast.parse((SOURCE.parent / "transition_exact_closure_v2.py").read_text())
after_ast = ast.parse(SOURCE.read_text())
for name in ("operative_coverage", "dynamic_counts", "engine", "campaign", "predecessor_verifier"):
    before = next(n for n in before_ast.body if isinstance(n, ast.FunctionDef) and n.name == name)
    after = next(n for n in after_ast.body if isinstance(n, ast.FunctionDef) and n.name == name)
    assert ast.dump(before, include_attributes=False) == ast.dump(after, include_attributes=False)
checks.append(dict(name="projection mathematics, campaign guard, engine and predecessor verifier unchanged from v2", status="PASS"))


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(ref):
    p = ROOT / ref["path"]
    assert pin(p) == ref
    return json.loads(p.read_bytes())


def rejected(name, fn):
    try:
        fn()
    except (ValueError, OSError) as exc:
        checks.append(dict(name=name, status="HOSTILE-REJECTED", exception=type(exc).__name__, message=str(exc)))
    else:
        raise AssertionError("Hostile accepted: " + name)


scopepath = ROOT / "planning/after-theory397/scope-v1.json"
scope = json.loads(scopepath.read_bytes())
view = read(scope["operative_binding_view"])
coverage = read(scope["complete_current_inputs"]["current_coverage"])
life = read(scope["complete_current_inputs"]["local_debt_lifecycle"])
live = {tuple(x) for x in view["operative_pairs"]}
completed = {tuple(x) for x in view["completed_local_pairs"]}
allpairs = {tuple(x) for x in view["all_historical_pairs"]}
assert len(live) == 2288 and len(completed) == 96 and len(allpairs) == 2384
assert not live & completed and live | completed == allpairs
original_rows = coverage["rows"]
assert len(original_rows) == 2290
independent_rows = [r for r in original_rows if (r["commitment_id"], r["facet_id"]) in live]
removed = [r for r in original_rows if (r["commitment_id"], r["facet_id"]) not in live]
assert len(removed) == 2 and all(r["facet_closed"] is True for r in removed)
assert {(r["commitment_id"], r["facet_id"]) for r in removed} == {
    (r["commitment_id"], r["facet_id"]) for r in life["completed_bindings"][-2:]}
projection = m.operative_coverage(scope, view, coverage, life)
assert projection["rows"] == independent_rows
assert all(a is b for a, b in zip(projection["rows"], independent_rows))
assert coverage["rows"] is original_rows and len(coverage["rows"]) == 2290
assert projection["bindings"] == 2288 and projection["facets"] == 555
assert projection["historical_contexts"] == 5307
assert projection["active_contexts"] == 5211
assert projection["completed_input_contexts"] == 96
assert sum(len(r["all_context_indices"]) for r in independent_rows) == 5211
assert sum(len(r["all_context_indices"]) for r in removed) == 2
assert all(r["facet_closed"] is False and r["broader_parent_closed"] is False for r in projection["rows"])
projection["opening_investigation_coverage"] = scope["complete_current_inputs"]["current_coverage"]
projection["exact_completed_lifecycle"] = scope["complete_current_inputs"]["local_debt_lifecycle"]
projection_raw = (json.dumps(projection, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode()
assert 1_000_000 < len(projection_raw) < 100_000_000
checks.append(dict(name="actual exact pending projection independently reconstructed", status="PASS",
                   opening_investigations=2290, pending_bindings=2288, pending_facets=555,
                   completed_bindings=96, historical_bindings=2384, active_contexts=5211,
                   completed_contexts=96, historical_contexts=5307,
                   removed_exact_pairs=[[r["commitment_id"], r["facet_id"]] for r in removed],
                   all_pending_rows_and_literal_contexts_unchanged=True,
                   original_input_not_mutated=True, projected_bytes=len(projection_raw),
                   projected_sha256=sha256(projection_raw).hexdigest()))
del projection_raw, projection, independent_rows, original_rows, coverage

ordinary_store = m.base.store
configured = m.configured_base()
assert configured.store is ordinary_store
assert configured.store_projection is m.store_projection
assert "store_projection" in configured.capture.__code__.co_names
assert "store" in configured.capture.__code__.co_names
outputs = m.engine(398)
assert len(outputs) == 14 and all(len(v) < 1_000_000 for v in outputs.values())
for text in outputs.values():
    ast.parse(text)
checks.append(dict(name="only projection route changes; ordinary store and 14 compact code roles retained", status="PASS"))

with tempfile.TemporaryDirectory(prefix="independent-transition-store-") as temp:
    root = Path(temp)
    out = root / "campaign-code/theory395-398/engineering"
    out.mkdir(parents=True)
    exact = m.PROJECTION_PATH
    target = out / exact
    raw = b"x" * 1_000_001
    with patch.object(m.base, "ROOT", root), patch.object(m.base, "OUT", out):
        first = m.store_projection(exact, raw)
        assert first == dict(path=str(target.relative_to(root)), bytes=len(raw), sha256=sha256(raw).hexdigest())
        assert target.read_bytes() == raw
        second = m.store_projection(exact, raw)
        assert second == first
        checks.append(dict(name="above-1MB exact artifact stored and repeated byte-identically", status="PASS"))
        rejected("immutable target rejects different bytes", lambda: m.store_projection(exact, b"different"))
        assert target.read_bytes() == raw
        rejected("ordinary store still rejects 1MB", lambda: m.base.store("small.json", b"x" * 1_000_000))
        assert not (out / "small.json").exists()
        for badpath in (exact + ".other", "captures-v1/theory399/operative-receiver-coverage-v1.json", "../escape.json", str(target)):
            rejected("other large artifact path " + badpath, lambda p=badpath: m.store_projection(p, b"x"))
        rejected("bytearray rejected", lambda: m.store_projection(exact, bytearray(raw)))
        rejected("decimal 100MB boundary rejected", lambda: m.store_projection(exact, b"x" * 100_000_000))
        target.unlink()
        outside = root / "outside"
        outside.write_bytes(raw)
        target.symlink_to(outside)
        rejected("existing target symlink rejected", lambda: m.store_projection(exact, raw))
        target.unlink()
        target.symlink_to(root / "not-existing")
        rejected("dangling target symlink rejected", lambda: m.store_projection(exact, raw))
        target.unlink()
        parent = target.parent
        parent.rmdir()
        outside_dir = root / "outside-directory"
        outside_dir.mkdir()
        parent.symlink_to(outside_dir, target_is_directory=True)
        rejected("intermediate symlink rejected", lambda: m.store_projection(exact, raw))
        assert not (outside_dir / target.name).exists()
        parent.unlink()
        parent.mkdir()
        with patch.object(m.base, "OUT", root / "wrong-engineering"):
            rejected("different output directory rejected", lambda: m.store_projection(exact, raw))
        # An unexpected writer changes the file immediately before final pinning.
        original_pin = m.base.pin
        def changed_before_pin(path):
            Path(path).write_bytes(b"z" * len(raw))
            return original_pin(path)
        with patch.object(m.base, "pin", side_effect=changed_before_pin):
            rejected("final storage pin must still match requested bytes", lambda: m.store_projection(exact, raw))
        target.unlink()
        actual_link = m.os.link
        def identical_collision(source, destination):
            Path(destination).write_bytes(raw)
            actual_link(source, destination)
        with patch.object(m.os, "link", side_effect=identical_collision):
            got = m.store_projection(exact, raw)
        assert got == first
        checks.append(dict(name="identical concurrent immutable target accepted", status="PASS"))
        target.unlink()
        def different_collision(source, destination):
            Path(destination).write_bytes(b"bad")
            actual_link(source, destination)
        with patch.object(m.os, "link", side_effect=different_collision):
            rejected("different concurrent immutable target rejected", lambda: m.store_projection(exact, raw))
        assert target.read_bytes() == b"bad"
        assert sorted(p.name for p in target.parent.iterdir()) == [target.name]
        checks.append(dict(name="temporary storage files cleaned on success and failure", status="PASS"))

receipt = dict(schema="Theory398ProjectionStoreIndependentReview-v1", status="PASS-ADVISORY",
               authority="Narrow engineering maintenance only; no mathematical admission or actual capture",
               automatic_promotions=0, candidate=pin(SOURCE), checks=checks,
               input_pins=[pin(scopepath), scope["operative_binding_view"],
                           scope["complete_current_inputs"]["current_coverage"],
                           scope["complete_current_inputs"]["local_debt_lifecycle"]],
               actual_capture_run=False, aliases_changed=False, canonical_checks_changed=False,
               limitation="Bounded sequential and injected-collision controls; not a proof against arbitrary hostile filesystem races.")
(HERE / "transition-review-v1.json").write_text(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
print(json.dumps(dict(status="PASS-ADVISORY", controls=len(checks), candidate=receipt["candidate"])))
