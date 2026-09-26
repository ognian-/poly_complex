"""Post-panel bounded cost theorem check and receipt summary; write-once evidence."""
from dataclasses import asdict
import json
from pathlib import Path
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as old
import theory280_ac as new
import test_theory270_ac_independent as independent

ROOT = Path(__file__).resolve().parents[1]


def main():
    evidence = json.loads((ROOT/"theory280-ac.json").read_text())
    record = {"schema": "Theory280ACSupplement-v1", "prospective_panel_unchanged": True,
              "scope": "post-panel exact explicit-family costs for m=2,...,10; no tuning",
              "pins": {p: old.sha(ROOT/p) for p in ("theory280-ac.json", "theory280-ac-proof.md",
                       "apoly/theory280_ac.py", "apoly/theory280_ac_supplement.py")},
              "automatic_promotions": 0, "family": []}
    total = audited = 0
    for m in range(2, 11):
        source = ((1, 2)*m+(2,), (1, 2)*(m+1)+(2,))
        beta, gamma = new.coordinates((2,))
        moved = tuple(new.substitute(w, gamma) for w in source)
        data = old.recognize(moved)
        path, phases = new.streaming_schedule(moved, data)
        lifted, _ = new.lift_schedule(path, phases, beta, (2,))
        proposal = {"selected": {"basis_path": (2,), "native_path": lifted,
                                  "predicted_exact_atoms": len(lifted)}}
        with patch.object(ac, "apply", wraps=ac.apply) as counted:
            outcome = new.execute(source, proposal)
        total += counted.call_count
        assert counted.call_count == outcome["native_calls_total"]
        assert outcome["status"] == "found"
        certificate = outcome["certificate"]
        predicted = (3*m+8, 4*m+4, 5*m*m+16*m+30)
        assert tuple(certificate[k] for k in ("atomic_length", "peak_total_length", "work")) == predicted
        with patch.object(independent, "independent_step", wraps=independent.independent_step) as counted:
            audit = old.audit(source, outcome)
        audited += counted.call_count
        record["family"].append({"m": m, "predicted_cost": predicted, "result": outcome, "audit": audit})
    record["author_native_calls"] = total
    record["independent_native_calls"] = audited
    summary = []
    for row in evidence["cases"]:
        summary.append({"id": row["id"], "source": row["source"],
            "arms": {a: {"status": r["status"], "calls": r["native_calls_total"],
                           "decision": r.get("policy_decision"),
                           "cost": tuple(r["certificate"][k] for k in ("atomic_length", "peak_total_length", "work")) if r["certificate"] else None,
                           "basis": r.get("proposal", {}).get("selected", {}).get("basis_path") if r.get("proposal", {}).get("selected") else None}
                     for a, r in row["arms"].items()}})
    record["panel_summary"] = summary
    old.install(ROOT/"theory280-ac-supplement.json", record)
    print(json.dumps({"tests": evidence["tests"], "totals": evidence["totals"],
                      "elapsed_seconds": evidence["elapsed_seconds"],
                      "supplement_calls": (total, audited), "cases": summary}, indent=2))


if __name__ == "__main__":
    main()
