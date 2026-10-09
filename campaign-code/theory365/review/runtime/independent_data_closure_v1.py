"""Read-only independent typed closure of current365 data and exact source spans."""
import ast
from hashlib import sha256
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
pins={}; spans=[]; checks=[]


def check(name,condition):
    if not condition: raise AssertionError(name)
    checks.append(name)


def pin(path,expected=None):
    physical=ROOT/path; raw=physical.read_bytes(); actual=sha256(raw).hexdigest()
    if expected is not None: check('digest '+path,actual==expected)
    if path in pins: check('alias consistency '+path,pins[path]==actual)
    pins[path]=actual
    resolved=physical.resolve()
    check('authorized path '+path,resolved.is_relative_to(ROOT) or
          (expected is not None and any(resolved.is_relative_to(p) for p in
           (ROOT.parent/'poly-assist',ROOT.parent/'openai/math'))))
    return raw


def read(path): return json.loads(pin(path))
def refs(value):
    if type(value) is dict:
        if type(value.get('path')) is str and type(value.get('sha256')) is str:
            pin(value['path'],value['sha256'])
        for child in value.values(): refs(child)
    elif type(value) is list:
        for child in value: refs(child)


def lines(path,first,last,excerpt=None,expected=None):
    full=(ROOT/path).read_bytes().splitlines(keepends=True)
    check('bounded exact lines '+path,type(first) is int and type(last) is int
          and 1<=first<=last<=len(full))
    raw=b''.join(full[first-1:last])
    if excerpt is not None: check('exact excerpt '+excerpt,raw==(ROOT/excerpt).read_bytes())
    if expected is not None: check('exact span SHA '+path,sha256(raw).hexdigest()==expected)
    spans.append(dict(path=path,first=first,last=last,sha256=sha256(raw).hexdigest()))
    return raw


def anchor(primary,a):
    if type(a) is str:
        check('documentary anchor nonempty',bool(a)); return
    check('anchor dictionary',type(a) is dict)
    if 'byte_start' in a:
        raw=pin(a['path'],primary['sha256']); first=a['byte_start']; last=a['byte_end_exclusive']
        check('bounded byte anchor '+a['path'],type(first) is int and type(last) is int
              and 0<=first<last<=len(raw))
        span=raw[first:last]
        check('byte anchor hash '+a['path'],sha256(span).hexdigest()==a['span_sha256'])
        check('line-byte anchor agreement '+a['path'],span==lines(primary['path'],a['line_start'],a['line_end']))
    elif {'start_line','end_line','excerpt_sha256'}.issubset(a):
        pin(primary['path'],a['primary_sha256'])
        raw=lines(primary['path'],a['start_line'],a['end_line'],expected=a['excerpt_sha256'])
        if 'excerpt_bytes' in a: check('line anchor byte count',len(raw)==a['excerpt_bytes'])
    else: raise AssertionError('unknown operative anchor schema '+repr(a))


publication=read('theory365-publication.json'); current=publication['current']
check('exact current data schema',set(current)=={'atlas','grammar','coordinates','registry'})
source=(ROOT/'campaign-code/theory365/runtime-prep/apoly/theory365_live_search_current.py').read_text()
for node in ast.parse(source).body:
    if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='CURRENT' for t in node.targets):
        configured={kw.arg:ast.literal_eval(kw.value) for kw in node.value.keywords}
check('actual backend current paths equal publication',configured==current)
atlas=read(current['atlas']); grammar=read(current['grammar']); coordinate=read(current['coordinates'])
for ref in atlas['deltas'].values(): pin(ref['path'],ref['file_sha256'])
pin(atlas['parent_manifest'],atlas['parent_manifest_sha256'])
pin(grammar['delta_path'],grammar['delta_sha256']); pin(grammar['parent_manifest'],grammar['parent_manifest_sha256'])
pin(coordinate['jsonl'],coordinate['jsonl_sha256']); refs(coordinate['parent_manifest']); pin(current['registry'])
for field in ['specification','publisher']: refs(publication[field])
spec=read('theory365-publication-spec.json'); refs(spec['main_review'])
for family in ['components','schemas','coordinates','works']:
    for row in spec[family]: pin(row['proof'])
