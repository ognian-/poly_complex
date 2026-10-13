#!/usr/bin/env python3
"""Theory398 preview/capture adapter for the exact reviewed Theory397 closure.

Capture requires the predecessor's real clean, committed, pushed closure.
All writes are immutable engineering staging. Only root installs an opening.
"""
from pathlib import Path
from hashlib import sha256
import argparse, ast, importlib.util, inspect, io, json, re, tokenize

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
MANIFEST_PATH = str((HERE / 'actual-closure-sources-v1.json').relative_to(ROOT))


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pin(path):
    need(type(path) is str and not Path(path).is_absolute(), 'Relative literal dependency required')
    target = ROOT / path
    need(target.resolve() == target and target.resolve().is_relative_to(ROOT)
         and not target.is_symlink(), 'Contained literal dependency required')
    raw = target.read_bytes()
    need(len(raw) < 100_000_000, 'Individual dependency exceeds decimal 100MB')
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def read(path):
    return json.loads((ROOT / path).read_bytes())


manifest = read(MANIFEST_PATH)


def check_dependencies():
    need(manifest['campaign'] == 398 and manifest['previous_campaign'] == 397,
         'Wrong reviewed transition campaign')
    need(type(manifest['automatic_promotions']) is int and manifest['automatic_promotions'] == 0,
         'Transition authority changed')
    for role in ('previous_namespace_transition', 'previous_actual_closure_transition',
                 'actual_closure', 'actual_closure_helper', 'reviewed_installed_closure',
                 'publication_engineering_controls'):
        ref = manifest[role]
        need(type(ref['bytes']) is int and pin(ref['path']) == ref,
             'Changed reviewed transition dependency: ' + ref['path'])


check_dependencies()
spec = importlib.util.spec_from_file_location('theory398_prior_namespace_transition',
                                             ROOT / manifest['previous_namespace_transition']['path'])
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
base = prior.configured_base()
original_preview = base.preview


def campaign(n):
    need(type(n) is int and n == 398, 'Only the unopened Theory398 successor is supported')


def translate_397(source, n):
    campaign(n)
    mapping = {396: 397, 397: 398, 398: 399}
    tokens = []
    for token in tokenize.generate_tokens(io.StringIO(source).readline):
        text = token.string
        if token.type == tokenize.NUMBER and text in map(str, mapping):
            text = str(mapping[int(text)])
        elif token.type in (tokenize.STRING, tokenize.COMMENT, tokenize.NAME,
                            getattr(tokenize, 'FSTRING_MIDDLE', -1)):
            historical = {f'__UNCHANGED_RUNTIME_{i}__': name for i, name in enumerate(
                dict.fromkeys(re.findall(r'apoly/[A-Za-z0-9_]+\.py', text)))}
            for tag, name in historical.items():
                text = text.replace(name, tag)
            text = re.sub(r'(?i)(theory)(396|397|398)(?![0-9])',
                          lambda m: m[1] + str(mapping[int(m[2])]), text)
            text = re.sub(r'\bt397(?=[-_])', 't398', text)
            for tag, name in historical.items():
                text = text.replace(tag, name)
        tokens.append(token._replace(string=text))
    result = tokenize.untokenize(tokens)
    ast.parse(result)
    for runtime in re.findall(r'apoly/[A-Za-z0-9_]+\.py', source):
        need(result.count(runtime) == source.count(runtime), 'Historical runtime identity changed')
    return result


def engine(n):
    campaign(n)
    check_dependencies()
    outputs = prior.engine(n)
    old = f'campaign-code/theory{n}/closure-prep/finish_campaign_v5.py'
    need(len(outputs) == 12 and old in outputs, 'Inherited engine inventory differs')
    outputs.pop(old)
    for role, name in [('actual_closure', 'finish_campaign_v6.py'),
                       ('actual_closure_helper', 'closure_receipt_views_v1.py')]:
        path = f'campaign-code/theory{n}/closure-prep/' + name
        need(path not in outputs, 'Unexpected engine role collision')
        outputs[path] = translate_397((ROOT / manifest[role]['path']).read_text(), n).encode()
    need(len(outputs) == 13 and all(len(raw) < 1_000_000 for raw in outputs.values()),
         'Engine role count or inherited compact size bound differs')
    need(not any(p.endswith('blind-reference-namespace-v1.json') for p in outputs),
         'Future blind declaration must be fresh')
    return outputs


