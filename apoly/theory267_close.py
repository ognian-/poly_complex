"""Close only after native validation and the narrow export correction pass."""
from collections import Counter
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from atlas_delta_adapter import digest_value
from theory267_live_search import CURRENT

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    v=load('theory267-validation.json');assert v['passed'] and v['unit_tests']==44 and v['lean_theorems']==4
    old=load('theory267-policy.json');new=load('theory267-policy-v2.json')
    primary={r['id'] for r in load('theory267-search-v3.json')['rows']}
    assert len(primary)==24 and len(old['trajectories'])==len(new['trajectories'])==26
    corrected=[]
    for a,b in zip(old['trajectories'],new['trajectories']):
        assert {k:x for k,x in a.items() if k!='origin_class'}=={k:x for k,x in b.items() if k!='origin_class'}
        assert b['origin_class']==('constructor-informed frozen request' if b['id'] in primary else 'disclosed budget feedback')
        if a['origin_class']!=b['origin_class']:corrected.append(b['id'])
    assert set(corrected)==primary
    assert new['source_search_receipt_canonical_digest']==old['source_search_receipt_canonical_digest']
    assert not new['training_readiness'] and new['trained_models']==0 and new['automatic_promotions']==0
    for p,h in new['exporter_pins'].items():assert file_sha(ROOT/p)==h
    sidecar={'schema':'Theory267CurrentTrajectoryExport-v1','kind':'administrative-origin-correction',
      'atlas':pin(CURRENT['atlas']),'current_export':pin('theory267-policy-v2.json'),
      'superseded_origin_labels':pin('theory267-policy.json'),'argument':pin('theory267-policy-origin-erratum.md'),
      'changed_origin_labels':24,'unchanged_feedback_labels':2,'unchanged_nonorigin_trajectory_fields':True,
      'no_new_mathematical_records':True,'automatic_promotions':0}
    install('atlas-deltas/theory267/policy-current.json',json_data(sidecar))
    allowed={'apoly/theory267_companions.py','theory267-live-independent-review.md','theory267-live-independent-review.json'}
    changed={p:{'validated_sha256':h,'current_sha256':file_sha(ROOT/p)} for p,h in v['tested_snapshot'].items() if file_sha(ROOT/p)!=h}
    assert set(changed)<=allowed,changed
    review=load('theory267-live-independent-review.json')
    # An advisory append is not mistaken for a second execution of root tests.
    assert (ROOT/'theory267-final-integration-addendum.md').is_file()
    paths={p.relative_to(ROOT).as_posix() for pat in ('theory267*','apoly/theory267*.py',
      'apoly/test_theory267*.py','tests/test_theory267*.py','adjudication/theory267/**/*',
      'atlas-deltas/theory267/**/*','halo-deltas/theory267/**/*','evidence/Theory267-work-*.json')
      for p in ROOT.glob(pat) if p.is_file()}
    paths|={f'work-{i}.md' for i in range(38720,38764)}
    paths|={'env-lean/EnvLean/Theory267Support.lean','global-relation-complex-roadmap.md'}
    paths.discard('theory267-closure.json')
    closure={'schema':'Theory267Closure-v1','status':'complete','baseline_commit':'adbdfe6c2d8649c8313ca526bf6851d23c9f1c9c',
      'validation':pin('theory267-validation.json'),'current':{**CURRENT,'native_objects':'theory267-native-objects-v2.json',
        'trajectory_export':'theory267-policy-v2.json','policy_sidecar':'atlas-deltas/theory267/policy-current.json'},
      'work_range':[38720,38763],'work_records':44,'source_role_review':{'historical_total':279845,'new':27938,'remaining':0,
        'new_binding_rejections':6,'mathematical_proof_coverage':False,'includes_all_later_records':False},
      'native_search':{'primary':24,'constructed':12,'no_certificate':9,'budget_stop':3,'rules':69,'interfaces':75,
        'literal_objects':46,'all_seven_live_queries_passed':True,'automatic_record_bindings':0},
      'publication':pin('theory267-publication-v3.json'),'policy_origin_correction':sidecar,
      'post_validation_changes':changed,'post_validation_scope':'export origin annotation and advisory review clarification only; no native, mathematical or tested atlas data changed',
      'recurring_lanes':{'fresh_blind_four_client_halo':'ran','read_only_corpus':'four prerequisite papers after blind freeze',
        'independent_and_orthogonal_reviews':'ran; retained-support, completion, AC and integration',
        'trajectory_policy':'26 episodes, closed training gate; corrected origin metadata',
        'categorical_kahler':'no-change receipt','discrete_lie':'no-change receipt','learned_training':'intentionally deferred: no clean holdout advantage'},
      'hard_benchmark_obligations_discharged':0,'hard_benchmark_obligations_open':15,
      'automatic_promotions':0,'storage_split':False,'history_rewrite':False,'external_submission':False,
      'successor':'actual octic stratified resolution/support kernel; controlled outer solid towers; paid AC spectral transports; receiver-interface retrieval',
      'snapshot':{p:file_sha(ROOT/p) for p in sorted(paths)}}
    install('theory267-closure.json',json_data(closure))
    print({'complete':True,'snapshot_files':len(paths),'corrected_origin_labels':len(corrected),'post_validation_files':sorted(changed)})

if __name__=='__main__':build()
