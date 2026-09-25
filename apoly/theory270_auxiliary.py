"""Freeze maintained pointers and the actual recurring lanes."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory270_live_search import CURRENT
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    install('theory270-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    config={'schema':'AtlasSearchCurrent-v1','backend':'theory270_live_search','data':CURRENT,
      'manual':'search-manual.md','status':'current after Theory270 publication and validation','automatic_promotions':0}
    install('theory270-search-config.json',json_data(config))
    corpus={'schema':'Theory270Corpus-v1','blind_first':pin('theory270-blind-halo.json'),
      'source_packets':[pin('theory270-hodge-source-review.json'),pin('theory270-solid-source-review.md')],
      'main_reading':'Full exact elevator implication/proof and solid generalities; local mathematical arguments separately main-admitted',
      'orthogonal_result':'Source challenge proves a nonzero exceptional-support class where coarse cycle computation gives zero',
      'reviews':[pin('theory270-hodge-independent-review.json'),pin('theory270-solid-independent-review.json')],
      'additional_primary_sources':['https://dlmf.nist.gov/16.17','https://dlmf.nist.gov/5.11','https://dlmf.nist.gov/5.7'],
      'downloads':0,'mirror_mutations':0,'automatic_promotions':0}
    install('theory270-corpus.json',json_data(corpus))
    native=read('theory270-search.json')
    install('theory270-policy.json',json_data({'schema':'Theory270Policy-v1','source':pin('theory270-policy.md'),
      'freeze':pin('theory270-native-freeze.json'),'implementation_pins':native['implementation_pins'],
      'trajectories':native['rows'],'families':sorted({r['family']for r in native['rows']}),
      'effective_independent_sample_size':'not estimated; correlated construction families',
      'temporal_holdout':False,'whole_lineage_holdout':False,'leakage_audit':'constructor-informed hostiles and mathematically exposed question author',
      'equal_budget_symbolic_comparison':pin('theory270-ac.json'),
      'source_query_review':pin('theory270-retrieval-independent-review.json'),
      'training_enabled':False,'RL_or_return_conditioned_enabled':False,'weights_written':False,'automatic_promotions':0}))
    halo=deepcopy(read('theory269-conditioned-halo.json'))
    halo.update(schema='Theory270ConditionedHalo-v1',source=pin('theory270-conditioned-halo.md'),
      blind_packet_sha256=file_sha(ROOT/'theory270-blind-halo.json'),
      role='fresh blind and source work, rotated independent reviewers; reused AC attacker explicitly disclosed')
    deltas={'classical-hodge':'Actual coarse image zero, smooth-model nonzero exceptional boundary class; no hard gate discharged.',
      'condensed-perfectoid':'Unrestricted ordinary derived inputs and uniform finite solid envelopes; arbitrary solid and realization remain.',
      'categorical-kahler':'Fresh sentinel no-change; no supplied conjecture input.',
      'discrete-lie':'Fresh sentinel no-change; no new ambient-extension receiver.'}
    for client in halo['clients']:client['delta']=deltas[client['client_id']]
    install('theory270-conditioned-halo.json',json_data(halo))
    install('halo-deltas/theory270/manifest.json',json_data({'schema':'Theory270HaloManifest-v1',
      'parent_manifest':'halo-deltas/theory269/manifest.json','parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory269/manifest.json'),
      'packets':[pin(p)for p in('theory270-blind-halo.json','theory270-conditioned-halo.json','theory270-corpus.json','theory270-policy.json')],
      'all_fifteen_hard_gates_remain_open':True,'hard_obligations_discharged':0,'automatic_promotions':0}))
    e=read('theory270-profile-eager.json');l=read('theory270-profile-lazy-query.json')
    def normalized_queries(d):
        qs=deepcopy(d['query_results'])
        for q in qs:q['result'].pop('elapsed_seconds',None)
        return qs
    a=deepcopy(e['execution']);b=deepcopy(l['execution']);a.pop('packet_digest');b.pop('packet_digest')
    et=deepcopy(e['translation']);lt=deepcopy(l['translation'])
    et.pop('registry_digest');lt.pop('registry_digest')
    assert a==b and et==lt and normalized_queries(e)==normalized_queries(l)
    install('theory270-search-performance.json',json_data({'schema':'Theory270LazyMeasurement-v1',
      'protocol':pin('theory270-search-freeze.md'),'runner':pin('apoly/theory270_search_experiment.py'),
      'questions':pin('theory270-independent-questions.json'),
      'observations':[pin('theory270-profile-'+m+'.json')for m in('eager','lazy-native','lazy-query')],
      'native_semantics_equal':True,'ranked_source_outputs_equal':True,
      'excluded_fields':['query elapsed_seconds','implementation-bound native packet_digest','translation registry_digest (three new admitted raw sorts)'],
      'initial_lazy_native_observation':'before later zero-denominator guard normalization; unchanged endpoint operation and core lazy lifecycle',
      'cached_single_observation_not_throughput_study':True,'improved_retrieval_claim':False,'automatic_promotions':0}))
if __name__=='__main__':build()
