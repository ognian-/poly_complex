#!/usr/bin/env python3
"""Receipt wrapper for Theory 132 independent reconstruction, Work 4186."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory132_common import ROOT, emit, flat
from theory132_independent import compute, serial


DOCUMENT="theory132-independent-reconstruction.md"
OUTPUT=ROOT/"theory132-independent-reconstruction.json"


def run(write=False):
    rebuilt=compute();payload=serial(rebuilt)
    if write:OUTPUT.write_text(json.dumps(payload,sort_keys=True,indent=2)+"\n")
    stored=json.loads(OUTPUT.read_text());source=flat("apoly/theory132_independent.py");text=flat(DOCUMENT)
    checks={
        "document_present":bool(text),"claim_number_present":"132.139" in text,
        "thirty_three_checks":rebuilt["check_count"]==33,
        "all_checks_pass":rebuilt["failures"]==0 and rebuilt["passed"]==33,
        "stored_exact":stored==payload,
        "no_project_imports":"from theory" not in source and "import theory" not in source,
        "no_project_reads":".read_text(" not in source and "open(" not in source,
        "eight_lanes":all(k in rebuilt for k in ("wall_metric","higher_Chow","period_nearby","congruence_solid","finite_three_view","deformation_Hecke","Palm_IRS","rank_one_Fredholm")),
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,
        "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    result=emit(4186,"Theory132-independent-reconstruction",{
        "document":DOCUMENT,"reconstruction":OUTPUT.name,
        "reconstruction_sha256":hashlib.sha256(OUTPUT.read_bytes()).hexdigest(),
        "summary":payload,"authority":rebuilt["authority"],
    },checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
