"""Read-only continuity inventory; no source/search/native construction.

References resolve into one pinned complete scope, preserving whole records and
every distinct variant. Historical digest references are history, not claims
about the current working tree. Root alone adjudicates mathematics.
"""
from collections import defaultdict, Counter
from hashlib import sha256
from pathlib import Path
import argparse
import json

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
DEFAULT = 'planning/after-theory365/scope-v2.json'


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'),
                      ensure_ascii=False, allow_nan=False).encode()


def digest(value):
    return sha256(canonical(value)).hexdigest()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def walk(value, pointer=''):
    if isinstance(value, dict):
        yield pointer, value
        for key, child in value.items():
            token = str(key).replace('~', '~0').replace('/', '~1')
            yield from walk(child, pointer + '/' + token)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from walk(child, pointer + '/' + str(index))


def resolve(value, pointer):
    for token in pointer.split('/')[1:]:
        token = token.replace('~1', '/').replace('~0', '~')
        value = value[int(token)] if isinstance(value, list) else value[token]
    return value


def ref(scope_pin, pointer, value):
    return dict(scope=scope_pin, json_pointer=pointer,
                canonical_sha256=digest(value), full_record_preserved=True)


def inventory(scope, scope_pin):
    facets, operative, candidates = {}, defaultdict(list), {}
    parents = []
    for qi, question in enumerate(scope['questions']):
        qid = question['commitment_id']
        qp = '/questions/' + str(qi)
        parent_facets = set()
        for pointer, row in walk(question, qp):
            if 'facet_id' not in row:
                continue
            fid, h = row['facet_id'], digest(row)
            item = facets.setdefault(fid, dict(facet_id=fid, variants={}, parents=[], parent_occurrences=[]))
            item['variants'].setdefault(h, ref(scope_pin, pointer, row))
            if qid not in item['parents']:
                item['parents'].append(qid)
            item['parent_occurrences'].append(dict(parent=qid, json_pointer=pointer, canonical_sha256=h))
            parent_facets.add(fid)
        latest = {}
        for fi, row in enumerate(question.get('current_facet_receiver_interpretations', [])):
            assert row.get('current_remaining_operand'), (qid, row['facet_id'])
            latest[row['facet_id']] = (fi, row)
        for fid, (fi, row) in latest.items():
            operative[fid].append(dict(parent=qid,
                interpretation=ref(scope_pin, qp+'/current_facet_receiver_interpretations/'+str(fi),row),
                current_remaining_operand=row['current_remaining_operand']))
        for fi, row in enumerate(question.get('pending_candidate_extensions', [])):
            fid, h = row['facet_id'], digest(row)
            item = candidates.setdefault(fid, dict(facet_id=fid, variants={}, parents=[]))
            item['variants'].setdefault(h, ref(scope_pin, qp+'/pending_candidate_extensions/'+str(fi),row))
            if qid not in item['parents']: item['parents'].append(qid)
        source_records=[]
        for name in ('source_context_refs','historical_source_context_refs'):
            for si, row in enumerate(question.get(name, [])):
                source_records.append(dict(kind=name, source_id=row.get('source_id'),
                    full_source_record=ref(scope_pin,qp+'/'+name+'/'+str(si),row)))
        local_inputs={}
        for key,value in question.items():
            if key.startswith('current_local_inputs_from_theory'):
                local_inputs[key]=[dict(facet_id=row.get('facet_id'),
                    authority=row.get('authority'),current_local_result=row.get('current_local_result'),
                    full_local_input=ref(scope_pin,qp+'/'+key+'/'+str(i),row))
                    for i,row in enumerate(value)]
        parents.append(dict(commitment_id=qid, full_parent=ref(scope_pin,qp,question),
            question=question['question'],completion_test=question['completion_test'],
            original_registered_next_action=question.get('original_registered_next_action'),
            current_parent_remaining_operand=question.get('current_parent_remaining_operand'),
            exact_missing_operand=question.get('exact_missing_operand'),next_action=question['next_action'],
            concrete_new_probe=question.get('concrete_new_probe'),
            lines=question.get('lines',[]), dependencies=question.get('dependencies',[]),
            watch_inputs=question.get('watch_inputs',[]),watch_lines=question.get('watch_lines',[]),
            source_ids=question.get('source_ids',[]),source_records=source_records,
            all_facet_ids=sorted(parent_facets),current_operative_facet_ids=sorted(latest),
            operative_interpretations=[dict(facet_id=fid,
                current_remaining_operand=row['current_remaining_operand'],
                full_interpretation=ref(scope_pin,qp+'/current_facet_receiver_interpretations/'+str(fi),row))
                for fid,(fi,row) in sorted(latest.items())],
            pending_candidate_ids=[row['facet_id'] for row in question.get('pending_candidate_extensions',[])],
            inherited_completed_local_inputs=local_inputs,
            retained_pending_routes=question.get('retained_pending_cross_line_routes',[]),
            full_scope_facets_guards_provenance_watch_records=[ref(scope_pin,qp+'/'+key,question[key])
                for key in ('retained_facets','retained_guards','accepted_source_facets','accepted_actual_math_facets',
                    'accepted_cross_facets','integrated_local_advances','remaining_full_question','historical_theory364_complete_record')
                if key in question], status=question.get('status')))
    for row in facets.values():
        row['variants']=[dict(canonical_sha256=h,full_record=v) for h,v in sorted(row['variants'].items())]
    for row in candidates.values():
        row['variants']=[dict(canonical_sha256=h,full_packet=v) for h,v in sorted(row['variants'].items())]
    return parents, facets, dict(operative), candidates


