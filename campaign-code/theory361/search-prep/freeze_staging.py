#!/usr/bin/env python3
"""Draft additive runtime freeze generator. Root review/activation remains external.

Read canonical root files or staged target bytes, write a PENDING dependency
manifest only below search-prep. Run after all current publication pointers
and root review records have settled; never modify inherited manifests.
"""
import argparse
import ast
from hashlib import sha256
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
STAGE=HERE/'staged'
PARENTS=('theory360-runtime-dependencies.json', 'theory360-search-revision-dependencies.json')
SERVICE='apoly/theory361_services.py'
DYNAMIC_CODE=(
    'campaign-code/theory361/period-frontier/graph_product_probe.py',
    'campaign-code/theory361/work2-frontier/work2_exact.py',
    'campaign-code/theory361/work2-frontier/heisenberg_probe.py',
)
READ_DATA=(
    'campaign-code/theory361/period-frontier/graph-family-defect-comparison.json',
    'campaign-code/theory361/period-frontier/integral-compactification-maps.json',
    'campaign-code/theory361/period-frontier/retained-complement-maps.json',
    'campaign-code/theory360/period-hodge/full84-actual-period-matrix.json',
    'campaign-code/theory361/work2-frontier/uniform-boundary-certificates-v2.json',
    'campaign-code/theory361/work2-frontier/mixed-pair-certificates.json',
    'campaign-code/theory358/root/work2-poly-group-comparison.json',
    *(f'campaign-code/theory361/work2-frontier/advisory-input-{i}.json' for i in range(6)),
)
MUTABLE={'search-current.json', 'search-manual.md', 'research-frontier-current.json',
         'discovery-frontier/commitments-v1.jsonl', 'global-relation-complex-roadmap.md'}


def path(name):
    staged=STAGE/name
    return staged if staged.is_file() else ROOT/name


def pin(name):
    data=path(name).read_bytes()
    return dict(path=name, sha256=sha256(data).hexdigest())


def read(name): return json.loads(path(name).read_text())


def static_code(roots):
    queue=list(roots); seen=set(); edges=[]
    while queue:
        name=queue.pop()
        if name in seen: continue
        seen.add(name)
        tree=ast.parse(path(name).read_text(), filename=name)
        for node in ast.walk(tree):
            modules=[alias.name for alias in node.names] if isinstance(node, ast.Import) else [node.module] if isinstance(node, ast.ImportFrom) and node.module else []
            for module in modules:
                candidate='apoly/'+module.split('.')[0]+'.py'
                if path(candidate).is_file():
                    edges.append(dict(importer=name, imported=candidate))
                    queue.append(candidate)
    return seen, edges


def references(value):
    if type(value) is dict:
        if type(value.get('path')) is str and ('sha256' in value or 'file_sha256' in value):
            yield value['path'], value.get('sha256', value.get('file_sha256'))
        for key,item in value.items():
            if key in {'parent_manifest', 'parent_catalogue', 'jsonl'} and type(item) is str and path(item).is_file():
                yield item, None
            yield from references(item)
    elif type(value) is list:
        for item in value: yield from references(item)


def freeze(args):
    inherited={}
    for name in PARENTS:
        for ref in read(name)['pins']:
            if ref['path'] in inherited and inherited[ref['path']]['sha256'] != ref['sha256']:
                raise ValueError('conflicting inherited pin: '+ref['path'])
            inherited[ref['path']]=ref
    # Rehash old evidence only to freeze the transitive dependency boundary,
    # without executing or rebuilding any historical mathematics.
    for ref in inherited.values():
        if pin(ref['path'])['sha256'] != ref['sha256']:
            raise ValueError('changed inherited pin: '+ref['path'])
    config=read('theory361-search-current.json')
    roots=[str(p.relative_to(STAGE)) for p in (STAGE/'apoly').glob('*.py')]
    roots += ['apoly/theory361_period.py', 'apoly/theory361_group_higher.py',
              'apoly/theory361_crossed_carrier.py', 'apoly/theory361_clock_cells.py',
              'apoly/theory361_eml_stein.py', 'apoly/theory361_source.py', *DYNAMIC_CODE]
    code,edges=static_code(roots)
    paths=set(code)|set(READ_DATA)|set(config['data'].values())|set(args.pin)
    paths.update([args.root_review, args.runtime_review,
                  'theory361-search-current.json', 'theory361-search-manual.md',
                  'campaign-code/theory361/native-profiles.json',
                  'adjudication/theory361/manifest.json',
                  config['retained_question_context']['manifest'],
                  config['current_root_adjudication'], config['current_context_publication'],
                  'theory361-mechanism-contracts.json', 'theory361-source-context-manifest-v2.json',
                  'theory361-source-context-refinement.json', 'theory361-candidate-evidence-refinement.json',
                  'campaign-code/theory361/run-python.sh'])
    queue=list(paths); walked=set()
    while queue:
        name=queue.pop()
        if name in walked or name in MUTABLE: continue
        walked.add(name)
        if name.endswith('.json'):
            for target,expected in references(read(name)):
                if target in MUTABLE: continue
                if expected is not None and pin(target)['sha256'] != expected:
                    raise ValueError('changed referenced evidence: '+target)
                if target not in paths: paths.add(target); queue.append(target)
    paths-=MUTABLE|set(inherited)|{SERVICE, 'theory361-runtime-dependencies.json'}
    service=path(SERVICE).read_text()
    if service.count("DEPENDENCY_SHA='PENDING'") != 1:
        raise ValueError('exact single PENDING activation literal required')
    packet=dict(schema='Theory361ReviewedDependenciesDraft-v1',
                parent_manifests=[pin(name) for name in PARENTS],
                inherited_pins_referenced_not_duplicated=len(inherited),
                pins=[pin(name) for name in sorted(paths)],
                reviewed_unactivated_service=pin(SERVICE),
                root_review=pin(args.root_review), independent_runtime_review=pin(args.runtime_review),
                root_adjudication=pin(config['current_root_adjudication']),
                explicit_dynamic_source_imports=list(DYNAMIC_CODE),
                explicit_runtime_read_data_and_atoms=list(READ_DATA),
                static_import_closure=dict(local_code_files=len(code), import_edges=edges),
                activation_boundary='Root replaces the sole declared service PENDING digest after fresh draft review; no other source bytes change',
                automatic_promotions=0)
    target=STAGE/'theory361-runtime-dependencies.json'
    target.parent.mkdir(parents=True, exist_ok=True)
    data=(json.dumps(packet, indent=2, sort_keys=True)+'\n').encode()
    if target.exists() and target.read_bytes() != data: raise ValueError('refuse frozen dependency mutation')
    target.write_bytes(data)
    print('PENDING FREEZE', len(paths), 'new pins;', sha256(data).hexdigest())


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', default=str(STAGE))
    parser.add_argument('--root-review', required=True)
    parser.add_argument('--runtime-review', required=True)
    parser.add_argument('--pin', action='append', default=[])
    args=parser.parse_args()
    STAGE=Path(args.stage).resolve()
    if not STAGE.is_relative_to(HERE): raise ValueError('stage must remain below search-prep')
    freeze(args)
