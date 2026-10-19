#!/usr/bin/env python3
"""Root invocation only, after reviewed admission: exact three-event append.

Does not publish frontier/scope pointers or mark research executed. The admission
must pin the exact proposal, helper and gate, preventing a review-before-edit race.
"""
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from detour_gate_v1 import check, read_pin, load_canonical
from segmented_ledger_v1 import LedgerSnapshot, prepare_append, install, root_lock, need, pin_bytes


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--admission', required=True)
    args = p.parse_args()
    admission = json.loads((ROOT / args.admission).read_bytes())
    need(admission['adjudicated_by'] == 'root' and admission['approved'] is True and
         admission['automatic_promotions'] == 0, 'Root opening admission required')
    for key, name in [('proposal', 'opening-proposal-v1.json'), ('gate', 'detour_gate_v1.py'),
                      ('install_helper', 'install_opening_v1.py')]:
        expected = str((HERE / name).relative_to(ROOT))
        need(admission[key]['path'] == expected, 'Admission names wrong artifact')
        read_pin(ROOT, admission[key])
    need(admission.get('independent_review'), 'Independent gate review required')
    for ref in admission['independent_review']:
        read_pin(ROOT, ref)
    proposal = json.loads(read_pin(ROOT, admission['proposal']))
    scope = json.loads(read_pin(ROOT, proposal['execution_scope']))
    suffix = read_pin(ROOT, scope['registration_suffix'])
    with root_lock(ROOT) as lock:
        baseline = LedgerSnapshot(ROOT, proposal['baseline_manifest'])
        plan = prepare_append(baseline, suffix)
        need(plan.manifest_ref == proposal['proposed_manifest'], 'Proposal/append mismatch')
        canonical, cache_module, _ = load_canonical()
        cache = cache_module.EvidenceCache(canonical)
        with cache.installed():
            receipt = check(ROOT, scope, plan.snapshot, 'opening', canonical=canonical)
            cache.finish()
        result = install(plan, lock)
    print(json.dumps(dict(installation=result, opening_gate=receipt,
                         scope_pointer_updated=False, mathematical_execution_credit=0), indent=2))


if __name__ == '__main__':
    main()
