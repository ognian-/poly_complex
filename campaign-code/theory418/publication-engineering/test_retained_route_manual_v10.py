"""Exercise the staged route guards with actual frozen input and hostile copies."""
from pathlib import Path
import ast, copy, json, sys
from hashlib import sha256

R = Path(__file__).resolve().parents[3]
E = Path(__file__).parent
sys.path.insert(0, str(R / 'campaign-code/theory418/publication-prep'))
from campaign_context_v2 import load_capture
from publication_io_v1 import read, pin

staged = E / 'proposed-helpers-v10/publication-prep/publish_scoped_math_v3.py'
tree = ast.parse(staged.read_text())
start = next(i for i, n in enumerate(tree.body) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'policy_route' for t in n.targets))
end = next(i for i, n in enumerate(tree.body[start:], start) if isinstance(n, ast.Assign) and any(isinstance(t, ast.Subscript) and isinstance(t.value, ast.Name) and t.value.id == 'cfg' and isinstance(t.slice, ast.Constant) and t.slice.value == 'policy_bound_native_search' for t in n.targets))
code = compile(ast.Module(body=tree.body[start:end+1], type_ignores=[]), str(staged), 'exec')
capture = load_capture()
cfg = read(capture['current_search']['path'])
assert cfg['entrypoint'] == 'apoly/current_atlas_search_417.py'
assert (capture['native_rules'], capture['native_interfaces'], capture['current_entrypoint_rule_union'], capture['current_entrypoint_interface_union']) == (427, 439, 436, 443)

def run(c):
    env = dict(copy=copy, previous_cfg=c, cfg=copy.deepcopy(c), capture=capture, pin=pin)
    exec(code, env)
    return env['cfg']['policy_bound_native_search']

actual = run(cfg)
assert actual['entrypoint'] == 'apoly/policy_bound_search_417.py'
assert actual['prepare'] == 'python3 apoly/policy_bound_search_417.py prepare --directory SIBLING_DIRECTORY --config theory418-search-current-v1.json'
assert actual['run'] == 'python3 apoly/policy_bound_search_417.py run --directory SIBLING_DIRECTORY -- COMMAND'
hostiles = []
for name, mutate in (
    ('unrecognized_418_wrapper', lambda c: c['policy_bound_native_search'].update(entrypoint='apoly/policy_bound_search_418.py')),
    ('changed_implementation', lambda c: c['policy_bound_native_search']['implementation'].update(sha256='0'*64)),
    ('changed_qualified_entrypoint', lambda c: c['policy_bound_native_search']['qualified_entrypoint'].update(sha256='0'*64)),
    ('changed_policy_pin', lambda c: c['policy_bound_native_search']['current_policy'].update(sha256='0'*64)),
    ('changed_native_counts', lambda c: c['policy_bound_native_search'].update(native_rules=428)),
    ('automatic_promotion', lambda c: c['policy_bound_native_search'].update(automatic_promotions=1)),
):
    c = copy.deepcopy(cfg); mutate(c)
    try:
        run(c)
    except AssertionError:
        hostiles.append(dict(name=name, rejected=True))
    else:
        raise AssertionError('Hostile route accepted: '+name)

manual = R / 'campaign-code/theory418/root/manual-input-v2.md'
m = manual.read_text()
assert 'current_atlas_search_418.py' not in m and 'policy_bound_search_418.py' not in m
assert 'current_atlas_search_417.py' in m and 'policy_bound_search_417.py' in m
assert 'theory418-search-current-v1.json' in m
publisher_text = staged.read_text()
preflight_text = (E / 'proposed-helpers-v10/publication-prep/preflight_v3.py').read_text()
assert publisher_text.count('manual-input-v2.md') == 2 and 'manual-input-v1.md' not in publisher_text
assert preflight_text.count('manual-input-v2.md') == 1 and 'manual-input-v1.md' not in preflight_text

def file_pin(p):
    b=p.read_bytes(); return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
result=dict(schema='Theory418RetainedRouteManualHelperValidation-v1', status='PASS',
    staged_publisher=file_pin(staged), staged_preflight=file_pin(E / 'proposed-helpers-v10/publication-prep/preflight_v3.py'),
    manual=file_pin(manual), frozen_configuration=capture['current_search'], actual_route=actual,
    source_native_rules=427, source_native_interfaces=439, current_entrypoint_rules=436, current_entrypoint_interfaces=443,
    hostile_checks=hostiles, root_adjudicated=False, automatic_promotions=0,
    scope='Read-only execution of exact staged policy-route guard block against actual frozen configuration plus explicit hostile copies; full publication preview remains root-owned.')
(E / 'retained-route-manual-validation-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(dict(status='PASS',actual_route=actual['entrypoint'],hostile_checks=len(hostiles),manual=str(manual.relative_to(R))),indent=2))
