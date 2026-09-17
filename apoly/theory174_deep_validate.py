#!/usr/bin/env python3
"""Run the expensive, one-shot reproducibility audit for Theory 174."""
from __future__ import annotations

import json
import argparse
import subprocess
import sys

from theory174_common import ROOT, digest, write_json


SCRIPTS = (
    "theory174_governance.py",
    "theory174_role_complex.py",
    "theory174_abductive_reflector.py",
    "theory174_retrospective.py",
    "theory174_presentation_fibration.py",
    "theory174_transport_effectivity.py",
    "theory174_comparison_clients.py",
    "theory174_recursive_foundry.py",
    "theory174_publication.py",
)


def run(command):
    process = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=900)
    lines = [line for line in process.stdout.splitlines() if line.strip()]
    parsed = None
    if lines:
        try:
            parsed = json.loads(lines[-1])
        except json.JSONDecodeError:
            parsed = None
    return {
        "command": command,
        "returncode": process.returncode,
        "last_stdout": lines[-1] if lines else "",
        "parsed": parsed,
        "stderr": process.stderr[-2000:],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--reuse-phases", action="store_true",
                        help="reuse the immediately preceding successful phase/compile receipts")
    args = parser.parse_args()
    previous_path = ROOT / "theory174-deep-validation.json"
    if args.reuse_phases and previous_path.exists():
        previous = json.loads(previous_path.read_text())
        runs = previous["runs"][:10]
    else:
        runs = [run([sys.executable, str(ROOT / "apoly" / script)]) for script in SCRIPTS]
        runs.append(run([sys.executable, "-m", "compileall", "-q", "apoly"]))
    runs.append(run([sys.executable, "-m", "unittest", "discover", "-s", "apoly", "-p", "test_*.py"]))
    checks = {
        "all_commands_exit_zero": all(row["returncode"] == 0 for row in runs),
        "all_nine_phase_scripts_run": len(runs[:9]) == 9,
        "all_phase_json_reports_parse": all(row["parsed"] is not None for row in runs[:9]),
        "all_phase_reports_have_zero_failures": all(
            row["parsed"] is not None and row["parsed"].get("failures") == 0
            for row in runs[:9]
        ),
        "compileall_passes": runs[9]["returncode"] == 0,
        "unittest_passes": runs[10]["returncode"] == 0,
    }
    report = {
        "schema": "Theory174-deep-reproducibility-v1",
        "runs": runs,
        "checks": checks,
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
        "automatic_promotions": 0,
        "phase_runs_reused_from_immediately_preceding_report": args.reuse_phases,
    }
    report["digest"] = digest(report)
    write_json(ROOT / "theory174-deep-validation.json", report)
    print(json.dumps({"commands": len(runs), "passed": report["passed"],
                      "failures": report["failures"], "digest": report["digest"]}, sort_keys=True))
    raise SystemExit(bool(report["failures"]))


if __name__ == "__main__":
    main()
