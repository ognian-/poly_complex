"""Materialize the 208 prospectively frozen main-reader calibration inputs.

This is not a review or adjudication of these records; it joins already frozen
payloads and strict-check excerpts for the main integrator's independent read.
"""
import argparse
import gzip
import json
import theory265_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST, RECORDS, CHECKS
from theory257_adjudication import ROOT, file_sha, install, json_data

def run(write=False):
    manifest=json.loads((ROOT/MANIFEST).read_text());ids=manifest['calibration_ids']
    assert len(ids)==len(set(ids))==208
    rows={r['record_id']:r for r in selected()}
    checks={r['record_id']:r for r in (json.loads(line) for line in gzip.decompress((ROOT/CHECKS).read_bytes()).decode().splitlines()) if r['record_id'] in ids}
    out=[{'record_id':rid,'selected_record':rows[rid],'strict_source_predicate':checks.get(rid),'main_review_status':'not adjudicated by this materializer'} for rid in ids]
    packet={'schema':'Theory265MainCalibrationInputs-v1','baseline_commit':BASELINE,'allocated':208,'calibration_ids':ids,'records':out,'input_pins':{p:file_sha(ROOT/p) for p in (MANIFEST,RECORDS,CHECKS)},'code_sha256':file_sha(ROOT/'apoly/theory265_bulk_calibration.py'),'main_adjudication_status':'pending','automatic_promotions':0,'mathematical_claims_verified':0}
    if write:install('theory265-bulk-calibration-inputs.json',json_data(packet))
    print(json.dumps({'allocated':208,'strict_check_excerpts':len(checks),'not_strict_check_ids':[rid for rid in ids if rid not in checks],'main_adjudication_status':'pending'},indent=2));return packet

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');run(parser.parse_args().write)
