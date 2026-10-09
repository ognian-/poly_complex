#!/usr/bin/env python3
"""V5 draft additive runtime freeze. Root review/activation remains external.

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
STAGE=HERE/'staged-v3'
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
REFINEMENT='theory361-source-excerpt-pin-refinement.json'
OCCURRENCE_AUDIT='campaign-code/theory361/search-prep/historical-excerpt-occurrences-v3.json'
OCCURRENCE_AUDIT_SHA='8eed9be4c168affdd08f74f1d3f03cfe49d4ed146831f0c605dfc5c1a893550a'
BAD_PATH='campaign-code/theory361/source-excerpts/schwartz-pointwise-1210-1275.tex'
BAD_SHA='7316a41a4c3e66c41bbd903eefa62f053d42c07371be947c837ea39e1fe3bb12'
CORRECT_SHA='a321a0faed0bcff78447320c5a77e6ea040cf797b0f63a43829767f6cc0d63de'
PRIMARY='../poly-assist/sources/arxiv/2609.24681v1/source/main.tex'
BASELINE='theory361-baseline.json'
BASELINE_SHA='932105049e2db32b0f518c35a0275923b7c8330b4e673fe9ada86d97e77b1646'
PARENT_SHAS={
    'theory360-runtime-dependencies.json':'e7fdc8921beece2e20b4e7d4f03a21d81c45db54122fb38ec6eab44ec370326c',
    'theory360-search-revision-dependencies.json':'aade12a92d470502c7cad4d7e809def9673db567fa2d4abff16993ccc555125e',
}
ARCHIVE_AUDIT='campaign-code/theory361/search-prep/archive-qualification-v5.json'
ARCHIVE_AUDIT_SHA='f8f03c008ba9fe69158638aa36ce24600e2f0435f108b605e7653c8095b9f252'
SOURCE_ARCHIVE_AUDIT='campaign-code/theory361/search-prep/freeze-helper-v4-delivery.json'
SOURCE_ARCHIVE_AUDIT_SHA='a8e5b8e4f7f4f19027678a2f560d5b872c68477ef5557b0492c810c882f02b5a'
ARCHIVE_PAIRS={
    ('theory360-work2-adjudication.md','4f59bc06cf6fc710f67ffb524a59e25eb259be2f38edab29513f0e514ce3a8bf'):
        ('campaign-code/theory360/queue-origin-drafts/theory360-work2-adjudication.md','a065359cea387617ebc8da7e3b7bcc4523659eba982fa016a6a9a94a82fec163','theory360-admission-evidence-refinement.json'),
    ('theory360-mellin-support.md','329b0fe5d2f103cb86d073922e3c664a05ba898a2cdefd3c098f952f59c0a589'):
        ('campaign-code/theory360/queue-origin-drafts/theory360-mellin-support.md','b5b77f067e6e2dcd53c2f57c92bc4a7cba8456050c395e7518000baad65ca6b3','theory360-admission-evidence-refinement.json'),
    ('theory360-eml-law.md','f8542a962ffe7d4d4fb9b81baa3af62504377b012a1fe4bb987ee881e8ca1b25'):
        ('campaign-code/theory360/queue-origin-drafts/theory360-eml-law.md','ea40006b97d92b35e16228d2ec68958e2d747538985583d803275474e58bd0e2','theory360-admission-evidence-refinement.json'),
    ('campaign-code/theory361/corpus/receiver-probes-proof.md','eba8fe160e800da9138e963820d654d6dba87aac3759d7cf53d0bb285a23e4d6'):
        ('campaign-code/theory361/candidate-drafts/corpus-probes-unsealed-v1.md','d0f12f6f537fee7d38f9babe3ddffacc8d4da6109ee38b60eb2990f11ae048cd','theory361-candidate-evidence-refinement.json'),
}


def path(name):
    staged=STAGE/name
    return staged if staged.is_file() else ROOT/name


def pin(name):
    data=path(name).read_bytes()
    return dict(path=name, sha256=sha256(data).hexdigest())


def read(name): return json.loads(path(name).read_text())


def verify_parent_boundary():
    if pin(BASELINE)['sha256'] != BASELINE_SHA:
        raise ValueError('changed exact campaign baseline')
    baseline={ref['path']:ref['sha256'] for ref in read(BASELINE)['pins']}
    for name,expected in PARENT_SHAS.items():
        if baseline.get(name) != expected or pin(name)['sha256'] != expected:
            raise ValueError('changed exact baseline parent dependency: '+name)
    return dict(baseline=pin(BASELINE), parents=[pin(name) for name in PARENTS],
                nested_historical_syntax_delegated=True,
                runtime_parent_services_remain_strict=True, automatic_promotions=0)


class ArchivedProofResolver:
    """Resolve four exact historical proposals; never substitute current proof."""
    def __init__(self):
        if pin(ARCHIVE_AUDIT)['sha256'] != ARCHIVE_AUDIT_SHA or pin(SOURCE_ARCHIVE_AUDIT)['sha256'] != SOURCE_ARCHIVE_AUDIT_SHA:
            raise ValueError('changed exact archive qualification audit')
        packet=read(ARCHIVE_AUDIT)
        if packet.get('schema') != 'Theory361QualifiedHistoricalProofReferenceAudit-v1' or type(packet.get('automatic_promotions')) is not int or packet['automatic_promotions'] != 0:
            raise ValueError('strict archival qualification schema required')
        if packet['source_audit_file'] != SOURCE_ARCHIVE_AUDIT or packet['source_audit_sha256'] != SOURCE_ARCHIVE_AUDIT_SHA or packet['qualifications'] != read(SOURCE_ARCHIVE_AUDIT)['core_qualified_occurrences']:
            raise ValueError('qualification differs from exact V4 audited occurrences')
        self.allowed={}
        self.resolutions=[]
        self.refinements=[]
        self.containers={}
        for row in packet['qualifications']:
            key=(row['container']['path'],tuple(row['json_pointer']),row['target'],row['expected'])
            if (row['target'],row['expected']) not in ARCHIVE_PAIRS or key in self.allowed:
                raise ValueError('unreviewed or duplicate archived proposal qualification')
            self.allowed[key]=row
            name=row['container']['path'];expected=row['container']['sha256']
            if name in self.containers and self.containers[name] != expected:
                raise ValueError('conflicting qualified historical container pin')
            self.containers[name]=expected
        for name,expected in self.containers.items():
            if pin(name)['sha256'] != expected:
                raise ValueError('changed qualified historical proof container: '+name)
        refinement360=read('theory360-admission-evidence-refinement.json')
        if refinement360.get('automatic_proof_promotion') is not False or refinement360.get('automatic_promotions') != 0:
            raise ValueError('historical proof refinement promotion boundary changed')
        declared360={(r['original_proposed_ref']['path'],r['original_proposed_ref']['sha256']):r for r in refinement360['resolutions']}
        refinement361=read('theory361-candidate-evidence-refinement.json')
        if refinement361.get('history_preserved') is not True or refinement361.get('root_adjudication_uses_final_only') is not True or refinement361.get('automatic_promotions') != 0:
            raise ValueError('candidate archival authority boundary changed')
        for (target,old),(archive,current,refinement) in ARCHIVE_PAIRS.items():
            if pin(archive)['sha256'] != old or pin(target)['sha256'] != current:
                raise ValueError('strict archive or current admitted proof bytes changed: '+target)
            if refinement == 'theory360-admission-evidence-refinement.json':
                row=declared360.get((target,old))
                if row is None or row['physical_frozen_draft'] != dict(path=archive,sha256=old) or row['current_admitted_ref'] != dict(path=target,sha256=current):
                    raise ValueError('declared360 historical proof mapping changed')
            elif refinement361['original_candidate_digest'] != old or refinement361['exact_original_bytes_archived_at'] != archive or refinement361['final_sealed_proof'] != dict(path=target,sha256=current):
                raise ValueError('declared361 candidate archive mapping changed')
            self.refinements.append(dict(historical_target=target,historical_sha256=old,
                physical_frozen_draft=pin(archive),current_admitted_ref=pin(target),
                refinement=pin(refinement),automatic_promotions=0))

    def resolve(self,container,target,expected,pointer):
        if (target,expected) not in ARCHIVE_PAIRS: return False
        key=(container,tuple(pointer),target,expected)
        row=self.allowed.get(key)
        if row is None or pin(container)['sha256'] != row['container']['sha256']:
            raise ValueError('archived proposal pair outside exact qualified container/pointer: '+container+' at '+json.dumps(list(pointer)))
        archive,current,refinement=ARCHIVE_PAIRS[target,expected]
        if pin(archive)['sha256'] != expected or pin(target)['sha256'] != current:
            raise ValueError('archive or current admitted proof changed during resolution')
        self.resolutions.append(dict(container=pin(container),json_pointer=list(pointer),
            historical_target=target,historical_sha256=expected,
            physical_frozen_draft=pin(archive),current_admitted_ref=pin(target),
            refinement=pin(refinement),classification='qualified historical proposal; current final proof retained separately',
            automatic_promotions=0))
        return True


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


class ExcerptDiagnosticResolver:
    """One exact pair, qualified by raw container hash and exact JSON pointer."""
    def __init__(self):
        if pin(OCCURRENCE_AUDIT)['sha256'] != OCCURRENCE_AUDIT_SHA:
            raise ValueError('changed bounded historical occurrence audit')
        audit=read(OCCURRENCE_AUDIT)
        if audit.get('bad_pair') != dict(path=BAD_PATH, sha256=BAD_SHA):
            raise ValueError('known diagnostic pair changed')
        self.allowed={row['path']:row for row in audit['occurrences']}
        self.exclusions=[]
        refinement=read(REFINEMENT)
        if refinement.get('schema') != 'Theory361ExcerptProvenanceRefinement-v1' or type(refinement.get('automatic_promotions')) is not int or refinement['automatic_promotions'] != 0:
            raise ValueError('reviewed exact excerpt provenance refinement required')
        if refinement.get('current_selected_span') != dict(path=BAD_PATH, sha256=CORRECT_SHA) or refinement.get('full_primary') != dict(path=PRIMARY, sha256=BAD_SHA):
            raise ValueError('changed corrected span/full-primary declarations')
        if refinement.get('exact_source_lines') != dict(start=1210, end=1275) or refinement.get('current_context_manifest') != 'theory361-source-context-manifest-v3.json':
            raise ValueError('changed exact source interval/current context')
        diagnostic=refinement.get('historical_diagnostic_pair', {})
        if diagnostic != dict(path=BAD_PATH, sha256=BAD_SHA, classification='invalid selected-span claim; stored hash actually belongs to full primary'):
            raise ValueError('changed historical diagnostic classification')
        if refinement.get('all_active_pins_require_exact_bytes') is not True or refinement.get('historical_bad_pair_not_promoted') is not True:
            raise ValueError('active strictness/diagnostic authority changed')
        declared=refinement['historical_context_manifest']
        if declared != {key:self.allowed['theory361-source-context-manifest-v2.json'][key] for key in ('path','sha256')}:
            raise ValueError('changed historical V2 raw container declaration')
        for container in self.allowed.values():
            if pin(container['path'])['sha256'] != container['sha256']:
                raise ValueError('changed enumerated historical diagnostic container: '+container['path'])
        if pin(BAD_PATH)['sha256'] != CORRECT_SHA or pin(PRIMARY)['sha256'] != BAD_SHA:
            raise ValueError('strict corrected span/full-primary byte verification failed')
        primary=path(PRIMARY).read_bytes().splitlines(keepends=True)
        if b''.join(primary[1209:1275]) != path(BAD_PATH).read_bytes():
            raise ValueError('corrected excerpt differs from exact full-primary source lines')

    def exclude(self, container, target, expected, pointer):
        if (target, expected) != (BAD_PATH, BAD_SHA): return False
        # This independently fixed audit digest already guards its exact bytes
        # in __init__. Its one bad_pair field names the rejected historical
        # claim and cannot be covered by its own recursive occurrence list.
        if container == OCCURRENCE_AUDIT and pointer == ('bad_pair',):
            if pin(container)['sha256'] != OCCURRENCE_AUDIT_SHA:
                raise ValueError('changed occurrence-audit diagnostic container')
            self.exclusions.append(dict(container=pin(container), json_pointer=list(pointer),
                invalid_diagnostic_pair=dict(path=target, sha256=expected),
                corrected_active_span=dict(path=BAD_PATH, sha256=CORRECT_SHA),
                classification='exact audited diagnostic descriptor; no active selected-span authority',
                automatic_promotions=0))
            return True
        row=self.allowed.get(container)
        if row is None or pin(container)['sha256'] != row['sha256'] or list(pointer) not in row['json_pointers']:
            raise ValueError('known invalid pair outside exact enumerated historical diagnostic occurrence: '+container+' at '+json.dumps(list(pointer)))
        self.exclusions.append(dict(container=pin(container), json_pointer=list(pointer),
            invalid_diagnostic_pair=dict(path=target, sha256=expected),
            corrected_active_span=dict(path=BAD_PATH, sha256=CORRECT_SHA),
            classification='historical invalid nested reference excluded from active pin claims; raw JSON remains pinned',
            automatic_promotions=0))
        return True


def references(value, pointer=()):
    if type(value) is dict:
        if type(value.get('path')) is str and ('sha256' in value or 'file_sha256' in value):
            yield value['path'], value.get('sha256', value.get('file_sha256')), pointer
        for key,item in value.items():
            if key in {'parent_manifest', 'parent_catalogue', 'jsonl'} and type(item) is str and path(item).is_file():
                yield item, None, pointer+(key,)
            yield from references(item, pointer+(key,))
    elif type(value) is list:
        for index,item in enumerate(value): yield from references(item, pointer+(index,))


def freeze(args):
    parent_boundary=verify_parent_boundary()
    resolver=ExcerptDiagnosticResolver()
    archives=ArchivedProofResolver()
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
                  'theory361-mechanism-contracts.json', config['source_context_manifest'],
                  'theory361-source-context-refinement.json', 'theory361-candidate-evidence-refinement.json',
                  config['coordinate_conventions'], config['source_excerpt_pin_refinement'],
                  config['compact_guard_refinement'], OCCURRENCE_AUDIT, BAD_PATH, PRIMARY,
                  ARCHIVE_AUDIT, BASELINE, 'theory360-admission-evidence-refinement.json',
                  'campaign-code/theory361/run-python.sh'])
    for (target,old),(archive,current,refinement) in ARCHIVE_PAIRS.items():
        paths.update((target,archive,refinement))
    queue=list(paths); walked=set()
    while queue:
        name=queue.pop()
        if name in walked or name in MUTABLE: continue
        walked.add(name)
        # Frozen360 parent manifests already check these exact raw files. New
        # dependency wiring does not reinterpret their old nested claim syntax.
        # References from current361 JSON still check target bytes before this
        # delegated boundary is reached; a stale current reference stays fatal.
        if name in inherited or name in PARENTS or name == BASELINE: continue
        if name.endswith('.json'):
            for target,expected,pointer in references(read(name)):
                if target in MUTABLE: continue
                if resolver.exclude(name, target, expected, pointer): continue
                if archives.resolve(name, target, expected, pointer): continue
                if expected is not None and pin(target)['sha256'] != expected:
                    raise ValueError('changed referenced evidence: '+target)
                if target not in paths: paths.add(target); queue.append(target)
    paths-=MUTABLE|set(inherited)|{SERVICE, 'theory361-runtime-dependencies.json'}
    service=path(SERVICE).read_text()
    if service.count("DEPENDENCY_SHA='PENDING'") != 1:
        raise ValueError('exact single PENDING activation literal required')
    packet=dict(schema='Theory361ReviewedDependenciesDraft-v5',
                parent_manifests=[pin(name) for name in PARENTS],
                exact_parent_boundary=parent_boundary,
                inherited_pins_referenced_not_duplicated=len(inherited),
                inherited_frozen_JSON_nested_reinterpretation=False,
                pins=[pin(name) for name in sorted(paths)],
                reviewed_unactivated_service=pin(SERVICE),
                root_review=pin(args.root_review), independent_runtime_review=pin(args.runtime_review),
                root_adjudication=pin(config['current_root_adjudication']),
                explicit_dynamic_source_imports=list(DYNAMIC_CODE),
                explicit_runtime_read_data_and_atoms=list(READ_DATA),
                excerpt_diagnostic_resolution=dict(
                    authority='root-reviewed provenance refinement required; no mathematical promotion',
                    refinement=pin(REFINEMENT), occurrence_audit=pin(OCCURRENCE_AUDIT),
                    corrected_span=pin(BAD_PATH), full_primary=pin(PRIMARY),
                    excluded_nested_diagnostic_references=resolver.exclusions,
                    all_other_mismatches_fatal=True, raw_historical_JSON_pins_preserved=True,
                    automatic_promotions=0),
                historical_proof_reference_resolution=dict(
                    qualification_audit=pin(ARCHIVE_AUDIT),
                    source_audit_file=SOURCE_ARCHIVE_AUDIT,
                    source_audit_sha256=SOURCE_ARCHIVE_AUDIT_SHA,
                    mappings=archives.refinements,
                    qualified_historical_resolutions=archives.resolutions,
                    exact_archived_and_current_bytes_checked_separately=True,
                    all_unlisted_pairs_containers_pointers_fatal=True,
                    automatic_promotions=0),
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
