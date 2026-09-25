"""Post-publication integration and isolated source-role coverage diagnostic.

These are not held-out discovery experiments and do not rescore the frozen
constructor test. The only ablated variable is the source-role registry.
"""
from copy import deepcopy
import gzip,json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory258_search import TextIndex
from theory260_live_search_v2 import AtlasConstructiveCurrentSearch as AtlasConstructiveLiveSearch
from theory260_search import PARENT
from theory260_live_search_v2 import CURRENT_V2 as CURRENT

QUESTIONS=[
 'integral cochain map graph tower naturality',
 'finite profunctor representability coend comparison',
 'fractional curvature multiplicity real rank',
 'native filler observer vanishing obstruction',
 'graded dimension Chow primitive profile',
 'Mellin contour pole multiplicity residue transfer',
]

def main():
    engine=AtlasConstructiveLiveSearch();q=json.loads((ROOT/'adjudication/theory260/heldout-questions-v1.json').read_text())['questions'][0]
    try:
        env=engine.propose(q['question'],given=q['given'],goal=q['goal']);p=env['construction_plans']
        candidate=p['portfolio'][0]['id']
        result=engine.run(env,candidate,reviewer='main live integration check',evidence='theory260-search-findings.md',checker_budget=4)
        bad=deepcopy(env);bad['source_pins'].clear();alias_rejected=False
        try:engine.run(bad,candidate,reviewer='hostile integration test',evidence='theory260-publication-review.md')
        except ValueError:alias_rejected=True
        source=env['source_retrieval'];coverage=source['global_coverage']
        checks=(result['status']=='constructed' and result['checker_calls']==3 and alias_rejected
                and len(source['fused']['portfolio'])<=4 and len(p['portfolio'])<=4
                and source['review_registry']['count']==111948 and coverage['typed_coordinates']==492)
        out={'schema':'Theory260LiveIntegration-v2','checks_passed':checks,'question_origin':'already adjudicated H01 reused only for new-wrapper integration; not a holdout',
          'envelope':env,'execution':result,'pin_mutation_rejected':alias_rejected,'source_pins':dict(engine.pins),
          'reviewed_records':source['review_registry']['count'],'typed_coordinates':coverage['typed_coordinates'],
          'global_coverage':coverage,'automatic_promotions':0,'new_discovery_claim':False}
        if not checks:print(json.dumps({'status':result['status'],'calls':result['checker_calls'],'coverage':coverage,'alias_rejected':alias_rejected}));raise ValueError('live integration failed')
        install('adjudication/theory260/live-search-smoke-v2.json',json_data(out))
        old=[json.loads(x) for x in gzip.decompress((ROOT/PARENT['registry']).read_bytes()).splitlines()]
        before=TextIndex([{'id':r['id'],'collection':r['collection'],'text':r['operative_claim'],
           'source':r['source_ref'],'relation_role':r['relation_role'],'retained_debt':r['retained_debt'],'authority':r['authority']} for r in old],concepts=True)
        after=engine.parent.reviewed;oldids=set(before.rows);diffs=[]
        for question in QUESTIONS:
            a=before.search(question,4);b=after.search(question,4)
            ai=[r['id'] for r in a['portfolio']];bi=[r['id'] for r in b['portfolio']]
            diffs.append({'question':question,'before':a,'after':b,'top_four_changed':ai!=bi,
              'new_tranche_ids_in_after':[i for i in bi if i not in oldids]})
        diagnostic={'schema':'Theory260CoverageDiagnostic-v2','causal_discovery_claim':False,
          'query_design':'six explicit post-evaluation development questions; not independent or usefulness-graded',
          'source_role_counts':[len(before.rows),len(after.rows)],'review_cap_each':4,
          'identical_algorithm':'apoly/theory258_search.py:TextIndex.search with concepts=True',
          'registry_pins':{p:file_sha(ROOT/p) for p in (PARENT['registry'],CURRENT['registry'])},
          'runs':diffs,'changed_top_four':sum(r['top_four_changed'] for r in diffs),
          'new_tranche_review_occurrences':sum(len(r['new_tranche_ids_in_after']) for r in diffs),
          'manual_usefulness_adjudication':False,'automatic_promotions':0,
          'meaning':'indexing/ranking effects only; changing registry also changes inverse-document-frequency weights'}
        install('adjudication/theory260/coverage-diagnostic-v2.json',json_data(diagnostic))
        print(json.dumps({'checks_passed':checks,'global_coverage':coverage,'changed_top_four':diagnostic['changed_top_four'],'new_tranche_review_occurrences':diagnostic['new_tranche_review_occurrences']}))
    finally:engine.close()

if __name__=='__main__':main()
