"""Re-execute the frozen blind selectors after explicit policy-view repair."""
from pathlib import Path
from hashlib import sha256
import importlib
import json
import os
import sys
import time

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "apoly"))
OUT = Path(os.environ["THEORY378_BLIND_REPAIR_OUTPUT"])
questions = json.loads((ROOT / "campaign-code/theory378/blind/question-manifest-v1.json").read_text())
probes = [p for p in questions["probes"] if p["mode"] == "native-interface-visibility-empty-given"]
config = json.loads((ROOT / "theory377-search-current-v1.json").read_text())
module = importlib.import_module(config["backend"])
start = time.monotonic()
receipts = []
owner = module.AtlasObjectBoundSearch(given=[], use_catalogue=False, config=config["data"])
try:
    for probe in probes:
        output = owner.interfaces(probe["obligation"]["expected_type"], 16)
        receipt = dict(probe_id=probe["id"], result=output,
                       actual_elapsed_seconds=time.monotonic()-start,
                       automatic_promotions=0, interpretation="Exact supplied-input interface visibility only")
        path = OUT / (probe["id"] + ".json")
        path.open("x").write(json.dumps(receipt, indent=2, sort_keys=True) + "\n")
        raw = path.read_bytes()
        receipts.append(dict(path=str(path), bytes=len(raw), sha256=sha256(raw).hexdigest()))
        print(probe["id"], "completed", flush=True)
    owner.verify()
finally:
    owner.close()
(OUT / "receipt-v1.json").open("x").write(json.dumps(dict(
    schema="Theory378FrozenBlindNativeRepairReplay-v1", selectors=len(receipts),
    receipts=receipts, elapsed_seconds=time.monotonic()-start, automatic_promotions=0,
    original_failure_preserved=True, historical_verifiers_unmodified=True,
    new_mathematical_inputs_exposed=False, native_checker_calls=0,
    interpretation="Replay of previously frozen blind questions in the explicit historical-policy view."),
    indent=2, sort_keys=True) + "\n")
