"""Independent actual configured439 publication/runtime integration review.

Read-only against configured/authoritative files. Writes this review directory
and one fresh sibling view using the root-admitted preparation helper.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import argparse
import gzip
import importlib.util
import json
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('configured439review', ROOT / 'campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py')
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)
m = p.migration_validator()


def write(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')


def save(name, value):
    path = HERE / ('configured-' + name + '-v1.json.gz')
    path.write_bytes(gzip.compress(json.dumps(value, sort_keys=True).encode(), mtime=0))
    return m.pin(path)


def cli(command, expected=0):
    process = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=420)
    assert process.returncode == expected, (command, process.returncode, process.stdout[:4000], process.stderr[:4000])
    return dict(argv=command, returncode=process.returncode, stdout=json.loads(process.stdout), stderr=process.stderr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', default='theory439-search-current-v1.json')
    ap.add_argument('--view', required=True)
    ap.add_argument('--reuse', default=str(ROOT.parent / 'poly_complex-theory438-final-independent-v2'))
    args = ap.parse_args()
    config_pin = m.pin(args.config)
    config = json.loads(m.checked(config_pin))
    admission = json.loads(m.checked(config['root_publication_admission']))
    selected = json.loads(m.checked(admission['selected_records']))['records']
    record_ids = [x['id'] for x in selected]
    registry = json.loads(m.checked(config['checked_source_services']['manifest']))
    baseline = json.loads(m.checked(admission['baseline_configuration']))
    old_registry = json.loads(m.checked(baseline['checked_source_services']['manifest']))
    assert registry['services'][:439] == old_registry['services']
    new_services = registry['services'][439:]
    assert len(old_registry['services']) == 439 and len(new_services) == 3
    assert len(selected) == 11
    expected_records = 4359 + len(selected)
    assert config['policy_bound_native_search']['native_rules'] == 436
    assert config['policy_bound_native_search']['native_interfaces'] == 443
    for key in ('native_principal_product_extension', 'native_recorder_continuation_extension', 'native_recorder_principal_extension'):
        assert config[key] == baseline[key]
    rows = []

    def complete(name, value, **extra):
        rows.append(dict(name=name, status='PASS', evidence=save(name, value), **extra))
        print(name, 'PASS', flush=True)

    # Create changed native inputs before the helper freezes this namespace.
    inherited_inputs = ROOT / 'campaign-code/theory438/review-runtime'
    given = json.loads((inherited_inputs / 'input-415-given-v1.json').read_text())
    given[0]['value'].update(left=19, right=13)
    given_path = HERE / 'configured-native-given-v1.json'
    hostile_path = HERE / 'configured-native-hostile-v1.json'
    write(given_path, given)
    hostile = deepcopy(given)
    hostile[0]['value']['left'] = True
    write(hostile_path, hostile)
    for name in ('request', 'goal'):
        write(HERE / ('configured-native-' + name + '-v1.json'), json.loads((inherited_inputs / ('input-415-' + name + '-v1.json')).read_text()))

    # Exercise real publisher guards using exact root selections as the base.
    sys.path.insert(0, str(ROOT / 'campaign-code/theory439/publication'))
    publisher_spec = importlib.util.spec_from_file_location('publisher439independent', ROOT / 'campaign-code/theory439/publication/publish_admitted_v2.py')
    publisher = importlib.util.module_from_spec(publisher_spec)
    publisher_spec.loader.exec_module(publisher)
    hostiles = HERE / 'configured-publisher-hostiles-v1'
    hostiles.mkdir(exist_ok=True)
    cases = []
    for key, value in [('automatic_promotions', False), ('automatic_promotions', 0.0), ('automatic_promotions', 1), ('root_adjudicated', False), ('expected_records', True), ('expected_new_services', True)]:
        variant = deepcopy(admission)
        variant[key] = value
        cases.append((key + '-' + repr(value), variant))
    bad_baseline = deepcopy(admission)
    bad_baseline['baseline_configuration']['sha256'] = '0' * 64
    cases.append(('changed-baseline', bad_baseline))
    for index, (name, variant) in enumerate(cases):
        path = hostiles / (str(index) + '.json')
        write(path, variant)
        try:
            publisher.stage(str(path.relative_to(ROOT)), 91000 + index)
        except ValueError as exc:
            complete('publisher-' + name, dict(reason=str(exc), input=m.pin(path)))
        else:
            raise AssertionError('Publisher accepted hostile ' + name)
        assert not (ROOT / ('campaign-code/theory439/publication/outputs-v' + str(91000 + index))).exists()

    # Prepare through the documented, admitted helper; preserve source metadata.
    source_before = p.verify(args.reuse)
    helper = config['policy_bound_native_search']['preparation_helper']
    m.checked(helper)
    command = ['python3', '-B', helper['path'], '--config', args.config, '--directory', args.view, '--reuse', args.reuse]
    prepared = cli(command)
    view = p.location(args.view)
    preparation = prepared['stdout']
    assert p.verify(view) == preparation
    assert p.verify(args.reuse) == source_before
    assert preparation['configuration'] == args.config
    assert preparation['configuration_sha256'] == config_pin['sha256']
    assert preparation['reuse_source_configuration_sha256'] == source_before['configuration_sha256']
    assert preparation['preparation_helper'] == helper
    assert 'independent_private_review_only' not in preparation
    for ref in preparation['readonly_intake_cache_pins']:
        m.checked(ref)
        assert p.digest(view / ref['path']) == ref['sha256']
    complete('documented-helper', prepared)

    def wrapped(arguments):
        command = shlex.split(config['policy_bound_native_search']['run'].replace('SIBLING_DIRECTORY', str(view)))
        assert command.pop() == 'COMMAND'
        return cli(command + arguments)

    def native(arguments):
        out, code = p.run(view, arguments)
        assert code == 0, out
        assert out['view']['configuration'] == args.config and out['review_mode'] == 'root-admitted'
        return out

    with ThreadPoolExecutor(max_workers=4) as pool:
        full_query = pool.submit(wrapped, ['query', record_ids[0], '--limit', '2'])
        info = cli(['python3', '-B', 'apoly/reviewed_frontier_qualified_435.py', '--config', args.config, 'info'])
        assert info['stdout']['records'] == expected_records
        assert set(record_ids) <= set(info['stdout']['ids'])
        complete('reviewed-info', info)
        for identifier in record_ids:
            out = cli(['python3', '-B', 'apoly/reviewed_frontier_qualified_435.py', '--config', args.config, 'get', identifier])
            value = out['stdout']
            assert value['found'] is True and value['record']['id'] == identifier
            assert value['library_records'] == expected_records
            assert value['record']['full_parent_closed'] is False and value['record']['guards']
            complete('get-' + identifier, out)
        out = cli(['python3', '-B', 'apoly/current_atlas_search_qualified_435.py', '--config', args.config, 'query', 'Theory439', '--reviewed-only', '--limit', '12'])
        assert set(record_ids) <= set(out['stdout']['result']['reviewed_frontier']['full_eligible_order'])
        assert out['stdout']['result']['reviewed_frontier']['library_records'] == expected_records
        complete('manual-reviewed-query', out)
        listed = cli(['python3', '-B', 'apoly/checked_source_service_context_429.py', '--config', args.config, 'list', '--query', 'Theory439'])
        assert all(x['id'] in json.dumps(listed['stdout']) for x in new_services)
        complete('manual-service-discovery', listed)
        jobs = []
        for service in new_services:
            for label, ref, expected in [('positive', service['positive'], 0), ('changed', service['changed'], 0), ('hostile', service['hostiles'][0], 2)]:
                m.checked(ref)
                command = ['python3', '-B', 'apoly/checked_source_service_context_429.py', '--config', args.config, 'execute', service['id'], '--input', ref['path']]
                jobs.append((service, label, pool.submit(cli, command, expected)))
        for service, label, job in jobs:
            out = job.result()
            value = out['stdout']
            assert value['service'] == service['id']
            assert value['status'] == ('guard-rejected' if label == 'hostile' else 'checked')
            assert value['admitted_service_context']['guards'] == service['guards']
            assert value['admitted_service_context']['child_output_preserved'] is True
            assert value['atlas_mutated'] is False and value['native_source_port'] is False
            complete(service['id'] + '-' + label, out)

        out = native(['info'])
        assert out['result']['result']['reviewed_frontier']['records'] == expected_records
        complete('wrapped-info', out)
        command = ['native', '--request', str((HERE / 'configured-native-request-v1.json').relative_to(ROOT)), '--given', str(given_path.relative_to(ROOT)), '--goal', str((HERE / 'configured-native-goal-v1.json').relative_to(ROOT)), '--execute', '--checker-budget', '2', '--max-steps', '2', '--reviewer', 'Theory439-independent-configured-runtime-review', '--evidence', 'campaign-code/theory439/review-runtime/publication-binding-review-v2.json']
        out = native(command)
        assert out['result']['result']['result']['status'] == 'constructed'
        assert out['result']['result']['result']['certificate']['result']['value']['product'] == 247
        complete('native-changed-19-times-13', out)
        command[command.index('--given') + 1] = str(hostile_path.relative_to(ROOT))
        out = native(command)
        assert out['result']['result']['result']['status'] == 'no-certificate'
        complete('native-boolean-hostile', out)
        full = full_query.result()
        value = full['stdout']
        assert value['view']['configuration'] == args.config
        assert value['execution_route'] == 'Source435-combined-current-records-historical-policy-view'
        result = value['result']['result']
        assert 'raw_source_result' in result and result['reviewed_frontier']['matches'][0]['id'] == record_ids[0]
        complete('full-source-and-reviewed-query', full)

    assert m.pin(args.config) == config_pin
    assert p.verify(view) == preparation and p.verify(args.reuse) == source_before
    for ref in preparation['readonly_intake_cache_pins']:
        m.checked(ref)
        assert p.digest(view / ref['path']) == ref['sha256']
    report = dict(schema='Theory439IndependentConfiguredRuntimeReview-v1', status='PASS-ADVISORY', root_adjudicated=False, automatic_promotions=0, configuration=config_pin, manual=m.pin(config['immutable_manual']), root_publication_admission=config['root_publication_admission'], runtime_preparation_admission=config['current_runtime_preparation_admission'], preparation_helper=helper, tests=rows, new_records=len(selected), total_records=expected_records, new_services=len(new_services), total_services=len(registry['services']), inherited_services_exactly_unchanged=439, native_rules=436, native_interfaces=443, new_native_rules=0, new_native_interfaces=0, full_source_and_reviewed_query_executed=True, aliases_mutated=False, view_source_unchanged=True, authority='Independent review of actual configured written retrieval, other-agent wrappers, dispatcher, preparation helper, and inherited native route. Moving child mathematics independently reviewed elsewhere; no duplicate mathematical execution credit or campaign closure authority.')
    write(HERE / 'configured-public-review-v1.json', report)
    print(json.dumps(dict(status=report['status'], tests=len(rows), configuration=config_pin)), flush=True)


if __name__ == '__main__':
    main()
