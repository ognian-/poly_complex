"""Offline comparisons on actual CURRENT367 captures; never opens Source.

Root first seals/runs the actual backend. This adapter consumes those captures.
All branches remain in their original content-addressed files.
"""
import argparse
from pathlib import Path
from collections import Counter
from common_v1 import ROOT, digest, pin, read, write_new

def evaluate(payload_paths, readiness):
    ready=read(readiness)
    if ready.get('adjudicated_by')!='root' or ready.get('automatic_promotions')!=0 or not ready.get('actual_CURRENT367_ready'):
        raise ValueError('explicit root actual_CURRENT367_ready seal required')
    results=[]
    for path in payload_paths:
        document=read(path)
        actual=document.get('actual_query',document.get('actual_source_result',document))
        if actual.get('current_root_adjudication')!='theory367-commitment-adjudication-v1.json':
            raise ValueError('capture is not actual CURRENT367: '+str(path))
        arm=actual['reviewed_metadata_families']
        rows=arm['full_scored_metadata']
        if arm.get('native_checker_calls')!=0 or arm.get('automatic_promotions')!=0:
            raise ValueError('retrieval/execution boundary changed')
        if not arm['policy'].get('no_regex_grouping') or not arm['policy'].get('preserve_top1'):
            raise ValueError('changed reviewed exact-family policy')
        ids=[r['source_record']['id'] for r in rows]
        if len(ids)!=len(set(ids)) or [r['lexical']['raw_rank']for r in rows]!=list(range(1,len(rows)+1)):
            raise ValueError('malformed complete pool')
        seen=set();grouped=[]
        for row in rows:
            family=row['display_family_id']
            if family not in seen:
                seen.add(family)
                if len(grouped)<4:grouped.append(row)
        if grouped!=arm['discovery_portfolio']:
            raise ValueError('actual portfolio differs from frozen deterministic exact-family rule')
        score=rows[:4]
        if rows and (not grouped or rows[0]['source_record']['id']!=grouped[0]['source_record']['id']):
            raise ValueError('top1 not retained')
        source_guards=actual.get('raw_source_result')
        if not isinstance(source_guards,dict):raise ValueError('missing retained complete raw source branch')
        results.append(dict(payload=pin(path),request_id=document.get('request_id',document.get('frozen_proposal',{}).get('request_id')),
            query=actual['question'],query_digest=digest(actual['question']),pool_digest=digest(rows),
            source_index_digest=arm['source_index_digest'],family_map=arm['family_map'],raw_source_result_digest=digest(source_guards),
            eligible_raw_count=len(rows),exact_reviewed_display_family_count=len(seen),
            raw_top4_ids=[r['source_record']['id']for r in score],family_top4_ids=[r['source_record']['id']for r in grouped],
            raw_top4_distinct_display_families=len({r['display_family_id']for r in score}),
            family_top4_distinct_display_families=len({r['display_family_id']for r in grouped}),
            top1_retained=not rows or score[0]['source_record']['id']==grouped[0]['source_record']['id'],
            all_raw_siblings_preserved=True,raw_source_guards_preserved=True,
            native_checker_calls=0,manual_usefulness_label=None,native_route_recovery=None,authority='computational metadata ranking only'))
    gain=[r['family_top4_distinct_display_families']-r['raw_top4_distinct_display_families']for r in results]
    return dict(schema='Theory367ActualCurrentPoolComparison-v1',automatic_promotions=0,status='PASS',
        plan=pin('campaign-code/theory367/recurrent/evaluation-plan-v1.json'),root_readiness=pin(readiness),records=results,
        metrics=dict(queries=len(results),top1_preserved=sum(r['top1_retained']for r in results),
            improved_display_diversity=sum(g>0 for g in gain),total_distinct_display_slot_gain=sum(gain),
            all_raw_siblings_retained=all(r['all_raw_siblings_preserved']for r in results),native_checker_calls=0,
            model_calls=0,source_queries_replayed=0,new_Source_instances=0),
        equal_checker_budget=dict(score_baseline=0,exact_family_policy=0,display_slots_per_arm=4),
        mathematical_gain_claimed=False,training_readiness=False,
        nonclaim='Display slot diversity is an operational visibility metric. Neither exact family grouping nor a newly visible recipe supplies receiver-local mathematics, a native constructor, or a benchmark discharge.')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--ready',required=True)
    parser.add_argument('--payload',action='append',default=[])
    parser.add_argument('--payload-directory')
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    paths=args.payload+([str(p)for p in sorted((ROOT/args.payload_directory).rglob('*.json.gz'))] if args.payload_directory else [])
    if not paths:raise ValueError('actual current captures required')
    result=evaluate(paths,args.ready)
    write_new(ROOT/args.output,result)
    print(result['metrics'])
