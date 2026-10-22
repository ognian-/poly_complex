"""Exercise the callable comparison service and its arithmetic/authority guards.

Default writes no files. --write-receipts freezes local JSON receipts; run only
for a new package revision. Subprocess checks include documented exit status.
"""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write-receipts", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    expected = json.loads((root/"requests/expected-v1.json").read_text())
    rows = []
    for name, wanted in expected.items():
        request = root/"requests"/(name+".json")
        process = subprocess.run([sys.executable, str(root/"prior_art_check_v1.py"),
                                  "--input", str(request)], text=True,
                                 capture_output=True, timeout=10)
        receipt = json.loads(process.stdout)
        assert receipt["status"] == wanted["status"], (name, receipt)
        assert receipt.get("guard") == wanted["guard"], (name, receipt)
        assert process.returncode == (0 if wanted["status"] == "accepted" else 2), name
        assert type(receipt["automatic_promotions"]) is int and receipt["automatic_promotions"] == 0
        if name == "positive":
            # Independent fixed target values from the paper's a=2 model.
            assert receipt["cardona_quer"]["j_actual"] == "-3472875/4"
            assert receipt["cardona_quer"]["other_branch_j"] == "10125/64"
            assert receipt["hoshi_miyake"]["coefficients_ascending"] == [
                "145604", "20196", "1089", "612", "66", "0", "1"]
        if name == "changed":
            assert receipt["cardona_quer"]["j_actual"] == "-6847995/64"
            assert receipt["marks"]["P"] == ["0", "16/5"]
            assert receipt["hoshi_miyake"]["coefficient_residual"] == ["0"]*7
        if args.write_receipts:
            (root/"receipts"/(name+".json")).write_text(
                json.dumps(receipt, indent=2, sort_keys=True)+"\n")
        rows.append({"case": name, "status": receipt["status"], "guard": receipt.get("guard"),
                     "exit_code": process.returncode,
                     "request_sha256": hashlib.sha256(request.read_bytes()).hexdigest()})
    output = {"schema": "Theory442K3PriorArtValidation-v1", "cases": rows,
              "passed": len(rows), "failed": 0, "automatic_promotions": 0,
              "independent_mathematical_families": 1,
              "scope": "Changed inputs and adversarial guards of one comparison family; not independent discoveries"}
    print(json.dumps(output, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
