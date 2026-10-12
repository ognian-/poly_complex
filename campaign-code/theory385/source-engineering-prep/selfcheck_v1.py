#!/usr/bin/env python3
"""Bounded operational tests; virtual fixtures never open a campaign."""
from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util
import json
import types
import install_source_roots_v1 as adapter

ROOT = adapter.ROOT
checks = {}


def check(name, condition):
    checks[name] = bool(condition)
    if not condition:
        raise AssertionError(name)


def rejected(f):
    try:
        f()
    except (ValueError, FileNotFoundError):
        return True
    return False


deps = json.loads((adapter.HERE/'dependencies-v1.json').read_bytes())
for ref in deps['dependencies']:
    adapter.read_pin(ROOT, ref)
old = (ROOT/'campaign-code/theory384/publication-prep-v2/publication_io_v1.py').read_bytes()
new = (ROOT/'campaign-code/theory384/publication-prep-v3/publication_io_v1.py').read_bytes()
check('same historical independently reviewed one-line delta', adapter.extend_io(old) == new)
check('duplicate extension rejected', rejected(lambda: adapter.extend_io(new)))
check('changed anchor rejected', rejected(lambda: adapter.extend_io(old.replace(b'poly-assist', b'other'))))
module = types.ModuleType('virtual_io')
module.__file__ = str(ROOT/'campaign-code/theory384/publication-prep-v3/publication_io_v1.py')
exec(compile(new, module.__file__, 'exec'), module.__dict__)
with TemporaryDirectory() as d:
    base = Path(d); root = base/'poly_complex'; root.mkdir()
    for relative in ['poly-assist', 'openai/math', 'openai/math-sibling', 'foreign']:
        (base/relative).mkdir(parents=True)
    module.ROOT = root
    for name, relative in [('repository', 'poly_complex/input'), ('assistant', 'poly-assist/source'), ('math', 'openai/math/source')]:
        p = base/relative; p.write_bytes(b'untouched source')
        check(name+' absolute read accepted', module.path_for(p) == p)
        check(name+' relative read accepted', module.path_for(Path('..')/relative) == p)
    check('repository write accepted', module.path_for('output', write=True) == root/'output')
    for relative in ['poly-assist/source', 'openai/math/source', 'openai/math-sibling/output', 'foreign/output']:
        check(relative+' write rejected', rejected(lambda relative=relative: module.path_for(base/relative, write=True)))
    check('sibling prefix confusion rejected', rejected(lambda: module.path_for('../openai/math-sibling/source')))
    check('parent traversal rejected', rejected(lambda: module.path_for('../openai/math/../../foreign/source')))
    (base/'openai/math/escape').symlink_to(base/'foreign', target_is_directory=True)
    check('allowed source symlink escape rejected', rejected(lambda: module.path_for('../openai/math/escape/source')))
    (root/'escape').symlink_to(base/'foreign', target_is_directory=True)
    check('repository symlink read escape rejected', rejected(lambda: module.path_for('escape/source')))
    check('repository symlink write escape rejected', rejected(lambda: module.path_for('escape/output', write=True)))
    (root/'source-link').symlink_to(base/'openai/math/source')
    check('symlink to allowed source read accepted', module.path_for('source-link') == base/'openai/math/source')
    check('symlink to allowed source write rejected', rejected(lambda: module.path_for('source-link', write=True)))
    (root/'output-link').symlink_to(root/'input')
    check('repository output symlink rejected', rejected(lambda: module.path_for('output-link', write=True)))
    check('source bytes unchanged', (base/'openai/math/source').read_bytes() == b'untouched source')

