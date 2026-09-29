"""Frozen semantic questions on predecessor source indexes, not proof promotion."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory296_source import DirectQuestionSearch

def main():
    deck=json.loads((ROOT/'theory318-search-questions.json').read_text())
    config=json.loads((ROOT/'theory317-current-config.json').read_text())['data']
    start=perf_counter();engine=DirectQuestionSearch(config);rows=[]
    try:
        for q in deck['questions']:
            r=engine.query(q['query'],limit=4)
            rows.append({'id':q['id'],'semantic_question':q['question'],'query':q['query'],'result':r})
            print(q['id'],flush=True)
    finally:engine.close()
    install('theory318-source-probes.json',json_data({'schema':'Theory318SourceProbes-v1',
      'configuration':config,'question_pin':file_sha(ROOT/'theory318-search-questions.json'),
      'questions':rows,'per_arm_cap':4,'wall_seconds':perf_counter()-start,
      'chronology':'predecessor atlas only; semantic questions frozen before proofs; no native record bindings',
      'automatic_promotions':0}))

if __name__=='__main__':main()
