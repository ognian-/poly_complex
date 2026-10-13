"""Strict pinned file adapter for the actual recorder-square transfer checker."""
from pathlib import Path
from hashlib import sha256
import argparse
import importlib.util
import json
import sys

ROOT=Path(__file__).resolve().parents[3]
FIXTURE='campaign-code/theory395/root/experiments/concurrent-attachment-transfer-v1.json'
FIXTURE_SHA256='97bfa6a043dee26bb33283f0e72ccd515a0a7d6e6f5e8e7741fbef9dea62383c'

def strict(raw):
    if len(raw)>4096:raise ValueError('Input byte budget 4096')
    def pairs(values):
        result={}
        for key,value in values:
            if key in result:raise ValueError('Duplicate JSON key: '+key)
            result[key]=value
        return result
    def constant(value):raise ValueError('Non-JSON numeric constant: '+value)
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=constant)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--input',required=True);args=ap.parse_args()
    try:
        payload=strict(Path(args.input).read_bytes())
        raw=(ROOT/FIXTURE).read_bytes()
        if len(raw)!=18812 or sha256(raw).hexdigest()!=FIXTURE_SHA256:raise ValueError('Actual recorder-square fixture changed')
        spec=importlib.util.spec_from_file_location('theory395_square_primary',ROOT/'campaign-code/theory395/root/concurrent_attachment_service_v1.py')
        primary=importlib.util.module_from_spec(spec);spec.loader.exec_module(primary)
        output=primary.execute(payload)
        if (ROOT/FIXTURE).read_bytes()!=raw:raise ValueError('Actual recorder-square fixture changed during execution')
        code=0
    except (OSError,ValueError,TypeError,KeyError,RecursionError) as error:
        output=dict(status='guard-rejected',reason=str(error),automatic_promotions=0);code=2
    print(json.dumps(output,indent=2,sort_keys=True,allow_nan=False))
    return code

if __name__=='__main__':raise SystemExit(main())
