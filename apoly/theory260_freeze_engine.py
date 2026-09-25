"""Freeze tested constructors before independently authored evaluation inputs."""
from datetime import datetime,timezone
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory260_planner import RULES

PATHS=['apoly/theory260_planner.py','apoly/theory260_equipment.py',
 'apoly/theory260_receivers.py','apoly/theory260_reflection.py','apoly/theory260_search.py',
 'apoly/theory259_routing.py','apoly/theory259_receivers.py','apoly/theory259_incidence.py',
 'apoly/theory258_constructors.py','apoly/theory258_lowering.py',
 'apoly/theory258_search.py','apoly/theory253_global_index.py',
 'atlas-deltas/theory259/atlas/manifest.json','atlas-deltas/theory259/grammar-manifest-v2.json',
 'theory259-coordinate-delta.json','theory259-coordinate-delta.jsonl',
 'adjudication/theory259/operational-records-v1.jsonl.gz']

def freeze():
    value={'schema':'Theory260ImplementationFreeze-v1','frozen_utc':datetime.now(timezone.utc).isoformat(),
      'pins':{p:file_sha(ROOT/p) for p in PATHS},
      'rules':[{'name':r.name,'inputs':list(r.inputs),'output':r.output} for r in RULES],
      'review':'theory260-independent-review.md','review_sha256':file_sha(ROOT/'theory260-independent-review.md'),
      'post_review_change':'zero-order jet derivatives explicitly reject insufficient precision; all 66 tests rerun successfully',
      'evaluation_design':{'questions':20,'review_cards_per_arm':4,'primitive_calls_per_question_per_arm':4,
        'arms':['parent-single-step-router','structured-one-step','structured-composed-up-to-four'],
        'registry':'frozen Theory259 83961; fourth-tranche coverage excluded',
        'supplied_input_translation':'independently authored mathematical inputs; no automatic text-to-data claim',
        'grades':'main manually checks requested outcome and source authority; constructor success alone insufficient'},
      'training':False,'automatic_promotions':0,
      'nonclaims':['instance-holdout, not whole-lineage holdout','new programs are not necessarily novel mathematics',
                   'candidate count is not useful-result count','separate retrieval/program channels are not a doubled equal-budget arm']}
    install('adjudication/theory260/implementation-freeze-v1.json',json_data(value))
    print(value['frozen_utc'])

if __name__=='__main__':freeze()