driver = ROOT/'campaign-code/theory384/engineering-prep/migrate_campaign_v2.py'
spec = importlib.util.spec_from_file_location('future_engineering_only', driver)
migration = importlib.util.module_from_spec(spec); spec.loader.exec_module(migration)
files = migration.plan_files(385)  # Pure in-memory text migration; no capture/install.
publisher = files['publication-prep/publish_scoped_math_v1.py']
parent = json.loads((ROOT/'theory384-search-current-v1.json').read_bytes())
retention = adapter.verify_metadata_retention(publisher, parent)
check('actual future configuration block retains full corpus metadata', retention['status'] == 'PASS')
changed = publisher.replace(b"assert cfg['runtime_revision']['native_rules']", b"cfg['corpus_card_retrieval'] = {}\nassert cfg['runtime_revision']['native_rules']")
check('metadata rewrite rejected', rejected(lambda: adapter.verify_metadata_retention(changed, parent)))
missing = dict(parent); del missing['corpus_card_retrieval']
check('missing inherited metadata rejected', rejected(lambda: adapter.verify_metadata_retention(publisher, missing)))

with TemporaryDirectory() as d:
    root = Path(d)
    for ref in deps['dependencies']:
        target = root/ref['path']; target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(adapter.read_pin(ROOT, ref))
    check('installation plan before actual preparation rejected', rejected(lambda: adapter.plan(root)))
    closure_path = 'campaign-code/theory384/actual-clean-closure-v1.json'
    closure = adapter.canonical(dict(campaign=384, clean_tree=True, goal_complete=False))
    (root/closure_path).parent.mkdir(parents=True, exist_ok=True); (root/closure_path).write_bytes(closure)
    capture_path = 'campaign-code/theory385/continuity-prep/predecessor-capture-v1.json'
    config_ref = next(r for r in deps['dependencies'] if r['path'] == 'theory384-search-current-v1.json')
    capture = adapter.canonical(dict(campaign=385, previous_campaign=384, five_campaign_ordinal=5,
        goal_complete=False, actual_predecessor_closure=adapter.pin(closure, closure_path), current_search=config_ref))
    (root/capture_path).parent.mkdir(parents=True); (root/capture_path).write_bytes(capture)
    pubfiles = {p: raw for p, raw in files.items() if p.startswith('publication-prep/')}
    refs = []
    for relative, raw in pubfiles.items():
        path = 'campaign-code/theory385/'+relative
        target=root/path; target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(raw)
        refs.append(adapter.pin(raw, path))
    receipt = dict(campaign=385, previous_campaign=384, five_campaign_ordinal=5, campaign_opened=False,
        automatic_promotions=0, actual_capture=adapter.pin(capture, capture_path), files=refs)
    receipt_path = root/(adapter.SOURCE+'/migration-receipt-v2.json')
    receipt_path.write_bytes(adapter.canonical(receipt))
    outputs, evidence = adapter.plan(root)
    check('virtual prepared campaign accepted without installation', evidence['status'] == 'PLAN-PASS')
    check('only I/O guard changes', all(raw == (root/(adapter.SOURCE+'/'+name)).read_bytes()
        for name, raw in outputs.items() if name != 'publication_io_v1.py'))
    check('fifth-campaign lock name preserved', b'theory385-publication.lock' in outputs['publication_io_v1.py'])
    check('capture bytes unchanged', (root/capture_path).read_bytes() == capture)
    check('role routing bytes unchanged', outputs['input_versions_v1.py'] == (root/(adapter.SOURCE+'/input_versions_v1.py')).read_bytes())
    check('no installation on plan', not (root/adapter.DEST).exists())
    (root/adapter.DEST).mkdir()
    (root/(adapter.DEST+'/publication_io_v1.py')).write_bytes(b'conflict')
    check('different immutable destination rejected', rejected(lambda: adapter.plan(root)))
    (root/(adapter.DEST+'/publication_io_v1.py')).unlink()
    (root/(adapter.SOURCE+'/publication_io_v1.py')).write_bytes(b'changed dependency')
    check('changed prepared dependency rejected', rejected(lambda: adapter.plan(root)))

print(json.dumps(dict(schema='Theory385ReadOnlySourceAdapterSelfcheck-v1', status='PASS',
    checks=checks, count=len(checks), actual_campaign_opened=False,
    actual_campaign_capture_created=False, protected_effort_credit=0,
    temporary_fixtures_removed=True, automatic_promotions=0,
    boundary='Virtual engineering fixtures and the real inherited configuration-building block; no publication or mathematical execution.'), sort_keys=True, indent=2))
