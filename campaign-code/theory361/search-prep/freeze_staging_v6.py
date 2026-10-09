#!/usr/bin/env python3
"""Finite typed runtime freeze draft. Root review and activation are external.

Only structures actually opened by the current readers are traversed. Research
chronology and proposed historical references are retained as raw documentary
bytes, without interpreting their nested dictionaries as executable pin claims.
Use --audit-only to inspect the finite inventory without creating a manifest.
"""
import argparse
import ast
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
STAGE = HERE / 'staged-v3'
SERVICE = 'apoly/theory361_services.py'
CONFIG = 'theory361-search-current.json'
BASELINE = 'theory361-baseline.json'
BASELINE_SHA = '932105049e2db32b0f518c35a0275923b7c8330b4e673fe9ada86d97e77b1646'
PARENT_SHAS = {
    'theory360-runtime-dependencies.json': 'e7fdc8921beece2e20b4e7d4f03a21d81c45db54122fb38ec6eab44ec370326c',
    'theory360-search-revision-dependencies.json': 'aade12a92d470502c7cad4d7e809def9673db567fa2d4abff16993ccc555125e',
}
DYNAMIC_CODE = (
    'campaign-code/theory361/period-frontier/graph_product_probe.py',
    'campaign-code/theory361/work2-frontier/work2_exact.py',
    'campaign-code/theory361/work2-frontier/heisenberg_probe.py',
    'apoly/theory359_binding_search.py',
)
READ_DATA = (
    'campaign-code/theory361/period-frontier/graph-family-defect-comparison.json',
    'campaign-code/theory361/period-frontier/integral-compactification-maps.json',
    'campaign-code/theory361/period-frontier/retained-complement-maps.json',
    'campaign-code/theory360/period-hodge/full84-actual-period-matrix.json',
    'campaign-code/theory361/work2-frontier/uniform-boundary-certificates-v2.json',
    'campaign-code/theory361/work2-frontier/mixed-pair-certificates.json',
    'campaign-code/theory358/root/work2-poly-group-comparison.json',
    *(f'campaign-code/theory361/work2-frontier/advisory-input-{i}.json' for i in range(6)),
    'theory257-techniques-v2.json',
    'theory258-constructors.md',
    'theory256-finite-free-tower-boundary.md',
    'theory266-coordinate-erratum.json',
    'theory267-coordinate-bindings.json',
    'theory269-source-clarifications.json',
)
MUTABLE = {'search-current.json', 'search-manual.md', 'research-frontier-current.json',
           'discovery-frontier/commitments-v1.jsonl', 'global-relation-complex-roadmap.md'}
REFINEMENT = 'theory361-source-excerpt-pin-refinement.json'
EXCERPT = 'campaign-code/theory361/source-excerpts/schwartz-pointwise-1210-1275.tex'
EXCERPT_SHA = 'a321a0faed0bcff78447320c5a77e6ea040cf797b0f63a43829767f6cc0d63de'
PRIMARY = '../poly-assist/sources/arxiv/2609.24681v1/source/main.tex'
PRIMARY_SHA = '7316a41a4c3e66c41bbd903eefa62f053d42c07371be947c837ea39e1fe3bb12'
DOCUMENTARY_DIAGNOSTICS = (
    'campaign-code/theory361/search-prep/historical-excerpt-occurrences-v3.json',
    'campaign-code/theory361/search-prep/archive-qualification-v5.json',
    'campaign-code/theory361/search-prep/freeze-helper-v4-delivery.json',
    'campaign-code/theory361/search-prep/dependency-walk-v5.json',
    'campaign-code/theory361/search-prep/documentary-boundary-trace-v5.json',
)
ARCHIVES = (
    ('campaign-code/theory360/queue-origin-drafts/theory360-work2-adjudication.md',
     '4f59bc06cf6fc710f67ffb524a59e25eb259be2f38edab29513f0e514ce3a8bf'),
    ('campaign-code/theory360/queue-origin-drafts/theory360-mellin-support.md',
     '329b0fe5d2f103cb86d073922e3c664a05ba898a2cdefd3c098f952f59c0a589'),
    ('campaign-code/theory360/queue-origin-drafts/theory360-eml-law.md',
     'f8542a962ffe7d4d4fb9b81baa3af62504377b012a1fe4bb987ee881e8ca1b25'),
    ('campaign-code/theory361/candidate-drafts/corpus-probes-unsealed-v1.md',
     'eba8fe160e800da9138e963820d654d6dba87aac3759d7cf53d0bb285a23e4d6'),
)


