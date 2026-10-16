"""Prepare only the exact historical-policy files inspected for live native417.

This is not a historical Source execution view. The unmodified public wrapper
verifies its policy/configuration binding and routes explicit415/416/417 requests
to the live repository with its pinned interpreter and all admission checks.
Missing historical dependencies remain absent: other command routes may reject.
The live AGENTS.md remains controlling; old policy bytes are verification data.
"""
from pathlib import Path
import argparse, importlib.util, json, os

R = Path(__file__).resolve().parents[3]
WRAPPER = R / 'apoly/policy_bound_search_417.py'
spec = importlib.util.spec_from_file_location('unchanged_policy417', WRAPPER)
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)


def need(ok, why):
    if not ok:
        raise ValueError(why)


def prepare(directory, configuration):
    policy.policy()
    view = policy.location(directory)
    config = Path(configuration).resolve()
    need(config.is_relative_to(R) and config.is_file() and not config.is_symlink(),
         'Contained regular current configuration required')
    need((R / 'search-current.json').read_bytes() == config.read_bytes(),
         'Exact current configuration must be activated')
    frontend, wrapper = policy.configuration_binding(config)
    need(not view.exists(), 'Use a fresh disposable directory')
    relative = str(config.relative_to(R))
    # Read-set of policy.verify: the root performs policy/source/admission checks.
    names = sorted({relative, policy.WRAPPER, policy.QUALIFIED_ENTRYPOINT,
                    policy.LAUNCHER, 'AGENTS.md'})
    for name in names:
        source = R / name
        need(source.is_file() and not source.is_symlink()
             and source.resolve().is_relative_to(R), 'Contained regular file: ' + name)
    view.mkdir()
    for name in names:
        source, target = R / name, view / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if name == 'AGENTS.md':
            target.write_bytes((R / policy.SNAPSHOT).read_bytes())
        else:
            os.link(source, target)
    metadata = dict(schema='HistoricalPolicySearchView-v2', repository=str(R),
        directory=str(view), files=len(names), configuration=relative,
        configuration_sha256=policy.digest(config),
        current_policy_sha256=policy.CURRENT_POLICY,
        historical_policy_sha256=policy.HISTORICAL_POLICY,
        historical_snapshot=policy.SNAPSHOT, qualified_entrypoint=frontend,
        policy_wrapper=wrapper, native_entrypoint_sha256=frontend['sha256'],
        launcher_sha256=policy.digest(R / policy.LAUNCHER),
        only_substitution='AGENTS.md', automatic_promotions=0,
        hardlinked_files_must_not_be_edited=True,
        preparation_kind='reviewed-minimal-live-native-verification-view',
        verification_files=names,
        scope='Explicit415/416/417 native routes run in the live repository; historical Source/info route is outside this preparation.',
        historical_source_execution_supported=False,
        preparation_implementation=policy.file_pin(Path(__file__)))
    (view / policy.MANIFEST).write_text(json.dumps(metadata, sort_keys=True, indent=2) + '\n')
    need(policy.verify(view) == metadata, 'Unmodified wrapper verification failed')
    need(len([p for p in view.rglob('*') if p.is_file()]) == len(names) + 1,
         'Unexpected view content')
    policy.policy()
    return metadata


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--directory', required=True)
    p.add_argument('--config', required=True)
    args = p.parse_args()
    print(json.dumps(prepare(args.directory, args.config), sort_keys=True, indent=2))
