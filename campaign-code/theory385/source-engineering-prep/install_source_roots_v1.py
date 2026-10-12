#!/usr/bin/env python3
"""Append-only operational adapter, only after actual Theory385 preparation."""
from hashlib import sha256
from pathlib import Path
import argparse
import ast
import copy
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = 'campaign-code/theory385/publication-prep'
DEST = 'campaign-code/theory385/publication-prep-v2'
ANCHOR = "        allowed |= value.is_relative_to(ROOT.parent / 'poly-assist')\n"
ADDITION = "        allowed |= value.is_relative_to(ROOT.parent / 'openai' / 'math')\n"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def canonical(value):
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False)+'\n').encode()


def pin(raw, path):
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def literal(root, relative):
    path = root / relative
    require(not Path(relative).is_absolute() and path.resolve() == path
            and path.is_relative_to(root), 'Nonliteral repository path: '+relative)
    return path


def read_pin(root, ref):
    raw = literal(root, ref['path']).read_bytes()
    require(pin(raw, ref['path']) == ref, 'Changed pin: '+ref['path'])
    return raw


def extend_io(raw):
    text = raw.decode()
    require(text.count(ANCHOR) == 1 and ADDITION not in text,
            'Expected the exact unextended read-only guard')
    result = text.replace(ANCHOR, ANCHOR+ADDITION).encode()
    ast.parse(result)
    return result


def verify_metadata_retention(publisher, parent):
    """Execute only the actual configuration-building block with typed stubs."""
    metadata = parent.get('corpus_card_retrieval')
    require(isinstance(metadata, dict), 'Missing inherited corpus-card metadata')
    require(metadata.get('automatic_promotions') == 0
            and metadata.get('default_native_route_changed') is False
            and metadata.get('source_claims_proved') is False,
            'Changed inherited corpus-card authority')
    text = publisher.decode()
    start = "cfg=copy.deepcopy(read('theory384-search-current-v1.json'));"
    stop = "assert cfg['runtime_revision']['native_rules']"
    require(text.count(start) == 1 and text.count(stop) == 1,
            'Configuration builder changed; fresh review required')
    block = text[text.index(start):text.index(stop)]
    require('corpus_card_retrieval' not in text,
            'Do not rewrite inherited source-card metadata')
    before = copy.deepcopy(parent)
    def read(path):
        require(path == 'theory384-search-current-v1.json', 'Unexpected configuration read')
        return parent
    env = dict(copy=copy, read=read, pin=lambda p: dict(path=p),
        atlas_ref={}, grammar_ref={}, coord={}, records=[{}], services=[{}, {}],
        previous_services=[{}], library_ref={}, review_freeze={'lane_advisories': []},
        capture=parent['runtime_revision'], service_registry='fixture-registry',
        service_admission='fixture-admission', input_path=lambda role: 'fixture-'+role)
    exec(compile(block, '<actual-configuration-block>', 'exec'), env)
    require(parent == before, 'Configuration builder mutated its parent')
    require(env['cfg']['corpus_card_retrieval'] == metadata,
            'Inherited corpus-card metadata changed')
    require(env['cfg']['corpus_card_retrieval'] is not metadata,
            'Metadata was not copied independently')
    return dict(status='PASS', actual_configuration_block_executed=True,
                implementation=metadata['implementation'], review=metadata['review'],
                corpus_card_metadata_unchanged=True, parent_configuration_unchanged=True)