def path(name):
    candidate = STAGE / name
    return candidate if candidate.is_file() else ROOT / name


def read(name):
    return json.loads(path(name).read_bytes())


def file_sha(name):
    return sha256(path(name).read_bytes()).hexdigest()


def strict_pairs(value, pointer=()):
    """Used only inside explicitly selected current-metadata fields."""
    if type(value) is dict:
        if 'path' in value and ('sha256' in value or 'file_sha256' in value):
            yield value['path'], value.get('sha256', value.get('file_sha256')), pointer
        for key, item in value.items():
            yield from strict_pairs(item, pointer + (key,))
    elif type(value) is list:
        for number, item in enumerate(value):
            yield from strict_pairs(item, pointer + (number,))


class TypedDependencies:
    def __init__(self):
        self.pins = {}
        self.roles = {}
        self.claims = []
        self.inherited = {}
        self.code_edges = []
        self.traversed = {}

    def add(self, name, role, expected=None, owner=None, selector=None):
        if type(name) is not str or not name or name in MUTABLE:
            raise ValueError('invalid or mutable dependency path: ' + repr(name))
        if expected is not None and (type(expected) is not str or not re.fullmatch('[0-9a-f]{64}', expected)):
            raise ValueError('invalid declared raw digest: ' + name)
        if name not in self.pins:
            self.pins[name] = file_sha(name)
        actual = self.pins[name]
        if expected is not None and actual != expected:
            raise ValueError('changed typed dependency: ' + name + ' from ' + str(owner) + ' at ' + str(selector))
        if name in self.inherited and actual != self.inherited[name]:
            raise ValueError('conflicting inherited dependency: ' + name)
        self.roles.setdefault(name, set()).add(role)
        if expected is not None:
            self.claims.append(dict(owner=owner, selector=selector, path=name, sha256=expected))
        return dict(path=name, sha256=actual)

    def declared(self, ref, role, owner, selector):
        if type(ref) is not dict or type(ref.get('path')) is not str or 'sha256' not in ref:
            raise ValueError('exact typed path/sha256 pair required: ' + owner + ' at ' + str(selector))
        return self.add(ref['path'], role, ref['sha256'], owner, selector)

    def parent_boundary(self):
        self.add(BASELINE, 'baseline', BASELINE_SHA, 'helper constants', 'BASELINE_SHA')
        baseline = {row['path']: row['sha256'] for row in read(BASELINE)['pins']}
        parents = []
        for name, expected in PARENT_SHAS.items():
            if baseline.get(name) != expected:
                raise ValueError('baseline parent header changed: ' + name)
            parents.append(self.add(name, 'parent dependency manifest', expected, BASELINE, 'pins'))
            for row in read(name)['pins']:
                previous = self.inherited.get(row['path'])
                if previous is not None and previous != row['sha256']:
                    raise ValueError('conflicting inherited manifests: ' + row['path'])
                self.inherited[row['path']] = row['sha256']
        for name, expected in self.inherited.items():
            self.add(name, 'inherited runtime dependency', expected, 'exact parent manifests', 'pins')
        return dict(baseline=self.add(BASELINE, 'baseline'), parents=parents,
                    historical_nested_syntax_not_interpreted=True,
                    runtime_parent_services_remain_strict=True, automatic_promotions=0)

    def atlas(self, latest):
        name = latest
        seen = set()
        while True:
            if name in seen:
                raise ValueError('atlas manifest cycle')
            seen.add(name)
            self.add(name, 'atlas manifest')
            data = read(name)
            for collection, row in data['deltas'].items():
                self.add(row['path'], 'atlas delta segment', row['file_sha256'], name, 'deltas.' + collection)
            if name == latest:
                self.current_metadata(name, data.get('top_level_overlay', {}))
            if 'parent_manifest' not in data:
                self.add(data['parent'], 'atlas base', data['parent_file_sha256'], name, 'parent')
                break
            self.add(data['parent_manifest'], 'atlas manifest', data['parent_manifest_sha256'], name, 'parent_manifest')
            name = data['parent_manifest']
        self.traversed.setdefault('atlas_views', {})[latest] = len(seen)
        if latest == read(CONFIG)['data']['atlas']:
            self.traversed['atlas_manifests'] = len(seen)

    def current_metadata(self, owner, fields):
        for key, value in fields.items():
            if key.startswith('current_'):
                for name, expected, pointer in strict_pairs(value, (key,)):
                    self.add(name, 'current metadata claim', expected, owner, list(pointer))

    def grammar(self, latest):
        name = latest
        seen = set()
        while True:
            if name in seen:
                raise ValueError('grammar manifest cycle')
            seen.add(name)
            self.add(name, 'grammar manifest')
            data = read(name)
            self.add(data['delta_path'], 'grammar delta segment', data['delta_sha256'], name, 'delta_path')
            if 'parent_manifest' not in data:
                self.add(data['parent'], 'grammar base')
                canonical = json.dumps(read(data['parent']), sort_keys=True, separators=(',', ':'), ensure_ascii=True)
                if sha256(canonical.encode('ascii')).hexdigest() != data['parent_digest']:
                    raise ValueError('grammar base semantic mismatch')
                break
            self.add(data['parent_manifest'], 'grammar manifest', data['parent_manifest_sha256'], name, 'parent_manifest')
            name = data['parent_manifest']
        self.traversed['grammar_manifests'] = len(seen)

    def coordinates(self, latest):
        name = latest
        seen = set()
        first = None
        while True:
            if name in seen:
                raise ValueError('coordinate metadata cycle')
            seen.add(name)
            self.add(name, 'coordinate metadata')
            data = read(name)
            self.add(data['jsonl'], 'coordinate segment', data['jsonl_sha256'], name, 'jsonl')
            if 'parent_manifest' in data:
                ref = data['parent_manifest']
                if type(ref) is dict:
                    self.declared(ref, 'coordinate metadata', name, 'parent_manifest')
                else:
                    self.add(ref, 'coordinate metadata', data['parent_manifest_sha256'], name, 'parent_manifest')
            if not data.get('parent_delta'):
                first = (name, data)
                break
            self.add(data['parent_delta'], 'coordinate segment', data.get('parent_delta_sha256'), name, 'parent_delta')
            # Match coordinate_chain() exactly, rather than assuming the
            # optional documentary parent_manifest changes its reader route.
            name = data['parent_delta'].replace('.jsonl', '.json')
        legacy = []
        if first[1].get('parent_count', 0):
            base_name = 'theory196-coordinate-registry.json'
            self.add(base_name, 'legacy coordinate metadata')
            base = read(base_name)
            self.add(base['jsonl'], 'legacy coordinate segment', base['jsonl_sha256'], base_name, 'jsonl')
            first_number = int(Path(first[0]).stem.split('-')[0].removeprefix('theory'))
            for number in range(196, first_number):
                older = f'theory{number}-coordinate-delta.json'
                self.add(older, 'legacy coordinate metadata')
                data = read(older)
                self.add(data['jsonl'], 'legacy coordinate segment', data['jsonl_sha256'], older, 'jsonl')
                legacy.append(older)
        self.traversed['coordinate_metadata'] = len(seen)
        self.traversed['legacy_coordinate_metadata'] = legacy

    def registry(self, name):
        self.add(name, 'manual registry manifest')
        data = read(name)
        if type(data.get('automatic_promotions')) is not int or data['automatic_promotions'] != 0:
            raise ValueError('strict registry zero promotion required')
        for number, row in enumerate(data['pins']):
            self.declared(row, 'manual registry declared pin', name, ['pins', number])
        self.declared(data['records'], 'manual registry records', name, 'records')
        self.declared(data['parent_manifest'], 'manual registry parent', name, 'parent_manifest')
        parent = read(data['parent_manifest']['path'])
        self.declared(parent['records'], 'manual registry parent records', data['parent_manifest']['path'], 'records')
        raw = path(data['records']['path']).read_bytes()
        prefix = path(parent['records']['path']).read_bytes()
        if not raw.startswith(prefix) or len(prefix) != data['inherited_prefix_bytes'] or sha256(prefix).hexdigest() != data['inherited_prefix_sha256']:
            raise ValueError('manual registry historical prefix changed')
        rows = [json.loads(line) for line in raw.splitlines()]
        if len(rows) != data['record_count'] or data['inherited_records'] != len(prefix.splitlines()):
            raise ValueError('manual registry record counts changed')
        self.traversed['manual_registry_records'] = len(rows)
        self.traversed['manual_registry_declared_pins'] = len(data['pins'])

    def profiles(self, name):
        self.add(name, 'native profiles')
        profiles = read(name)['profiles']
        if len(profiles) != 11:
            raise ValueError('expected eleven reviewed native profiles')
        for number, row in enumerate(profiles):
            if row.get('automatic_promotions') != 0 or row.get('source_card_cast') is not False:
                raise ValueError('profile authority boundary changed')
            for key in ('input_path', 'request_path', 'goal_path'):
                self.add(row['native_binding'][key], 'native profile literal triple')
            self.add(row['expected_output_path'], 'native profile expected root output')
            for index, evidence in enumerate(row['evidence']):
                self.declared(evidence, 'native profile reviewed evidence', name, ['profiles', number, 'evidence', index])
        self.traversed['native_profiles'] = len(profiles)
        self.traversed['native_ports'] = len({row['native_binding']['interface'] for row in profiles})
        if self.traversed['native_ports'] != 8:
            raise ValueError('expected eight reviewed native ports')

    def sources(self, name):
        self.add(name, 'current source context')
        data = read(name)
        if data.get('schema') != 'Theory361AdditiveSourceContext-v3' or type(data.get('automatic_promotions')) is not int or data['automatic_promotions'] != 0:
            raise ValueError('strict current V3 source context required')
        primary_paths = set()
        selected_paths = set()
        for number, row in enumerate(data['sources']):
            primary = row['physical_source']
            self.declared(primary, 'current physical primary source', name, ['sources', number, 'physical_source'])
            primary_paths.add(primary['path'])
            for index, span in enumerate(row['selected_passages']):
                self.declared(span, 'current selected source passage', name, ['sources', number, 'selected_passages', index])
                selected_paths.add(span['path'])
                if 'physical_path' in span:
                    if span['physical_path'] != primary['path'] or span['source_sha256'] != primary['sha256']:
                        raise ValueError('selected passage primary declaration differs: ' + span['path'])
                    self.add(span['physical_path'], 'current selected passage primary', span['source_sha256'], name, ['sources', number, 'selected_passages', index, 'physical_path'])
        if len(data['sources']) != 86 or len(primary_paths) != 67:
            raise ValueError('reviewed V3 physical source inventory changed')
        self.traversed['source_identities'] = len(data['sources'])
        self.traversed['unique_primary_sources'] = len(primary_paths)
        self.traversed['unique_selected_passages'] = len(selected_paths)
        # No historical bad pair is an exception to an active pin. Verify the
        # corrected span and its source, then retain the old diagnostic raw.
        refinement = read(REFINEMENT)
        self.declared(refinement['current_selected_span'], 'current corrected source passage', REFINEMENT, 'current_selected_span')
        self.declared(refinement['full_primary'], 'current corrected passage primary', REFINEMENT, 'full_primary')
        if refinement['current_selected_span'] != dict(path=EXCERPT, sha256=EXCERPT_SHA) or refinement['full_primary'] != dict(path=PRIMARY, sha256=PRIMARY_SHA):
            raise ValueError('reviewed corrected span or full primary changed')
        if refinement['exact_source_lines'] != dict(start=1210, end=1275):
            raise ValueError('reviewed corrected source interval changed')
        if b''.join(path(PRIMARY).read_bytes().splitlines(keepends=True)[1209:1275]) != path(EXCERPT).read_bytes():
            raise ValueError('corrected selected passage is not its exact primary span')

    def source_lowerer(self):
        library = 'theory257-techniques-v2.json'
        self.add(library, 'source lowerer library')
        for number, row in enumerate(read(library)['contracts']):
            source = row['source']
            self.declared(source, 'source lowerer contract primary', library, ['contracts', number, 'source'])
            if source['anchor'] not in path(source['path']).read_text():
                raise ValueError('source lowerer contract anchor missing: ' + row['id'])
        for name in ('theory258-constructors.md', 'theory256-finite-free-tower-boundary.md'):
            self.add(name, 'source lowerer native descriptor source')

    def code(self, roots):
        queue = list(roots)
        seen = set()
        while queue:
            name = queue.pop()
            if name in seen:
                continue
            seen.add(name)
            self.add(name, 'static local import closure')
            tree = ast.parse(path(name).read_text(), filename=name)
            for node in ast.walk(tree):
                modules = [alias.name for alias in node.names] if isinstance(node, ast.Import) else [node.module] if isinstance(node, ast.ImportFrom) and node.module else []
                for module in modules:
                    candidates = (str(Path(name).parent / (module.replace('.', '/') + '.py')),
                                  'apoly/' + module.replace('.', '/') + '.py',
                                  module.replace('.', '/') + '.py')
                    imported = next((candidate for candidate in candidates if path(candidate).is_file()), None)
                    if imported is not None:
                        self.code_edges.append(dict(importer=name, imported=imported))
                        queue.append(imported)
        self.traversed['static_code_files'] = len(seen)

    def documentary(self, names):
        for name in sorted(set(names)):
            self.add(name, 'raw documentary evidence; nested history not traversed')

    def final_recheck(self):
        for name, expected in self.pins.items():
            if file_sha(name) != expected:
                raise ValueError('dependency changed during typed freeze: ' + name)


