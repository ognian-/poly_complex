"""Derive context occurrences separately from parent/facet binding counts."""
from collections import defaultdict

def derive_counts(historical_contexts,coverage,opening_view,admission,lifecycle):
    grouped=defaultdict(set)
    for i,row in enumerate(historical_contexts['contexts']):
        grouped[(row['commitment_id'],row['facet_id'])].add(i)
    historical=set(grouped)
    assert historical=={tuple(p)for p in opening_view['all_historical_pairs']}
    opening={tuple(p)for p in opening_view['operative_pairs']}
    oldcompleted={tuple(p)for p in opening_view['completed_local_pairs']}
    closed=set() if admission is None else {(r['commitment_id'],r['facet_id'])for r in admission['completed_bindings']}
    nowcompleted={(r['commitment_id'],r['facet_id'])for r in lifecycle['completed_bindings']}
    assert nowcompleted==oldcompleted|closed and not oldcompleted&closed
    assert closed<=opening and opening==historical-oldcompleted
    assert len(coverage['rows'])==len(opening)
    assert {(r['commitment_id'],r['facet_id'])for r in coverage['rows']}==opening
    for r in coverage['rows']:
        values=r['all_context_indices']
        assert len(values)==len(set(values))
        assert set(values)==grouped[(r['commitment_id'],r['facet_id'])]
    def occurrences(pairs):
        values=[i for pair in pairs for i in grouped[pair]]
        assert len(values)==len(set(values))
        return set(values)
    opening_occ=occurrences(opening);oldcomplete_occ=occurrences(oldcompleted)
    retired_occ=occurrences(closed);pending=opening-closed
    active_occ=occurrences(pending);complete_occ=occurrences(nowcompleted)
    all_occ=set(range(len(historical_contexts['contexts'])))
    assert not opening_occ&oldcomplete_occ and opening_occ|oldcomplete_occ==all_occ
    assert not active_occ&complete_occ and active_occ|complete_occ==all_occ
    assert retired_occ==opening_occ-active_occ
    return dict(historical_bindings=len(historical),historical_contexts=len(all_occ),
        opening_investigated_bindings=len(opening),opening_investigated_contexts=len(opening_occ),
        inherited_completed_bindings=len(oldcompleted),inherited_completed_contexts=len(oldcomplete_occ),
        new_completed_bindings=len(closed),new_completed_contexts=len(retired_occ),
        successor_pending_bindings=len(pending),successor_pending_facets=len({f for c,f in pending}),
        successor_active_contexts=len(active_occ),successor_completed_bindings=len(nowcompleted),
        successor_completed_contexts=len(complete_occ))