def plan(root=ROOT):
    deps = json.loads((HERE/'dependencies-v1.json').read_bytes())
    for ref in deps['dependencies']:
        read_pin(root, ref)
    frozen = {r['path']: r for r in deps['dependencies']}
    previous_io = read_pin(root, frozen['campaign-code/theory384/publication-prep-v2/publication_io_v1.py'])
    reviewed_io = read_pin(root, frozen['campaign-code/theory384/publication-prep-v3/publication_io_v1.py'])
    require(extend_io(previous_io) == reviewed_io, 'Historical reviewed one-line delta differs')
    review = json.loads(read_pin(root, frozen['campaign-code/theory384/review-publication/readonly-source-roots-review-v1.json']))
    require(review['status'] == 'PASS' and all(c['pass_'] for c in review['checks']),
            'Historical read-root review did not pass')
    receipt_path = SOURCE+'/migration-receipt-v2.json'
    receipt_raw = literal(root, receipt_path).read_bytes()
    receipt = json.loads(receipt_raw)
    require(receipt['campaign'] == 385 and receipt['previous_campaign'] == 384
            and receipt['five_campaign_ordinal'] == 5 and receipt['campaign_opened'] is False
            and receipt['automatic_promotions'] == 0, 'Wrong actual preparation receipt')
    capture = json.loads(read_pin(root, receipt['actual_capture']))
    require(capture['campaign'] == 385 and capture['previous_campaign'] == 384
            and capture['five_campaign_ordinal'] == 5 and capture['goal_complete'] is False,
            'Wrong actual fifth-campaign capture')
    closure = json.loads(read_pin(root, capture['actual_predecessor_closure']))
    require(closure['campaign'] == 384 and closure['clean_tree'] is True,
            'Actual clean predecessor closure required')
    parent_ref = frozen['theory384-search-current-v1.json']
    require(capture['current_search'] == parent_ref, 'Capture did not retain reviewed predecessor configuration')
    parent = json.loads(read_pin(root, parent_ref))
    for key in ('implementation', 'review'):
        ref = parent['corpus_card_retrieval'][key]
        require(frozen.get(ref['path']) == ref, 'Source-card '+key+' pin changed')
    originals = {Path(r['path']).name: read_pin(root, r) for r in receipt['files']
                 if r['path'].startswith(SOURCE+'/')}
    require('publication_io_v1.py' in originals and 'publish_scoped_math_v1.py' in originals,
            'Preparation lacks required publisher files')
    require({p.name for p in literal(root, SOURCE).iterdir()} == set(originals)|{'migration-receipt-v2.json'},
            'Unexpected prepared publication file; review before extending')
    originals['migration-receipt-v2.json'] = receipt_raw
    retention = verify_metadata_retention(originals['publish_scoped_math_v1.py'], parent)
    outputs = dict(originals)
    outputs['publication_io_v1.py'] = extend_io(originals['publication_io_v1.py'])
    require(originals['publication_io_v1.py'].replace(b'theory385', b'theory384') == previous_io,
            'Prepared I/O helper differs beyond campaign lock name')
    for name, raw in outputs.items():
        target = literal(root, DEST+'/'+name)
        require(not target.exists() or target.read_bytes() == raw,
                'Immutable extension conflicts: '+str(target))
    if literal(root, DEST).exists():
        require({p.name for p in literal(root, DEST).iterdir()} <= set(outputs),
                'Unexpected extension file')
    evidence = dict(schema='Theory385ReadOnlySourceAdapter-v1', status='PLAN-PASS',
        campaign=385, migration_receipt=pin(receipt_raw, receipt_path),
        actual_capture=receipt['actual_capture'], dependency_manifest=pin((HERE/'dependencies-v1.json').read_bytes(), str((HERE/'dependencies-v1.json').relative_to(ROOT))),
        source_directory=SOURCE, destination_directory=DEST,
        only_changed_file='publication_io_v1.py', exactly_one_read_containment_line_added=True,
        unchanged_files=[n for n in sorted(outputs) if n != 'publication_io_v1.py'],
        output_pins=[pin(raw, DEST+'/'+name) for name, raw in sorted(outputs.items())],
        metadata_retention=retention, writes_restricted_to_repository=True,
        campaign_opened=False, mathematical_execution=False, automatic_promotions=0,
        protected_effort_credit=0, commit_push_or_goal_operations=0,
        boundary='Root must review and execute the actual campaign. No atlas, ledger, aliases, roles or counts are changed.')
    return outputs, evidence


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    require(__debug__, 'Run ordinary Python')
    files, evidence = plan()
    if args.apply:
        receipt_path = literal(ROOT, str((HERE/'installation-receipt-v1.json').relative_to(ROOT)))
        evidence['status'] = 'INSTALLED-ENGINEERING-ONLY'
        payload = canonical(evidence)
        require(not receipt_path.exists() or receipt_path.read_bytes() == payload,
                'Immutable installation receipt differs')
        literal(ROOT, DEST).mkdir(exist_ok=True)
        for name, raw in sorted(files.items()):
            target = literal(ROOT, DEST+'/'+name)
            if not target.exists():
                with target.open('xb') as stream:
                    stream.write(raw)
        if not receipt_path.exists():
            with receipt_path.open('xb') as stream:
                stream.write(payload)
    print(json.dumps(evidence, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
