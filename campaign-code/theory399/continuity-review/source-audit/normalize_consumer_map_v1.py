"""Normalize already audited exact source-consumer pairs; no coverage by ownership."""
from pathlib import Path
import hashlib,json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
def read(path): return json.loads((ROOT/path).read_text())
def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
def resolve(reference):
    data=read(reference['manifest']['path'])
    for token in reference.get('json_pointer','').strip('/').split('/'):
        if token:
            token=token.replace('~1','/').replace('~0','~')
            data=data[int(token)] if isinstance(data,list) else data[token]
    return data
def save(name,data):
    raw=(json.dumps(data,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
    p=OUT/name
    assert not p.exists() or p.read_bytes()==raw
    p.write_bytes(raw)
    return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

audit_path='campaign-code/theory399/continuity-review/source-audit/advisory-v1.json'
a=read(audit_path)
missing=[]
for r in a['uncovered_pair_comparisons']:
    evidence=[r['original_full_source_predicate_ref']['manifest'],r['source_inventory_ref']['manifest']]
    c=r['current_result_ref']
    evidence+=c.get('current_operand_pins',[c['manifest']] if 'manifest' in c else [])
    missing.append(dict(
        source_kind=r['kind'],source_id=r['source_id'],consumer_test_ordinal=r['consumer_test_ordinal'],
        consumer_lane=r['consumer_lane'],source_receiver_argument=r['source_receiver_comparison'],
        actual_missing_input=r['remaining_receiver_guard'],
        next_exact_probe=r['source_specific_successor']+' Receiver check: '+r['cheapest_falsifier'],
        falsifier=r['cheapest_falsifier'],evidence=evidence,
        original_full_source_predicate_ref=r['original_full_source_predicate_ref'],
        original_source_next_application=r['original_source_next_application'],
        original_source_falsifiers=r['original_source_falsifiers'],
        current_primary_result_ref=c,current_changed_result=r['current_changed_result'],
        actual_receiver=r['actual_receiver'],
        source_mechanism=r['source_mechanism'],
        root_current_selected_packet_pending=r['root_current_selected_packet_pending'],
        audit_class='fresh-bounded-manual-source-hypothesis-and-receiver-comparison',
        independent_execution_credit=0,new_source_implementation_credit=0,source_obligation_closed=False,
        automatic_promotions=0,
    ))
missing_pin=save('missing-source-consumer-probes-v1.json',dict(
    schema='Theory399MissingSourceConsumerProbes-v1',rows=missing,count=len(missing),
    audit=pin(audit_path),authority='Advisory manual guard comparisons; zero new execution credit.',
    automatic_promotions=0))

old_path='campaign-code/theory398/continuity-review/source-followups-v1.json'
old=read(old_path)
sources={('literal',r['source_action_ordinal']):(r,'/source_actions/'+str(i)) for i,r in enumerate(old['source_actions'])}
sources.update({('supplemental',r['id']):(r,'/additional_source_followups/'+str(i)) for i,r in enumerate(old['additional_source_followups'])})
tests={}
for filename,key in [('analytic/per-test-results-v1.json','records'),('geometry/per-test-results-v1.json','records'),('integral-history/per-test-results-v1.json','tests')]:
    p='campaign-code/theory399/'+filename
    for i,r in enumerate(read(p)[key]):tests[r['ordinal']]=(r,dict(manifest=pin(p),json_pointer=f'/{key}/{i}',full_record_preserved=True))
present=[]
for r in a['existing_pair_map']:
    row=resolve(r['evidence'])
    source,ptr=sources[r['kind'],r['source_id']]
    test,tref=tests[r['consumer_test_ordinal']]
    argument=next((row[k] for k in ['source_mechanism_execution','actual_changed_application','current_consumer_pass','actual_consumer','result','changed_source_result','changed_result'] if k in row),None)
    assert argument
    current_source_guard=next((row[k] for k in ['source_receiver_guards','guards_and_remaining_operand','remaining_exact_inputs','remaining_operand','guard','guards'] if k in row),None)
    present.append(dict(
        source_kind=r['kind'],source_id=r['source_id'],consumer_test_ordinal=r['consumer_test_ordinal'],
        consumer_lane=r['consumer_lane'],primary_pass=r['evidence'],
        source_receiver_argument=argument,declared_pass_guard=current_source_guard,
        current_changed_result=test['statement'],current_primary_result_ref=tref,
        actual_receiver=test.get('actual_receiver',test.get('actual_changed_receiver')),
        actual_missing_input=test['remaining_operand'],
        next_exact_probe=source['next_source_application'],
        falsifier=source.get('cheapest_falsifiers',source.get('cheapest_falsifier',source.get('original_literal_falsifier'))),
        original_full_source_predicate_ref=dict(manifest=pin(old_path),json_pointer=ptr,full_record_preserved=True),
        original_source_next_application=source['next_source_application'],
        evidence=[r['evidence']['manifest'],tref['manifest'],pin(old_path)],
        audit_class='primary-explicit-or-builder-recoverable-association-not-new-experiment',
        independent_execution_credit=0,new_source_implementation_credit=0,source_obligation_closed=False,
        automatic_promotions=0))
allrows=present+missing
assert len(allrows)==204
assert len({(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal']) for r in allrows})==204
all_pin=save('all-source-consumer-map-v1.json',dict(
    schema='Theory399ExactAllSourceConsumerMap-v1',count=204,primary_declared_or_recoverable_count=125,
    fresh_manual_guard_comparison_count=79,rows=allrows,audit=pin(audit_path),missing=missing_pin,
    integral_mapping_recovery=dict(
        builder=pin('campaign-code/theory399/integral-history/assemble_packet_v1.py'),
        literal='Exact literal dictionary SM at line62 supplies test operands concatenated into each literal source row; this is a direct builder reconstruction, not assignment ownership.',
        supplemental='Literal dictionary at line72: farsi->[67,28], resolution->[4,53], nilmanifold->[28,58].',
        implementation_credit=0),
    authority='Complete exact source-consumer association and bounded guard map. Source mechanism implementation is not inferred from204 associations.',
    source_closed=False,automatic_promotions=0))
print(json.dumps(dict(missing=missing_pin,all=all_pin),sort_keys=True))
