#!/usr/bin/env python3
"""Stage immutable v2 metadata after actual configured-v1 review; never install."""
from copy import deepcopy
from hashlib import sha256
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CONFIG1 = "theory441-search-current-v1.json"
CONFIG2 = "theory441-search-current-v2.json"
MANUAL1 = "theory441-search-manual-v1.md"
MANUAL2 = "theory441-search-manual-v2.md"
PENDING = ("Publication leaves final441 configured execution pending until its actual\n"
           "independent runtime receipt is installed. Engineering probes using inherited\n"
           "records do not establish new441 mathematical or public runtime authority.")
ALLOWED = {"schema", "documentation_revision", "immutable_configuration", "immutable_manual",
           "manual", "previous_documentation_configuration", "current_runtime_validation",
           "current_configuration_verification_pending", "status", "runtime_overlay_command"}


def need(value, message):
    if not value:
        raise ValueError(message)


def path(name):
    p = Path(name)
    target = ROOT / p
    need(not p.is_absolute() and ".." not in p.parts and target.resolve() == target,
         "Contained nonsymlink path required")
    return target


def content_pin(name, data):
    return {"path": name, "bytes": len(data), "sha256": sha256(data).hexdigest()}


def pin(name):
    return content_pin(name, path(name).read_bytes())


def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True, allow_nan=False) + "\n").encode()


def build(config, manual, review, review_ref, config_ref, manual_ref):
    need(review.get("status", "").startswith("PASS") and type(review.get("automatic_promotions")) is int
         and review["automatic_promotions"] == 0, "Actual configured runtime review must pass")
    need(review.get("configuration") == config_ref and review.get("manual") == manual_ref,
         "Configured review must bind exact installed v1 configuration and manual")
    need(config.get("schema") == "Theory441CurrentSearch-v1" and
         config.get("immutable_configuration") == CONFIG1 and config.get("immutable_manual") == MANUAL1 and
         config.get("manual") == MANUAL1, "Installed immutable441v1 metadata required")
    need(type(config.get("automatic_promotions")) is int and config["automatic_promotions"] == 0,
         "Automatic promotions must remain integer zero")
    need(config.get("current_configuration_verification_pending") is True and
         config.get("current_runtime_validation") is None, "Unexpected v1 verification state")
    need(manual.count(PENDING) == 1, "Exact pending-execution paragraph required")
    need(config["runtime_overlay_command"].count(CONFIG1) == 1, "Exact v1 overlay command required")
    final = deepcopy(config)
    final.update(schema="Theory441CurrentSearch-v2", documentation_revision="theory441-v2",
                 immutable_configuration=CONFIG2, immutable_manual=MANUAL2, manual=MANUAL2,
                 previous_documentation_configuration=config_ref, current_runtime_validation=review_ref,
                 current_configuration_verification_pending=False,
                 status="Theory441 scoped mathematics with actual configured-v1 runtime review; final-v2 routing and campaign closure are separately recorded.",
                 runtime_overlay_command=config["runtime_overlay_command"].replace(CONFIG1, CONFIG2))
    changed = {key for key in set(config) | set(final) if config.get(key) != final.get(key)}
    need(changed <= ALLOWED, "Unexpected runtime or mathematical input change")
    need({k: v for k, v in final.items() if k not in ALLOWED} ==
         {k: v for k, v in config.items() if k not in ALLOWED}, "Non-documentation inputs changed")
    note = ("Actual Theory441 v1 configured execution passed independent review, pinned at\n"
            f"`{review_ref['path']}` (SHA-256 `{review_ref['sha256']}`).\n"
            "Final v2 preserves every native, Source, written and service input from v1.\n"
            "It changes documentation paths and records that actual v1 verification.\n"
            "Final v2 routing is checked separately before current aliases are activated;\n"
            "the v1 receipt is not relabeled as a v2 execution receipt.")
    final_manual = manual.replace(CONFIG1, CONFIG2).replace(PENDING, note)
    return final, final_manual, sorted(changed)


def stage(review_path):
    inputs = {name: pin(name) for name in [CONFIG1, MANUAL1, review_path]}
    config = json.loads(path(CONFIG1).read_bytes())
    review = json.loads(path(review_path).read_bytes())
    final, manual, changed = build(config, path(MANUAL1).read_text(), review,
                                  inputs[review_path], inputs[CONFIG1], inputs[MANUAL1])
    outputs = {CONFIG2: encode(final), MANUAL2: manual.encode()}
    directory = HERE / "final-config-v2"
    # Check all destination and staging conflicts before writing anything.
    for name, data in outputs.items():
        for target in [path(name), directory / name]:
            need(not target.exists() or target.read_bytes() == data, "Immutable v2 conflict: " + str(target))
    rows = []
    for name, data in outputs.items():
        target = directory / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            target.write_bytes(data)
        rows.append({"destination": name, "staged": pin(str(target.relative_to(ROOT))),
                     "expected": content_pin(name, data), "mutable": False})
    need(all(pin(name) == ref for name, ref in inputs.items()), "Input changed during finalization")
    report = {"schema": "Theory441FinalConfigurationStage-v1", "status": "STAGED-VERIFIED-V1-METADATA-V2",
              "implementation": pin(str(Path(__file__).relative_to(ROOT))), "input_pins": list(inputs.values()),
              "configured_v1_review": inputs[review_path], "configuration": content_pin(CONFIG2, outputs[CONFIG2]),
              "manual": content_pin(MANUAL2, outputs[MANUAL2]), "outputs": rows,
              "changed_configuration_keys": changed, "native_source_written_service_inputs_unchanged": True,
              "final_v2_execution_review_pending": True, "aliases_activated": False, "installed": False,
              "automatic_promotions": 0}
    target = directory / "stage-manifest.json"
    data = encode(report)
    need(not target.exists() or target.read_bytes() == data, "Immutable stage manifest conflict")
    if not target.exists():
        target.write_bytes(data)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--review", required=True)
    args = parser.parse_args()
    try:
        print(json.dumps(stage(args.review), indent=2, sort_keys=True))
    except (ValueError, KeyError, TypeError, OSError) as error:
        parser.exit(2, str(error) + "\n")
