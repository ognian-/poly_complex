"""Prospective native-realization questions on the unchanged Theory330 atlas."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory323_source import DirectQuestionSearch
def build():
 deck=json.loads((ROOT/'theory331-search-questions.json').read_text())
 cfg=json.loads((ROOT/'theory331-baseline.json').read_text())['data']
 start=perf_counter();source=DirectQuestionSearch(cfg);rows=[]
 try:
  for q in deck['questions']:
   rows.append({**q,'result':source.query(q['query'],limit=3)});print(q['id'],flush=True)
 finally:source.close()
 install('theory331-source-probes.json',json_data({'schema':'Theory331SourceProbes-v1',
  'configuration':cfg,'question_pin':file_sha(ROOT/'theory331-search-questions.json'),
  'questions':rows,'per_question_cap':3,'wall_seconds':perf_counter()-start,
  'chronology':'parent atlas queried before concrete new constructor ASTs',
  'no_source_record_bindings':True,'automatic_promotions':0}))
if __name__=='__main__':build()
