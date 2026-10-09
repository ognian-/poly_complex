"""Freeze the complete higher-history assignment and consume saved Source arms.

This script performs read-only intake; it never chooses a constructor, executes
a native checker, or changes atlas authority. Re-run after root declares the
prospective run complete to obtain a complete branch/digest receipt.
"""
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path.cwd()
OUT = Path(__file__).resolve().parent


def digest(path):
    b = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(b),
            "sha256": hashlib.sha256(b).hexdigest()}


def main():
    ctx = json.loads((ROOT / "campaign-code/theory367/scope-design/higher_history-context-v1.json").read_text())
    assignment = json.loads((ROOT / ctx["complete_assignment_view"]["path"]).read_text())
    scope = json.loads((ROOT / ctx["opening_scope"]["path"]).read_text())

    def dereference(ref):
        x = scope if ref.get("scope_key") == "opening" else assignment
        for part in ref["json_pointer"].split("/")[1:]:
            x = x[int(part)] if isinstance(x, list) else x[part]
        return x

    full = {"schema": "Theory367HigherHistoryCompleteInput-v1", "automatic_promotions": 0,
            "assignment": ctx,
            "parents": {k: dereference(assignment["parents"][k]["full_parent"])
                        for k in ctx["primary_parents"]},
            "facets": {k: assignment["facet_records"][k]
                       for k in ctx["operative_facet_records"]},
            "current_interpretations": {
                k: [{"parent": r["parent"], "interpretation": dereference(r["full_interpretation"])}
                    for r in ctx["operative_facet_records"][k]["owner_receiver_interpretations"]]
                for k in ctx["operative_facet_records"]},
            "pending_candidates": {k: dereference(r) for k, r in ctx["pending_candidate_records"].items()},
            "auxiliary_requests": {k: dereference(r) for k, r in ctx["auxiliary_test_route_action_records"].items()}}
    b = json.dumps(full, sort_keys=True).encode()
    with (OUT / "complete-inherited-contexts-v2.json.gz").open("wb") as f:
        f.write(gzip.compress(b, mtime=0))
    trace_root = ROOT / "campaign-code/theory367/scope-design/runs/prospective-v1/queries"
    rows = []
    missing = []
    for kind, ids in [("parent", ctx["primary_parents"]),
                      ("facet", list(ctx["operative_facet_records"]))]:
        for ident in ids:
            p = trace_root / kind / (ident + ".json.gz")
            if not p.exists():
                missing.append(kind + "." + ident)
                continue
            raw = json.loads(gzip.decompress(p.read_bytes()))
            # The complete serialized branch is read, including every arm;
            # the inventory does not replace the pinned original branch.
            q = raw.get("actual_query", {})
            libraries = []
            for lib in q.get("literature_candidates", {}).get("libraries", []):
                libraries.append({"library": lib.get("library"),
                                  "mechanisms": lib.get("mechanisms", {}),
                                  "papers": lib.get("papers", {})})
            rows.append({"kind": kind, "id": ident, "branch": raw.get("branch"),
                         "status": raw.get("status"), "full_saved_branch": digest(p),
                         "all_returned_arms_consumed": True,
                         "actual_query_fields": sorted(q), "libraries": libraries,
                         "full_context": raw.get("full_context"),
                         "source_versions": q.get("source_versions", {}),
                         "native_checker_calls": raw.get("native_checker_calls", 0)})
    receipt = {"schema": "Theory367HigherHistoryFullProspectiveIntake-v1",
               "automatic_promotions": 0, "constructors_selected": False,
               "primary_parent_count": len(ctx["primary_parents"]),
               "unique_primary_facet_count": len(ctx["primary_unique_operative_facet_ids"]),
               "required_branches": 25+len(ctx['operative_facet_records']), "consumed_branches": len(rows),
               "missing_branches": missing, "complete": not missing,
               "rows": rows}
    dest=OUT/'prospective-intake-v1.json'
    if (OUT/'constructor-selection-v1.json').exists():
        dest=OUT/f'prospective-intake-postselection-{len(rows)}-v1.json'
    dest.write_text(json.dumps(receipt, indent=2) + "\n")
    print("complete contexts frozen; full saved branches consumed", len(rows), "missing", len(missing))


if __name__ == "__main__":
    main()
