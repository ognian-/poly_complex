"""Child-only v2 wrapper selecting the exact current pure supplement-v5 API.

The pinned v1 integration implementation and historical outputs stay intact.
No new mathematics, receipt execution, Source/runtime imports or global writes.
"""
import argparse
import gzip
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[2]
MANIFEST = OWN / "late-halo-root-continuity-frozen-inputs-v2.json"


def implementation():
    frozen = json.loads(MANIFEST.read_bytes())
    ref = frozen["inputs"]["integration_implementation_v1"]
    code = (ROOT / ref["path"]).resolve()
    if code.parent != OWN or hashlib.sha256(code.read_bytes()).hexdigest() != ref["sha256"] or code.stat().st_size != ref["bytes"]:
        raise ValueError("Changed pinned v1 integration implementation")
    spec = importlib.util.spec_from_file_location("late_halo_integration_pinned_v1", code)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    result.MANIFEST = MANIFEST
    return result


def prepare(input_path, tag):
    pure = implementation()
    scope, report, frozen = pure.build(pure.read(input_path))
    report.update(draft_input=pure.pin(input_path), execution_helper=pure.pin(__file__),
                  integration_implementation=frozen["inputs"]["integration_implementation_v1"],
                  preferred_current_supplement_API=frozen["inputs"]["supplement_api"])
    scope_pin = pure.write_new(tag, "scope-UNADJUDICATED.json.gz", scope)
    templates = pure.feedback_templates(scope, scope_pin, frozen)
    template_pin = pure.write_new(tag, "receiver-preparation-UNADJUDICATED.json.gz", templates)
    report.update(scope_draft=scope_pin, substantive_receiver_preparation=template_pin)
    return pure.write_new(tag, "report-UNADJUDICATED.json", report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True)
    parser.add_argument("--tag", required=True)
    args = parser.parse_args()
    print(json.dumps(prepare(args.input, args.tag), sort_keys=True))
