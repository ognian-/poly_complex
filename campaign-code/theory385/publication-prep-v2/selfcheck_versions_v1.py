"""Exact version routing controls in a temporary root; no publication runs."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import json
import tempfile
import campaign_context_v1 as context
import input_versions_v1 as versions


def run():
    checks = []

    def ok(name, condition):
        assert condition, name
        checks.append(dict(name=name, status='PASS'))

    with tempfile.TemporaryDirectory(prefix='theory385-input-versions-') as tmp:
        root = Path(tmp)
        directory = root / 'campaign-code/theory385/root'
        directory.mkdir(parents=True)
        data = dict(schema='Theory385RootInputVersions-v1', root_adjudicated=True,
                    automatic_promotions=0, inputs={})

        def install(role, version, extra=None):
            path = f'campaign-code/theory385/root/{versions.ROLE_STEMS[role]}-v{version}.json'
            item = dict(root_adjudicated=True, adjudicated_by='root', automatic_promotions=0)
            item.update(extra or {})
            raw = json.dumps(item, sort_keys=True).encode()
            (root / path).write_bytes(raw)
            return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

        for role, minimum in versions.MINIMUM_VERSIONS.items():
            data['inputs'][role] = install(role, minimum)
        map_file = root / versions.MAP
        map_file.write_text(json.dumps(data))
        ok('all seven conventional current roles accepted', versions.validate_input_versions(root) == data)
        for role in versions.ROLE_STEMS:
            ok('exact conventional path: ' + role,
               versions.input_path(role, root) == versions.conventional_paths()[role])
        for role, minimum in versions.MINIMUM_VERSIONS.items():
            data['inputs'][role] = install(role, minimum + 3)
        map_file.write_text(json.dumps(data))
        ok('later positive integer versions accepted through root map', versions.validate_input_versions(root) == data)

        def reject(name, mutate):
            trial = deepcopy(data)
            mutate(trial)
            try:
                versions.validate_role_map(trial, root)
            except (ValueError, KeyError, FileNotFoundError, TypeError):
                checks.append(dict(name=name, status='PASS'))
            else:
                raise AssertionError(name + ' accepted')

        reject('missing role rejected', lambda x: x['inputs'].pop('selected_records'))
        reject('extra role rejected', lambda x: x['inputs'].update(extra={}))
        reject('map root authority required', lambda x: x.update(root_adjudicated=False))
        reject('map truthy authority rejected', lambda x: x.update(root_adjudicated=1))
        reject('map automatic promotion rejected', lambda x: x.update(automatic_promotions=1))
        reject('wrong campaign schema rejected', lambda x: x.update(schema='Theory384RootInputVersions-v1'))
        for path in ['campaign-code/theory384/root/selected-records-input-v2.json',
                     'campaign-code/theory385/root/../selected-records-input-v4.json',
                     '/tmp/selected-records-input-v4.json',
                     'campaign-code/theory385/root/residual-handoff-v4.json',
                     'campaign-code/theory385/root/selected-records-input-v0.json',
                     'campaign-code/theory385/root/selected-records-input-v04.json',
                     'campaign-code/theory385/root/selected-records-input-v4.1.json']:
            reject('wrong namespace role or integer version: ' + path,
                   lambda x, path=path: x['inputs']['selected_records'].update(path=path))
        reject('assembly v1 below current conventional minimum rejected',
               lambda x: x['inputs']['record_assembly'].update(path='campaign-code/theory385/root/record-assembly-input-v1.json'))
        reject('changed bytes rejected', lambda x: x['inputs']['selected_records'].update(bytes=1))
        reject('changed digest rejected', lambda x: x['inputs']['selected_records'].update(sha256='0'*64))
        reject('byte cap enforced', lambda x: x['inputs']['selected_records'].update(bytes=100_000_000))
        for role in versions.ROLE_STEMS:
            reject('per-input automatic promotion rejected: ' + role,
                   lambda x, role=role: x['inputs'].update({role:install(role, 8, {'automatic_promotions':1})}))
        for role in ['selected_records','residual_decisions','reviewed_mathematics','record_assembly','successor_portfolio']:
            reject('per-input root authority rejected: ' + role,
                   lambda x, role=role: x['inputs'].update({role:install(role, 9, {'root_adjudicated':False})}))
        reject('lifecycle root authority rejected', lambda x:x['inputs'].update(
            local_debt_lifecycle=install('local_debt_lifecycle',10,{'adjudicated_by':'advisory'})))
        target = root / data['inputs']['selected_records']['path']
        saved = target.read_bytes()
        target.unlink()
        alternate = directory / 'symlink-target.json'
        alternate.write_bytes(saved)
        target.symlink_to(alternate)
        reject('input symlink rejected even with matching digest', lambda x:None)
        target.unlink()
        target.write_bytes(saved)
        map_file.unlink()
        alternate_map = directory / 'alternate-map.json'
        alternate_map.write_text(json.dumps(data))
        map_file.symlink_to(alternate_map)
        try:
            versions.validate_input_versions(root)
        except ValueError:
            checks.append(dict(name='version map symlink rejected', status='PASS'))
        else:
            raise AssertionError('Version map symlink accepted')

    capture = context.load_capture()
    publication = context.read_pinned(context.ROOT, capture['previous_publication'])
    previous_map = context.read_pinned(context.ROOT, publication['root_input_versions'])
    for role, ref in previous_map['inputs'].items():
        ok('immutable published predecessor role retained: ' + role,
           context.predecessor_input_path(role) == ref['path'])
    for role, key in [('residual_decisions','latest_residual_decisions'),
                      ('residual_handoff','latest_residual_handoff'),
                      ('successor_portfolio','latest_successor_test_portfolio')]:
        ok('captured current predecessor ref agrees with published map: ' + role,
           capture['inventory_spec']['current_adjudication_documents'][key] == previous_map['inputs'][role])
    previous_services = context.read_pinned(context.ROOT,capture['checked_service_prefix'])['services']
    prior_publication = json.loads((context.ROOT / 'theory381-scoped-math-publication-v1.json').read_bytes())
    earlier_services = context.read_pinned(context.ROOT,prior_publication['checked_service_registry'])['services']
    ok('entire earlier checked service objects retained in captured prefix',
       previous_services[:len(earlier_services)] == earlier_services)
    return dict(schema='Theory385VersionRoutingEngineeringChecks-v1',status='PASS',checks=checks,
                predecessor_map=publication['root_input_versions'],
                observed_service_prefix_lengths=[len(earlier_services),len(previous_services)],
                authoritative_writes=0,automatic_promotions=0,root_adjudicated=False)


if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,indent=2))
