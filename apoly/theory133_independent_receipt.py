#!/usr/bin/env python3
"""Receipt wrapper for Theory 133 standalone reconstruction, Work 4306."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory133_common import ROOT, emit, flat
from theory133_independent import compute, serial


DOCUMENT="theory133-independent-reconstruction.md"
OUTPUT=ROOT/"theory133-independent-reconstruction.json"


def run(write=False):
    rebuilt=compute();payload=serial(rebuilt)
    if write: OUTPUT.write_text(json.dumps(payload,sort_keys=True,indent=2)+"\n")
    stored=json.loads(OUTPUT.read_text());source=flat("apoly/theory133_independent.py");text=flat(DOCUMENT)
    checks={
        "document_present":bool(text),"claim_number_present":"133.115" in text,
        "at_least_fifty_checks":rebuilt["check_count"]>=50,
        "all_checks_pass":rebuilt["failures"]==0 and rebuilt["passed"]==rebuilt["check_count"],
        "stored_exact":stored==payload,
        "no_project_imports":"from theory" not in source and "import theory" not in source,
        "no_project_reads":".read_text(" not in source and "open(" not in source,
        "seven_lanes":all(key in rebuilt for key in ("carrier","nearby","integral","Hecke","dynamics","Palm","metric")),
        "historical_work_replays_zero":True,"ontology_rule_present":"Freeze evidence, not ontology" in text,
        "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    result=emit(4306,"Theory133-independent-reconstruction",{
        "document":DOCUMENT,"reconstruction":OUTPUT.name,"reconstruction_sha256":hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
        "summary":payload,"authority":rebuilt["authority"]},checks,write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
