"""Exact root admission of current runtime/documentation snapshots.

This maintenance adapter does not rewrite mathematical publication, scopes,
ledger events, or the original immutable snapshots. No import-time mutation.
"""
from hashlib import sha256
from pathlib import Path
import json
import re

ALLOWED_KEYS = ['documentation_revision', 'immutable_configuration',
                'immutable_manual', 'manual', 'policy_bound_native_search']


def need(value, message):
    if not value:
        raise ValueError(message)


def checked_pin(root, ref, expected_path=None):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'}, 'Exact snapshot pin required')
    name = ref['path']
    need(type(name) is str and name and not Path(name).is_absolute() and
         '..' not in Path(name).parts, 'Unsafe snapshot evidence path')
    if expected_path is not None:
        need(name == expected_path, 'Wrong snapshot role/version: ' + name)
    need(type(ref['bytes']) is int and 0 < ref['bytes'] < 100_000_000 and
         type(ref['sha256']) is str and re.fullmatch('[0-9a-f]{64}', ref['sha256']),
         'Malformed snapshot digest')
    path = root / name
    need(path.resolve() == path and not path.is_symlink(), 'Snapshot must be literal and confined')
    raw = path.read_bytes()
    need(len(raw) == ref['bytes'] and sha256(raw).hexdigest() == ref['sha256'],
         'Changed snapshot evidence: ' + name)
    return raw


def validate_current_snapshots(root, campaign=393):
    """Admit one precise v1 -> v2 runtime fix; all other config fields equal."""
    root = Path(root).resolve()
    name = f'campaign-code/theory{campaign}/root/current-search-snapshots-v1.json'
    path = root / name
    need(path.resolve() == path and not path.is_symlink(), 'Snapshot admission must be literal')
    admission = json.loads(path.read_bytes())
    need(admission.get('schema') == f'Theory{campaign}CurrentSearchSnapshotAdmission-v1' and
         admission.get('campaign') == campaign and admission.get('root_adjudicated') is True and
         admission.get('adjudicated_by') == 'root' and
         type(admission.get('automatic_promotions')) is int and admission['automatic_promotions'] == 0,
         'Current snapshots lack exact root authority')
    for key in ['runtime_route_change_only', 'native_and_mathematical_data_unchanged',
                'historical_snapshots_preserved']:
        need(admission.get(key) is True, 'Missing maintenance boundary: ' + key)
    need(type(admission.get('reason')) is str and admission['reason'].strip(), 'Missing concrete repair reason')
    need(admission.get('allowed_changed_configuration_keys') == ALLOWED_KEYS,
         'Unreviewed configuration change allowance')
    checked_pin(root, admission['mathematical_publication'],
                f'theory{campaign}-scoped-math-publication-v1.json')
    published, current = admission['published_snapshots'], admission['current_snapshots']
    need(set(published) == set(current) == {'configuration', 'manual'}, 'Snapshot roles differ')
    old_path, new_path = f'theory{campaign}-search-current-v1.json', f'theory{campaign}-search-current-v2.json'
    old_manual, new_manual = f'theory{campaign}-search-manual-v1.md', f'theory{campaign}-search-manual-v2.md'
    old = json.loads(checked_pin(root, published['configuration'], old_path))
    new = json.loads(checked_pin(root, current['configuration'], new_path))
    checked_pin(root, published['manual'], old_manual)
    checked_pin(root, current['manual'], new_manual)
    changed = sorted(k for k in old.keys() | new.keys() if old.get(k) != new.get(k))
    need(changed == ALLOWED_KEYS, 'Configuration changes exceed or omit the exact admitted maintenance')
    need(new['documentation_revision'] == f'theory{campaign}-v2' and
         new['immutable_configuration'] == new_path and new['immutable_manual'] == new_manual and
         new['manual'] == new_manual, 'Current documentation self-pointers are not v2')
    need({k: v for k, v in old.items() if k not in ALLOWED_KEYS} ==
         {k: v for k, v in new.items() if k not in ALLOWED_KEYS},
         'Mathematical/native/data configuration changed')
    old_route, new_route = old['policy_bound_native_search'], new['policy_bound_native_search']
    need(set(new_route) == set(old_route) | {'qualified_entrypoint', 'previous_runtime_review'},
         'Runtime route field set changed')
    need(new_route['previous_runtime_review'] == old_route['review'],
         'Original runtime review provenance changed')
    route_mutable = {'entrypoint', 'implementation', 'qualified_entrypoint', 'prepare', 'run', 'review',
                     'previous_runtime_review'}
    need({k: v for k, v in old_route.items() if k not in route_mutable} ==
         {k: v for k, v in new_route.items() if k not in route_mutable},
         'Historical-policy/native authority guard changed')
    wrapper = 'apoly/policy_bound_search_393.py'
    need(new_route['entrypoint'] == wrapper and
         new_route['isolated_explicit_view'] is True and
         new_route['live_root_native_policy_rejection_preserved'] is True and
         type(new_route['automatic_promotions']) is int and new_route['automatic_promotions'] == 0,
         'Repaired route lacks isolation/authority guards')
    checked_pin(root, old_route['implementation'])
    checked_pin(root, new_route['implementation'], wrapper)
    checked_pin(root, new_route['qualified_entrypoint'], new['entrypoint'])
    checked_pin(root, new_route['review'])
    need(type(new_route['prepare']) is str and wrapper in new_route['prepare'] and
         new_path in new_route['prepare'] and type(new_route['run']) is str and
         wrapper in new_route['run'], 'Documented policy commands do not use admitted wrapper/config')
    evidence = admission['repair_evidence']
    need(type(evidence) is list and evidence, 'Repair lacks pinned failure/review evidence')
    for ref in evidence:
        checked_pin(root, ref)
    return dict(configuration=new_path, manual=new_manual, admission=name,
                published_configuration=old_path, published_manual=old_manual,
                published=published, current=current)