def assert_refs(scope, value):
    n=0
    for _, row in walk(value):
        if 'json_pointer' in row and 'canonical_sha256' in row and 'scope' in row:
            assert digest(resolve(scope,row['json_pointer']))==row['canonical_sha256'], row['json_pointer']
            n+=1
    return n


def write(name,value):
    target=OWN/name
    with target.open('x') as handle:
        json.dump(value,handle,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)
        handle.write('\n')
    return pin(str(target.relative_to(ROOT)))


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--scope',default=DEFAULT)
    args=parser.parse_args()
    scope=json.loads((ROOT/args.scope).read_text());sp=pin(args.scope)
    parents,facets,operative,candidates=inventory(scope,sp)
    qids=[p['commitment_id'] for p in parents]
    assert len(qids)==len(set(qids))==63
    assert set(qids)==set(scope['carried_commitment_ids'])==set(scope['must_attempt_commitment_ids'])
    batches={p['commitment_id']:[] for p in parents}
    for batch in scope['execution_batches']:
        for qid in batch['commitment_ids']:batches[qid].append(batch['name'])
    assert all(batches.values()), 'An original parent has no execution batch'
    assert len(facets)==148 and sum(len(f['variants']) for f in facets.values())==362
    assert len(operative)==106 and len(candidates)==6
    assert set(scope['current_cp_remaining_operands'])=={'CP'+str(i) for i in range(1,10)}
    assert set(scope['current_prym_remaining_operands'])=={'P'+str(i) for i in range(1,10)}
    assert len(scope['current_projector_action_remaining_operands'])==5
    routes=scope['retained_pending_cross_line_routes_from_theory365']['routes']
    assert len(routes)==2
    for route in routes:
        assert set(route['parents'])<=set(qids) and set(route['existing_facets'])<=set(facets)
        for qid in route['parents']:
            q=scope['questions'][qids.index(qid)]
            assert route in q['retained_pending_cross_line_routes'], (qid,route['id'])
            assert route['first_test'] in q['next_action'], (qid,route['id'])
    for p in parents:p['execution_batches']=batches[p['commitment_id']]
    packet=dict(schema='Theory366OpeningLosslessInventory-v1',status='PASS',authority='Advisory record conservation; no mathematical promotion',
        automatic_promotions=0,scope=sp,source_search_constructor_calls=0,
        facet_records=facets,operative_facets=operative,pending_candidates=candidates,
        all_parent_records=[p['full_parent'] for p in parents],
        cp_remaining_operands=scope['current_cp_remaining_operands'],
        prym_remaining_operands=scope['current_prym_remaining_operands'],
        projector_actions=scope['current_projector_action_remaining_operands'],
        cp_prym_integrated_local_history=[ref(sp,'/'+key,scope[key]) for key in scope if key.startswith('local_tests_integrated_from_theory')],
        complete_new_discovery_and_candidate_histories=[ref(sp,'/'+key,scope[key]) for key in scope if key.startswith('new_discoveries')],
        routes=scope['retained_pending_cross_line_routes_from_theory365'],
        historical_hash_policy='Historical scope-local pins are preserved without treating them as live current-working-tree digest claims.',
        counts=dict(parents=len(parents),facet_ids=len(facets),full_variants=sum(len(f['variants']) for f in facets.values()),
            operative_facet_ids=len(operative),facet_parent_incidences=sum(len(f['parents']) for f in facets.values()),
            operative_parent_facet_incidences=sum(len(v) for v in operative.values()),
            candidate_packets=len(candidates),CP_tests=9,P_tests=9,projector_actions=5,pending_cross_line_routes=2,
            parent_source_context_records=sum(len(p['source_records']) for p in parents)))
    packet['resolved_lossless_references']=assert_refs(scope,packet)
    inv=write('canonical-inventory-v1.json',packet)
    crosswalk=dict(schema='Theory366ParentAssignmentCrosswalk-v1',scope=sp,inventory=inv,parents=parents,
        assignment_rule='Every listed operative facet requires an actual pass; parent next_action and batch name are scheduling aids and cannot substitute for full tests, historical variants, candidate packets or source records.',
        authority='Advisory complete assignment input; root retains sole admission authority',automatic_promotions=0)
    crosswalk['resolved_lossless_references']=assert_refs(scope,crosswalk)
    cw=write('assignment-crosswalk-v1.json',crosswalk)
    print(json.dumps(dict(status='PASS',counts=packet['counts'],inventory=inv,crosswalk=cw),sort_keys=True))


if __name__=='__main__':main()
