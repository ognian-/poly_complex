"""Freeze maintained pointers, corpus, policy and unchanged benchmark tests."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory269_live_search import CURRENT

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    install('theory269-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    config={'schema':'AtlasSearchCurrent-v1','backend':'theory269_live_search','data':CURRENT,
      'manual':'search-manual.md','status':'current after Theory269 publication and validation','automatic_promotions':0}
    install('theory269-search-config.json',json_data(config))
    corpus={'schema':'Theory269Corpus-v1','blind_first':pin('theory269-blind-halo.json'),
      'source_packets':[pin('theory269-hodge-source-review.json'),pin('theory269-solid-source-review.json')],
      'main_reading':'exact mirrored source passages plus the complete solid generalities; receiver proofs independently checked',
      'reviews':[pin('theory269-hodge-independent-review.json'),pin('theory269-solid-independent-review.json')],
      'orthogonal_result':'finite noncommutative inverse kernel supports, but does not formalize, the infinite strict Roos argument',
      'downloads':0,'mirror_mutations':0,'automatic_promotions':0}
    install('theory269-corpus.json',json_data(corpus))
    native=read('theory269-search.json')
    trajectories=[]
    for row in native['rows']+[native['feedback']]:
        trajectories.append({k:row[k] for k in ('id','family','given','question','translation','execution','status','checker_calls')})
    install('theory269-policy.json',json_data({'schema':'Theory269Policy-v1','source':pin('theory269-policy.md'),
      'freeze':pin('theory269-native-freeze.json'),'implementation_pins':native['implementation_pins'],
      'trajectories':trajectories,'families':sorted({r['family']for r in trajectories}),
      'effective_independent_sample_size':'not estimated; three correlated receiver families',
      'temporal_holdout':False,'whole_lineage_holdout':False,'leakage_audit':'constructor-informed controls; sibling and test receipts not independent examples',
      'equal_budget_symbolic_comparison':pin('theory269-ac.json'),
      'source_proposal_comparison':pin('theory269-retrieval.json'),
      'training_enabled':False,'RL_or_return_conditioned_enabled':False,'weights_written':False,
      'automatic_promotions':0}))
    halo=deepcopy(read('theory268-conditioned-halo.json'))
    halo.update(schema='Theory269ConditionedHalo-v1',source=pin('theory269-conditioned-halo.md'),
      blind_packet_sha256=file_sha(ROOT/'theory269-blind-halo.json'),
      role='fresh blind four-client sentinel, exact-source readers, rotated independent reviewers; main admission')
    deltas={'classical-hodge':'Actual full central semistable model and exact support quotient; joined cycle not yet computed.',
      'condensed-perfectoid':'All-object shift criterion and genuinely upper-unbounded comparison families; general receiver remains.',
      'categorical-kahler':'Sentinel no-change; no named conjecture receiver input.',
      'discrete-lie':'Sentinel no-change; finite AC and solid comparisons do not prove Lie rigidity.'}
    for client in halo['clients']:client['delta']=deltas[client['client_id']]
    install('theory269-conditioned-halo.json',json_data(halo))
    install('halo-deltas/theory269/manifest.json',json_data({'schema':'Theory269HaloManifest-v1',
      'parent_manifest':'halo-deltas/theory268/manifest.json','parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory268/manifest.json'),
      'packets':[pin(p)for p in ('theory269-blind-halo.json','theory269-conditioned-halo.json','theory269-corpus.json','theory269-policy.json')],
      'all_fifteen_hard_gates_remain_open':True,'hard_obligations_discharged':0,'automatic_promotions':0}))

if __name__=='__main__':build()