def execution_dependencies():
    check_dependencies()
    return dict(closure_implementation=manifest['actual_closure'],
                closure_receipt_helper=manifest['actual_closure_helper'],
                reviewed_transition_sources=pin(MANIFEST_PATH),
                transition_implementation=pin(str(Path(__file__).resolve().relative_to(ROOT))))


def declared_verifier(n, validation, actual_closure, actual_helper):
    campaign(n)
    check_dependencies()
    need(validation['closure_implementation'] == actual_closure == manifest['actual_closure'],
         'Validation does not pin the exact reviewed Theory397 v6 closure')
    need(actual_helper == manifest['actual_closure_helper'], 'Actual closure helper differs')
    # v6 did not emit this field. Its absence is preserved, never retrospectively
    # represented as an existing validation claim. This transition captures it.
    if 'closure_receipt_helper' in validation:
        need(validation['closure_receipt_helper'] == actual_helper,
             'Explicit predecessor helper declaration differs')
    return actual_closure['path']


def predecessor_verifier(n, pointer):
    campaign(n)
    receipt = base.read(pointer['actual_clean_closure'])
    validation = base.read(receipt['validation'])
    return declared_verifier(n, validation, pin(validation['closure_implementation']['path']),
                             pin(manifest['actual_closure_helper']['path']))


def replace_once(source, old, new):
    need(source.count(old) == 1, 'Changed capture adaptation anchor: ' + old[:100])
    return source.replace(old, new)


def configured_base():
    """Use actual reviewed capture logic; add exact execution provenance only."""
    base.engine = engine
    base.campaign = campaign
    base.predecessor_verifier = predecessor_verifier
    # Start from the hash-pinned original function instead of copying historical
    # receipts or extracting a previously dynamically compiled function.
    source = inspect.getsource(prior.original.imported_original_capture())
    source = source.replace('captures-v10/', 'captures-v1/').replace('staging-v10/', 'staging-v1/')
    source = replace_once(source, '    outputs=engine(n)',
                          '    dependencies=execution_dependencies()\n    outputs=engine(n)')
    source = replace_once(source, "    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)",
                          "    captured['actual_predecessor_execution_dependencies']=dependencies\n"
                          "    need(execution_dependencies()==dependencies,'Execution dependencies changed during capture')\n"
                          "    outputs[f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']=encode(captured)")
    source = replace_once(source, "actual_clean_predecessor=final_ref,outputs=staged,",
                          "actual_clean_predecessor=final_ref,actual_predecessor_execution_dependencies=dependencies,outputs=staged,")
    base.execution_dependencies = execution_dependencies
    exec(compile(source, str(Path(__file__).resolve()) + ':reviewed-capture', 'exec'), base.__dict__)
    return base


def preview(n, request):
    campaign(n)
    current = configured_base()
    capture_manifest = current.read(str((current.OUT / f'captures-v1/theory{n}/capture-manifest-v1.json').relative_to(ROOT)))
    deps = execution_dependencies()
    need(capture_manifest['actual_predecessor_execution_dependencies'] == deps,
         'Capture execution dependencies differ from reviewed transition')
    capture = current.read(capture_manifest['outputs'][f'campaign-code/theory{n}/prep/predecessor-capture-v1.json']['preview'])
    need(capture['actual_predecessor_execution_dependencies'] == deps,
         'Predecessor capture execution dependencies differ')
    return original_preview(n, request)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['plan', 'capture', 'preview'], nargs='?', default='plan')
    parser.add_argument('--campaign', type=int, required=True)
    parser.add_argument('--request')
    args = parser.parse_args()
    campaign(args.campaign)
    if args.stage == 'plan':
        outputs = engine(args.campaign)
        result = dict(schema='Theory398ActualClosureTransitionPlan-v1', status='ENGINE-PLAN-ONLY',
                      campaign=398, generated_files=[dict(path=p, bytes=len(raw), sha256=sha256(raw).hexdigest())
                                                     for p, raw in outputs.items()],
                      actual_predecessor_execution_dependencies=execution_dependencies(),
                      unchanged_publication_roles=11, engine_roles=13,
                      actual_campaign_opened=False, repository_writes=0, automatic_promotions=0)
    elif args.stage == 'capture':
        result = configured_base().capture(args.campaign)
    else:
        need(args.request, 'Explicit root opening request required')
        result = preview(args.campaign, args.request)
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
