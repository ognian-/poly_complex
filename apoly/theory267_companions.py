"""Publish main-adjudicated policy/corpus companions from frozen executions."""
from collections import Counter
from copy import deepcopy
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory266_search_experiment import trajectory
from atlas_delta_adapter import digest_value

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    search=load('theory267-search-v3.json')
    environment={'baseline_commit':'adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c',
      'implementation_pins':search['implementation_pins'],'freeze_pins':search['freeze_pins'],
      'authority_pins':{p:file_sha(ROOT/p) for p in ('theory267-hodge.md','theory267-solid.md',
        'theory267-ac.md','theory267-main-mathematics.md','theory267-search.md')},
      'automatic_promotions':0}
    rows=deepcopy(search['rows'])+[deepcopy(search['feedback'][k]) for k in ('partial','completed')]
    episodes=[]
    primary_ids={r['id'] for r in search['rows']}
    for r in rows:
        r['family_id']=r['family'];r['origin']='constructor-informed frozen request' if r['id'] in primary_ids else 'disclosed budget feedback'
        t=trajectory(r,digest_value(environment));t['schema']='AtlasTrajectory-Theory267-v1';episodes.append(t)
    assert len(episodes)==26 and len({r['id'] for r in episodes})==26
    install('theory267-policy-v2.json',json_data({'schema':'Theory267VerifierConstrainedPolicy-v2',
      'retained_predecessor':pin('theory267-policy.json'),
      'origin_correction':'Use immutable primary IDs before adding export fields. V1 accidentally tagged all26 as feedback; V2 has24 frozen primaries and2 feedbacks. No actions, costs or authority changed.',
      'exporter_pins':{p:file_sha(ROOT/p) for p in ('apoly/theory267_companions.py','apoly/theory266_search_experiment.py')},
      'environment':environment,'environment_digest':digest_value(environment),
      'search_receipt':pin('theory267-search-v3.json'),'source_search_receipt_canonical_digest':digest_value(search),
      'trajectories':episodes,'family_counts':dict(Counter(r['family_id'] for r in episodes)),
      'effective_independent_sample_size':'not estimated; three correlated mathematical receiver families, not26 independent examples',
      'temporal_holdout':'literal requests frozen before bindings; constructor/code-informed, not an untouched model temporal holdout',
      'whole_lineage_holdout':'none','leakage_audit':'Authors knew mathematical objectives and constructor families; canonicalization manual; companion receipts grouped.',
      'hostile_outcomes':{'native_counts':search['status_counts'],'forged_mask_rejections':search['mutations'],
        'independent_review':pin('theory267-search-independent-review-v2.json')},
      'symbolic_baseline':'deterministic typed template execution; no learned competing arm',
      'equal_checker_budget':'primary requests each cap8; feedback caps1/2 disclosed; AC internal native/named budgets distinct from outer calls; no speedup claim',
      'primary_checker_calls':33,'feedback_checker_calls':3,'separate_direct_mutation_checks':2,
      'training_readiness':False,'trained_models':0,'new_weights':0,'RL_or_return_conditioned_enabled':False,
      'reopening':'New whole-family requests and frozen-code temporal evaluation, with competing rankings at equal exact-checker budgets.',
      'automatic_promotions':0}))
    h=load('theory267-hodge-source-review.json');s=load('theory267-solid-source-review.json')
    sources=h['sources']+[s['source']]
    mirrored={r['path']:r['sha256'] for r in sources}
    for r in sources:
        if 'archive_path' in r:mirrored[r['archive_path']]=r['archive_sha256']
    assert all(file_sha(ROOT/p)==v for p,v in mirrored.items())
    install('theory267-corpus.json',json_data({'schema':'Theory267ReadOnlyCorpus-v1',
      'blind_packet':pin('theory267-blind-halo.json'),'intake_after_blind_freeze':True,
      'source_packets':[pin('theory267-hodge-source-review.json'),pin('theory267-solid-source-review.json')],
      'sources':sources,'mirrored_source_pins':mirrored,'new_mirrors':0,'mirror_writes':0,
      'new_2026_papers':0,'why_older_sources':'Actual receiver prerequisites, dimension/regularity guards and compact-product scope were decisive; freshness alone does not authorize intake.',
      'reader_roles':['fresh exact-source reader','atlas-adapter reader','independent skeptical reconstruction','orthogonal lost-support comparison'],
      'gains':['smooth-total-space residue guard distinguishes resolved from singular central support',
        'dualizable quotient and reflective-local limit argument extend the solid receiver without illegal tensor-limit exchange'],
      'automatic_promotions':0,'hard_obligations_discharged':0}))
    print({'episodes':26,'families':len(set(r['family_id'] for r in episodes)),'source_papers':len(sources)})

if __name__=='__main__':build()
