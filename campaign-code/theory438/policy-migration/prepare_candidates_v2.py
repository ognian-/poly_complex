"""Prepare advisory policy migration records without public activation."""
from pathlib import Path
import copy
import difflib
import importlib.util
import json
import subprocess

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('migration', HERE / 'migration_contract_v2.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
ROOT = m.ROOT


def write(name, value):
    (HERE / name).write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')
    return m.pin(HERE / name)


def main():
    old_policy = subprocess.check_output(['git', 'show', '5bf84d767df1da87ea7d4feecfb318ab3b4ee8fa^:AGENTS.md'], cwd=ROOT)
    (HERE / 'historical-active-policy-415-417.md').write_bytes(old_policy)
    (HERE / 'policy-delta-v1.patch').write_text(''.join(difflib.unified_diff(old_policy.decode().splitlines(True), (ROOT / 'AGENTS.md').read_text().splitlines(True), fromfile='historical-active415-417', tofile='current-live')))
    write('policy-delta-review-v2.json', dict(schema='Theory438PolicyDeltaEngineeringReview-v1', status='ADVISORY', root_adjudicated=False,
        old_policy=m.pin(HERE / 'historical-active-policy-415-417.md'), current_policy=m.POLICY,
        delta=m.pin(HERE / 'policy-delta-v1.patch'), baseline_commit='509623ec07e4bd5775a7d947eafb429886b69513',
        finding='Exactly three added lines permit explicit user-authorized detours while preserving deferred commitments and return conditions. No native mathematics or verifier authority is relaxed.', automatic_promotions=0))
    source = ROOT / 'theory437-search-current-v2.json'
    config = json.loads(source.read_text())
    frozen = {'configuration': m.pin(source), 'historical_admissions': [], 'source_pins': [], 'automatic_promotions': 0}
    keys = {415:'native_recorder_principal_extension', 416:'native_recorder_continuation_extension', 417:'native_principal_product_extension'}
    for number in [415, 416, 417]:
        oldref, old = m.historical(number)
        frozen['historical_admissions'].append(oldref)
        for ref in old['dependencies'] + old['evidence']:
            if ref['path'] != 'AGENTS.md':
                m.checked(ref)
                if ref not in frozen['source_pins']:
                    frozen['source_pins'].append(ref)
        candidate = copy.deepcopy(old)
        candidate.update(status='CANDIDATE-NATIVE-COMPOSITION', root_adjudicated=False,
            adjudicated_by='pending-root-review', authority='Private migration candidate only; no public admission or activation.',
            dependencies=m.expected_dependencies(old))
        candidate['policy_migration'] = dict(schema='Theory438NativePolicyMigration-v1', historical_admission=oldref, current_policy=m.POLICY,
            wrapper=m.pin(m.WRAPPER), validator=m.pin(m.VALIDATOR), independent_review=None, root_admission=None,
            mathematical_contracts_unchanged=True, automatic_promotions=0)
        m.validate(candidate, number, candidate=True)
        config[keys[number]]['admission'] = write(f'candidate-admission-{number}-v2.json', candidate)
    binding = config['policy_bound_native_search']
    binding.update(current_policy=m.POLICY, entrypoint=m.WRAPPER, implementation=m.pin(m.WRAPPER),
        prepare=f'python3 {m.WRAPPER} prepare --directory SIBLING_DIRECTORY --config FINAL_ROOT_CONFIG',
        run=f'python3 {m.WRAPPER} run --directory SIBLING_DIRECTORY -- COMMAND')
    config['policy_migration_candidate_only'] = True
    write('candidate-config-v2.json', config)
    write('preservation-manifest-v2.json', frozen)
    print(json.dumps(dict(status='CANDIDATES-PREPARED', root_adjudicated=False, automatic_promotions=0)))


if __name__ == '__main__':
    main()
