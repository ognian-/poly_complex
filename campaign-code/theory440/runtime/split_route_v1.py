#!/usr/bin/env python3
"""Theory440 reviewed metadata over the unchanged verified Theory439 runtime.

No filesystem view is prepared. The native/Source arm keeps its exact439
configuration and policy gates; reviewed retrieval uses the live440 metadata
through the unchanged435 owner. Checked services retain their existing429 CLI.
Public execution requires a separate root admission of this thin wrapper.
"""
from copy import deepcopy
from hashlib import sha256
import argparse
import importlib.util
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
WRAPPER = 'campaign-code/theory440/runtime/split_route_v1.py'
BASE_CONFIG = 'theory439-search-current-v2.json'
BASE_SHA = 'f57b396168c89af8a909a297a13041881d18aff465e1f420da0dea7854d855f6'
POLICY = 'campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py'
POLICY_SHA = 'a59c27fc85c75251301e44ffde519484accb4cf336bf12186f4552c3ce0f8777'
REVIEWED = 'apoly/reviewed_frontier_qualified_435.py'
REVIEWED_SHA = '4fc1046db621cb6fb41a38693bceda39bb3bf4baaded3b9c2d11cb9fd5af32eb'
SERVICE = 'apoly/checked_source_service_context_429.py'
SERVICE_SHA = '58850da66108bb752e663af794f711c8cb9f8313985b1557e5e6ed61f2b49411'
NATIVE_KEYS = ('entrypoint', 'backend', 'data', 'data_dependency', 'runtime_revision',
    'native_composition_extension', 'native_principal_product_extension',
    'native_recorder_continuation_extension', 'native_recorder_principal_extension',
    'policy_bound_native_search', 'current_native_policy_admission',
    'current_native_policy_metadata_admission', 'theory438_policy_migration')


def need(value, reason):
    if not value:
        raise ValueError(reason)


def zero(value):
    return type(value) is int and value == 0


def contained(relative):
    path = Path(relative)
    target = ROOT / path
    need(not path.is_absolute() and '..' not in path.parts and
         target.resolve() == target and target.is_file(), 'Contained regular file required')
    return target


def pin(relative):
    raw = contained(relative).read_bytes()
    return dict(path=relative, bytes=len(raw), sha256=sha256(raw).hexdigest())


def checked(ref):
    need(type(ref) is dict and set(ref) == {'path', 'bytes', 'sha256'} and
         type(ref['bytes']) is int and ref['bytes'] >= 0 and pin(ref['path']) == ref,
         'Changed exact runtime dependency')
    return json.loads(contained(ref['path']).read_bytes())


def module(relative, expected, name):
    need(pin(relative)['sha256'] == expected, 'Changed inherited runtime implementation')
    spec = importlib.util.spec_from_file_location(name, contained(relative))
    value = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def bindings(config_path, directory, *, candidate=False):
    """Candidate mode is a Python review API only; it grants no public admission."""
    config_ref = pin(config_path)
    config = checked(config_ref)
    base_ref = pin(BASE_CONFIG)
    need(base_ref['sha256'] == BASE_SHA, 'Changed frozen439 configuration')
    baseline = checked(base_ref)
    need(zero(config.get('automatic_promotions')), 'Automatic promotions must be integer zero')
    need(all(key in config and config[key] == baseline[key] for key in NATIVE_KEYS),
         'Theory440 overlay changed an inherited native/backend binding')
    need(config['reviewed_frontier']['entrypoint'] == REVIEWED and
         zero(config['reviewed_frontier'].get('automatic_promotions')) and
         config['reviewed_frontier'].get('native_execution') is False and
         pin(REVIEWED) in config['reviewed_frontier']['operator_dependencies'],
         'Exact reviewed435 owner dependency required')
    need(config['checked_source_services']['entrypoint'] == SERVICE and
         config['checked_source_services']['dispatcher'] == pin(SERVICE),
         'Exact checked-service429 dispatcher required')
    route = config['runtime_overlay440']
    need(route.get('schema') == 'Theory440RuntimeOverlayBinding-v1' and
         route.get('baseline_configuration') == base_ref and
         route.get('implementation') == pin(WRAPPER) and
         route.get('inherited_wrapper') == pin(POLICY) and
         route.get('reviewed_frontend') == pin(REVIEWED) and
         route.get('service_frontend') == pin(SERVICE) and
         route.get('native_configuration_unchanged') is True and
         route.get('new_filesystem_view_required') is False and
         zero(route.get('automatic_promotions')), 'Invalid explicit split-route binding')
    admission_ref = route.get('admission')
    if not candidate:
        admission = checked(admission_ref)
        need(admission.get('schema') == 'Theory440RuntimeOverlayAdmission-v1' and
             admission.get('adjudicated_by') == 'root' and
             admission.get('root_adjudicated') is True and
             admission.get('status') == 'ADMITTED-UNCHANGED-NATIVE-AND-REVIEWED-OVERLAY' and
             admission.get('implementation') == pin(WRAPPER) and
             admission.get('baseline_configuration') == base_ref and
             admission.get('native_contracts_unchanged') is True and
             admission.get('new_filesystem_view_required') is False and
             zero(admission.get('automatic_promotions')), 'Root runtime-overlay admission required')
        review = checked(admission['independent_review'])
        need(type(review.get('status')) is str and review['status'].startswith('PASS'),
             'Independent overlay review has not passed')
        dependencies = admission['dependencies']
        required = {POLICY, REVIEWED, SERVICE, 'AGENTS.md',
            'campaign-code/theory438/policy-migration/migration_contract_v3.py',
            'campaign-code/theory438/review-runtime/readonly-intake-cache-pins-v1.json'}
        need(required <= {ref['path'] for ref in dependencies}, 'Incomplete overlay dependencies')
        for ref in dependencies:
            # Dependency files include Python and Markdown, so hash without JSON decoding.
            need(pin(ref['path']) == ref, 'Changed admitted overlay dependency')
    policy = module(POLICY, POLICY_SHA, 't440_inherited_policy')
    policy.policy()
    view = policy.verify(directory)
    need(view['configuration'] == BASE_CONFIG and view['configuration_sha256'] == BASE_SHA,
         'Split route requires an exact verified439v2 source view')
    policy.configuration_binding(contained(config_path))
    return config, config_ref, policy, view


