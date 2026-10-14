#!/usr/bin/env python3
"""Actual-input bad-draft rejection and corrected-draft in-memory admission."""
from pathlib import Path
from hashlib import sha256
import json,sys
ROOT=Path(__file__).resolve().parents[3];D='campaign-code/theory403/'
sys.path[:0]=[str(ROOT/D/'publication-engineering'),str(ROOT/D/'publication-prep')]
from assemble_authorized_inputs_v1 import Plan,prepare_continuity

def pin(path):
    raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
    rows=[]
    for version in (1,2):
        path=D+f'review-continuity/advisory-packet-v{version}.json'
        plan=Plan(continuity_inputs=path)
        try:prepare_continuity(plan)
        except ValueError as error:
            assert version==1 and 'Coverage global context indices differ:'in str(error),(version,str(error))
            rows.append(dict(input=pin(path),rejected=True,reason=str(error),planned_outputs=len(plan.outputs),installed_outputs=0))
        else:
            assert version==2,'Bad context-index draft passed'
            rows.append(dict(input=pin(path),passed=True,planned_outputs=len(plan.outputs),installed_outputs=0))
    out=dict(schema='Theory403IndependentGlobalContextAdmissionReview-v1',status='PASS-ADVISORY',
      automatic_promotions=0,implementation=pin(D+'publication-engineering/assemble_authorized_inputs_v1.py'),
      selected=pin(D+'root/selected-records-input-v1.json'),root_decisions=pin(D+'root/publication-decisions-v1.json'),
      cases=rows,scope='Actual immutable v1/v2 advisory inputs; in-memory prepare_continuity only, with no Plan.apply and no atlas, ledger, root artifact or alias mutation.')
    target=ROOT/D/'review-publication/global-context-preinstallation-review-v1.json'
    payload=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode()
    if target.exists():assert target.read_bytes()==payload
    else:target.write_bytes(payload)
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
