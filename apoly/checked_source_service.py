"""Discover and invoke explicitly admitted finite source-mechanism checkers.

This service executes bounded checked instances on supplied JSON receivers.
It does not construct missing geometric data or mutate/promote the atlas.
The registry and its admission are selected by the maintained configuration.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode()


def read_pin(ref):
    if type(ref) is not dict or type(ref.get("path")) is not str:
        raise ValueError("Explicit contained evidence pin required")
    name = Path(ref["path"])
    path = (ROOT / name).resolve()
    if name.is_absolute() or not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError("Service evidence must be contained in repository")
    data = path.read_bytes()
    if (type(ref.get("bytes")) is not int or len(data) != ref["bytes"]
            or sha256(data).hexdigest() != ref.get("sha256")):
        raise ValueError("Changed checked-service evidence: " + ref["path"])
    return data


def load(config):
    raw = Path(config).read_bytes()
    configuration = json.loads(raw)
    spec = configuration["checked_source_services"]
    manifest = json.loads(read_pin(spec["manifest"]))
    admission = json.loads(read_pin(spec["admission"]))
    if (manifest.get("schema") != "CheckedSourceServiceRegistry-v1"
            or admission.get("schema") != "CheckedSourceServiceAdmission-v1"
            or admission.get("adjudicated_by") != "root"
            or admission.get("status") != "ADMITTED-CHECKED-INSTANCES"
            or any(type(x.get("automatic_promotions")) is not int
                   or x["automatic_promotions"] != 0 for x in (spec, manifest, admission))):
        raise ValueError("Explicit root checked-instance admission required")
    rows = manifest["services"]
    decisions = {x["id"]: x for x in admission["decisions"]}
    if len(decisions) != len(admission["decisions"]) or len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate checked service identity")
    if set(decisions) != {r["id"] for r in rows}:
        raise ValueError("Registry and admission differ")
    for row in rows:
        if (sha256(canonical(row)).hexdigest() != decisions[row["id"]]["record_sha256"]
                or row.get("capability") != "checked-instance"
                or row.get("native_source_port") is not False
                or type(row.get("automatic_promotions")) is not int
                or row["automatic_promotions"] != 0):
            raise ValueError("Service exceeds its admitted boundary")
        if (type(row.get("max_input_bytes")) is not int or not 1 <= row["max_input_bytes"] <= 10000000
                or type(row.get("timeout_seconds")) is not int or not 1 <= row["timeout_seconds"] <= 300
                or type(row.get("arguments")) is not list
                or any(type(x) is not str for x in row["arguments"])):
            raise ValueError("Invalid admitted service execution budget")
        for evidence in [row["implementation"], *row["evidence"], *row["dependencies"]]:
            read_pin(evidence)
    return rows, dict(path=str(Path(config).resolve()), sha256=sha256(raw).hexdigest()), spec


def execute(row, data):
    if type(data) is not dict or data.get("schema") != row["input_schema"]:
        raise ValueError("Wrong supplied receiver schema")
    encoded = canonical(data)
    if len(encoded) > row["max_input_bytes"]:
        raise ValueError("Supplied receiver exceeds byte budget")
    # Freeze the actual supplied bytes for the child; a concurrently modified
    # caller input cannot change the computation after this point.
    with tempfile.TemporaryDirectory(prefix="poly-checked-instance-") as directory:
        path = Path(directory) / "input.json"
        path.write_bytes(encoded)
        prefix = (["./campaign-code/theory361/run-python.sh"]
                  if row["environment"] == "sage" else [sys.executable])
        if row["environment"] not in ("sage", "python"):
            raise ValueError("Unknown admitted execution environment")
        arguments = [str(path) if item == "{input}" else item for item in row["arguments"]]
        if row["arguments"].count("{input}") != 1:
            raise ValueError("Exactly one literal input placeholder required")
        command = [*prefix, row["implementation"]["path"], *arguments]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True,
                                timeout=row["timeout_seconds"])
    try:
        value = json.loads(result.stdout)
    except json.JSONDecodeError:
        value = None
    if result.returncode == 0:
        if (type(value) is not dict or value.get("schema") != row["output_schema"]
                or type(value.get("automatic_promotions")) is not int
                or value["automatic_promotions"] != 0):
            raise ValueError("Checker did not return its admitted exact output schema")
    status = "checked" if result.returncode == 0 else (
        "guard-rejected" if result.returncode == 2 and type(value) is dict
        and value.get("status") in ("rejected", "GUARD_REJECTED", "guard-rejected") else "execution-failed")
    if status == "checked" and (str(value.get("status", "")).startswith("budget-stop")
                                or value.get("status") == "declared-count-overflow"):
        status = "checked-partial"
    return dict(schema="CheckedSourceServiceInvocation-v1", service=row["id"],
                supplied_input_sha256=sha256(encoded).hexdigest(),
                status=status,
                capability="checked-instance", output=value, stderr=result.stderr,
                child_returncode=result.returncode, automatic_promotions=0,
                atlas_mutated=False, native_source_port=False,
                geometry_or_unsupplied_receiver_inferred=False,
                invocation=[*prefix, row["implementation"]["path"],
                            *row["arguments"]]), result.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=str(ROOT / "search-current.json"))
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("list")
    p.add_argument("--query", default="")
    p = sub.add_parser("execute")
    p.add_argument("service")
    p.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        rows, config, spec = load(args.config)
        if args.command == "list":
            tokens = set(args.query.casefold().split())
            matches = [row for row in rows if all(t in canonical(row).decode().casefold() for t in tokens)]
            print(json.dumps(dict(schema="CheckedSourceServiceDiscovery-v1", configuration=config,
                                  matches=matches, automatic_promotions=0,
                                  execution_requires_literal_input=True), indent=2, sort_keys=True))
            return 0
        matches = [r for r in rows if r["id"] == args.service]
        if len(matches) != 1:
            raise ValueError("Unknown exact checked-service identity")
        data = Path(args.input).read_bytes()
        if len(data) > matches[0]["max_input_bytes"]:
            raise ValueError("Input byte budget")
        result, code = execute(matches[0], json.loads(data))
        rows_after, config_after, spec_after = load(args.config)
        if (rows_after, config_after, spec_after) != (rows, config, spec):
            raise ValueError("Service policy changed during execution")
        print(json.dumps(dict(result, configuration=config), indent=2, sort_keys=True))
        return code
    except subprocess.TimeoutExpired as error:
        print(json.dumps(dict(status="budget-stop", reason=str(error),
                              mathematical_obstruction_claimed=False,
                              automatic_promotions=0)), file=sys.stderr)
        return 3
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(json.dumps(dict(status="rejected", reason=str(error), automatic_promotions=0)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
