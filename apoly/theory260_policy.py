"""Canonical, pinned action traces and honest learned-policy readiness audit."""
from collections import Counter
import json
from theory257_adjudication import ROOT,install,json_data,file_sha,digest

EXEC='adjudication/theory260/heldout-executions-v1.json'
QUEST='adjudication/theory260/heldout-questions-v1.json'
GRADE='theory260-search-adjudication.json'
GROUPS={1:'filtered-affine',2:'filtered-affine',9:'filtered-affine',15:'filtered-affine',
 3:'formal-implicit',13:'formal-implicit',4:'finite-category',5:'finite-category',6:'finite-category',
 8:'finite-category',12:'finite-category',16:'finite-category',17:'finite-category',18:'finite-category',
 7:'cochain-cone',10:'cochain-cone',14:'cochain-cone',11:'graph-modules',19:'null-number-theory',20:'null-counting'}

def main():
    runs=json.loads((ROOT/EXEC).read_text());qs={q['id']:q for q in json.loads((ROOT/QUEST).read_text())['questions']}
    ds={d['id']:d for d in json.loads((ROOT/GRADE).read_text())['decisions']};rows=[]
    for i,r in enumerate(runs['rows'],1):
        for arm,a in r['arms'].items():
            for j,x in enumerate(a['executions']):
                events=x.get('events')
                if events is None:
                    events=[{'step':{'rule':x['kind'],'inputs':['explicit-old-receiver-payload']},
                      'input_hashes':[x['actual_input_digest']],
                      'result':x['result'],'result_hash':x['result_digest']}]
                row={'schema':'Theory260PolicyTrajectory-v1','id':f'T260-TRAJECTORY-{i:02d}-{arm}-{j}',
                  'question_id':r['id'],'mathematical_family_block':GROUPS[i],
                  'input_packet_hash':digest(qs[r['id']]['given']),'question_hash':digest(qs[r['id']]['question']),
                  'source':{'path':EXEC,'sha256':file_sha(ROOT/EXEC),'json_pointer':f'/rows/{i-1}/arms/{arm}/executions/{j}'},
                  'actions':[{'rule':e['step']['rule'],'input_hashes':e['input_hashes'],
                    'result_hash':e['result_hash'],'status':e['result']['status'] if 'value' in e['result'] else e['result']['status'],
                    'receiver_evidence_pointer':f'/rows/{i-1}/arms/{arm}/executions/{j}'+(f'/events/{k}' if 'events' in x else '/result')}
                    for k,e in enumerate(events)],
                  'checker_calls':a['checker_calls'] if arm=='parent-single-step-router' else x['checker_calls'],
                  'question_level_main_grade':ds[r['id']]['arms'][arm]['grade'],
                  'grade_is_not_reward_for_every_candidate':True,
                  'individual_trajectory_target_review_required':i in (6,16),
                  'automatic_promotions':0,'guard_updates':{},'learner_authority':'rank proposals only; never proof or promotion'}
                row['digest']=digest(row);rows.append(row)
    raw=''.join(json.dumps(r,sort_keys=True,separators=(',',':'))+'\n' for r in rows).encode()
    path='adjudication/theory260/policy-trajectories-v1.jsonl';install(path,raw)
    receipt={'schema':'Theory260PolicyReadiness-v1','trajectories':{'path':path,'sha256':file_sha(ROOT/path),'count':len(rows)},
      'primitive_actions':sum(len(r['actions']) for r in rows),'mathematical_family_blocks':dict(Counter(GROUPS.values())),
      'effective_sample_statement':'20 authored questions, five construction-family blocks and two unrelated null blocks; not 57 independent proofs and not a statistical ESS estimate',
      'leakage_audit':{'answer_key_read_after_execution':True,'instance_temporal_freeze':True,'whole_lineage_holdout':False,
        'question_author_knows_exposed_families':True,'companion_outputs_grouped':True,
        'v2_wrapper_only_amendment_before_root_saw_questions':True,
        'H06_and_H16_candidate_grades_need_local_target_alignment':True},
      'symbolic_baselines':'parent one-step vs structured one-step vs composed under the same four-call ceiling; actual calls differ',
      'hard_guard_relaxations':0,'automatic_promotions':0,'model_training_run':False,'reinforcement_readiness_gate':False,
      'reason_no_training':'Few deliberately curated family blocks and no independent whole-lineage validation. Training now would reward known templates and wrong-object candidates.',
      'next_data':'goal-occurrence-aligned manual trajectory labels plus independently frozen whole-family transfer tasks',
      'weights_written':False,'source_pins':{p:file_sha(ROOT/p) for p in (EXEC,QUEST,GRADE,'adjudication/theory260/heldout-author-v1.json')}}
    install('theory260-policy-readiness.json',json_data(receipt));print({'trajectories':len(rows),'primitive_actions':receipt['primitive_actions']})

if __name__=='__main__':main()