def documentary_files():
    # Finite campaign documents, frozen review receipts, written work records,
    # and evidence manifests. This list never follows their nested history.
    names = {str(p.relative_to(ROOT)) for pattern in ('theory361*.json', 'theory361*.md', 'evidence/Theory361-work-*-v1.json') for p in ROOT.glob(pattern)}
    for evidence in ROOT.glob('evidence/Theory361-work-*-v1.json'):
        match = re.fullmatch(r'Theory361-work-(\d+)-v1.json', evidence.name)
        if match:
            names.add('work-' + match[1] + '.md')
    review = ROOT / 'campaign-code/theory361/review'
    names.update(str(p.relative_to(ROOT)) for p in review.rglob('*') if p.is_file() and p.suffix in {'.json', '.md'})
    for pattern in ('campaign-code/theory361/root*.md', 'campaign-code/theory361/root*.json'):
        names.update(str(p.relative_to(ROOT)) for p in ROOT.glob(pattern))
    names.update(DOCUMENTARY_DIAGNOSTICS)
    names.update((REFINEMENT, 'theory360-admission-evidence-refinement.json',
                  'campaign-code/theory361/corpus/receiver-probes-proof.md',
                  'theory361-period-adjudication.md',
                  'campaign-code/theory361/work2-frontier/advisory-proof.md',
                  'campaign-code/theory361/run-python.sh'))
    # Old provisional proofs remain exact raw archives, without substituting
    # their hash for any current admitted proof or invoking an exception.
    names.update(name for name, expected in ARCHIVES)
    return names - MUTABLE - {'theory361-runtime-dependencies.json'}


