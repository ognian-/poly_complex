"""Additive root discussion questions; no historical parent/context rewrite."""
from hashlib import sha256
import json

def need(ok,msg):
    if not ok:raise ValueError(msg)

def validate_supplement(supplement,scope_ref,view,tests,checked):
    need(supplement['schema']=='Theory418DiscussionSupplement-v1','Unexpected supplement schema')
    need(supplement['root_adjudicated'] is True and supplement['adjudicated_by']=='root' and type(supplement['automatic_promotions']) is int and supplement['automatic_promotions']==0,'Root discussion adjudication required')
    need(supplement['predecessor_scope']==scope_ref,'Discussion predecessor differs')
    rows=supplement['commitments'];need(type(rows) is list and rows,'Explicit additive questions required')
    pairs={tuple(x) for x in view['all_historical_pairs']};ids=set();rowids=set()
    for row in rows:
        for key in ('id','persistent_question_id','question','success_predicate'):
            need(type(row[key]) is str and row[key], 'Nonempty discussion '+key+' required')
        need(row['id'] not in rowids,'Duplicate discussion row id');rowids.add(row['id'])
        need(row['persistent_question_id'] not in ids,'Duplicate persistent discussion question');ids.add(row['persistent_question_id'])
        ordinals=row['consumer_test_ordinals'];need(type(ordinals) is list and ordinals and len(set(ordinals))==len(ordinals) and all(type(n) is int and 1<=n<=len(tests) for n in ordinals),'Invalid discussion consumer ordinal')
        parents=row['parent_bindings'];need(type(parents) is list and parents,'Existing parent bindings required')
        need(all((x['commitment_id'],x['facet_id']) in pairs for x in parents),'Unknown discussion parent/facet')
        need(type(row['guards']) is list and row['guards'],'Explicit discussion guards required')
        need(type(row['source_refs']) is list and row['source_refs'],'Pinned discussion sources required')
        for ref in row['source_refs']:need(checked(ref) is not False,'Discussion source pin differs')
    return sorted(ids)

def validate_registration(registration,supplement_ref,prefix,raw,checked):
    need(registration['root_adjudicated'] is True and registration['adjudicated_by']=='root' and type(registration['automatic_promotions']) is int and registration['automatic_promotions']==0,'Root discussion registration required')
    need(registration['supplement']==supplement_ref and registration['ledger_before']==prefix,'Registration ancestry differs')
    after=registration['ledger_after'];need(after['path']==prefix['path'],'Discussion ledger differs')
    need(len(raw)>=after['bytes'],'Registration prefix missing')
    need(type(after['bytes']) is int and type(after['events']) is int and after['bytes']>prefix['bytes'],'Exact increasing registration boundary required')
    actual=raw[:after['bytes']]
    need(actual.endswith(b'\n') and len(actual.splitlines())==after['events'],'Registration line/event boundary differs')
    need(sha256(actual).hexdigest()==after['sha256'],'Registration suffix changed')
    need(sha256(actual[:prefix['bytes']]).hexdigest()==prefix['sha256'],'Predecessor ledger prefix changed')
    events=[json.loads(x) for x in actual[prefix['bytes']:].splitlines()]
    expected=list(range(prefix['events']+1,after['events']+1))
    need(events and [x['sequence'] for x in events]==expected==registration['event_sequences'],'Registration sequences differ')
    supplement=checked(supplement_ref);parents={x['commitment_id'] for q in supplement['commitments'] for x in q['parent_bindings']}
    for event in events:
        need(event['schema']=='ResearchCommitmentEvent-v1' and event['event']=='change' and event['automatic_promotions']==0,'Discussion registration must preserve broad parent identities')
        need(supplement_ref in event['evidence'],'Discussion registration missing exact supplement')
        need(parents<=set(event['changes']['commitment_ids']),'Discussion registration omits parent')
    return actual
