"""Same frozen queries/rankers, changed persistent storage only."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory323_source import DirectQuestionSearch
from theory323_source_index import ManagedChartDriver

def main():
    old=json.loads((ROOT/'theory323-source-probes.json').read_text())
    paths=('apoly/theory323_cache.py','apoly/theory323_source.py','apoly/theory323_source_index.py','apoly/theory323_cache_probe.py')
    pins={p:file_sha(ROOT/p) for p in paths}
    start=perf_counter(); source=DirectQuestionSearch(old['configuration'])
    rows=[]
    try:
        cold=source.global_index.atlas.cache_report()
        for q in old['questions']:
            result=source.query(q['query'],limit=3)
            for arm in ('metadata','reviewed_roles'):
                a=[x['id'] for x in result[arm]['portfolio']]
                b=[x['id'] for x in q['result'][arm]['portfolio']]
                assert a==b,(q['id'],arm,a,b)
                rows.append({'question':q['id'],'arm':arm,'same_ordered_ids':a})
        chart=ManagedChartDriver(ROOT,old['configuration']['atlas'])
        try:
            warm=chart.atlas.cache_report()
            assert chart.atlas.cache_path==source.global_index.atlas.cache_path
            assert chart.atlas.cache_reused
        finally:chart.close()
    finally:source.close()
    assert all(file_sha(ROOT/p)==h for p,h in pins.items())
    install('theory323-cache-integration-v3.json',json_data({'schema':'Theory323CacheIntegration-v3',
        'previous_receipt':{'path':'theory323-cache-integration-v2.json','sha256':file_sha(ROOT/'theory323-cache-integration-v2.json')},
        'correction':'immutable canonical source pins, pre-read auxiliary/config pins and failed constructor closure; original cold and intermediate receipts preserved',
        'cold_or_reused_initial':cold,'warm_chart':warm,'ordered_retrieval_comparison':rows,
        'scope':'same parent data, unchanged rankers; no search yield gain inferred',
        'elapsed_seconds':perf_counter()-start,'source_probe_sha256':file_sha(ROOT/'theory323-source-probes.json'),
        'code_pins':pins,
        'automatic_promotions':0}))
    print('PASS shared disk cache and all48 ordered source results',flush=True)
if __name__=='__main__':main()