context=read('theory365-question-context-v1.json'); refs(context['scope']); refs(context['complete_contexts'])
scope=read(context['scope']['path']); opening={r['question'] for r in scope['questions']}
check('full63 opening context',len(opening)==63 and len(context['rows'])==63
      and {r['question'] for r in context['rows']}==opening)
for row in context['rows']: refs(row['full_opening_record']['scope'])
book=read('theory365-discovery-candidates-v2.json'); refs(book['mathematical_evidence'])
check('actual30 root facets',len(book['facets'])==30 and book['adjudicated_by']=='root')
for row in book['facets']:
    for field in ['evidence','root_written_proof','full_advisory_proposal_preserved']:
        if field in row: refs(row[field])
adjudication=read('theory365-commitment-adjudication-v1.json'); refs(adjudication['scope']); refs(adjudication['mathematical_evidence'])
check('actual63 root parents',len(adjudication['rows'])==63 and adjudication['adjudicated_by']=='root')
for row in adjudication['rows']: refs(row['proofs']); refs(row['full_opening_record']['scope'])
sources=read('theory365-source-context-manifest-v1.json'); refs(sources['parent_manifest']); refs(sources['root_receiver_reviews'])
check('actual33 selected-source rows',len(sources['new_sources'])==33)
for row in sources['new_sources']:
    refs(row)
    if 'source' in row and 'original_literal_path' in row:
        pin(row['original_literal_path'],row['source']['sha256'])
        for e in row['excerpts']: lines(row['source']['path'],e['source_start_line'],e['source_end_line'],e['path'])
    if 'full_source' in row:
        s=row['span']; lines(row['full_source']['path'],s['start_line'],s['end_line'],s['passage']['path'])
    if 'primary' in row and 'excerpt' in row:
        lines(row['primary']['path'],row['start_line'],row['end_line'],row['excerpt']['path'])
    if 'selected_anchor' in row: anchor(row['primary'],row['selected_anchor'])
cards=read('theory365-external-sourcecards-v1.json')
check('actual11 nonexecuting external cards',len(cards['cards'])==11 and cards['activation_review_pending'] is False
      and cards['adjudicated_by']=='root')
for field in ['selected_source_manifest','source_reader_packet','parent_inventory','previous_inventory','root_receiver_review']:
    if field in cards: refs(cards[field])
ids=set()
for card in cards['cards']:
    check('unique SourceCard '+card['id'],card['id'] not in ids and card['input_sort']=='SourceCard'
          and card['executable'] is False and type(card['automatic_promotions']) is int and card['automatic_promotions']==0)
    ids.add(card['id']); refs(card['source_ref'])
    for p in card['selected_passages']:
        pin(p['physical_primary'],p['primary_sha256']); pin(p['path'],p['sha256'])
        lines(p['physical_primary'],p['line_first'],p['line_last'],p['path'])
    for a in card.get('selected_primary_anchors',[]): anchor(card['source_ref'],a)
for name,value in [('publication',publication),('spec',spec),('context',context),('book',book),
                   ('adjudication',adjudication),('sources',sources),('cards',cards)]:
    check('strict zero '+name,type(value['automatic_promotions']) is int and value['automatic_promotions']==0)
pin('theory365-main-integration.md')
receipt=dict(schema='Theory365IndependentCurrentDataClosure-v1',automatic_promotions=0,
    checks=len(checks),pins=[dict(path=p,sha256=s) for p,s in sorted(pins.items())],
    exact_source_spans=spans,full_original_questions=63,current_facets=30,source_rows=33,external_cards=11,
    Source_backend_instances=0,native_engine_instances=0,global_mutations=0,
    limits=['Typed live references only; documentary anchor strings are not executable source spans.',
            'Root runtime manifests and installed activation hashes will need a later version-pinned comparison.'])
(HERE/'independent-data-closure-receipt-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(checks=len(checks),pins=len(pins),exact_source_spans=len(spans)),sort_keys=True))
