"""Independent lossless successor check. Scheduling consistency is not proof."""
from pathlib import Path
import argparse
import json
from opening_inventory_v1 import canonical, digest, walk, inventory, pin, ref

ROOT=Path(__file__).resolve().parents[3]


def retained_values(value):
    return {digest(row) for _,row in walk(value)}


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--opening',default='planning/after-theory365/scope-v2.json')
    p.add_argument('--successor',required=True)
    p.add_argument('--output',required=True)
    args=p.parse_args()
    opening=json.loads((ROOT/args.opening).read_text())
    successor=json.loads((ROOT/args.successor).read_text())
    before,oldfac,oldop,oldcan=inventory(opening,pin(args.opening))
    after,newfac,newop,newcan=inventory(successor,pin(args.successor))
    oldq={q['commitment_id']:q for q in opening['questions']}
    newq={q['commitment_id']:q for q in successor['questions']}
    assert set(oldq)<=set(newq)
    checks=0
    for cid,row in oldq.items():
        future=newq[cid]
        for key in ('question','completion_test','original_registered_next_action','original_registration_sequence'):
            if key in row:assert row[key]==future[key], (cid,key)
            checks+=1
        for key in ('retained_facets','retained_guards','dependencies','source_ids','watch_inputs','watch_lines',
                    'source_context_refs','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets'):
            if key not in row:continue
            assert {digest(v) for v in row[key]}<={digest(v) for v in future[key]}, (cid,key)
            checks+=len(row[key])
        # Old route questions and variants survive even when their local test
        # becomes a new input and the live missing operand legitimately changes.
        future_records=retained_values(future)
        for route in row.get('retained_pending_cross_line_routes',[]):
            assert digest(route) in future_records,(cid,route['id'])
            checks+=1
        assert future.get('next_action') and future.get('current_parent_remaining_operand'),cid
    for fid,record in oldfac.items():
        assert fid in newfac,fid
        assert {v['canonical_sha256'] for v in record['variants']}<={v['canonical_sha256'] for v in newfac[fid]['variants']},fid
        assert set(record['parents'])<=set(newfac[fid]['parents']),fid
        checks+=len(record['variants'])+len(record['parents'])
    assert set(oldop)<=set(newop),'Operative facets require full test adjudication before removal; audit closure separately.'
    for fid,record in oldcan.items():
        assert fid in newcan,fid
        assert {v['canonical_sha256'] for v in record['variants']}<={v['canonical_sha256'] for v in newcan[fid]['variants']},fid
        assert set(record['parents'])<=set(newcan[fid]['parents']),fid
    for key,names in (('current_cp_remaining_operands',{'CP'+str(i) for i in range(1,10)}),
                      ('current_prym_remaining_operands',{'P'+str(i) for i in range(1,10)})):
        assert set(successor[key])==names
        assert all(successor[key].values())
    assert len(successor['current_projector_action_remaining_operands'])==5
    assert all(successor['current_projector_action_remaining_operands'])
    for _,obj in walk(successor):
        if 'automatic_promotions' in obj:assert type(obj['automatic_promotions']) is int and obj['automatic_promotions']==0
    output=(ROOT/args.output).resolve()
    assert output.is_relative_to(Path(__file__).resolve().parent)
    receipt=dict(schema='Theory366IndependentSuccessorConservation-v1',status='PASS',
        opening=pin(args.opening),successor=pin(args.successor),checks=checks,
        inherited_parents=len(oldq),successor_parents=len(newq),inherited_facet_ids=len(oldfac),
        inherited_full_variants=sum(len(v['variants']) for v in oldfac.values()),
        successor_facet_ids=len(newfac),successor_full_variants=sum(len(v['variants']) for v in newfac.values()),
        inherited_operative_facets=len(oldop),successor_operative_facets=len(newop),candidate_packets=len(newcan),
        automatic_promotions=0,authority='Record conservation only. Root must separately check mathematical attempts, changed-producer watches and completion tests.',
        source_search_constructor_calls=0)
    with output.open('x') as h:json.dump(receipt,h,sort_keys=True,indent=2);h.write('\n')
    print(json.dumps(receipt,sort_keys=True))


if __name__=='__main__':main()