def run(config_path, directory, arguments, *, candidate=False):
    config, config_ref, policy, view = bindings(config_path, directory, candidate=candidate)
    args = list(arguments)
    if args and args[0] == '--':
        args.pop(0)
    need(args, 'Supply one search command')
    need(not any(x.startswith('--') and len(x.split('=', 1)[0]) > 2 and
                 '--config'.startswith(x.split('=', 1)[0]) for x in args),
         'The configured split route owns the configuration argument')
    inherited = None
    owner = None
    command = args[0]
    try:
        if command == 'query':
            parser = argparse.ArgumentParser(prog='query', allow_abbrev=False)
            parser.add_argument('command', choices=['query'])
            parser.add_argument('question')
            parser.add_argument('--limit', type=int, default=4)
            parser.add_argument('--reviewed-only', action='store_true')
            parser.add_argument('--receiver-scope')
            parser.add_argument('--polarity', choices=['supplied-witness', 'condition',
                'separator', 'missing-witness'])
            parsed = parser.parse_args(args)
            need(not parsed.reviewed_only or not (parsed.receiver_scope or parsed.polarity),
                 'Reviewed-only retrieval has no implicit Source receiver binding')
        elif command == 'info':
            need(args == ['info'], 'Info accepts no forwarded arguments')
        else:
            # Existing router retains its complete parser, guards, policy admission
            # checks, input handling and native interpreter for all other commands.
            inherited, code = policy.run(directory, args)
            need(pin(config_path) == config_ref and policy.verify(directory) == view,
                 'Configuration or inherited view changed during delegated execution')
            bindings(config_path, directory, candidate=candidate)
            return dict(schema='Theory440SplitRuntimeResult-v1',
                review_mode='candidate-private-api' if candidate else 'root-admitted',
                root_admission_pending=candidate, configuration=config_ref,
                inherited_configuration=pin(BASE_CONFIG), execution=inherited,
                reviewed_overlay_applied=False, new_filesystem_view_created=False,
                automatic_promotions=0), code
        reviewed_module = module(REVIEWED, REVIEWED_SHA, 't440_inherited_reviewed')
        owner = reviewed_module.QualifiedReviewedFrontier(config, root=ROOT)
        if command == 'query' and parsed.reviewed_only:
            result = dict(reviewed_frontier=owner.query(parsed.question, parsed.limit))
            code = 0
        else:
            inherited, code = policy.run(directory, args)
            need(code == 0, 'Inherited runtime rejected: ' + inherited.get('stderr', ''))
            result = deepcopy(inherited['result']['result'])
            result['reviewed_frontier'] = (owner.info() if command == 'info'
                else owner.query(parsed.question, parsed.limit))
        owner.verify()
        need(pin(config_path) == config_ref and policy.verify(directory) == view,
             'Configuration or inherited view changed during query')
        bindings(config_path, directory, candidate=candidate)
        return dict(schema='Theory440SplitRuntimeResult-v1',
            review_mode='candidate-private-api' if candidate else 'root-admitted',
            root_admission_pending=candidate, configuration=config_ref,
            inherited_configuration=pin(BASE_CONFIG), reviewed_configuration=config_ref,
            command=command, result=result, inherited_execution=inherited,
            reviewed_overlay_applied=True, reviewed_frontend=pin(REVIEWED),
            new_filesystem_view_created=False, native_contracts_unchanged=True,
            automatic_promotions=0), code
    finally:
        if owner is not None:
            owner.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    sub = parser.add_subparsers(dest='action', required=True)
    runner = sub.add_parser('run', allow_abbrev=False)
    runner.add_argument('--config', required=True)
    runner.add_argument('--directory', required=True)
    runner.add_argument('arguments', nargs=argparse.REMAINDER)
    options = parser.parse_args()
    try:
        result, code = run(options.config, options.directory, options.arguments)
        print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(json.dumps(dict(status='rejected', reason=str(error), automatic_promotions=0)), file=sys.stderr)
        code = 2
    raise SystemExit(code)
