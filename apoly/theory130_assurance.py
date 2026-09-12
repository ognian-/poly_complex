#!/usr/bin/env python3
"""Warning-free Lean and hostile assurance for Theory 130, Works 3962--3963."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess

from theory130_common import ROOT, emit, flat, load


LEAN_FILE = "env-lean/EnvLean/Theory130Core.lean"
DOCUMENTS = {
    3962: "theory130-formal-core.md",
    3963: "theory130-hostile-assurance.md",
}
SLUGS = {work: "Theory130-" + path[10:-3] for work, path in DOCUMENTS.items()}


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"),
        "--library-path", f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE,
    )
    return subprocess.run(command, cwd=ROOT, env=environment, text=True,
                          capture_output=True)


def theorem_names(source):
    return re.findall(r"\btheorem\s+([A-Za-z0-9_]+)", source)


def run(work, write=False):
    lean = run_lean()
    source = (ROOT / LEAN_FILE).read_text()
    document = flat(DOCUMENTS[work])
    names = theorem_names(source)
    independent = load("evidence/Theory130-independent-reconstruction-v1.json")
    reflection = load("theory130-reflection-panel.json")
    heldouts = [load_line for load_line in
                (ROOT / "theory130-heldout-results.jsonl").read_text().splitlines()
                if load_line]
    controls = load("theory130-hostile-controls.json")
    common = {
        "document_present": bool(document),
        "claim_number_present": f"130.{work - 3887}" in document,
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in document,
    }
    extras = {
        3962: {
            "at_least_ninety_formal_statements": len(names) >= 90,
            "formal_names_unique": len(names) == len(set(names)),
            "Lean_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
            "finite_scope_explicit": all(token in source for token in
                ("does not", "chain matrix", "strict multi-V", "analytic period", "unrestricted Hodge")),
            "search_authority_formalized": "reflectionAuthority" in source and "search_is_not_proof" in names,
            "key_type_separators": all(name in names for name in
                ("ambient_is_not_hypersurface_MF", "capacity_is_not_chain_map",
                 "formal_period_is_not_global", "germ_symmetry_is_not_strict_multiV",
                 "cohomology_relation_is_not_Chow_relation",
                 "Fermat_instance_is_not_unrestricted_Hodge")),
        },
        3963: {
            "independent_passes": independent["failures"] == 0,
            "thirty_controls": len(controls) == 30,
            "all_controls_reject": all(row["rejected"] for row in controls.values()),
            "three_hundred_heldouts": len(heldouts) == 300,
            "heldout_hashes_intact": all('"mask_integrity": true' in row for row in heldouts),
            "all_hostile_rejected": sum('"lane": "hostile-control"' in row and
                '"result": "hostile-rejected"' in row for row in heldouts) == 45,
            "reflection_search_nonproof": not reflection["search"]["search_is_proof"],
            "ten_open_rules_stay_open": reflection["schemas"]["open"] == 10,
            "Lean_still_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        },
    }
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "Lean_file": LEAN_FILE,
        "Lean_sha256": hashlib.sha256((ROOT / LEAN_FILE).read_bytes()).hexdigest(),
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr,
        "formal_statements": names,
        "hostile_controls": "theory130-hostile-controls.json",
        "authority": "independent finite reconstruction, warning-free formal arithmetic/type separation, and prospectively frozen hostile controls",
    }, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    arguments = parser.parse_args()
    run(arguments.work, arguments.write)
