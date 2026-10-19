#!/usr/bin/env python3
"""Root-only Theory435 opening installation with all dependency pins enforced.

This helper also verifies an already-installed exact opening. It does not open
successor campaigns, publish frontier pointers, or supply mathematical authority.
"""
from pathlib import Path
import argparse
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from detour_gate_v2 import check, read_pin, all_pins, load_canonical
from segmented_ledger_v1 import LedgerSnapshot, prepare_append, install, root_lock, need, contained, decode

REQUIRED_DEPENDENCIES = {
    'canonical_checker': 'apoly/research_commitments.py',
    'canonical_adapter': 'campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py',
    'segment_adapter': 'campaign-code/theory424/ledger-engineering/segmented_ledger_v1.py',
    'canonical_cache': 'campaign-code/theory397/commitment-checker-cache/research_commitments_cached_v2.py',
}


def validate_proposal_dependencies(root, proposal, overlay=None):
    dependencies = proposal.get('dependency_pins', {})
    need(REQUIRED_DEPENDENCIES.keys() <= dependencies.keys(), 'Missing required adapter dependency pins')
    for key, expected_path in REQUIRED_DEPENDENCIES.items():
        need(dependencies[key]['path'] == expected_path, 'Wrong declared dependency: ' + key)
        read_pin(root, dependencies[key])
    need(proposal['immutable_canonical_checker'] == dependencies['canonical_checker'] and
         proposal['canonical_adapter'] == dependencies['canonical_adapter'],
         'Conflicting proposal dependency pins')
    # Include every additional declared dependency and every other proposal pin.
    all_pins(root, proposal, overlay)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--admission', required=True)
    args = parser.parse_args()
    admission = decode(contained(ROOT, args.admission).read_bytes())
    need(admission['adjudicated_by'] == 'root' and admission['approved'] is True and
         type(admission['automatic_promotions']) is int and admission['automatic_promotions'] == 0,
         'Root opening admission required')
    for key, name in [('proposal', 'opening-proposal-v2.json'), ('gate', 'detour_gate_v2.py'),
                      ('install_helper', 'install_opening_v2.py')]:
        need(admission[key]['path'] == str((HERE / name).relative_to(ROOT)), 'Admission names wrong artifact')
        read_pin(ROOT, admission[key])
    need(admission.get('independent_review'), 'Independent gate review required')
    all_pins(ROOT, admission)
    proposal = decode(read_pin(ROOT, admission['proposal']))
    staged = contained(ROOT, proposal['staged_publication_directory'])
    overlay = {}
    for source in (staged / 'discovery-frontier/commitment-segments').glob('*'):
        path = str(source.relative_to(ROOT))
        target = contained(ROOT, path)
        need(target.is_file(), 'Invalid staged publication input')
        overlay[str(source.relative_to(staged))] = target.read_bytes()
    validate_proposal_dependencies(ROOT, proposal, overlay)
    scope = decode(read_pin(ROOT, proposal['execution_scope']))
    suffix = read_pin(ROOT, scope['registration_suffix'])
    with root_lock(ROOT) as lock:
        current = decode((ROOT / 'discovery-frontier/commitments-current-v1.json').read_bytes())['manifest']
        already_installed = current == proposal['proposed_manifest']
        if already_installed:
            snapshot = LedgerSnapshot(ROOT, proposal['proposed_manifest'])
            plan = None
        else:
            baseline = LedgerSnapshot(ROOT, proposal['baseline_manifest'])
            plan = prepare_append(baseline, suffix)
            need(plan.manifest_ref == proposal['proposed_manifest'], 'Proposal/append mismatch')
            snapshot = plan.snapshot
        canonical, cache_module, before = load_canonical()
        cache = cache_module.EvidenceCache(canonical)
        with cache.installed():
            receipt = check(ROOT, scope, snapshot, 'opening', canonical=canonical)
            cache.finish()
        snapshot.finish()
        validate_proposal_dependencies(ROOT, proposal, overlay)
        all_pins(ROOT, admission)
        need(cache_module.trail(cache_module.CHECKER) == before, 'Canonical checker changed during invocation')
        result = (dict(status='ALREADY-INSTALLED-VERIFIED', manifest=proposal['proposed_manifest'],
                       automatic_promotions=0) if already_installed else install(plan, lock))
    print(json.dumps(dict(installation=result, opening_gate=receipt, scope_pointer_updated=False,
                         mathematical_execution_credit=0), indent=2))


if __name__ == '__main__':
    main()
