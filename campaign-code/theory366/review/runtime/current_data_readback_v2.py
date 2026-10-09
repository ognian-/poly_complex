"""Independent typed current-record closure before root runtime activation."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
pins={};checks=[];spans=[]


def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(name)


def pin(path,expected=None):
    raw=(ROOT/path).read_bytes();digest=sha256(raw).hexdigest()
    if expected is not None:check('exact digest '+path,digest==expected)
    resolved=(ROOT/path).resolve()
    check('authorized source path '+path,resolved.is_relative_to(ROOT)or(expected is not None and any(
        resolved.is_relative_to(p)for p in (ROOT.parent/'poly-assist',ROOT.parent/'openai/math'))))
    if path in pins:check('alias consistency '+path,pins[path]==digest)
    pins[path]=digest
    return raw


def read(path):return json.loads(pin(path))
def refs(value):
    if type(value)is dict:
        if type(value.get('path'))is str and type(value.get('sha256'))is str:pin(value['path'],value['sha256'])
        for child in value.values():refs(child)
    elif type(value)is list:
        for child in value:refs(child)
def zero(value,name):check('strict integer0 '+name,type(value.get('automatic_promotions'))is int and value['automatic_promotions']==0)
def lines(primary,first,last,excerpt=None,expected=None):
    raw=(ROOT/primary).read_bytes().splitlines(keepends=True)
    check('bounded selected span '+primary,type(first)is int and type(last)is int and 1<=first<=last<=len(raw))
    selected=b''.join(raw[first-1:last])
    if excerpt is not None:check('exact selected excerpt '+excerpt,selected==(ROOT/excerpt).read_bytes())
    if expected is not None:check('exact selected span digest '+primary,sha256(selected).hexdigest()==expected)
    spans.append(dict(primary=primary,start_line=first,end_line=last,sha256=sha256(selected).hexdigest()))
    return selected


publication=read('theory366-publication-v2.json');zero(publication,'publication');data=publication['current']
check('actual four current data roots',set(data)=={'atlas','grammar','coordinates','registry'})
backend=(ROOT/'campaign-code/theory366/runtime-prep/backend-draft-v5.py').read_text()
for node in ast.parse(backend).body:
    if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='CURRENT'for t in node.targets):
        declared={k.arg:ast.literal_eval(k.value)for k in node.value.keywords}
check('prepared v4 current paths equal actual publication',declared==data)
atlas=read(data['atlas'])
for reference in atlas['deltas'].values():pin(reference['path'],reference['file_sha256'])
pin(atlas['parent_manifest'],atlas['parent_manifest_sha256'])
grammar=read(data['grammar']);pin(grammar['delta_path'],grammar['delta_sha256']);pin(grammar['parent_manifest'],grammar['parent_manifest_sha256'])
coordinates=read(data['coordinates']);pin(coordinates['jsonl'],coordinates['jsonl_sha256']);refs(coordinates['parent_manifest']);pin(data['registry'])
for field in ('specification','publisher'):refs(publication[field])
spec=read('theory366-publication-spec.json');zero(spec,'publication specification');refs(spec['main_review'])
check('31 written schemas and zero native executors',len(spec['schemas'])==31 and all(s['executor']is None for s in spec['schemas']))
for family in ('components','schemas','coordinates','works'):
    for row in spec[family]:pin(row['proof'])
context=read('theory366-question-context-v1.json');zero(context,'question context');refs(context['scope']);refs(context['complete_contexts'])
scope=read(context['scope']['path']);opening=read('planning/after-theory365/scope-v2.json')
check('all63 entire opening records exactly conserved',scope['questions']==opening['questions']and len(scope['questions'])==63)
check('all63 exact original questions in current context',len(context['rows'])==63 and {r['question']for r in context['rows']}=={r['question']for r in scope['questions']})
for i,row in enumerate(context['rows']):
    check('full opening pointer '+row['commitment_id'],row['full_opening_record']['json_pointer']=='/questions/'+str(i))
    refs(row['full_opening_record']['scope'])
book=read('theory366-discovery-candidates-v1.json');zero(book,'facet book')
check('31 root facets, full variants, zero broad closures',book['adjudicated_by']=='root'and len(book['facets'])==31
      and len(book['full_first_registered_variants'])==31 and book['full_parent_closures']==0)
refs(book['mathematical_evidence']);refs(book['root_written_admission'])
for f in book['facets']:
    zero(f,f['facet_id']);refs(f['root_written_proof']);refs(f.get('full_advisory_proposal_preserved',{}))
    check('facet keeps remaining debt/native guard '+f['facet_id'],bool(f['remaining_operands'])and f['full_parent_closed']is False
          if 'full_parent_closed'in f else bool(f['remaining_operands'])and f['native_producer_inferred']is False)
adjudication=read('theory366-commitment-adjudication-v1.json');zero(adjudication,'adjudication');refs(adjudication['scope']);refs(adjudication['mathematical_evidence'])
check('63 root parents stay partial',len(adjudication['rows'])==63 and adjudication['adjudicated_by']=='root'and adjudication['full_parent_closures']==0)
for row in adjudication['rows']:
    refs(row['proofs']);refs(row['full_opening_record']['scope']);refs(row['fresh_author_pass']);refs(row['prospective_search'])
    check('parent broader test remains open '+row['commitment_id'],row['full_parent_closed']is False and bool(row['exact_missing_operand']))
sources=read('theory366-source-context-manifest-v2.json');zero(sources,'source context');refs(sources['parent_manifest']);refs(sources['root_receiver_reviews'])
check('47 normalized current source rows',len(sources['new_sources'])==47 and sources['current_selected_source_entries']==47)
for source in sources['new_sources']:
    refs(source)
    if 'excerpt'in source:lines(source['primary']['path'],source['start_line'],source['end_line'],source['excerpt']['path'])
cards=read('theory366-external-sourcecards-v2.json');zero(cards,'external SourceCards')
oldcards=read('theory365-external-sourcecards-v1.json')
check('13 SourceCards retain exact previous11 and add only two',len(cards['cards'])==13 and cards['cards'][:11]==oldcards['cards'])
check('external card admission complete',cards['adjudicated_by']=='root'and cards['activation_review_pending']is False)
for field in ('selected_source_manifest','source_reader_packet','parent_inventory','previous_inventory','root_receiver_review'):
    if field in cards:refs(cards[field])
for c in cards['cards']:
    zero(c,c['id']);refs(c['source_ref']);check('nonexecuting SourceCard '+c['id'],c['input_sort']=='SourceCard'and c['executable']is False)
    for selected in c['selected_passages']:
        pin(selected['physical_primary'],selected['primary_sha256']);pin(selected['path'],selected['sha256'])
        lines(selected['physical_primary'],selected['line_first'],selected['line_last'],selected['path'])
    for a in c.get('selected_primary_anchors',[]):
        if type(a)is str:check('documentary anchor remains documentary',bool(a));continue
        if 'byte_start'in a:
            raw=pin(a['path'],c['source_ref']['sha256']);first,last=a['byte_start'],a['byte_end_exclusive']
            check('bounded exact byte anchor '+a['path'],type(first)is int and type(last)is int and 0<=first<last<=len(raw))
            check('exact byte-line anchor '+a['path'],raw[first:last]==lines(c['source_ref']['path'],a['line_start'],a['line_end'],expected=a['span_sha256']))
        else:
            check('known exact line anchor',{'primary_sha256','start_line','end_line','excerpt_sha256'}<=a.keys())
            pin(c['source_ref']['path'],a['primary_sha256']);lines(c['source_ref']['path'],a['start_line'],a['end_line'],expected=a['excerpt_sha256'])
mechanisms=read('theory366-mechanism-contracts-v1.json');zero(mechanisms,'written mechanisms')
check('27 root written mechanism contracts',mechanisms['adjudicated_by']=='root'and len(mechanisms['contracts'])==27)
for c in mechanisms['contracts']:
    zero(c,c['id']);refs(c['root_written_proof']);check('nonexecuting mechanism '+c['id'],c['semantic_executable']is False and c['native_input_inferred']is False)
sys.path.insert(0,str(ROOT/'apoly'))
from theory267_retrieval import DeterministicTextIndex
for rows in (cards['cards'],mechanisms['contracts']):
    check('actual index preparation retains '+str(len(rows))+' records',len(DeterministicTextIndex(rows,concepts=True).rows)==len(rows))
receipt=dict(schema='Theory366IndependentTypedCurrentDataReadback-v2',status='PASS CURRENT RECORDS; actual activation pending',
    checks=checks,pins=[dict(path=p,sha256=s)for p,s in sorted(pins.items())],exact_source_spans=spans,
    current=data,full_original_questions=63,current_facets=31,written_mechanism_contracts=27,external_cards=13,source_rows=47,
    Source_backend_instances=0,native_engine_instances=0,global_mutations=0,automatic_promotions=0,
    limits=['Typed current records and exact spans checked; no new mathematical proof adjudication.',
        'Root activation, actual current Source, native identity and CLI controls are pending.'])
with (HERE/'current-data-readback-receipt-v2.json').open('x')as h:json.dump(receipt,h,sort_keys=True,indent=2);h.write('\n')
print(json.dumps(dict(status=receipt['status'],checks=len(checks),pins=len(pins),exact_source_spans=len(spans)),sort_keys=True))
