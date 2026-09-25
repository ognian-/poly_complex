"""Append campaign manifests after their constituent artifacts exist."""
import argparse,json
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,file_sha,install,json_data

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def halo():
    paths=['theory261-blind-halo.md','theory261-blind-halo.json',
      'theory261-conditioned-halo.md','theory261-conditioned-halo.json',
      'theory261-corpus-review.md','theory261-corpus-review.json',
      'theory261-policy.md','theory261-policy-readiness.json']
    parent='halo-deltas/theory260/manifest.json'
    d={'schema':'Theory261HaloManifest-v1','parent_manifest':parent,'parent_manifest_sha256':file_sha(ROOT/parent),
      'blind_input_manifest':'benchmark-clients/manifest-v31.json','published_registry_manifest':'benchmark-clients/manifest-v31.json',
      'packets':[pin(p) for p in paths],'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,
      'fresh_worker_instances':2,'reused_orthogonal_reviewer_instances':1,
      'sentinel_context':'fresh blind worker; conditioned corpus after blind freeze; main conditioned integration',
      'automatic_promotions':0}
    d['digest']=digest_value(d);install('halo-deltas/theory261/manifest.json',json_data(d))

def evidence():
    paths=['theory261.md','theory261-plan.md','theory261-baseline.json','theory261-publication.json',
      'theory261-native-evidence.json','theory261-native-objects.json','theory261-formal-kernel.json',
      'theory261-search-adjudication.json','theory261-heldout-runs.json','theory261-validation.json',
      'theory261-live-smoke.json','theory261-integration-review.md','global-relation-complex-roadmap.md',
      'theory261-reviewed-inputs.json','adjudication/theory261/coverage-v1.json',
      'halo-deltas/theory261/manifest.json','theory261-independent-math-review.md',
      'theory261-character-stabilizers.md','theory261-cm-cycle-theorem.md',
      'theory261-hodge-reopening.md','theory261-homotopy-roos.md','theory261-general-roos-transfer.md',
      'theory261-main-bulk-review.md','theory261-coordinate-corrections.md',
      'adjudication/theory261/bulk-rejection-classification-v1.json']
    paths += [f'work-{n}.md' for n in range(38455,38491)]
    paths += sorted(str(p.relative_to(ROOT)) for p in (ROOT/'apoly').glob('*theory261*.py'))
    paths += sorted(str(p.relative_to(ROOT)) for p in (ROOT/'tests').glob('test_theory261*.py'))
    d={'schema':'Theory261CampaignEvidence-v1','baseline':'0892c7c5d55f4c2e04677e3a7822fe7ebecee14d',
      'work_range':[38455,38490],'work_count':36,'artifacts':[pin(p) for p in dict.fromkeys(paths)],
      'authority':'separately scoped mathematical, formal, computational, source and heuristic artifacts',
      'automatic_promotions':0}
    d['digest']=digest_value(d);install('evidence/Theory261-campaign-v1.json',json_data(d))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('kind',choices=['halo','evidence']);a=p.parse_args()
    halo() if a.kind=='halo' else evidence()
