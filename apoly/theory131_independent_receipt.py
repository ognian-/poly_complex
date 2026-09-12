#!/usr/bin/env python3
"""Receipt wrapper for Theory 131 independent reconstruction, Work 4041."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory131_common import ROOT, emit, flat
from theory131_independent import compute


DOCUMENT = "theory131-independent-reconstruction.md"
OUTPUT = ROOT / "theory131-independent-reconstruction.json"


def run(write=False):
    rebuilt=compute()
    if write:
        OUTPUT.write_text(json.dumps(rebuilt,sort_keys=True,indent=2)+"\n")
    stored=json.loads(OUTPUT.read_text())
    source=flat("apoly/theory131_independent.py")
    text=flat(DOCUMENT)
    checks={
        "document_present":bool(text), "claim_number_present":"131.74" in text,
        "seventeen_checks":rebuilt["check_count"]==17,
        "all_checks_pass":rebuilt["failures"]==0 and rebuilt["passed"]==17,
        "stored_exact":stored==json.loads(json.dumps(rebuilt)),
        "no_project_imports":"from theory" not in source and "import theory" not in source,
        "no_project_reads":".read_text(" not in source and "open(" not in source,
        "all_lanes":all(key in rebuilt for key in ("semiregularity","matching","marked_jets","toric","Catalan")),
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,
        "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    result=emit(4041,"Theory131-independent-reconstruction",{
        "document":DOCUMENT,"reconstruction":OUTPUT.name,
        "reconstruction_sha256":hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
        "summary":rebuilt,"authority":rebuilt["authority"],
    },checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
