"""Freeze staged365 manifests after final root evidence; never install/activate.

Missing final evidence is a pending gate, not a placeholder SHA or a seal.
Only schema-selected live references are followed. No Source is constructed.
"""
import argparse
import ast
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
REQUIRED=(
    'theory365-main-integration.md', 'theory365-discovery-candidates-v2.json',
    'theory365-commitment-adjudication-v1.json', 'theory365-question-context-v1.json',
    'theory365-source-context-manifest-v1.json', 'theory365-external-sourcecards-v1.json',
    'theory365-publication.json', 'theory365-publication-spec.json',
    'atlas-deltas/theory365/atlas/manifest.json', 'atlas-deltas/theory365/grammar-manifest.json',
    'theory365-coordinate-delta.json',
)
PORT_TRIPLES=(
    ('marked-gem-map-metric-arithmetic','MarkedSamplingArithmeticInput365','MarkedGEMMapMetricArithmetic365'),
    ('original-graph-local-metric-arithmetic','OriginalGraphLocalMetricArithmeticInput365','OriginalGraphLocalMetricArithmetic365'),
    ('original-clock-variational-arguments-arithmetic','OriginalClockVariationalArgumentsInput365','OriginalClockVariationalArguments365'),
)


def sha(path): return sha256(path.read_bytes()).hexdigest()
def encoded(value): return (json.dumps(value,indent=2,sort_keys=True)+'\n').encode()


def configured_data(source):
    for node in ast.parse(source).body:
        if (isinstance(node,ast.Assign) and len(node.targets)==1
                and isinstance(node.targets[0],ast.Name) and node.targets[0].id=='CURRENT'
                and isinstance(node.value,ast.Call) and isinstance(node.value.func,ast.Name)
                and node.value.func.id=='dict' and not node.value.args):
            return {kw.arg:ast.literal_eval(kw.value) for kw in node.value.keywords}
    raise ValueError('explicit reviewed backend CURRENT dict required')