def collect(args):
    graph = TypedDependencies()
    parent_boundary = graph.parent_boundary()
    config = read(CONFIG)
    if type(config.get('automatic_promotions')) is not int or config['automatic_promotions'] != 0:
        raise ValueError('strict current configuration zero promotion required')
    graph.add(CONFIG, 'current configuration')
    graph.add('theory361-search-manual.md', 'current manual snapshot')
    receipt = 'campaign-code/theory361/search-staging-receipt.json'
    graph.add(receipt, 'reviewed immutable staged delivery')
    for number, ref in enumerate(read(receipt)['files']):
        graph.declared(ref, 'reviewed staged target bytes', receipt, ['files', number])
        if (ROOT / ref['path']).is_file() and sha256((ROOT / ref['path']).read_bytes()).hexdigest() != ref['sha256']:
            raise ValueError('canonical unactivated target differs from reviewed stage: ' + ref['path'])
    graph.atlas(config['data']['atlas'])
    graph.grammar(config['data']['grammar'])
    graph.coordinates(config['data']['coordinates'])
    graph.add(config['data']['registry'], 'configured reviewed registry gzip')
    graph.registry(config['manual_receiver_bindings']['manifest'])
    graph.profiles(config['literal_profiles'])
    graph.sources(config['source_context_manifest'])
    graph.source_lowerer()
    for additional in args.additional_config:
        graph.add(additional, 'explicit optional current configuration')
        selected = read(additional)
        if type(selected.get('automatic_promotions')) is not int or selected['automatic_promotions'] != 0:
            raise ValueError('optional configuration zero promotion required')
        if selected['backend'] != config['backend'] or selected['data']['grammar'] != config['data']['grammar'] or selected['data']['coordinates'] != config['data']['coordinates'] or selected['data']['registry'] != config['data']['registry']:
            raise ValueError('optional view must retain reviewed backend and auxiliary data')
        graph.atlas(selected['data']['atlas'])
    for additional in args.atlas:
        graph.atlas(additional)
    publication = config['current_context_publication']
    graph.add(publication, 'current metadata publication')
    graph.declared(read(publication)['current'], 'current metadata publication target', publication, 'current')
    graph.declared(read(publication)['parent'], 'current metadata publication parent', publication, 'parent')
    graph.current_metadata(publication, read(publication)['root_current_fields'])
    # Explicit current config paths are raw frozen documents; their arbitrary
    # historical provenance fields are not current reader dependencies.
    current_documents = [config[key] for key in ('current_root_adjudication', 'source_context_manifest',
        'source_context_refinement', 'candidate_evidence_refinement', 'coordinate_conventions',
        'source_excerpt_pin_refinement', 'compact_guard_refinement', 'receiver_scope_clarifications')]
    current_documents += [config['retained_question_context']['manifest'], config['reviewed_portable_native_contracts']['manifest']]
    graph.documentary(documentary_files() | set(current_documents) | set(args.pin) | {args.root_review, args.runtime_review, str(Path(__file__).relative_to(ROOT))})
    for name, expected in ARCHIVES:
        graph.add(name, 'exact archived proposed proof; no active proof substitution', expected, 'helper constants', 'ARCHIVES')
    roots = [str(p.relative_to(STAGE)) for p in (STAGE / 'apoly').glob('*.py')]
    roots += ['apoly/theory361_period.py', 'apoly/theory361_group_higher.py',
              'apoly/theory361_crossed_carrier.py', 'apoly/theory361_clock_cells.py',
              'apoly/theory361_eml_stein.py', 'apoly/theory361_source.py', *DYNAMIC_CODE]
    graph.code(roots)
    for name in READ_DATA:
        graph.add(name, 'explicit runtime read data or atom')
    service = path(SERVICE).read_text()
    if len(re.findall(r"^DEPENDENCY_SHA='PENDING'$", service, re.MULTILINE)) != 1:
        raise ValueError('exact single PENDING activation assignment required')
    graph.final_recheck()
    fresh = sorted(set(graph.pins) - set(graph.inherited) - {SERVICE, 'theory361-runtime-dependencies.json'})
    packet = dict(schema='Theory361ReviewedDependenciesDraft-v6',
        parent_manifests=[graph.add(name, 'parent dependency manifest') for name in PARENT_SHAS],
        exact_parent_boundary=parent_boundary,
        inherited_pins_referenced_not_duplicated=len(graph.inherited),
        pins=[dict(path=name, sha256=graph.pins[name]) for name in fresh],
        reviewed_unactivated_service=graph.add(SERVICE, 'normalized reviewed service'),
        root_review=graph.add(args.root_review, 'root authority boundary review'),
        independent_runtime_review=graph.add(args.runtime_review, 'independent runtime review'),
        root_adjudication=graph.add(config['current_root_adjudication'], 'current root adjudication'),
        dependency_authority_boundary=dict(
            traversal='typed actual reader structures only',
            current_raw_pin_mismatches_fatal=True,
            arbitrary_historical_documentary_nested_references_interpreted=False,
            historical_invalid_or_proposed_claims_promoted=False,
            documentary_diagnostics=[graph.add(name, 'documentary diagnostic only') for name in DOCUMENTARY_DIAGNOSTICS],
            invalid_historical_excerpt_retained_only_as_raw_documentary_evidence=True,
            corrected_active_span=graph.add(EXCERPT, 'current corrected source passage'),
            full_primary=graph.add(PRIMARY, 'current physical primary source'),
            historical_archives=[graph.add(name, 'exact proposed archive') for name, expected in ARCHIVES],
            runtime_parent_services_remain_strict=True,
            backend_source_all_pins_must_be_strict_subset=True,
            automatic_promotions=0),
        typed_traversal_counts=graph.traversed,
        typed_declared_claims=len(graph.claims),
        explicit_dynamic_source_imports=list(DYNAMIC_CODE),
        explicit_runtime_read_data_and_atoms=list(READ_DATA),
        explicit_optional_configurations=list(args.additional_config),
        explicit_optional_atlas_views=list(args.atlas),
        static_import_closure=dict(local_code_files=graph.traversed['static_code_files'], import_edges=graph.code_edges),
        activation_boundary='Root replaces the sole declared service PENDING digest after fresh draft review; no other source bytes change',
        automatic_promotions=0)
    audit = dict(schema='Theory361TypedRuntimeDependencyAudit-v6', helper=graph.add(str(Path(__file__).relative_to(ROOT)), 'freeze helper'),
        automatic_promotions=0, manifest_created=False, unresolved_current_claims=0,
        new_pins=len(fresh), inherited_pins=len(graph.inherited), total_physical_files=len(graph.pins),
        typed_traversal_counts=graph.traversed,
        roles_count=dict(Counter(role for roles in graph.roles.values() for role in roles)),
        pins_with_roles=[dict(path=name, sha256=graph.pins[name], inherited=name in graph.inherited, roles=sorted(graph.roles[name])) for name in sorted(graph.pins)],
        current_declared_pin_claims=graph.claims,
        draft_manifest=packet)
    return packet, audit


