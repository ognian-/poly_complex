"""Independent standard-library checks of the child draft and narrow v3 diff.

Reads frozen mathematics/outputs; no repository modules, Source or runtime
imports. Writes only a new late-halo-* postchange validation receipt.
"""
import argparse
import ast
from collections import Counter
import copy
import gzip
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent


def require(test, label):
    if not test:
        raise ValueError(label)


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
        separators=(",", ":"), allow_nan=False).encode()).hexdigest()


def pin(p):
    p = p if isinstance(p, Path) else ROOT / p
    p = p.resolve()
    require(p.is_relative_to(ROOT), "Read outside repository")
    raw = p.read_bytes()
    return {"path": str(p.relative_to(ROOT)), "bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}


def read(ref):
    require(pin(ref["path"]) == ref, "Physical digest mismatch")
    p = ROOT / ref["path"]
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == ".gz" else raw)


def pointer(value, address):
    for token in address.split("/")[1:]:
        token = token.replace("~1", "/").replace("~0", "~")
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def check(report_pin):
    report = read(report_pin)
    require(report["status"] == "UNADJUDICATED" and report["root_adjudication"] is None and
            report["global_writes"] == report["new_facets"] == report["new_incidences"] == 0,
            "Child authority boundary")
    scope, templates = read(report["scope_draft"]), read(report["substantive_receiver_preparation"])
    frozen = read(report["frozen_inputs"])
    refs = frozen["inputs"]
    for ref in refs.values():
        require(pin(ref["path"]) == ref, "Changed frozen input")
    latest, row_counts, endpoint, bindings, actions = {}, 0, 0, 0, 0
    for qi, parent in enumerate(scope["questions"]):
        cid = parent["commitment_id"]
        actions += len(parent.get("root_theory368_guarded_successor_next_actions", []))
        for ri, row in enumerate(parent["current_facet_receiver_interpretations"]):
            latest[(cid, row["facet_id"])] = (qi, ri, row)
            if "root_guarded_successor_subtests_from_theory368" in row:
                row_counts += 1
                bindings += len(row["root_guarded_successor_subtests_from_theory368"])
                endpoint += len(row["root_endpoint_constant_map_guard_addenda_from_theory368"])
                require(row["status"] == "pending" and row["automatic_promotions"] == 0 and
                        row["semantic_executable"] is False and row["new_native_ports"] == 0,
                        "Guard clone authority")
                history = parent["current_facet_receiver_interpretations"][:ri]
                prior = next(x for x in reversed(history) if x["facet_id"] == row["facet_id"])
                for key, value in prior.items():
                    if key in ("current_remaining_operand", "receiver_specific_next_probe"):
                        require(row[key].startswith(value), "Guard operand prefix altered")
                    elif key == "current_remaining_debt":
                        require(all(row[key][k] == v for k, v in value.items()), "Prior debt altered")
                    else:
                        require(row[key] == value, "Guard clone altered inherited field")
    require(len(scope["questions"]) == 63 and len(latest) == 1035 and
            len({fid for cid, fid in latest}) == 228, "Complete operative inventory")
    require((row_counts, bindings, endpoint, actions) == (21, 24, 4, 17), "Guard/action counts")
    recipe = read(refs["primary_preview_recipe"])
    opening = read(recipe["original_scope"])
    current = {q["commitment_id"]: q for q in scope["questions"]}
    for old in opening["questions"]:
        new = current[old["commitment_id"]]
        for key, value in old.items():
            actual = new[key]
            retained = actual[:len(value)] == value if isinstance(value, list) else (
                all(k in actual and actual[k] == v for k, v in value.items()) if isinstance(value, dict) else actual == value)
            require(retained, "Opening historical field lost: " + key)
    checked_refs = set()
    template_pairs = set()
    for row in templates["receiver_rows"]:
        pair = (row["commitment_id"], row["facet_id"])
        require(pair not in template_pairs and pair in latest, "Template pair mismatch")
        template_pairs.add(pair)
        require(row["prepared_receiver_local_math"] and row["receiver_pending_mathematics"]["inherited_typed_remaining_operand"],
                "Missing substantive prepared receiver math/debt")
        require(row["actual_receiver_pass_completed"] is row["actual_current_watch_execution_claimed"] is
                row["root_review_completed"] is row["full_original_parent_closed"] is False and
                row["automatic_promotions"] == row["new_native_ports"] == 0 and
                row["root_completion_fields_pending"]["receiver_local_math"] is None,
                "Prepared feedback promoted")
        qi, ri, actual = latest[pair]
        require(row["receiver_pending_mathematics"]["inherited_typed_remaining_operand"] == actual["current_remaining_operand"],
                "Remaining operand type/value changed")
        for key, value in row["prepared_typed_guard_analysis_inputs"].items():
            require(value == actual[key], "Typed guard changed")
        for key in ("full_current_parent", "full_current_receiver_row"):
            ref = row[key]
            require(ref["manifest"] == report["scope_draft"], "Reference container mismatch")
            cached = (ref["json_pointer"], ref["canonical_sha256"])
            if cached not in checked_refs:
                require(digest(pointer(scope, ref["json_pointer"])) == ref["canonical_sha256"], "Canonical UTF8 reference changed")
                checked_refs.add(cached)
        if row["lineage"] == "late16":
            require(actual["root_adjudicated_scoped_local_facts"] == actual["root_proved_local_facts"] == [],
                    "Late pending control promoted")
    require(template_pairs == set(latest), "Incomplete1035 receiver feedback coverage")
    lineage = Counter(r["lineage"] for r in templates["receiver_rows"])
    require(dict(lineage) == {"primary-old804": 804, "primary-new183": 183, "supplement32": 32, "late16": 16},
            "Lineage coverage")
    # Extract only the added pure guard function from v3; never import a finalizer.
    v2_path = OWN / "continuity-draft-finalize-helper-v2.py"
    v3_path = OWN / "late-halo-continuity-finalize-helper-v3.py"
    a, b = ast.parse(v2_path.read_text()), ast.parse(v3_path.read_text())
    function = next(n for n in b.body if isinstance(n, ast.FunctionDef) and n.name == "typed_guard_union")
    env = {"require": require, "digest": digest, "deepcopy": copy.deepcopy}
    exec(compile(ast.Module(body=[function], type_ignores=[]), str(v3_path), "exec"), env)
    union = env["typed_guard_union"]
    # The only AST delta is the new function and two specified calls.
    b.body.remove(function)
    changes = 0
    for node in ast.walk(b):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "typed_guard_union":
            require(len(node.args) == 2 and isinstance(node.args[0], ast.Subscript), "Unexpected v3 call")
            node.func.id = "unique"
            node.args = [ast.BinOp(left=node.args[0], op=ast.Add(), right=node.args[1])]
            changes += 1
    require(changes == 2 and ast.dump(a, include_attributes=False) == ast.dump(b, include_attributes=False), "Broader finalizer diff")
    frozen_rows = read(pin(OWN / "continuity-draft-successor-additions-v3.json"))
    primary = [r for p in frozen_rows["parents"] for r in p["append_fields"]["current_facet_receiver_interpretations"]]
    types = Counter(type(r["current_receiver_guards"]).__name__ for r in primary)
    require(len(primary) == 987 and dict(types) == {"dict": 744, "list": 243}, "Frozen987 typed guards")
    duplicate_lists = 0
    for row in primary:
        original = row["current_receiver_guards"]
        extra = ["independent engineering guard-addition control"]
        new = union(original, extra)
        require(new[:len(original)] == original if isinstance(original, list) else new[0] == original,
                "Inherited guard content lost")
        require(union(original, []) == original and union(original, extra + extra) == new, "Noop or dedup failed")
        if isinstance(original, list) and len({digest(v) for v in original}) != len(original):
            duplicate_lists += 1
    require(duplicate_lists == 14, "Historical duplicate guard controls")
    invalid = 0
    for value in (None, "guard", 3, ("guard",)):
        try:
            union(value, [])
        except ValueError:
            invalid += 1
    require(invalid == 4, "Invalid guard types accepted")
    return {"schema": "Theory368LateHaloIndependentPureContinuitySelfcheck-v1", "status": "PASS",
            "automatic_promotions": 0, "root_adjudication": None, "checked_child_report": report_pin,
            "helper": report["execution_helper"], "separate_finalizer_v3": pin(v3_path),
            "counts": report["counts"], "canonical_current_refs_checked": len(checked_refs),
            "opening_parent_history_preserved": 63, "typed987_guards": dict(types),
            "historical_duplicate_list_rows_preserved": duplicate_lists, "invalid_guard_type_controls_rejected": invalid,
            "finalizer_AST_delta_only_added_guard_function_and_two_calls": True,
            "Source_runtime_index_imports": 0, "actual_execution_claimed": False,
            "actual_receiver_passes_claimed": 0, "global_writes": 0,
            "limit": "Local child-draft conservation/schema/digest checks only; future actual root receipts and mathematical adoption remain unexecuted."}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    receipt = check(pin(args.report))
    output = (ROOT / args.output).resolve()
    require(output.parent == OWN and re.fullmatch(r"late-halo-[a-z0-9-]+\.json", output.name) and
            not output.exists(), "New child-only postchange output required")
    with output.open("x") as handle:
        json.dump(receipt, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    print(json.dumps(pin(output), sort_keys=True))
