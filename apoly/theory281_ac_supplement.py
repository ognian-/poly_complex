"""Post-panel full-box archives for the two declared hostile cap controls.

This checks reuse of actual retained tradeoffs; it does not retune the panel.
The write-once local freeze is installed before any native execution.
"""
from dataclasses import asdict
import json
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as cyclic
import theory281_ac as new
import test_theory270_ac_independent as independent


def run():
    rows = [c for c in json.loads(new.DESIGN.read_text())["cases"] if c["stratum"] == "historical-hostile-cost"]
    plan = {"schema": "Theory281ACArchiveSupplementDesign-v1", "timing": "post-panel; no policy changes",
            "cases": rows, "construction_limits": asdict(new.LIMITS), "allowance": new.ALLOWANCE,
            "purpose": "retain actual incomparable fully paid routes, then tighten the resource box without more transitions",
            "pins": {p: cyclic.sha(new.ROOT/p) for p in (
                "theory281-ac-design.json", "theory281-ac.json", "apoly/theory281_ac.py",
                "apoly/theory281_ac_supplement.py")}, "automatic_promotions": 0}
    design_path = new.ROOT/"theory281-ac-supplement-design.json"
    cyclic.install(design_path, plan)
    record = {"schema": "Theory281ACArchiveSupplement-v1", "cases": [], "status": "started",
              "design_sha256": cyclic.sha(design_path), "automatic_promotions": 0}
    try:
        for row in rows:
            source = tuple(tuple(w) for w in row["source"])
            with patch.object(ac, "apply", wraps=ac.apply) as calls:
                result = new.portfolio(source)
            assert calls.call_count == result["native_calls_total"]
            with patch.object(independent, "independent_step", wraps=independent.independent_step) as audits:
                checked = new.audit_all(source, result)
            tight = ac.Limits(**row["limits"])
            selected = new.choose(result["pareto_certificates"], tight)
            assert selected is not None
            all_complete = [p["outcome"]["certificate"] for p in result["attempts"] if p["outcome"]["certificate"]]
            assert selected == new.choose(all_complete, tight)
            record["cases"].append({**row, "full_box_result": result, "tight_selection": selected,
                "audits": checked, "author_native_calls": calls.call_count,
                "independent_native_calls": audits.call_count})
        record.update(status="completed", author_native_calls=sum(r["author_native_calls"] for r in record["cases"]),
                      independent_native_calls=sum(r["independent_native_calls"] for r in record["cases"]))
    except Exception as error:
        record.update(status="failed", failure={"class": type(error).__name__, "message": str(error)})
        raise
    finally:
        cyclic.install(new.ROOT/"theory281-ac-supplement.json", record)
    return {"author_native_calls": record["author_native_calls"],
            "independent_native_calls": record["independent_native_calls"],
            "cases": [{"id": r["id"], "archive_vectors": [new.vector(c) for c in r["full_box_result"]["pareto_certificates"]],
                       "tight_selected": new.vector(r["tight_selection"])} for r in record["cases"]]}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True))
