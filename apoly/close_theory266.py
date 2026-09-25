"""Freeze an already validated, committed Theory266 publication."""
import json,subprocess
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory266_validate import snapshot

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def close():
    v=json.loads((ROOT/'theory266-validation.json').read_text())
    assert v['passed'] and v['tested_snapshot']==snapshot()
    assert v['unit_tests']==36 and v['lean_theorems']==3
    assert len(v['live_native_results'])==2 and all(r['status']=='constructed' for r in v['live_native_results'])
    p=json.loads((ROOT/'theory266-publication.json').read_text())
    c=json.loads((ROOT/'adjudication/theory266/coverage-v1.json').read_text())
    assert p['work_addresses']==40 and c['combined_reviewed']==251907
    status=subprocess.check_output(['git','status','--porcelain'],cwd=ROOT,text=True)
    allowed={'theory266-closure.json','evidence/Theory266-campaign-manifest-v1.json'}
    assert all(line[3:] in allowed for line in status.splitlines()),status
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    requirements={
      'scope':['theory266-plan.md'],
      'resolved_join_and_nonzero_nearby_image':['theory266-hodge.md','theory266-hodge.json'],
      'nonstationary_solid_and_denominator_guards':['theory266-solid.md','theory266-solid.json'],
      'raw_AC_witness_acquisition':['theory266-ac.md','theory266-ac-v2.json'],
      'independent_reviews':['theory266-hodge-independent-review.md','theory266-solid-independent-review.md','theory266-ac-independent-review.md'],
      'main_mathematical_adjudication':['theory266-main-mathematics.md'],
      'search_feedback_and_manual_review':['theory266-search-v2.json','theory266-main-search-review.md'],
      'prospective_retrieval':['theory266-retrieval-run.json','theory266-retrieval-evaluation.json','theory266-retrieval-review.md'],
      'ninth_disjoint_source_role_tranche':['theory266-bulk-adjudication.json','adjudication/theory266/coverage-v1.json'],
      'coordinate_correction':['theory266-coordinate-erratum.json','theory266-coordinate-delta.json'],
      'fresh_halo':['theory266-blind-halo.json','theory266-conditioned-halo.json'],
      'read_only_corpus':['theory266-corpus.json','theory266-hodge-source-review.md'],
      'policy_readiness':['theory266-policy-v2.json','theory266-policy.md'],
      'formal_kernels':['env-lean/EnvLean/Theory266Transport.lean'],
      'append_only_publication_and_live_tests':['theory266-publication.json','theory266-validation.json','evidence/Theory266-independent-publication-v1.json'],
      'synthesis_successor':['theory266.md','global-relation-complex-roadmap.md'],
    }
    manifest={'schema':'Theory266CampaignManifest-v1','baseline':'7f8af1f48d5d5d54c1e6497b3935e9834229eb29',
      'head_before_closure_commit':head,'validation':pin('theory266-validation.json'),
      'closure_tool':pin('apoly/close_theory266.py'),
      'requirement_evidence':{k:[pin(p) for p in ps] for k,ps in requirements.items()},
      'tested_artifacts':v['tested_snapshot'],'work_range':[38680,38719],'automatic_promotions':0,
      'authority':'completion of scoped campaign, not completion of its remaining frontiers'}
    m='evidence/Theory266-campaign-manifest-v1.json';install(m,json_data(manifest))
    install('theory266-closure.json',json_data({'schema':'Theory266Closure-v1','completed':True,
      'head_before_closure_commit':head,'manifest':pin(m),'validation':pin('theory266-validation.json'),
      'work_count':40,'source_role_reviewed':251907,'historical_population':279845,'remaining_source_roles':27938,
      'grammar_added':8,'coordinates_added':7,'automatic_promotions':0,'all_fifteen_hard_gates_open':True,
      'lanes':{'blind':'fresh four-client sentinel before conditioning',
        'corpus':'pinned mirrored higher-Chow/solid sources and independently read Ran join source',
        'independent':'rotated Hodge/solid/AC plus bulk and publication checks',
        'bulk':'ninth disjoint source-role tranche;five binding rejections and one coordinate interpretation rejection',
        'search':'actual two-hop construction, retained prefixes and charged budget feedback',
        'retrieval':'prospective equal-cap intervention mixed13 versus14 useful cards; not default',
        'policy':'25 correlated episodes,six receiver labels;training gate closed',
        'formal':'three linear transport kernels only'},
      'no_ops':['learned training: no defensible independent holdout advantage',
                'default retrieval replacement: mixed intervention does not justify it'],
      'unchanged_clients':['categorical-Kahler hard gates','discrete-Lie hard gates'],
      'outside_scope':['challenge submission','sibling writes','automatic promotion'],
      'successor':'ambient support/weight comparison;E-local versus derived completion;native AC witness exposure;receiver-sensitive deterministic search and final disjoint role frame'}))
    print('Theory266 verified closure frozen')

if __name__=='__main__':close()