def freeze(args):
    packet, audit = collect(args)
    if args.audit_only:
        target = HERE / args.audit_output
        if not target.resolve().is_relative_to(HERE):
            raise ValueError('audit output must remain below search-prep')
        data = (json.dumps(audit, indent=2, sort_keys=True) + '\n').encode()
    else:
        target = STAGE / 'theory361-runtime-dependencies.json'
        data = (json.dumps(packet, indent=2, sort_keys=True) + '\n').encode()
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.read_bytes() != data:
        raise ValueError('refuse frozen typed dependency artifact mutation: ' + str(target))
    target.write_bytes(data)
    print(('AUDIT ONLY' if args.audit_only else 'PENDING FREEZE'), audit['new_pins'], 'new pins;',
          audit['inherited_pins'], 'inherited pins;', sha256(data).hexdigest())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', default=str(STAGE))
    parser.add_argument('--root-review', required=True)
    parser.add_argument('--runtime-review', required=True)
    parser.add_argument('--pin', action='append', default=[])
    parser.add_argument('--additional-config', action='append', default=[],
                        help='freeze a guarded optional atlas view with the identical backend and auxiliary data')
    parser.add_argument('--atlas', action='append', default=[],
                        help='explicitly selected extra atlas manifest; traverse its actual parent/delta structure')
    parser.add_argument('--audit-only', action='store_true')
    parser.add_argument('--audit-output', default='typed-dependency-audit-v6.json')
    args = parser.parse_args()
    STAGE = Path(args.stage).resolve()
    if not STAGE.is_relative_to(HERE):
        raise ValueError('stage must remain below search-prep')
    freeze(args)
