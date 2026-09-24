"""Export actual checked events, preserving mathematical-family dependence."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha,digest

def run():
    inputs=[('adjudication/theory258/constructor-feedback-v1.json','cases','known-native'),
            ('adjudication/theory258/heldout-probes-v1.json','probes','fresh-question')]
    rows=[]
    for path,key,phase in inputs:
        data=json.loads((ROOT/path).read_text())
        for c in data[key]:
            rows.append({'id':'T258-policy-'+c['id'],'family':c['family'],'phase':phase,
              'source':{'path':path,'sha256':file_sha(ROOT/path)},'input_digest':c['adjudication']['actual_input_digest'],
              'action':c['adjudication']['kind'],'adjudication':c['adjudication'],
              'feedback':c['feedback'],'automatic_promotions':0,'split_unit':c['family']})
    assert len(rows)==10 and len({r['family'] for r in rows})==5
    install('adjudication/theory258/policy-trajectories-v1.jsonl',(''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows)).encode())
    readiness={'schema':'Theory258PolicyReadiness-v1','trajectories':10,'families_upper_bound':5,
      'new_question_instances':3,'shared_source_and_algebra_dependencies':True,
      'effective_independent_sample_size':'not estimable; at most five mechanism families, not ten independent experiments',
      'trained':False,'reinforcement_enabled':False,'weights_written':False,
      'temporal_holdout':'implementation frozen before independent question deck; no learned model was fitted',
      'whole_lineage_holdout':'not claimed; the fresh instances reuse known mechanism families',
      'hostile_abstention':'constructor guard controls and provenance attacks are tested; semantic search still emits false contacts',
      'equal_checker_budget':'three-arm heldout card comparison uses four slots each; actual receiver capability is separately counted, no speedup claim',
      'leakage_audit':['heldout key was not a training or descriptor input','whole family grouping retained','companion proof receipts are not replicated training examples','no result becomes a guard certificate or automatic promotion'],
      'readiness_gate':'insufficient independent temporal/whole-lineage data for credible training benefit',
      'next':'collect distinct construction instances and false interpretations; learn routing only after family-heldout baseline readiness',
      'automatic_promotions':0}
    install('adjudication/theory258/policy-readiness-v1.json',json_data(readiness));print({'trajectories':10,'families':5,'trained':False})

if __name__=='__main__':run()
