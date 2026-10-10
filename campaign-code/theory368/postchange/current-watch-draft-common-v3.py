"""Pure preparation/receipt utilities; no index, Source or owner imports."""
from __future__ import annotations
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import ast
import gzip
import json
import runpy
import sys

sys.dont_write_bytecode = True
OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[2]
OUTPUT = OWN / 'current-watch-output-v1'
PORTFOLIO = 'campaign-code/theory368/scope-design/prospective-portfolio-v2.json'
SCIENCE = 'campaign-code/theory368/postchange/root-science-adjudication-v2.json'
FINALIZER = OWN / 'continuity-draft-finalize-helper-v2.py'
FAMILIES = 'theory368-metadata-family-map-v1.json'
#Exact public definitions are activated only after all actual gates pass.
#Their original modules import owner classes, so those modules are never loaded.
DEFINITIONS = [
 ('apoly/federated_atlas.py', ['canonical', 'sha_file']),
 ('apoly/theory258_lowering.py', ['STOP', 'NORMAL', 'tokens']),
 ('apoly/theory258_search.py', ['TextIndex']),
 ('apoly/theory267_retrieval.py', ['DeterministicTextIndex']),
 ('apoly/theory269_source_annotations.py', ['apply_clarifications']),
 ('apoly/theory323_source.py', ['metadata_rows', 'annotate']),
 ('apoly/theory253_global_index.py', ['IndexedHandle', '_semantic_digest', 'grammar_chain', 'coordinate_chain']),
 ('campaign-code/theory368/scope-design/run_metadata_arm_v1.py', ['seal', 'metadata_query'])]
FORBIDDEN = {'QuestionSearch', 'QuestionLowerer', 'DirectQuestionSearch',
             'ManagedGlobalMechanismIndex', 'GlobalMechanismIndex',
             'PersistentFederatedAtlas', 'AtlasObjectBoundSearch',
             'Source', 'SourceCard', 'install', 'append_probe', '__import__',
             'eval', 'exec', 'import_module'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def now():
    return datetime.now(timezone.utc).isoformat()


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False,
                      allow_nan=False).encode()


def digest(value):
    return sha256(canonical(value)).hexdigest()


def path(value):
    p = Path(value)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    require(p.is_relative_to(ROOT), 'Repository input outside root')
    return p


def read(value):
    p = path(value)
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == '.gz' else raw)


def pin(value):
    p = path(value)
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def verify(ref):
    require(isinstance(ref, dict) and {'path', 'bytes', 'sha256'} <= set(ref), 'Missing actual repository pin')
    require(pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')},
            'Changed actual repository evidence: ' + ref['path'])
    return ref


def pinned(ref):
    verify(ref)
    return read(ref['path'])


def pointer(value, address):
    for part in address.split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def record_ref(container, address, value):
    return dict(manifest=container, json_pointer=address, canonical_sha256=digest(value), full_record_preserved=True)


def verify_record(ref):
    value = pointer(pinned(ref['manifest']), ref['json_pointer'])
    require(digest(value) == ref['canonical_sha256'], 'Changed exact full-context record')
    return value


def file_sha(p):
    h = sha256()
    with Path(p).open('rb') as f:
        for block in iter(lambda: f.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def verify_external(ref):
    require(isinstance(ref, dict) and {'path', 'bytes', 'sha256'} <= set(ref), 'Missing closed warm-cache witness')
    p = Path(ref['path'])
    require(p.is_absolute() and p.resolve() == p and p.is_file() and not p.is_symlink() and
            p.stat().st_size == ref['bytes'] and file_sha(p) == ref['sha256'],
            'Changed/nonliteral existing warm-cache witness: ' + str(p))


def write(filename, value):
    p = OWN / filename
    require(p.parent == OWN and filename.startswith('current-watch-draft-'), 'Draft output outside ownership')
    with p.open('xb') as f:
        f.write(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False).encode() + b'\n')
    return pin(p)


def output_write(relative, value):
    p = OUTPUT / relative
    require(p.resolve().is_relative_to(OUTPUT) and p.parent.is_dir(), 'Unprepared or escaping metadata output route')
    raw = json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False).encode() + b'\n'
    with p.open('xb') as f:
        f.write(gzip.compress(raw, mtime=0) if p.suffix == '.gz' else raw)
    return pin(p)


def named(node):
    if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
        return [node.name]
    if isinstance(node, ast.Assign):
        return [t.id for t in node.targets if isinstance(t, ast.Name)]
    return []


