"""Append-only question-link and conservative origin-group corrections."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def once(p,raw):
 assert not(ROOT/p).exists() or (ROOT/p).read_bytes()==raw,p
 install(p,raw)
def build():
 original=read('theory327-sketch-feedback.json')
 family=next(r for r in original['families'] if r['family']=='noncyclic-log')
 assert family['frozen_question']=='Q6'
 questions={q['id']:q for q in read('theory327-search-questions.json')['questions']}
 once('theory327-sketch-question-clarification.json',json_data({
  'schema':'Theory327SketchQuestionClarification-v1','original':pin('theory327-sketch-feedback.json'),
  'question_deck':pin('theory327-search-questions.json'),'family':'noncyclic-log',
  'recorded_question':'Q6','corrected_question':'Q8','corrected_question_text':questions['Q8']['question'],
  'correction':'provenance link only; exact receiver, guard, proof and probe outcomes unchanged',
  'automatic_promotions':0}))
 mapping={'filling':'tropical','theta':'tropical','tropical':'tropical','hodge':'hodge-relative',
  'relative':'hodge-relative','spectral':'spectral-trace','trace':'spectral-trace',
  'correction':'spectral-trace','artin':'artin','geometric':'geometric'}
 rows=[json.loads(line) for line in (ROOT/'theory327-trajectories.jsonl').read_text().splitlines()]
 for row in rows:
  raw=row['origin_family'];row['raw_origin_family']=raw;row['origin_family']=mapping[raw]
  row['original_export']=pin('theory327-trajectories.jsonl')
  if row['id']=='t327-sketch-noncyclic-log':
   assert row['question']=='Q6';row['recorded_question']='Q6';row['question']='Q8'
   row['question_clarification']=pin('theory327-sketch-question-clarification.json')
 once('theory327-trajectories-v2.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
 p=deepcopy(read('theory327-policy.json'));p.update(schema='Theory327Policy-v2',
  previous_receipt=pin('theory327-policy.json'),trajectories=pin('theory327-trajectories-v2.jsonl'),
  raw_origin_tag_count=p['origin_family_count'],origin_family_count=len({r['origin_family'] for r in rows}),
  grouping='conservative five proof/module families; modes, native/sketch companions and branches not independent',
  raw_origin_to_group=mapping,question_clarification=pin('theory327-sketch-question-clarification.json'))
 assert p['origin_family_count']==5 and p['raw_episodes']==30 and not p['training_enabled']
 once('theory327-policy-v2.json',json_data(p))
 once('theory327-trajectory-correction.json',json_data({
  'schema':'Theory327TrajectoryCorrection-v1','original_policy':pin('theory327-policy.json'),
  'active_policy':pin('theory327-policy-v2.json'),'original_export':pin('theory327-trajectories.jsonl'),
  'active_export':pin('theory327-trajectories-v2.jsonl'),'question_clarification':pin('theory327-sketch-question-clarification.json'),
  'raw_origin_to_group':mapping,'raw_origin_tag_count':10,'corrected_origin_group_count':5,
  'new_mathematical_discovery':False,'future_training_must_use_corrected_groups':True,'automatic_promotions':0}))
 print('PASS append-only trajectory correction:30 episodes,5 grouped origins,Q8 restored')
if __name__=='__main__':build()
