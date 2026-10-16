#!/usr/bin/env python3
"""Explicit root-reviewed prepare/install command; no implicit ledger migration."""
from hashlib import sha256
from pathlib import Path
import argparse
import json

from segmented_ledger_v1 import (ALIAS, DIRECTORY, InstallPlan, LedgerSnapshot,
    atomic_write, contained, decode, encode, install, need, pin_bytes,
    prepare_rollover, root_lock)

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
IMPLEMENTATIONS = ('segmented_ledger_v1.py', 'research_commitments_segmented_v1.py',
                   'compact_segment_suffix_v1.py', 'rollover_command_v1.py')


def exact_pin(path):
    return pin_bytes(path, contained(ROOT,path).read_bytes())


def implementation_pins():
    return [exact_pin(str((HERE/name).relative_to(ROOT))) for name in IMPLEMENTATIONS]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command',choices=('prepare','install'))
    parser.add_argument('--proposal',required=True,help='Immutable proposal path inside repository')
    parser.add_argument('--admission',help='Exact root-admission JSON path inside repository; required to install')
    args=parser.parse_args()
    if args.command=='prepare':
        plan=prepare_rollover(ROOT)
        proposal=dict(schema='Theory424LedgerRolloverProposal-v1',legacy=plan.snapshot.manifest['segments'][0],
                      manifest=plan.snapshot.manifest,manifest_ref=plan.manifest_ref,
                      implementations=implementation_pins(),automatic_promotions=0,
                      source_research_novelty_credit=0)
        raw=encode(proposal)
        plan.snapshot.finish()
        atomic_write(ROOT,args.proposal,raw,immutable=True)
        print(json.dumps(dict(status='PREPARED-ONLY',proposal=pin_bytes(args.proposal,raw),
                              manifest=plan.manifest_ref,legacy_unchanged=True,automatic_promotions=0)))
        return
    need(args.admission is not None,'Explicit root admission is required for install')
    proposal_raw=contained(ROOT,args.proposal).read_bytes()
    proposal=decode(proposal_raw)
    admission=decode(contained(ROOT,args.admission).read_bytes())
    need(admission.get('schema')=='Theory424SegmentedLedgerRootAdmission-v1' and
         admission.get('adjudicated_by')=='root' and admission.get('root_adjudicated') is True and
         type(admission.get('automatic_promotions')) is int and admission['automatic_promotions']==0,
         'Missing exact root migration admission')
    need(admission.get('proposal')==pin_bytes(args.proposal,proposal_raw) and
         admission.get('implementations')==implementation_pins()==proposal.get('implementations'),
         'Root admission does not pin this proposal and implementation')
    reviews=admission.get('reviews')
    need(type(reviews) is list and reviews,'Independent migration review required')
    for ref in reviews:
        need(exact_pin(ref['path'])==ref,'Changed independent migration review')
    need(proposal.get('schema')=='Theory424LedgerRolloverProposal-v1' and
         type(proposal.get('automatic_promotions')) is int and proposal['automatic_promotions']==0,
         'Invalid migration proposal')
    manifest=proposal['manifest'];ref=proposal['manifest_ref'];raw=encode(manifest)
    need(ref==pin_bytes(f'{DIRECTORY}/manifest-v000001.json',raw) and
         manifest['version']==1 and manifest['segments']==[proposal['legacy']],
         'Rollover proposal must preserve precisely one existing legacy segment')
    outputs={ref['path']:raw}
    snapshot=LedgerSnapshot(ROOT,ref,overlay=outputs)
    alias=encode(dict(schema='ResearchCommitmentSegmentPointer-v1',manifest=ref,automatic_promotions=0))
    plan=InstallPlan(ROOT,None,None,outputs,ref,alias,snapshot)
    with root_lock(ROOT) as lock:
        result=install(plan,lock)
    result.update(legacy_unchanged=True,current_checker_route_changed=False)
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
