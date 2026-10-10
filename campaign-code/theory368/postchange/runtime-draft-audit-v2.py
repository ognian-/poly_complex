#!/usr/bin/env python3
"""Static inactive-draft audit. Never imports a search/source module."""
from pathlib import Path
import ast
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def pin(p):
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def read(name):
    return json.loads((OUT / name).read_text())


inputs = read('runtime-draft-input-pins-v1.json')
for ref in inputs['inputs']:
    assert pin(ROOT / ref['path']) == ref
generation = read('runtime-draft-generation-receipt-v1.json')
for ref in generation['files']:
    assert pin(ROOT / ref['path']) == ref
refinement = read('runtime-draft-current-data-refinement-v1.json')
for key in ('original', 'recommended_backend'):
    assert pin(ROOT / refinement[key]['path']) == refinement[key]
final_refinement = read('runtime-draft-final-refinement-v1.json')
for key in ('original_v2', 'recommended_backend'):
    assert pin(ROOT / final_refinement[key]['path']) == final_refinement[key]
py_names = ['runtime-draft-family-v1.py', 'runtime-draft-source-v1.py',
            'runtime-draft-backend-v1.py', 'runtime-draft-backend-v2.py', 'runtime-draft-backend-v3.py',
            'runtime-draft-cli-v1.py', 'runtime-draft-exact-binding-v1.py']
trees = {}
for name in py_names:
    tree = ast.parse((OUT / name).read_text(), filename=name)
    trees[name] = tree
    for node in ast.walk(tree):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, (ast.AnnAssign, ast.AugAssign)) else []
        for target in targets:
            assert not (isinstance(target, ast.Attribute) and isinstance(target.value, ast.Name)
                        and target.value.id in ('legacy', 'planned_helper', 'current_source')), 'Historical/module monkeypatch target'
old = ast.parse((ROOT / 'apoly/theory367_source.py').read_text())
new_family = (OUT / 'runtime-draft-family-v1.py').read_text().replace('Theory368FullScoredMetadataFamilies-v1', 'Theory367FullScoredMetadataFamilies-v1')
new = ast.parse(new_family)


def bodies(tree):
    result = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            result[node.name] = ast.dump(node, include_attributes=False)
    return result


assert bodies(old) == bodies(new), 'Undeclared family scoring/order/class change'
source = (OUT / 'runtime-draft-source-v1.py').read_text()
backend = (OUT / 'runtime-draft-backend-v3.py').read_text()
assert backend.count("EXTENSION_SHA='PENDING'") == 1
assert (OUT / 'runtime-draft-family-v1.py').read_text().count("FAMILY_SHA='PENDING'") == 1
assert backend.index('legacy.Parent.__init__') < backend.index('self._current365_source = current_source.Source(') < backend.index('self._capture_runtime_contract()') < backend.index('planned_helper.BatchPlannedSnapshot(')
assert backend.index('config is not None and (') < backend.index('legacy.Parent.__init__')
assert 'legacy.native_engine(' in backend and 'legacy.AtlasObjectBoundSearch._runtime_invariants(self)' in backend
assert 'self._current365_source.verify_extra()' in backend
assert '_sealed_current_source_helper' in backend and '_current_source_contract' in backend
assert "manifest.get('current') != CURRENT" in backend
assert "manifest.get('root_review_accepted') is not True" in backend
assert 'type(config) is not dict' in backend
assert 'type(config[key]) is not str' in backend
for text in ('semantic_execution=False', 'written_recipes_are_native_ports=False',
             'new_native_rules=0', 'native_rules=427', 'native_interfaces=439', 'SourceCard_cast=False'):
    assert text in source
cfg = read('runtime-draft-current-v1.json')
assert cfg['draft_only'] and not cfg['actual_current368_installed']
assert cfg['backend'] == 'theory368_live_search_current'
assert set(cfg['data']) == {'atlas', 'grammar', 'coordinates', 'registry'}
assert cfg['data']['registry'] == 'adjudication/theory267/operational-records-v1.jsonl.gz'
assert 'sha' not in cfg['runtime_revision'] and 'sha256' not in cfg['runtime_revision']
assert cfg['runtime_revision']['new_native_rules'] == cfg['runtime_revision']['new_native_interfaces'] == 0
assert cfg['runtime_revision']['native_rules'] == 427 and cfg['runtime_revision']['native_interfaces'] == 439
routes = {'current_context_publication': 'theory368-publication.json',
          'current_root_adjudication': 'theory368-commitment-adjudication-v1.json',
          'retained_question_context': 'theory368-question-context-v1.json',
          'source_context_manifest': 'theory368-source-context-manifest-v1.json',
          'manual': 'theory368-search-manual-v1.md'}
assert all(cfg[k] == v for k, v in routes.items())
assert all(v in source for k, v in routes.items() if k != 'manual')
plan = read('runtime-draft-installation-plan-v1.json')
dag = {row['node']: set(row['depends_on']) for row in plan['dependency_DAG']}
remaining = dict(dag)
removed = []
while remaining:
    available = sorted(node for node, deps in remaining.items() if not deps.intersection(remaining))
    assert available, 'Dependency DAG cycle'
    for node in available:
        removed.append(node)
        del remaining[node]
cli = (OUT / 'runtime-draft-cli-v1.py').read_text()
assert 'cli.dispatch =' not in cli and 'cli.load_config =' not in cli
assert "if args.command=='mechanisms':" in cli and 'ReviewedMechanismService' in cli
assert 'attach_declaration_cautions(dispatch(args,config),args,config)' in cli
assert 'live.close()' in cli and 'independently supplied --goal' in cli
receipt = dict(schema='Theory368InactiveRuntimeStaticAudit-v1', status='PASS-static-only',
    code=pin(Path(__file__)), generated_code_files_parsed=len(py_names),
    input_pins_verified=len(inputs['inputs']), family_algorithm_AST_identical_after_declared_schema_normalization=True,
    current_source_before_owner_capture=True, stale_supplied367_data_rejected_before_construction=True,
    no_historical_module_assignments=True, no_config_extension_digest_cycle=True,
    current_field_routes_match368=True, dependency_order=removed,
    native_rules=427,native_interfaces=439,new_native_rules=0,new_native_interfaces=0,
    recommended_backend=pin(OUT/'runtime-draft-backend-v3.py'),
    actual_current368_installed=False, Source_imports=0,Source_instances=0,
    native_calls=0,automatic_promotions=0,
    limits=['AST/content/DAG checks only; code was not imported or run.',
            'Actual owner initialization, full pin/alias contract comparison, documented recipes and permanent-poison controls remain root-required.',
            'Root must verify every exact display binding and all current-facet references before admission.'])
p = OUT / 'runtime-draft-audit-receipt-v2.json'
assert not p.exists()
p.write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
print(json.dumps(receipt))
