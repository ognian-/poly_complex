"""Family-grouped adjudicated trajectories; this campaign does not train weights."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha,digest

def run():
    source='adjudication/theory257/operational-comparison-v2.json'
    data=json.loads((ROOT/source).read_text());rows=[]
    for q in data['questions']:
        arm=q['arms']['reviewed']
        if 'probe' not in arm:continue
        first,second=arm['first'],arm['feedback']
        rows.append({'id':'T257-trajectory-'+q['id'],'family':q['family'],
          'source':{'path':source,'sha256':file_sha(ROOT/source),'question':q['id']},
          'initial_state_digest':digest(first['state']),
          'proposed_actions':first['portfolio'],'adjudication':arm['probe'],
          'feedback_state_digest':digest(second['state']),
          'retained_event_history':second['state'].get('events',[]),
          'final_portfolio':second['portfolio'],
          'authority':'manual receiver judgment; no learned proof or promotion',
          'split_unit':q['family'],'automatic_promotions':0})
    families=sorted({r['family'] for r in rows})
    assert len(rows)==16 and len(families)==8
    packet={'schema':'Theory257TrajectoryReadiness-v1','rows':len(rows),
      'mathematical_family_upper_bound':len(families),'families':families,
      'independence_note':'two variants per family are not independent discoveries; affine and fold kernels also share algebraic dependencies',
      'effective_independent_sample_size':'not estimable from this dependent purposive deck; at most eight families',
      'trained':False,'reinforcement_enabled':False,'weights_written':False,
      'readiness_gate':'insufficient independent temporal and whole-lineage samples for credible learning comparison',
      'temporal_holdout':'eight sentinel questions were frozen first but paired and prior-context exposed; no predictive-model holdout score',
      'whole_lineage_holdout':'not run as model training was not authorized by readiness; families reserved as indivisible units for a future split',
      'hostile_abstention':'new guarded mechanism layer rejects incompatible instances; old generic abduction still emits a null question',
      'equal_budget_baseline':'same four review slots and at most one probe; operational comparison is capability acceptance, not a learned-policy win',
      'leakage_audit':['no sealed benchmark key in exported source','source-family IDs identify grouping, not truth labels','no companion receipt multiplied into independent samples','no training or model-confidence promotion'],
      'next_action':'accumulate actual receiver adjudications and question-to-constraint failures across new families before fitting a ranking model',
      'automatic_promotions':0}
    install('adjudication/theory257/policy-trajectories-v1.jsonl',(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows)).encode())
    install('adjudication/theory257/policy-readiness-v1.json',json_data(packet))
    print({'trajectories':len(rows),'families':len(families),'trained':False})

if __name__=='__main__':run()