def definition_spec():
    rows = []
    for module, names in DEFINITIONS:
        tree = ast.parse(path(module).read_text())
        selected = {n: node for node in tree.body for n in named(node) if n in names}
        require(set(selected) == set(names), 'Public function closure changed: ' + module)
        for name in names:
            node = selected[name]
            require(not any(isinstance(n, (ast.Import, ast.ImportFrom)) for n in ast.walk(node)),
                    'Selected public definition imports a module')
            loaded = {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
            require(not loaded & FORBIDDEN, 'Selected public definition reaches an owner/native action')
            rows.append(dict(module=pin(module), definition=name, start_line=node.lineno,
                end_line=node.end_lineno, ast_sha256=sha256(ast.dump(node, include_attributes=False).encode()).hexdigest(),
                loaded_names=sorted(loaded), no_import_statements=True, no_owner_native_calls=True))
    return dict(schema='Theory368PurePublicMetadataDefinitionClosure-v1', automatic_promotions=0,
        definitions=rows, definition_count=len(rows), runtime_repository_module_imports=0,
        selected_code_unchanged=True, no_module_top_level_or_owner_definitions_executed=True,
        activation_requires_actual_closed_owner_and_current_publication=True)


def activate_public_metadata(expected_spec):
    #This is function-level activation of reviewed immutable source definitions,
    #not module import, monkeypatching or replacement of a live owner.
    require(definition_spec() == expected_spec, 'Reviewed public metadata AST closure changed')
    from collections import Counter, defaultdict
    from copy import deepcopy
    from dataclasses import dataclass
    from typing import Any
    import hashlib
    import math
    import re
    ns = dict(__name__='__main__', Counter=Counter, defaultdict=defaultdict,
              deepcopy=deepcopy, dataclass=dataclass, Any=Any, hashlib=hashlib,
              math=math, re=re, json=json, Path=Path, digest=digest)
    for module, names in DEFINITIONS:
        tree = ast.parse(path(module).read_text())
        nodes = {n: node for node in tree.body for n in named(node) if n in names}
        code = ast.Module(body=[nodes[n] for n in names], type_ignores=[])
        exec(compile(ast.fix_missing_locations(code), module + ':reviewed-public-definitions', 'exec', dont_inherit=True), ns)
    return ns


def check_historical_prefix(raw, prefix):
    retained=raw[:prefix['bytes']]
    require(sha256(retained).hexdigest() == prefix['sha256'] and len(retained) == prefix['bytes'] and
            len(retained.splitlines()) == prefix['events'] == 835 and retained.endswith(b'\n'),
            'Frozen historical835 ledger prefix changed')
    return retained


def frozen_context():
    """Validate historical input and its immutable prefix, not a stale ledger tip.

    The whole-ledger835 check belongs to prospective append finalization. This
    watcher preserves and validates that prefix even after legitimate appends.
    No receipt or new interpretation is produced by this read-only projection.
    """
    finalizer = runpy.run_path(str(FINALIZER))
    for key, expected_key in (('PORTFOLIO','PORTFOLIO_SHA256'),('SOURCE_READY','SOURCE_READY_SHA256'),
                             ('RUNTIME_CONFIGURATION','RUNTIME_CONFIGURATION_SHA256'),
                             ('RUNTIME_REVIEW','RUNTIME_REVIEW_SHA256'),
                             ('ROOT_ADJUDICATION','ROOT_ADJUDICATION_SHA256')):
        require(pin(finalizer[key])['sha256'] == finalizer[expected_key], 'Changed historical actual runtime binding: ' + key)
    names={'adjudication':'ROOT_ADJUDICATION','additions':'ADDITIONS','facets':'FACETS',
           'design':'LEDGER_DESIGN','portfolio':'PORTFOLIO','view':'VIEW',
           'source_ready':'SOURCE_READY','runtime_config':'RUNTIME_CONFIGURATION','runtime_review':'RUNTIME_REVIEW'}
    b={name:read(finalizer[key]) for name,key in names.items()}
    a=b['adjudication']
    require(a.get('adjudicated_by') == 'root' and a.get('mathematical_admission_completed') is True and
            a['component_count'] == len(a['components']) == 44 and a.get('automatic_promotions') == 0,
            'Historical root44 scientific admission missing')
    require(len(b['additions']['parents']) == 63 and len(b['facets']['facets']) == 42 and
            sum(x['old_operative_incidence_count'] for x in b['additions']['parents']) == 804 and
            sum(x['new_facet_parent_binding_count'] for x in b['additions']['parents']) == 183,
            'Frozen original804/new183 coverage changed')
    prefix=b['design']['current_prefix']
    with path(finalizer['LEDGER']).open('rb') as stream:
        raw=stream.read(prefix['bytes'])
    b['ledger_raw']=check_historical_prefix(raw,prefix)
    ready,cfg,review=b['source_ready'],b['runtime_config'],b['runtime_review']
    require(ready.get('authorized_by') == '/root' and ready.get('portfolio') == finalizer['PORTFOLIO'] and
            all(ready.get(k) is True for k in ('root_ready','blind_ready','source_runner_authorized',
                'immutable_inputs_and_code_reviewed','optimized_runtime_reviewed')),
            'Actual old Source293 readiness missing')
    require(ready.get('runtime_configuration') == pin(finalizer['RUNTIME_CONFIGURATION']) and
            ready.get('runtime_review') == pin(finalizer['RUNTIME_REVIEW']) and
            review.get('adjudicated_by') == 'root' and review.get('status') == 'PASS' and
            review.get('runtime_configuration') == pin(finalizer['RUNTIME_CONFIGURATION']) and
            review.get('default_search_changed') is False and review.get('native_rules') == 427 and
            review.get('native_interfaces') == 439 and cfg.get('backend') == 'theory368_batch_planned_live_search' and
            cfg.get('current_context_publication') == 'theory367-publication.json' and
            cfg.get('default_search_changed') is False,
            'Actual old Source293 qualified runtime changed')
    portfolio=b['portfolio']
    required=[pin(PORTFOLIO),portfolio['complete_retained_contexts'],portfolio['authoritative_scope'],
        portfolio['immutable_predecessor'],portfolio['opening_gate'],portfolio['blind_packet'],
        portfolio['baseline_configuration'],portfolio['baseline_manual'],portfolio['baseline_original_question_context'],
        *portfolio['code_pins'],pin(finalizer['RUNTIME_CONFIGURATION']),pin(finalizer['RUNTIME_REVIEW'])]
    ready_pins={r['path']:r for r in ready['pins']}
    for ref in required:
        require(ready_pins.get(ref['path']) == ref, 'Historical readiness pin omitted: ' + ref['path'])
        verify(ref)
    for doc in (ready,cfg,review):
        require(doc.get('automatic_promotions') == 0, 'Historical automatic promotion boundary changed')
    return finalizer,b


def gate_inputs(inputs):
    require(inputs.get('schema') == 'Theory368PostpublicationMetadataInputs-v1' and
            inputs.get('adjudicated_by') == 'root' and inputs.get('automatic_promotions') == 0 and
            inputs.get('actual_receipts_verified_for_preparation') is True,
            'Actual root post-publication input seal missing')
    for key in ('old_complete_Source293', 'configuration', 'root_scientific_adjudication',
                'publication', 'installed_search', 'closed_current_operator'):
        pinned(inputs.get(key))
    require(inputs['root_scientific_adjudication'] == pin(SCIENCE), 'Frozen root-v2 science binding changed')
    finalizer, baseline = frozen_context()
    finalizer['old_source'](inputs['old_complete_Source293'], baseline)
    cfg, publication, install, operator = [pinned(inputs[k]) for k in
        ('configuration', 'publication', 'installed_search', 'closed_current_operator')]
    require(cfg.get('backend') == 'theory368_live_search_current' and
            cfg.get('current_context_publication') == 'theory368-publication.json',
            'Metadata watch still points to old/prepublication data')
    require(publication.get('status') == 'PASS' and publication.get('adjudicated_by') == 'root' and
            publication.get('actual_append_only_publication_completed') is True and
            publication.get('root_scientific_adjudication') == pin(SCIENCE), 'Actual publication receipt missing')
    require(install.get('status') == 'PASS' and install.get('actual_installed_search_checks_completed') is True and
            install.get('actual_backend') == cfg['backend'] and install.get('configuration') == inputs['configuration'] and
            install.get('publication') == inputs['publication'] and
            install.get('root_scientific_adjudication') == pin(SCIENCE), 'Installed current368 receipt missing')
    require(operator.get('status') == 'PASS' and operator.get('actual_backend') == cfg['backend'] and
            operator.get('configuration') == inputs['configuration'] and
            operator.get('actual_instance_closed') is True and operator.get('all_actual_owners_closed') is True and
            operator.get('publication') == inputs['publication'], 'Installed current owner must actually close first')
    require(inputs.get('expected_complete_metadata_index_digest') == operator.get('complete_metadata_index_digest') ==
            install.get('complete_index_digest'), 'Actual closed operator and installed metadata index seals differ')
    warm = inputs.get('existing_closed_warm_cache')
    require(isinstance(warm, dict) and warm == operator.get('existing_closed_warm_cache'),
            'Actual closed current operator warm-cache witnesses missing')
    root_digest = pin(cfg['data']['atlas'])['sha256']
    require(warm.get('root_digest') == root_digest, 'Warm cache belongs to a different atlas')
    for key in ('database', 'entry_owner', 'cache_owner', 'lease'):
        verify_external(warm.get(key))
    db = Path(warm['database']['path'])
    require(db.name == 'index.sqlite' and db.parent.name == root_digest and
            Path(warm['entry_owner']['path']) == db.parent / '.entry.json' and
            Path(warm['lease']['path']) == db.parent / '.lease', 'Noncanonical existing warm-cache routes')
    supplement = inputs.get('additional_metadata_portfolio')
    require(inputs.get('required_supplement_direction_count') == 4 and supplement is not None,
            'Complete current watch must include all four accepted reopening directions and parent bindings')
    if supplement:
        portfolio = pinned(supplement)
        require(portfolio.get('direction_count') == 4, 'All four accepted supplemental directions are mandatory')
        descriptor = pinned(portfolio['descriptor'])
        review = pinned(portfolio['root_supplement_adjudication'])
        require(review.get('adjudicated_by') == 'root' and review.get('automatic_promotions') == 0 and
                review.get('descriptor') == portfolio['descriptor'],
                'Actual supplement root review does not bind the query descriptor')
        publication_supplement = publication.get('actual_supplement_bindings')
        require(isinstance(publication_supplement, dict) and
                publication_supplement.get('descriptor') == portfolio['descriptor'] and
                publication_supplement.get('root_supplement_adjudication') == portfolio['root_supplement_adjudication'] and
                publication_supplement.get('complete_publication_with_supplement_verified') is True,
                'Metadata supplement queries require their actual installed publication')
    for doc in (cfg, publication, install, operator):
        require(doc.get('automatic_promotions') == 0, 'Automatic promotion boundary changed')
    return cfg, warm


def data_graph(cfg):
    #Same manifest traversal as the reviewed standalone preparer, with the
    #actual current family map rather than its historical367 filename.
    rows = {}
    def add(p, expected=None):
        r = pin(p)
        require(expected is None or r['sha256'] == expected, 'Changed canonical source link: ' + p)
        require(p not in rows or rows[p] == r, 'Conflicting canonical metadata pin')
        rows[p] = r
    p = cfg['data']['atlas']
    while True:
        add(p); d = read(p)
        for r in d['deltas'].values():
            add(r['path'], r['file_sha256'])
        if not d.get('parent_manifest'):
            add(d['parent'], d['parent_file_sha256']); break
        p = d['parent_manifest']; add(p, d['parent_manifest_sha256'])
    p = cfg['data']['grammar']
    while True:
        add(p); d = read(p); add(d['delta_path'], d['delta_sha256'])
        if not d.get('parent_manifest'):
            add(d['parent']); break
        p = d['parent_manifest']; add(p, d['parent_manifest_sha256'])
    p = cfg['data']['coordinates']
    while True:
        add(p); d = read(p); add(d['jsonl'], d['jsonl_sha256'])
        if not d.get('parent_delta'):
            first = int(Path(p).stem.split('-')[0].removeprefix('theory'))
            if d.get('parent_count', 0):
                add('theory196-coordinate-registry.json'); add(read('theory196-coordinate-registry.json')['jsonl'])
                for number in range(196, first):
                    m = 'theory' + str(number) + '-coordinate-delta.json'; add(m)
                    z = read(m); add(z['jsonl'], z['jsonl_sha256'])
            break
        p = d['parent_delta'].replace('.jsonl', '.json')
    for p in ('theory266-coordinate-erratum.json', 'theory267-coordinate-bindings.json',
              'theory269-source-clarifications.json', FAMILIES):
        add(p)
    return list(rows.values())
