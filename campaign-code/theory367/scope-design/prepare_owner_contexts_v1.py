#!/usr/bin/env python3
"""Compact complete assignment contexts for root's four mathematical owners."""
from collections import Counter
from common_v1 import ROOT,OWN,read,pin,digest,write,now

OWNER_BUNDLES={
    'geometry':['affine_periods_integral_weights','cycles_targets_choices'],
    'clock':['clock_law_states_metric'],
    'higher_history':['higher_work2_integral_fillers','initialized_native_history','operation_laws_fibres'],
    'root':['categorical_group_prismatic','prospective_search_trajectory'],
}

def localref(viewpin,pointer,row):return dict(manifest=viewpin,json_pointer=pointer,canonical_sha256=digest(row),full_record_preserved=True)

def main():
    path='campaign-code/theory367/scope-design/assignment-view-v1.json';v=read(path);vp=pin(path);pp={}
    for owner,names in OWNER_BUNDLES.items():
        for name in names:
            for cid in v['bundles'][name]['primary_parents']:assert cid not in pp;pp[cid]=owner
    assert set(pp)==set(v['parents'])
    leaders={};members={}
    for fid,f in v['operative_facets'].items():
        votes=Counter(pp[p]for p in f['parents']);leaders[fid]=sorted(votes,key=lambda o:(-votes[o],list(OWNER_BUNDLES).index(o)))[0];members[fid]=sorted(votes)
    rows={}
    for owner,names in OWNER_BUNDLES.items():
        ps=[p for p,o in pp.items()if o==owner];touching={fid:f for fid,f in v['operative_facets'].items()if set(f['parents'])&set(ps)}
        auxiliary={rid:r for rid,r in v['auxiliary_requests'].items()if set(r['parents'])&set(ps)}
        # Root carries every topology/ranking literal test, including cross-owner
        # attachments; corresponding researchers retain their original parents.
        if owner=='root':auxiliary.update({rid:r for rid,r in v['auxiliary_requests'].items()if r['kind']in('topology-test','ranking-test','old-route')})
        contexts=dict(schema='Theory367OwnerCompleteReferenceContext-v1',created_utc=now(),owner=owner,automatic_promotions=0,authority='Assignment metadata only; independent receiver-local work is required.',
            opening_scope=v['scopes']['opening'],immutable_predecessor=v['scopes']['predecessor'],complete_assignment_view=vp,
            primary_parents=ps,mathematical_bundles=names,
            parent_records={cid:localref(vp,'/parents/'+cid,v['parents'][cid])for cid in ps},
            operative_facet_records={fid:dict(primary_owner=leaders[fid],all_owners=members[fid],all_receiver_parents=f['parents'],
                full_current_interpretations=localref(vp,'/operative_facets/'+fid,f),all_full_historical_variants=localref(vp,'/facet_records/'+fid,v['facet_records'][fid]),
                owner_receiver_interpretations=[r for r in f['interpretations']if r['parent']in ps],full_operand_refs=f['operand_refs'])for fid,f in touching.items()},
            pending_candidate_records={fid:localref(vp,'/pending_candidates/'+fid,f)for fid,f in v['pending_candidates'].items()if set(f['parents'])&set(ps)},
            auxiliary_test_route_action_records={rid:localref(vp,'/auxiliary_requests/'+rid,r)for rid,r in auxiliary.items()},
            primary_unique_operative_facet_ids=sorted(fid for fid,o in leaders.items()if o==owner),
            coverage_rule='Primary owner produces one reviewed full result; integration crossreferences it for every attached original parent interpretation. No parent, guard, variant, candidate or auxiliary test is closed by assignment metadata.',
            honest_attempt_requirements=['Pin question/proposal before source/constructor selection.','Record the actual new construction, receiver-local proof, source-mechanism investigation or prospective probe, with source/guard falsifiers.','Name the exact missing input and registered producer for a blocked attempt.','State per-parent and per-facet relevance and preserved guards; linked common evidence may be reused.','Record result authority, atlas disposition, residual obligations and reopening triggers.','After a producer/source/guard change, affected unfinished receivers need a later pertinent pass.'])
        ref=write(owner+'-context-v1.json',contexts)
        rows[owner]=dict(context=ref,primary_parents=ps,counts=dict(parents=len(ps),operative_ids_touched=len(touching),primary_operative_ids=sum(o==owner for o in leaders.values()),parent_facet_incidences=sum(len(v['parents'][cid]['current_operative_facet_ids'])for cid in ps),auxiliary_records=len(auxiliary)))
    assert sum(r['counts']['parents']for r in rows.values())==63 and sum(r['counts']['primary_operative_ids']for r in rows.values())==137
    assert sum(r['counts']['parent_facet_incidences']for r in rows.values())==704
    receipt=dict(schema='Theory367UniqueMathematicalOwnership-v1',status='PASS',owners=rows,complete_assignment_view=vp,
        primary_parent_owner=pp,primary_operative_facet_owner=leaders,all_operative_receiver_owners=members,
        orphan_parents=0,orphan_operative_ids=0,duplicate_primary_parents=0,duplicate_primary_operative_ids=0,
        deterministic_tie_rule='Most associated original parents per mathematical owner; fixed tie order geometry,clock,higher_history,root. Scheduling coordination only, no authority implication.',
        every_interpretation_preserved=True,full_historical_scope_preserved=True,mathematical_attempts=0,automatic_promotions=0)
    write('owner-assignment-receipt-v1.json',receipt)
    print({o:r['counts']for o,r in rows.items()},flush=True)

if __name__=='__main__':main()
