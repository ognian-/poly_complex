"""Append-only policy, corpus and conditioned halo receipts from actual evidence."""
from collections import Counter
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    search=read('theory268-search.json');rows=search['rows']+[search['feedback']]
    env={'implementation_pins':search['implementation_pins'],
      'freeze':pin('theory268-native-freeze.json'),
      'authorities':[pin(p) for p in ('theory268-mathematical-admission.md','theory268-hodge.md','theory268-solid.md','theory268-ac.md')]}
    trajectories=[]
    for row in rows:
        ex=row['execution'] or {}
        t={'id':row['id'],'family':row['family'],'given':row['given'],
          'question':row['question'],'translation':row['translation'],
          'actions':ex.get('events',[]),'status':row['status'],
          'checker_calls':row['checker_calls'],'checker_budget':row['checker_budget'],
          'certificate':ex.get('certificate'),'attempts':ex.get('attempts',[])}
        t['canonical_digest']=digest_value(t);trajectories.append(t)
    policy={'schema':'Theory268VerifierConstrainedPolicy-v1','source':pin('theory268-policy.md'),
      'environment':env,'environment_digest':digest_value(env),'trajectories':trajectories,
      'family_counts':dict(Counter(r['family'] for r in rows)),
      'primary_counts':search['status_counts'],'primary_checker_calls':search['checker_calls'],
      'feedback_checker_calls':search['feedback']['checker_calls'],
      'hostile_independent_review':pin('theory268-search-independent-review.json'),
      'AC_equal_online_budget_comparison':pin('theory268-ac.json'),
      'AC_postfreeze_separator':pin('theory268-ac-independent-review.json'),
      'temporal_holdout':False,'whole_lineage_holdout':False,
      'leakage_audit':'Constructor-informed controls; receipts and feedback remain one family; no blind recovery claim.',
      'effective_independent_sample_size':'not estimated; three correlated receiver families',
      'symbolic_baseline':'deterministic typed execution; no learned comparison',
      'training_readiness':False,'trained_models':0,'new_weights':0,
      'RL_or_return_conditioned_enabled':False,'automatic_promotions':0}
    install('theory268-policy.json',json_data(policy))
    corpus={'schema':'Theory268Corpus-v1','blind_freeze':pin('theory268-blind-halo.json'),
      'read_only_mirror':True,'downloads':0,'mirror_writes':0,
      'exact_source_reviews':[pin('theory268-hodge-source-review.json'),pin('theory268-solid-source-review.json')],
      'source_families':['1810.03131v2','2403.08472v3'],
      'roles':['exact-source','atlas-adapter','orthogonal skeptical reviewer'],
      'interpretation':'Pinned prerequisites read anew for new receivers; no claim of new literature discovery.',
      'main_admission':pin('theory268-mathematical-admission.md'),'automatic_promotions':0}
    install('theory268-corpus.json',json_data(corpus))
    halo=deepcopy(read('theory267-conditioned-halo.json'))
    halo.update(schema='Theory268ConditionedHalo-v1',source=pin('theory268-conditioned-halo.md'),
      blind_packet_sha256=file_sha(ROOT/'theory268-blind-halo.json'))
    changes={'classical-hodge':'Actual line-interior semistable model; endpoints, joined boundary and contracted support remain.',
      'condensed-perfectoid':'Outer-defect triangle and controlled coefficient towers; perfectoid receiver remains.',
      'categorical-kahler':'Sentinel no change; no new named geometric receiver.',
      'discrete-lie':'Sentinel no change; finite AC fold does not certify a Lie extension.'}
    for c in halo['clients']:
        c['delta']=changes[c['client_id']]
        assert all(o['status']=='open' for o in c['obligations'])
    install('theory268-conditioned-halo.json',json_data(halo))
    parent='halo-deltas/theory267/manifest.json'
    install('halo-deltas/theory268/manifest.json',json_data({'schema':'Theory268HaloManifest-v1',
      'parent_manifest':parent,'parent_manifest_sha256':file_sha(ROOT/parent),
      'automatic_promotions':0,'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
      'packets':[pin(p) for p in ('theory268-blind-halo.json','theory268-conditioned-halo.json','theory268-corpus.json','theory268-policy.json')]}))
    print({'trajectories':len(trajectories),'families':policy['family_counts'],'open_gates':15})

if __name__=='__main__':build()