def strict_zero(value,label):
    if type(value.get('automatic_promotions')) is not int or value['automatic_promotions']!=0:
        raise ValueError('strict zero promotions required: '+label)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--review-evidence',required=True,help='Root-selected independent runtime review evidence path')
    parser.add_argument('--root-reviewed',action='store_true',help='Root explicitly accepts the reviewed staged implementation')
    parser.add_argument('--extra-root-pin',action='append',default=[])
    parser.add_argument('--expected-facets',type=int,default=30)
    parser.add_argument('--suffix',default='v1',help='Append-only staged freeze version')
    args=parser.parse_args()
    if not re.fullmatch(r'v[1-9][0-9]*',args.suffix):
        raise ValueError('literal append-only freeze version required')
    missing=[p for p in (*REQUIRED,args.review_evidence,*args.extra_root_pin) if not (ROOT/p).is_file()]
    if missing or not args.root_reviewed:
        print(json.dumps(dict(status='PENDING final root evidence; no manifests written',
                              missing=missing,root_review_accepted=args.root_reviewed,
                              Source_backend_instances=0,global_mutations=0,automatic_promotions=0),sort_keys=True))
        return 2
    outputs=[HERE/('theory365-runtime-dependencies.staged-'+args.suffix+'.json'),
             HERE/('theory365-search-revision-dependencies.staged-'+args.suffix+'.json'),
             HERE/('freeze-receipt-'+args.suffix+'.json')]
    if any(p.exists() for p in outputs):
        raise ValueError('staged freeze exists; append a newly reviewed suffix instead of overwriting')
    sys.path.insert(0,str(ROOT/'apoly'))
    from theory361_services import pins as parent_pins, verify as verify_parent
    from theory362_live_search_current import verify_revision as verify362
    from theory364_live_search_current import verify_revision as verify364
    from continuation_search_extension import extension_pins
    verify_parent(); verify362(); verify364()
    inherited=parent_pins()
    previous=extension_pins('theory364-search-revision-dependencies.json','apoly/theory364_live_search_current.py')
    for supplied in (extension_pins('theory362-search-revision-dependencies.json','apoly/theory362_live_search_current.py'),previous):
        for path,expected in supplied.items():
            if path in inherited and inherited[path]!=expected:
                raise ValueError('conflicting inherited source pin: '+path)
            inherited[path]=expected
    pins={}
    planned={}
    def add(path,expected=None):
        if type(path) is not str or not path:
            raise ValueError('literal evidence path required')
        physical=ROOT/path
        resolved=physical.resolve()
        if not resolved.is_relative_to(ROOT):
            allowed=(ROOT.parent/'poly-assist',ROOT.parent/'openai/math')
            if expected is None or not any(resolved.is_relative_to(p) for p in allowed):
                raise ValueError('external source requires explicit pinned authorized primary: '+path)
        actual=sha(physical)
        if expected is not None and (type(expected) is not str or actual!=expected):
            raise ValueError('changed extension evidence: '+path)
        if path in inherited and inherited[path]!=actual:
            raise ValueError('conflicting inherited evidence: '+path)
        if path in pins and pins[path]!=actual:
            raise ValueError('conflicting current evidence: '+path)
        pins[path]=actual
        return dict(path=path,sha256=actual)
    def read(path):
        add(path)
        return json.loads((ROOT/path).read_text())
    def refs(value):
        # This function is invoked only on selected typed live fields below.
        if type(value) is dict:
            if type(value.get('path')) is str and type(value.get('sha256')) is str:
                add(value['path'],value['sha256'])
            for child in value.values(): refs(child)
        elif type(value) is list:
            for child in value: refs(child)
    def exact_lines(primary,first,last,excerpt=None):
        if type(first) is not int or type(last) is not int or not 1<=first<=last:
            raise ValueError('literal ordered primary lines required')
        full=(ROOT/primary['path']).read_bytes().splitlines(keepends=True)
        if last>len(full): raise ValueError('primary line range exceeds pinned file')
        raw=b''.join(full[first-1:last])
        if excerpt is not None and raw!=(ROOT/excerpt['path']).read_bytes():
            raise ValueError('selected excerpt differs from pinned primary lines: '+excerpt['path'])
        return raw
    def exact_anchor(primary,anchor):
        add(anchor['path'],primary['sha256'])
        full=(ROOT/anchor['path']).read_bytes()
        first,last=anchor['byte_start'],anchor['byte_end_exclusive']
        if type(first) is not int or type(last) is not int or not 0<=first<last<=len(full):
            raise ValueError('literal bounded primary byte interval required')
        raw=full[first:last]
        if sha256(raw).hexdigest()!=anchor['span_sha256']:
            raise ValueError('changed selected primary anchor: '+anchor['path'])
        if raw!=exact_lines(primary,anchor['line_start'],anchor['line_end']):
            raise ValueError('primary anchor byte/line addresses disagree')
    def selected_card_anchor(primary,anchor):
        if type(anchor) is str:
            # Historical page/proposition labels remain documentary metadata
            # in the already pinned card; they do not assert a byte interval.
            return
        if type(anchor) is not dict:
            raise ValueError('known documentary or exact selected-anchor schema required')
        if {'path','byte_start','byte_end_exclusive','span_sha256','line_start','line_end'}<=anchor.keys():
            exact_anchor(primary,anchor)
        elif {'primary_sha256','start_line','end_line','excerpt_sha256'}<=anchor.keys():
            if anchor['primary_sha256']!=primary['sha256']:
                raise ValueError('selected line anchor changed declared primary digest')
            raw=exact_lines(primary,anchor['start_line'],anchor['end_line'])
            if sha256(raw).hexdigest()!=anchor['excerpt_sha256']:
                raise ValueError('changed exact selected primary line hash')
            if ('excerpt_bytes' in anchor and
                    (type(anchor['excerpt_bytes']) is not int or anchor['excerpt_bytes']!=len(raw))):
                raise ValueError('selected primary excerpt byte count changed')
        else:
            raise ValueError('unreviewed selected primary anchor schema')
    for path in (*REQUIRED,args.review_evidence,*args.extra_root_pin): add(path)
    publication=read('theory365-publication.json'); strict_zero(publication,'publication')
    data=publication['current']
    if type(data) is not dict or set(data)!={'atlas','grammar','coordinates','registry'}:
        raise ValueError('exact four current configured data paths required')
    backend_source=(HERE/'apoly/theory365_live_search_current.py').read_text()
    service_source=(HERE/'apoly/theory365_services.py').read_text()
    if (configured_data(backend_source)!=data
            or len(re.findall(r"^EXTENSION_SHA='PENDING'$",backend_source,re.M))!=1
            or len(re.findall(r"^DEPENDENCY_SHA='PENDING'$",service_source,re.M))!=1):
        raise ValueError('reviewed backend data and sole unactivated module declarations required')
    atlas=read(data['atlas'])
    for ref in atlas['deltas'].values(): add(ref['path'],ref['file_sha256'])
    add(atlas['parent_manifest'],atlas['parent_manifest_sha256'])
    grammar=read(data['grammar'])
    add(grammar['delta_path'],grammar['delta_sha256'])
    add(grammar['parent_manifest'],grammar['parent_manifest_sha256'])
    coordinate=read(data['coordinates'])
    add(coordinate['jsonl'],coordinate['jsonl_sha256']); refs(coordinate['parent_manifest'])
    add(data['registry'])
    for field in ('specification','publisher'): refs(publication[field])
    specification=read('theory365-publication-spec.json'); strict_zero(specification,'specification')
    executed=[(r['name'],tuple(r['inputs']),r['output'],r['executor'])
              for r in specification['schemas'] if r.get('executor') is not None]
    expected=[(name,(ins,),outs,'theory365_services:'+family)
              for (name,ins,outs),family in zip(PORT_TRIPLES,('marked_sampling','graph_metric','variational_arguments'))]
    if sorted(executed)!=sorted(expected):
        raise ValueError('publication must expose exactly the three reviewed arithmetic executors')
    refs(specification['main_review'])
    for family in ('components','schemas','coordinates','works'):
        for row in specification[family]: add(row['proof'])
    context=read('theory365-question-context-v1.json'); strict_zero(context,'question context')
    refs(context['scope']); refs(context['complete_contexts'])
    for row in context['rows']: refs(row['full_opening_record']['scope'])
    scope=read(context['scope']['path'])
    questions={row['question'] for row in scope['questions']}
    if len(questions)!=63 or len(context['rows'])!=63 or {r['question'] for r in context['rows']}!=questions:
        raise ValueError('complete original63-question context required')
    book=read('theory365-discovery-candidates-v2.json'); strict_zero(book,'discovery facet book')
    if book.get('adjudicated_by')!='root' or len(book['facets'])!=args.expected_facets:
        raise ValueError('root final complete facet book required')
    # Current facet evidence and frozen proposals are live context, not arbitrary
    # old archive paths. Preserve their typed digest refs without promoting them.
    refs(book.get('mathematical_evidence',[]))
    for row in book['facets']:
        for field in ('evidence','root_written_proof','full_advisory_proposal_preserved'):
            if field in row: refs(row[field])
    adjudication=read('theory365-commitment-adjudication-v1.json'); strict_zero(adjudication,'root adjudication')
    if adjudication.get('adjudicated_by')!='root' or len(adjudication['rows'])!=63:
        raise ValueError('complete root63-parent adjudication required')
    refs(adjudication['scope']); refs(adjudication.get('mathematical_evidence',[]))
    for row in adjudication['rows']:
        refs(row.get('proofs',[])); refs(row['full_opening_record']['scope'])
    source_context=read('theory365-source-context-manifest-v1.json'); strict_zero(source_context,'source context')
    refs(source_context['parent_manifest'])
    refs(source_context.get('root_receiver_reviews',[]))
    for source in source_context['new_sources']:
        refs(source)
        if 'source' in source and 'original_literal_path' in source:
            add(source['original_literal_path'],source['source']['sha256'])
            for excerpt in source.get('excerpts',[]):
                exact_lines(source['source'],excerpt['source_start_line'],excerpt['source_end_line'],excerpt)
        if 'full_source' in source and 'span' in source:
            span=source['span']
            exact_lines(source['full_source'],span['start_line'],span['end_line'],span['passage'])
        if 'primary' in source and 'excerpt' in source:
            exact_lines(source['primary'],source['start_line'],source['end_line'],source['excerpt'])
        if 'primary' in source and 'selected_anchor' in source:
            exact_anchor(source['primary'],source['selected_anchor'])
    cards=read('theory365-external-sourcecards-v1.json'); strict_zero(cards,'external cards')
    if cards.get('activation_review_pending') is not False or cards.get('adjudicated_by')!='root':
        raise ValueError('root advisory external-card review required before freezing')
    for field in ('selected_source_manifest','source_reader_packet'): refs(cards[field])
    for field in ('parent_inventory','previous_inventory','root_receiver_review'):
        if field in cards: refs(cards[field])
    ids=set()
    for card in cards['cards']:
        strict_zero(card,'SourceCard')
        if (card.get('input_sort')!='SourceCard' or card.get('executable') is not False
                or any(type(card.get(k)) is not str or not card[k] for k in ('id','text','paper_id','name'))
                or card['id'] in ids):
            raise ValueError('unique nonexecuting exact SourceCard index fields required')
        ids.add(card['id']); refs(card['source_ref'])
        for span in card['selected_passages']:
            add(span['physical_primary'],span['primary_sha256']); add(span['path'],span['sha256'])
            exact_lines(dict(path=span['physical_primary']),span['line_first'],span['line_last'],span)
        for anchor in card.get('selected_primary_anchors',[]):
            selected_card_anchor(card['source_ref'],anchor)
    # Index constructor is pure card preparation, not a Source/backend instance.
    # It runs the exact inherited text-field/ID compatibility check without querying.
    from theory267_retrieval import DeterministicTextIndex
    index=DeterministicTextIndex(cards['cards'],concepts=True)
    if len(index.rows)!=len(cards['cards']): raise ValueError('external-card index lost rows')
    common_paths=(
        'campaign-code/theory365/clock-object/exact_local_ports.py',
        'campaign-code/theory365/clock-object/author-freeze-v1.json',
        'campaign-code/theory365/clock-object/manifest-v1.json',
        'campaign-code/theory365/runtime-prep/operational-contract-v1.json',
        'campaign-code/theory365/runtime-prep/filesystem-guard.md',
        'campaign-code/theory365/runtime-prep/static-controls-v2.json',
        'campaign-code/theory365/runtime-prep/static_controls.py',
        'campaign-code/theory365/runtime-prep/native_controls.py',
        'campaign-code/theory365/runtime-prep/freeze_dependencies.py',
        'campaign-code/theory365/runtime-prep/README.md',
    )
    common=[add(path) for path in (*common_paths,args.review_evidence)]
    for example in sorted((HERE/'examples').glob('*.json')): common.append(add(str(example.relative_to(ROOT))))
    packet=read('campaign-code/theory365/runtime-prep/prepared-packet-v1.json')
    for reference in packet['pins']:
        add(reference['path'],reference['sha256'])
    reviewed_code={r['target_path']:r for r in packet['code']}
    for source in sorted((HERE/'apoly').glob('*.py')):
        target='apoly/'+source.name; expected=sha(source)
        if target not in reviewed_code or expected!=reviewed_code[target]['sha256']:
            raise ValueError('prepared module differs from reviewed packet: '+target)
        planned[target]=expected
    # Native dependencies exclude their own activation target and the new backend,
    # so their SHA does not create a self-referential activation cycle.
    runtime_pins={r['path']:r['sha256'] for r in common}
    for target in ('apoly/theory365_ports.py','apoly/theory365_interfaces.py','apoly/theory365_search_extension.py'):
        runtime_pins[target]=planned[target]
    parents=[add('theory361-runtime-dependencies.json'),add('theory364-search-revision-dependencies.json')]
    runtime=dict(schema='Theory365FiniteArithmeticRuntimeDependencies-v1',
        automatic_promotions=0,root_review_accepted=True,root_review_evidence=add(args.review_evidence),
        new_native_rules=3,new_native_interfaces=3,native_rules=423,native_interfaces=435,
        finite_arithmetic_only=True,literal_ports=PORT_TRIPLES,parent_manifests=parents,
        pins=[dict(path=p,sha256=runtime_pins[p]) for p in sorted(runtime_pins)],
        reviewed_unactivated_service=dict(path='apoly/theory365_services.py',sha256=sha256(service_source.encode()).hexdigest()),
        activation_boundary='Root alone replaces sole DEPENDENCY_SHA PENDING declaration; all other source bytes retain reviewed normalized digest')
    runtime_bytes=encoded(runtime); runtime_sha=sha256(runtime_bytes).hexdigest()
    activated_service=service_source.replace("DEPENDENCY_SHA='PENDING'","DEPENDENCY_SHA='"+runtime_sha+"'",1)
    service_active_sha=sha256(activated_service.encode()).hexdigest()
    all_pins=dict(previous)
    for supplied in (pins,{p:s for p,s in planned.items() if p not in ('apoly/theory365_services.py','apoly/theory365_live_search_current.py')},
                     {'apoly/theory365_services.py':service_active_sha}):
        for path,expected in supplied.items():
            if path in all_pins and all_pins[path]!=expected:
                raise ValueError('conflicting frozen current extension pin: '+path)
            all_pins[path]=expected
    revision=dict(schema='Theory365FiniteArithmeticSearchExtension-v1',
        automatic_promotions=0,root_review_accepted=True,root_review_evidence=add(args.review_evidence),
        new_native_rules=3,new_native_interfaces=3,native_rules=423,native_interfaces=435,
        finite_arithmetic_only=True,literal_ports=PORT_TRIPLES,
        parent_manifests=[dict(path='theory364-search-revision-dependencies.json',sha256=sha(ROOT/'theory364-search-revision-dependencies.json'))],
        runtime_dependency=dict(path='theory365-runtime-dependencies.json',sha256=runtime_sha),
        pins=[dict(path=p,sha256=all_pins[p]) for p in sorted(all_pins)],
        reviewed_unactivated_backend=dict(path='apoly/theory365_live_search_current.py',sha256=sha256(backend_source.encode()).hexdigest()),
        current=data,full_original_question_count=63,current_discovery_facets=len(book['facets']),
        inherited_strict_pins_referenced=len(inherited),external_source_cards_are_native_inputs=False,
        mirrored_corpus_counts_changed=False,
        dependency_authority_boundary=dict(typed_current_data_and_live_source_references_only=True,
            arbitrary_historical_documentary_traversal=False,complete_previous364_pin_union_retained=True,
            parent362_binding_preserved=True,eager_current_source_pins_verified_before_initial_seal=True),
        verification_profile=dict(contract='campaign-code/theory365/runtime-prep/operational-contract-v1.json',
            filesystem_guard='campaign-code/theory365/runtime-prep/filesystem-guard.md',native_verifier_accelerated=False,
            metadata_shortcut_conditional_on_explicit_filesystem_assumptions=True,
            arbitrary_filesystem_cryptographic_equivalence_claimed=False,snapshot_failure_is_fail_stop=True),
        activation_boundary='Root alone replaces sole EXTENSION_SHA PENDING declaration; all other source bytes retain reviewed normalized digest')
    revision_bytes=encoded(revision); revision_sha=sha256(revision_bytes).hexdigest()
    # If targets are already staged globally, they must equal the reviewed copy
    # or solely activated expected copy; absence is allowed until root installation.
    expected_targets={**planned,'apoly/theory365_services.py':service_active_sha,
        'apoly/theory365_live_search_current.py':sha256(backend_source.replace("EXTENSION_SHA='PENDING'","EXTENSION_SHA='"+revision_sha+"'",1).encode()).hexdigest()}
    for target,expected in expected_targets.items():
        if (ROOT/target).exists() and sha(ROOT/target) not in (planned[target],expected):
            raise ValueError('global module differs from reviewed or sole activated bytes: '+target)
    receipt=dict(schema='Theory365StagedRuntimeDependencyFreeze-v1',status='FROZEN STAGED ONLY; root installation and activation remain pending',
        automatic_promotions=0,Source_backend_instances=0,global_mutations=0,automatic_activations=0,
        runtime=dict(staged=str(outputs[0].relative_to(ROOT)),target='theory365-runtime-dependencies.json',sha256=runtime_sha,pins=len(runtime_pins)),
        search=dict(staged=str(outputs[1].relative_to(ROOT)),target='theory365-search-revision-dependencies.json',sha256=revision_sha,pins=len(all_pins)),
        reviewed_code=packet['code'],sole_activated_service_sha256=service_active_sha,
        sole_activated_backend_sha256=expected_targets['apoly/theory365_live_search_current.py'],
        current=data,full_original_questions=63,current_discovery_facets=len(book['facets']),external_cards=len(cards['cards']),
        inherited_previous364_pins_retained=len(previous),root_review_evidence=add(args.review_evidence),
        limits=['No actual native engine or Source was initialized by this freezer.',
                'Only the two reviewed activation declarations may change; no mathematical promotion is performed.'])
    for path,raw in zip(outputs,(runtime_bytes,revision_bytes,encoded(receipt))):
        with path.open('xb') as stream: stream.write(raw)
    print(json.dumps(receipt,sort_keys=True))
    return 0


if __name__=='__main__': raise SystemExit(main())
