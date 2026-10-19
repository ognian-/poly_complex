"""Independent final439 qualification/metadata-only review.

The full service/native tests remain pinned as actual cfgv1 executions. This
tests final-config retrieval and live binding, without relabeling those tests.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import gzip
import importlib.util
import json
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OLD = 'theory439-search-current-v1.json'
NEW = 'theory439-search-current-v2.json'
spec = importlib.util.spec_from_file_location('readiness439', ROOT / 'campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py')
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
m = p.migration_validator()


def main():
    old_pin, new_pin = m.pin(OLD), m.pin(NEW)
    old, new = json.loads(m.checked(old_pin)), json.loads(m.checked(new_pin))
    review_pin = m.pin(HERE / 'configured-public-review-v1.json')
    review = json.loads(m.checked(review_pin))
    assert review['status'] == 'PASS-ADVISORY' and review['configuration'] == old_pin
    for test in review['tests']:
        m.checked(test['evidence'])
    assert new['current_runtime_validation'] == review_pin
    assert new['current_configuration_verification_pending'] is False
    changed = {key for key in old.keys() | new.keys() if old.get(key) != new.get(key)}
    allowed = {'current_qualification_addendum', 'current_runtime_validation', 'current_configuration_verification_pending', 'documentation_revision', 'immutable_configuration', 'immutable_manual', 'manual', 'policy_bound_native_search', 'previous_documentation_configuration', 'reviewed_frontier', 'schema', 'status', 'current_runtime_readiness_admission', 'recurrent_lanes'}
    assert changed <= allowed, changed - allowed
    assert new_pin['sha256'] == 'f57b396168c89af8a909a297a13041881d18aff465e1f420da0dea7854d855f6'
    old_lanes = json.loads(m.checked(old['recurrent_lanes']))
    new_lanes = json.loads(m.checked(new['recurrent_lanes']))
    assert {key for key in old_lanes.keys() | new_lanes.keys() if old_lanes.get(key) != new_lanes.get(key)} == {'runtime', 'trajectory'}
    assert new_lanes['runtime']['evidence'] == review_pin
    assert new_lanes['runtime']['native_contracts_unchanged'] is True
    assert new_lanes['trajectory']['training_run'] is False and new_lanes['trajectory']['holdout_eligible_samples'] == 0
    m.checked(new_lanes['trajectory']['evidence'])
    assert new['previous_documentation_configuration'] == old_pin
    assert new['immutable_configuration'] == NEW
    assert new['manual'] == new['immutable_manual'] == 'theory439-search-manual-v2.md'
    native = deepcopy(old['policy_bound_native_search'])
    native['prepare'] = native['prepare'].replace(OLD, NEW)
    assert new['policy_bound_native_search'] == native
    frontier = deepcopy(old['reviewed_frontier'])
    qualification_ref = m.pin('campaign-code/theory439/root/receiver-qualifications-v3.json')
    qualifications = json.loads(m.checked(qualification_ref))
    frontier['qualification_overlays'].append(qualification_ref)
    assert new['reviewed_frontier'] == frontier
    assert qualifications['root_adjudicated'] is True and qualifications['adjudicated_by'] == 'root'
    assert type(qualifications['automatic_promotions']) is int and qualifications['automatic_promotions'] == 0
    assert len(qualifications['qualifications']) == 11
    assert type(new['automatic_promotions']) is int and new['automatic_promotions'] == 0
    for name in ('current_qualification_addendum', 'current_runtime_readiness_admission'):
        if name in new:
            addition = json.loads(m.checked(new[name]))
            assert addition['root_adjudicated'] is True and addition['adjudicated_by'] == 'root'
            assert type(addition['automatic_promotions']) is int and addition['automatic_promotions'] == 0
    manual_pin = m.pin(new['immutable_manual'])
    manual = (ROOT / new['immutable_manual']).read_text()
    assert '--config ' + NEW in manual
    aliases = {name: m.pin(name) for name in ('search-current.json', 'search-manual.md')}
    rows = []

    def complete(name, value):
        path = HERE / ('final-readiness-' + name + '-v2.json.gz')
        path.write_bytes(gzip.compress(json.dumps(value, sort_keys=True).encode(), mtime=0))
        rows.append(dict(name=name, status='PASS', evidence=m.pin(path)))
        print(name, 'PASS', flush=True)

    def cli(command):
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=420)
        assert result.returncode == 0, (command, result.returncode, result.stdout[:5000], result.stderr[:5000])
        return dict(argv=command, returncode=result.returncode, stdout=json.loads(result.stdout), stderr=result.stderr)

    complete('qualification-and-metadata-diff', dict(changed_keys=sorted(changed), changes={key: dict(before=old.get(key), after=new.get(key)) for key in sorted(changed)}, all_other_fields_exact=True, all_service_native_and_written_record_bindings_unchanged=True, exact_new_qualification=qualification_ref))
    source = ROOT.parent / 'poly_complex-theory439-independent-v1'
    target = ROOT.parent / 'poly_complex-theory439-independent-v2'
    before = p.verify(source)
    assert before['configuration'] == OLD and before['configuration_sha256'] == old_pin['sha256']
    prepared = cli(shlex.split(new['policy_bound_native_search']['prepare'].replace('SIBLING_DIRECTORY', str(target))) + ['--reuse', str(source)])
    meta = prepared['stdout']
    assert p.verify(target) == meta and p.verify(source) == before
    assert meta['configuration'] == NEW and meta['configuration_sha256'] == new_pin['sha256']
    assert meta['reuse_source_configuration_sha256'] == old_pin['sha256']
    assert 'independent_private_review_only' not in meta
    complete('actual-final-helper', prepared)
    wrapper = shlex.split(new['policy_bound_native_search']['run'].replace('SIBLING_DIRECTORY', str(target)))
    assert wrapper.pop() == 'COMMAND'
    commands = [shlex.split(line) for line in manual.splitlines() if line.startswith('python3 ') and ' get ' in line]
    assert len(commands) == 3 and all('--config' in x and NEW in x for x in commands)

    with ThreadPoolExecutor(max_workers=4) as pool:
        wrapped_future = pool.submit(cli, wrapper + ['info'])
        query_future = pool.submit(cli, ['python3', '-B', 'apoly/current_atlas_search_qualified_435.py', '--config', NEW, 'query', 'Theory439', '--reviewed-only', '--limit', '12'])
        list_future = pool.submit(cli, ['python3', '-B', 'apoly/checked_source_service_context_429.py', '--config', NEW, 'list', '--query', 'Theory439'])

        # Use the actual unchanged public backend get method for all11 changed
        # qualified projections, with its full verify boundary around each call.
        # Constructor work is shared; no verification bypass or mocked receiver.
        sys.path.insert(0, str(ROOT / 'apoly'))
        from reviewed_frontier_qualified_435 import QualifiedReviewedFrontier
        owner = QualifiedReviewedFrontier(new)
        try:
            for qualification in qualifications['qualifications']:
                result = owner.get(qualification['record_id'])
                assert result['found'] is True and result['library_records'] == 4370
                record = result['record']
                assert record['current_receiver_qualification'] == qualification
                for current, field in [('current_statement', 'statement'), ('current_guards', 'guards'), ('current_remaining_operand', 'remaining_operand'), ('current_next_exact_test', 'next_exact_test')]:
                    assert qualification[current] and record[field] == qualification[current]
                assert record['full_parent_closed'] is False
                assert 'historical_remaining_operand' in record and 'historical_next_exact_test' in record
                complete('actual-backend-qualified-get-' + qualification['record_id'], result)
            info = owner.info()
            assert info['records'] == 4370
            complete('actual-final-backend-info', info)
        finally:
            owner.close()

        gets = [pool.submit(cli, command) for command in commands]
        for command, future in zip(commands, gets):
            result = future.result()
            assert result['stdout']['found'] is True and result['stdout']['record']['id'] == command[-1]
            assert result['stdout']['record']['full_parent_closed'] is False
            complete('actual-manual-get-' + command[-1], result)
        result = query_future.result()
        assert result['stdout']['result']['reviewed_frontier']['library_records'] == 4370
        assert result['stdout']['result']['reviewed_frontier']['matches']
        complete('actual-manual-query', result)
        result = list_future.result()
        ids = {row['id'] for row in result['stdout']['matches']}
        registry = json.loads(m.checked(new['checked_source_services']['manifest']))
        assert len(registry['services']) == 442
        assert {row['id'] for row in registry['services'][-3:]} <= ids
        complete('actual-manual-service-discovery', result)
        result = wrapped_future.result()
        value = result['stdout']
        assert value['view']['configuration'] == NEW and value['view']['configuration_sha256'] == new_pin['sha256']
        assert value['review_mode'] == 'root-admitted'
        assert value['current_native_admission_checked_before_and_after'] is True
        assert value['new_component_uses_historical_policy_view'] is False
        assert value['result']['result']['reviewed_frontier']['records'] == 4370
        assert value['result']['result']['native_principal_product_extension']['current_entrypoint_rule_union'] == 436
        assert value['result']['result']['native_principal_product_extension']['current_entrypoint_interface_union'] == 443
        complete('actual-final-wrapper-native-admissions-info', result)

    assert m.pin(OLD) == old_pin and m.pin(NEW) == new_pin
    assert p.verify(source) == before and p.verify(target) == meta
    assert {name: m.pin(name) for name in aliases} == aliases
    for ref in meta['readonly_intake_cache_pins']:
        m.checked(ref)
        assert p.digest(target / ref['path']) == ref['sha256']
    report = dict(schema='Theory439FinalCurrentReadinessReview-v2', status='PASS-ADVISORY', root_adjudicated=False, automatic_promotions=0, configuration=new_pin, manual=manual_pin, prior_full_integration=review_pin, qualification=qualification_ref, changed_top_level_keys=sorted(changed), tests=rows, unchanged_v1_execution_evidence=dict(configuration=old_pin, review=review_pin, checks=len(review['tests']), reexecuted_under_final_v2=False, includes=['three service positive/changed/hostile dispatches', 'native 19x13=247 and Boolean rejection', 'full combined Source/reviewed query']), preserved_bindings=dict(reviewed_records=4370, checked_services=442, native_rules=436, native_interfaces=443, new_native_additions=0, all_mathematical_service_and_native_contracts_exactly_unchanged=True), aliases_mutated=False, aliases_before_and_after=aliases, source_view_unchanged=True, validation_script=m.pin(Path(__file__)), authority='Actual final-config qualified retrieval, documented CLI discovery, helper and current-native-admission checks. Frozen cfgv1 service/native executions remain cfgv1 evidence. Root alone adjudicates closure and activates aliases.')
    path = HERE / 'configured-public-review-v2.json'
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + '\n')
    print(json.dumps(dict(status=report['status'], tests=len(rows), receipt=m.pin(path))), flush=True)


if __name__ == '__main__':
    main()
