"""Prospective contacts in pinned parent data, not new theorem discoveries."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory323_source import DirectQuestionSearch
if __name__=='__main__':
 deck=json.loads((ROOT/'theory329-search-questions.json').read_text())
 cfg=json.loads((ROOT/'theory329-baseline.json').read_text())['data']
 start=perf_counter();engine=DirectQuestionSearch(cfg);rows=[]
 try:
  for q in deck['questions']:
   rows.append({**q,'result':engine.query(q['query'],limit=3)});print(q['id'],flush=True)
 finally:engine.close()
 install('theory329-source-probes.json',json_data({'schema':'Theory329SourceProbes-v1','configuration':cfg,
  'question_pin':file_sha(ROOT/'theory329-search-questions.json'),'questions':rows,'per_arm_cap':3,
  'wall_seconds':perf_counter()-start,'chronology':'frozen parent data and semantic deck before native results',
  'automatic_promotions':0}))
