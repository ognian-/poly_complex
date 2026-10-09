"""Freeze a zero-new-native Theory366 advisory extension, without installing it.

Only schema-selected current evidence fields are followed. Historical references
inside a scope or advisory packet are not reinterpreted as live dependencies.
The full declared Theory365 extension union is retained, rather than rebuilt.
No Source or native engine is constructed. Root must select the reviewed draft,
accept the independent review, and later install the sole digest activation.
"""
import argparse
import ast
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
PARENT = 'theory365-search-revision-dependencies.json'
PARENT_BACKEND = 'apoly/theory365_live_search_current.py'
TARGET = 'apoly/theory366_live_search_current.py'
REQUIRED = (
    'theory366-main-integration.md', 'theory366-commitment-adjudication-v1.json',
    'theory366-question-context-v1.json', 'theory366-source-context-manifest-v2.json',
    'theory366-external-sourcecards-v2.json', 'theory366-mechanism-contracts-v1.json',
    'theory366-publication-v2.json', 'theory366-publication-spec.json',
    'atlas-deltas/theory366/atlas/manifest-v2.json',
    'atlas-deltas/theory366/grammar-manifest.json', 'theory366-coordinate-delta.json',
)


def sha(path): return sha256(path.read_bytes()).hexdigest()
def encoded(value): return (json.dumps(value, indent=2, sort_keys=True)+'\n').encode()
def zero(value, label):
    if type(value.get('automatic_promotions')) is not int or value['automatic_promotions'] != 0:
        raise ValueError('strict integer zero promotions required: '+label)


