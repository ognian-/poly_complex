#!/usr/bin/env python3
"""Fast local branch tests; never claims a new full historical or closure run."""
from pathlib import Path
from copy import deepcopy
import json
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from detour_gate_v2 import ROOT, read_pin, validate_effort
from install_opening_v2 import validate_proposal_dependencies
from segmented_ledger_v1 import pin_bytes, encode, need


def main():
    results = []

    def reject(label, operation, expected):
        try:
            operation()
        except (ValueError, KeyError) as exc:
            need(expected in str(exc), 'Wrong rejection in ' + label + ': ' + str(exc))
            results.append(dict(control=label, rejected=True, reason=str(exc)))
        else:
            raise AssertionError('Hostile input accepted: ' + label)

    evidence_path = 'campaign-code/theory435/root/prospective-contract-v1.json'
    evidence = pin_bytes(evidence_path, (ROOT / evidence_path).read_bytes())
    base_effort = dict(actual_units=24, implementation_units=10,
        rationale='Synthetic predicate test only; no actual campaign effort claim.',
        administration_and_writing_excluded=True, evidence=[evidence])
    validate_effort(ROOT, base_effort)
    for total, implementation in [(4, 1), (1e308, 1e308), (5e-324, 5e-324), (10**400, 10**400)]:
        valid = dict(base_effort, actual_units=total, implementation_units=implementation)
        validate_effort(ROOT, valid)
    bad_numbers = [
        ('boolean total', True, 1), ('boolean implementation', 1, True),
        ('NaN total', float('nan'), 1), ('NaN implementation', 1, float('nan')),
        ('infinite total', float('inf'), 1), ('infinite implementation', 1, float('inf')),
        ('negative infinity', 1, -float('inf')), ('string numeric', '24', 10),
    ]
    for label, total, implementation in bad_numbers:
        row = dict(base_effort, actual_units=total, implementation_units=implementation)
        reject(label, lambda row=row: validate_effort(ROOT, row), 'finite nonboolean')
    for label, total, implementation in [('over-total implementation', 1, 2),
                                        ('negative implementation', 1, -1), ('zero total', 0, 0)]:
        row = dict(base_effort, actual_units=total, implementation_units=implementation)
        reject(label, lambda row=row: validate_effort(ROOT, row), '0 <= implementation <= total')
    for label, total, implementation in [('below protected fraction', 100, 24),
                                        ('subnormal fraction underflow', 5e-324, 0)]:
        row = dict(base_effort, actual_units=total, implementation_units=implementation)
        reject(label, lambda row=row: validate_effort(ROOT, row), 'allocation not met')
    for label, changes, reason in [
        ('missing effort rationale', {'rationale': ' '}, 'rationale'),
        ('missing effort evidence', {'evidence': []}, 'pinned evidence'),
        ('admin included in effort', {'administration_and_writing_excluded': False}, 'exclude'),
    ]:
        row = dict(base_effort, **changes)
        reject(label, lambda row=row: validate_effort(ROOT, row), reason)

    with tempfile.TemporaryDirectory(prefix='hardening-fixture-', dir=HERE) as tmp_name:
        tmp = Path(tmp_name)
        fixture_root = tmp / 'root'
        fixture_root.mkdir()
        raw = b'{"engineering_fixture":true}\n'
        (fixture_root / 'inside.json').write_bytes(raw)
        inside = pin_bytes('inside.json', raw)
        read_pin(fixture_root, inside)
        outside = tmp / 'outside.json'
        outside.write_bytes(raw)
        (fixture_root / 'escape.json').symlink_to(outside)
        escaped = pin_bytes('escape.json', raw)
        reject('symlink escape', lambda: read_pin(fixture_root, escaped), 'Symlink or escaping')
        reject('symlink escape with staged overlay bytes',
               lambda: read_pin(fixture_root, escaped, {'escape.json': raw}), 'Symlink or escaping')
        (fixture_root / 'parent').symlink_to(tmp, target_is_directory=True)
        parent_escape = pin_bytes('parent/outside.json', raw)
        reject('symlinked parent escape', lambda: read_pin(fixture_root, parent_escape), 'Symlink or escaping')

    proposal = json.loads((HERE / 'opening-proposal-v2.json').read_bytes())
    staged = ROOT / proposal['staged_publication_directory']
    overlay = {str(p.relative_to(staged)): p.read_bytes() for p in
               (staged / 'discovery-frontier/commitment-segments').glob('*') if p.is_file()}
    validate_proposal_dependencies(ROOT, proposal, overlay)
    for key in ('canonical_checker', 'canonical_adapter', 'segment_adapter', 'canonical_cache'):
        altered = deepcopy(proposal)
        altered['dependency_pins'][key]['sha256'] = '0' * 64
        reject('tampered declared ' + key,
               lambda altered=altered: validate_proposal_dependencies(ROOT, altered, overlay), 'Changed pin')
    altered = deepcopy(proposal)
    altered['dependency_pins']['additional_declared_dependency'] = dict(evidence, sha256='0' * 64)
    reject('tampered additional declared dependency',
           lambda: validate_proposal_dependencies(ROOT, altered, overlay), 'Changed pin')
    altered = deepcopy(proposal)
    del altered['dependency_pins']['segment_adapter']
    reject('omitted segment adapter dependency',
           lambda: validate_proposal_dependencies(ROOT, altered, overlay), 'Missing required')

    # Reuse is explicitly limited to preserved historical evidence and unchanged
    # branches; root will execute the real installed opening with v2 separately.
    old_seal = json.loads((HERE / 'engineering-seal-v1.json').read_bytes())
    for ref in old_seal['artifacts']:
        read_pin(ROOT, ref)
    read_pin(ROOT, old_seal['hostile_check_receipt'])
    receipt = dict(schema='Theory435DetourHardeningReceipt-v2', status='PASS',
        scope='Local changed-branch engineering controls, not a full opening/closure execution',
        positive_controls=['finite budget', 'exact quarter', 'large finite float',
                           'subnormal positive budget', 'arbitrary-size integer budget',
                           'contained regular-file pin', 'actual declared dependencies'],
        hostile_controls=results, inherited_historical_receipt=old_seal['hostile_check_receipt'],
        historical_replay_run=False, complete_positive_closure_run=False,
        successor_reentry_supported=False, installed_events=0, mathematical_execution_credit=0,
        automatic_promotions=0)
    (HERE / 'hostile-checks-v2.json').write_bytes(encode(receipt))
    print(json.dumps(dict(status='PASS', local_hostile_controls=len(results),
                         historical_replay_run=False, installed_events=0), indent=2))


if __name__ == '__main__':
    main()
