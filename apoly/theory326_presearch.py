"""Prospective parent-atlas contacts, not a discovery or ranking benchmark."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory323_source import DirectQuestionSearch
if __name__=='__main__':
 deck=json.loads((ROOT/'theory326-search-questions.json').read_text())
 cfg=json.loads((ROOT/'theory326-baseline.json').read_text())['data']
 start=perf_counter(); engine=DirectQuestionSearch(cfg); rows=[]
 try:
  for q in deck['questions']:
   rows.append({**q,'result':engine.query(q['query'],limit=3)});print(q['id'],flush=True)
 finally: engine.close()
 install('theory326-source-probes.json',json_data({'schema':'Theory326SourceProbes-v1','configuration':cfg,
 'question_pin':file_sha(ROOT/'theory326-search-questions.json'),'questions':rows,'per_arm_cap':3,
 'wall_seconds':perf_counter()-start,'chronology':'frozen parent data and questions, before native results',
 'automatic_promotions':0}))