def configured_data(source):
    for node in ast.parse(source).body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name) and node.targets[0].id == 'CURRENT'
                and isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Name)
                and node.value.func.id == 'dict' and not node.value.args):
            return {kw.arg: ast.literal_eval(kw.value) for kw in node.value.keywords}
    raise ValueError('literal reviewed backend CURRENT dict required')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--review-evidence', required=True)
    parser.add_argument('--root-reviewed', action='store_true')
    parser.add_argument('--backend-draft', default='campaign-code/theory366/runtime-prep/backend-draft-v5.py')
    parser.add_argument('--cli-draft', default='campaign-code/theory366/runtime-prep/cli-draft-v1.py')
    parser.add_argument('--book-path', default='theory366-discovery-candidates-v1.json')
    parser.add_argument('--expected-facets', type=int, required=True)
    parser.add_argument('--extra-root-pin', action='append', default=[])
    parser.add_argument('--suffix', default='v1')
    args = parser.parse_args()
    if not re.fullmatch(r'v[1-9][0-9]*', args.suffix):
        raise ValueError('literal append-only freeze version required')
    required = (*REQUIRED, args.book_path, args.backend_draft, args.cli_draft,
                args.review_evidence, *args.extra_root_pin)
    missing = [p for p in required if not (ROOT/p).is_file()]
    if missing or not args.root_reviewed:
        print(json.dumps(dict(status='PENDING final root evidence; no manifests written',
            missing=missing, root_review_accepted=args.root_reviewed,
            Source_backend_instances=0, native_engine_instances=0,
            global_mutations=0, automatic_promotions=0), sort_keys=True))
        return 2
    outputs = [HERE/('theory366-search-revision-dependencies.staged-'+args.suffix+'.json'),
               HERE/('freeze-receipt-'+args.suffix+'.json')]
    if any(p.exists() for p in outputs):
        raise ValueError('staged freeze exists; append a newly reviewed version')
    parent = json.loads((ROOT/PARENT).read_text())
    zero(parent, 'inherited365 extension')
    if parent.get('new_native_rules') != 3 or parent.get('native_rules') != 423 or parent.get('native_interfaces') != 435:
        raise ValueError('literal reviewed inherited365 arithmetic registry required')
    inherited = {r['path']: r['sha256'] for r in parent['pins']+parent['parent_manifests']}
    for p in (PARENT, PARENT_BACKEND): inherited[p] = sha(ROOT/p)
    pins = {}
    spans = []
    def add(path, expected=None):
        if type(path) is not str or not path: raise ValueError('literal evidence path required')
        physical = ROOT/path
        resolved = physical.resolve()
        if not resolved.is_relative_to(ROOT):
            allowed = (ROOT.parent/'poly-assist', ROOT.parent/'openai/math')
            if expected is None or not any(resolved.is_relative_to(p) for p in allowed):
                raise ValueError('external source requires explicit authorized primary digest: '+path)
        actual = sha(physical)
        if expected is not None and (type(expected) is not str or actual != expected):
            raise ValueError('changed current evidence: '+path)
        for existing in (inherited, pins):
            if path in existing and existing[path] != actual:
                raise ValueError('conflicting retained evidence: '+path)
        pins[path] = actual
        return dict(path=path, sha256=actual)
    def read(path):
        add(path)
        return json.loads((ROOT/path).read_text())
    def refs(value):
        if type(value) is dict:
            if type(value.get('path')) is str and type(value.get('sha256')) is str:
                add(value['path'], value['sha256'])
            for child in value.values(): refs(child)
        elif type(value) is list:
            for child in value: refs(child)
    def lines(primary, first, last, excerpt=None, expected=None):
        full = (ROOT/primary['path']).read_bytes().splitlines(keepends=True)
        if type(first) is not int or type(last) is not int or not 1 <= first <= last <= len(full):
            raise ValueError('literal bounded primary line span required')
        raw = b''.join(full[first-1:last])
        if excerpt is not None and raw != (ROOT/excerpt['path']).read_bytes():
            raise ValueError('selected excerpt differs from pinned primary lines: '+excerpt['path'])
        if expected is not None and sha256(raw).hexdigest() != expected:
            raise ValueError('changed selected primary span digest')
        spans.append(dict(path=primary['path'], first=first, last=last, sha256=sha256(raw).hexdigest()))
        return raw
    def anchor(primary, selected):
        if type(selected) is str:
            if not selected: raise ValueError('nonempty documentary anchor required')
            return
        if type(selected) is not dict: raise ValueError('known selected anchor schema required')
        if {'path','byte_start','byte_end_exclusive','span_sha256','line_start','line_end'} <= selected.keys():
            add(selected['path'], primary['sha256'])
            full = (ROOT/selected['path']).read_bytes()
            first, last = selected['byte_start'], selected['byte_end_exclusive']
            if type(first) is not int or type(last) is not int or not 0 <= first < last <= len(full):
                raise ValueError('literal bounded primary byte span required')
            raw = full[first:last]
            if (sha256(raw).hexdigest() != selected['span_sha256'] or raw != lines(
                    primary, selected['line_start'], selected['line_end'])):
                raise ValueError('selected primary byte/line anchors disagree')
        elif {'primary_sha256','start_line','end_line','excerpt_sha256'} <= selected.keys():
            if selected['primary_sha256'] != primary['sha256']:
                raise ValueError('selected anchor changed primary digest')
            raw = lines(primary, selected['start_line'], selected['end_line'], expected=selected['excerpt_sha256'])
            if 'excerpt_bytes' in selected and (type(selected['excerpt_bytes']) is not int or selected['excerpt_bytes'] != len(raw)):
                raise ValueError('selected primary excerpt byte count changed')
        else: raise ValueError('unreviewed selected primary anchor schema')
    for path in required: add(path)
    add(str(Path(__file__).resolve().relative_to(ROOT)))
    publication = read('theory366-publication-v2.json'); zero(publication, 'publication')
    data = publication['current']
    if type(data) is not dict or set(data) != {'atlas','grammar','coordinates','registry'}:
        raise ValueError('exact four current configured data paths required')
    backend = (ROOT/args.backend_draft).read_text()
    if configured_data(backend) != data or len(re.findall(r"^EXTENSION_SHA='PENDING'$", backend, re.M)) != 1:
        raise ValueError('reviewed backend data and sole unactivated declaration required')
    atlas = read(data['atlas'])
    refs(atlas.get('top_level_overlay', {}).get('current_metadata_qualification', {}))
    for reference in atlas['deltas'].values(): add(reference['path'], reference['file_sha256'])
    add(atlas['parent_manifest'], atlas['parent_manifest_sha256'])
    grammar = read(data['grammar']); add(grammar['delta_path'], grammar['delta_sha256'])
    add(grammar['parent_manifest'], grammar['parent_manifest_sha256'])
    coordinates = read(data['coordinates']); add(coordinates['jsonl'], coordinates['jsonl_sha256'])
    refs(coordinates['parent_manifest']); add(data['registry'])
    for field in ('specification','publisher','metadata_qualification','qualified_publisher'):
        if field in publication: refs(publication[field])
    spec = read('theory366-publication-spec.json'); zero(spec, 'publication specification')
    if any(row.get('executor') is not None for row in spec['schemas']):
        raise ValueError('Theory366 written schemas must add zero native executors')
    refs(spec['main_review'])
    for family in ('components','schemas','coordinates','works'):
        for row in spec[family]: add(row['proof'])
    context = read('theory366-question-context-v1.json'); zero(context, 'question context')
    refs(context['scope']); refs(context['complete_contexts'])
    for row in context['rows']: refs(row['full_opening_record']['scope'])
    scope = read(context['scope']['path'])
    opening = json.loads((ROOT/'planning/after-theory365/scope-v2.json').read_text())
    old_questions = {r['commitment_id']: r for r in opening['questions']}
    new_questions = {r['commitment_id']: r for r in scope['questions']}
    if len(old_questions) != 63 or set(old_questions) != set(new_questions):
        raise ValueError('complete original63 parent identities required')
    for cid, old in old_questions.items():
        if old != new_questions[cid]: raise ValueError('full original opening parent record changed: '+cid)
    if len(context['rows']) != 63 or {r['question'] for r in context['rows']} != {r['question'] for r in old_questions.values()}:
        raise ValueError('complete original full-question current context required')
    book = read(args.book_path); zero(book, 'discovery facet book')
    if book.get('adjudicated_by') != 'root' or len(book['facets']) != args.expected_facets:
        raise ValueError('root reviewed complete final facet book required')
    refs(book.get('mathematical_evidence', []))
    for row in book['facets']:
        for field in ('evidence','root_written_proof','full_advisory_proposal_preserved'):
            if field in row: refs(row[field])
    adjudication = read('theory366-commitment-adjudication-v1.json'); zero(adjudication, 'root adjudication')
    if adjudication.get('adjudicated_by') != 'root' or len(adjudication['rows']) != 63:
        raise ValueError('complete root63-parent adjudication required')
    refs(adjudication['scope']); refs(adjudication.get('mathematical_evidence', []))
    for row in adjudication['rows']:
        refs(row.get('proofs', [])); refs(row['full_opening_record']['scope'])
    sources = read('theory366-source-context-manifest-v2.json'); zero(sources, 'source context')
    refs(sources['parent_manifest']); refs(sources.get('root_receiver_reviews', []))
    refs(sources.get('root_address_qualification', {}))
    for source in sources['new_sources']:
        refs(source)
        if 'source' in source and 'original_literal_path' in source:
            add(source['original_literal_path'], source['source']['sha256'])
            for selected in source.get('excerpts', []):
                lines(source['source'], selected['source_start_line'], selected['source_end_line'], selected)
        if 'full_source' in source and 'span' in source:
            selected = source['span']; lines(source['full_source'], selected['start_line'], selected['end_line'], selected['passage'])
        if 'full_source' in source and 'selected_spans' in source:
            if type(source['selected_spans']) is not list:
                raise ValueError('literal selected primary span list required')
            for selected in source['selected_spans']:
                snapshot = selected.get('snapshot', selected.get('passage', selected.get('excerpt')))
                if type(snapshot) is not dict or not {'path','sha256'} <= snapshot.keys():
                    raise ValueError('explicit pinned primary excerpt required')
                refs(snapshot)
                lines(source['full_source'], selected['start_line'], selected['end_line'], snapshot)
        if 'primary' in source and 'excerpt' in source:
            lines(source['primary'], source['start_line'], source['end_line'], source['excerpt'])
        if 'primary' in source and 'selected_anchor' in source: anchor(source['primary'], source['selected_anchor'])
    cards = read('theory366-external-sourcecards-v2.json'); zero(cards, 'external SourceCards')
    if cards.get('activation_review_pending') is not False or cards.get('adjudicated_by') != 'root':
        raise ValueError('root reviewed external SourceCards required')
    for field in ('selected_source_manifest','source_reader_packet','parent_inventory','previous_inventory','root_receiver_review'):
        if field in cards: refs(cards[field])
    ids = set()
    for card in cards['cards']:
        zero(card, 'SourceCard')
        if (card.get('input_sort') != 'SourceCard' or card.get('executable') is not False
                or any(type(card.get(k)) is not str or not card[k] for k in ('id','name','text','paper_id')) or card['id'] in ids):
            raise ValueError('unique nonexecuting literal SourceCard fields required')
        ids.add(card['id']); refs(card['source_ref'])
        for selected in card['selected_passages']:
            add(selected['physical_primary'], selected['primary_sha256']); add(selected['path'], selected['sha256'])
            lines(dict(path=selected['physical_primary']), selected['line_first'], selected['line_last'], selected)
        for selected in card.get('selected_primary_anchors', []): anchor(card['source_ref'], selected)
    mechanisms = read('theory366-mechanism-contracts-v1.json'); zero(mechanisms, 'portable written mechanisms')
    if mechanisms.get('adjudicated_by') != 'root' or type(mechanisms.get('contracts')) is not list:
        raise ValueError('root reviewed literal mechanism list required')
    mechanism_ids = set()
    for card in mechanisms['contracts']:
        zero(card, 'mechanism contract')
        if (card.get('semantic_executable') is not False
                or any(type(card.get(k)) is not str or not card[k] for k in ('id','name','text'))
                or card['id'] in mechanism_ids):
            raise ValueError('unique nonexecuting literal mechanism contract required')
        mechanism_ids.add(card['id'])
        for field in ('evidence','proof','root_written_proof','source_ref','recipe','research_script','review'):
            if field in card: refs(card[field])
    sys.path.insert(0, str(ROOT/'apoly'))
    from theory267_retrieval import DeterministicTextIndex
    for rows in (cards['cards'], mechanisms['contracts']):
        if len(DeterministicTextIndex(rows, concepts=True).rows) != len(rows):
            raise ValueError('actual deterministic text index lost rows')
    planned = {'apoly/theory366_search.py': sha(ROOT/args.cli_draft)}
    all_pins = dict(inherited)
    for supplied in (pins, planned):
        for path, expected in supplied.items():
            if path in all_pins and all_pins[path] != expected:
                raise ValueError('conflicting complete inherited/current extension pin: '+path)
            all_pins[path] = expected
    revision = dict(schema='Theory366WrittenMechanismSearchExtension-v1',
        automatic_promotions=0, root_review_accepted=True, root_review_evidence=add(args.review_evidence),
        new_native_rules=0, new_native_interfaces=0, native_rules=423, native_interfaces=435,
        parent_manifests=[dict(path=PARENT, sha256=sha(ROOT/PARENT))],
        pins=[dict(path=p, sha256=all_pins[p]) for p in sorted(all_pins)],
        reviewed_unactivated_backend=dict(path=TARGET, sha256=sha256(backend.encode()).hexdigest()),
        current=data, full_original_question_count=63, current_discovery_facets=len(book['facets']),
        written_mechanism_contracts=len(mechanisms['contracts']), external_source_cards_are_native_inputs=False,
        mirrored_corpus_counts_changed=False,
        dependency_authority_boundary=dict(typed_current_live_references_only=True,
            arbitrary_historical_documentary_traversal=False, complete_previous365_pin_union_retained=True,
            inherited_native_services_and_functions_unchanged=True, parent362_binding_preserved=True,
            eager_current_source_pins_verified_before_initial_seal=True,
            inherited_full_hash_verification_deferred_to_authorized_actual_constructor=True),
        activation_boundary='Root alone replaces the sole EXTENSION_SHA PENDING declaration; all other source bytes retain the reviewed normalized digest')
    raw = encoded(revision); digest = sha256(raw).hexdigest()
    active_backend = backend.replace("EXTENSION_SHA='PENDING'", "EXTENSION_SHA='"+digest+"'", 1)
    expected_backend = sha256(active_backend.encode()).hexdigest()
    for target, expected in {**planned, TARGET: expected_backend}.items():
        if (ROOT/target).exists() and sha(ROOT/target) not in (expected, sha256(backend.encode()).hexdigest() if target == TARGET else expected):
            raise ValueError('global target differs from reviewed or sole activated bytes: '+target)
    receipt = dict(schema='Theory366StagedAdvisoryDependencyFreeze-v1',
        status='FROZEN STAGED ONLY; root installation and activation remain pending',
        automatic_promotions=0, Source_backend_instances=0, native_engine_instances=0,
        global_mutations=0, automatic_activations=0,
        search=dict(staged=str(outputs[0].relative_to(ROOT)), target='theory366-search-revision-dependencies.json', sha256=digest, pins=len(all_pins)),
        reviewed_backend=dict(path=args.backend_draft, sha256=sha256(backend.encode()).hexdigest()),
        reviewed_CLI=dict(path=args.cli_draft, sha256=planned['apoly/theory366_search.py']),
        sole_activated_backend_sha256=expected_backend, current=data,
        full_original_questions=63, current_discovery_facets=len(book['facets']), external_cards=len(cards['cards']),
        written_mechanism_contracts=len(mechanisms['contracts']), inherited_previous365_pins_retained=len(inherited),
        exact_current_source_spans=spans, root_review_evidence=add(args.review_evidence),
        limits=['No actual Source/backend or native engine was initialized.',
                'Historical records inside the full scope remain context, not newly traversed executable dependencies.',
                'Root must separately check activation, actual current Source portfolios, CLI recipes and fail-stop controls.'])
    for path, output in zip(outputs, (raw, encoded(receipt))):
        with path.open('xb') as stream: stream.write(output)
    print(json.dumps(dict(status=receipt['status'], pins=len(all_pins), inherited_pins=len(inherited),
        revision_sha256=digest, Source_backend_instances=0, automatic_promotions=0), sort_keys=True))
    return 0


if __name__ == '__main__': raise SystemExit(main())
