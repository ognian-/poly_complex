"""Bounded pre-construction retrieval on frozen parent data."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory323_source import DirectQuestionSearch

def main():
    deck=json.loads((ROOT/'theory324-search-questions.json').read_text())
    config=json.loads((ROOT/'theory324-baseline.json').read_text())['data']
    start=perf_counter();engine=DirectQuestionSearch(config);rows=[]
    try:
        for q in deck['questions']:
            result=engine.query(q['query'],limit=3)
            rows.append({'id':q['id'],'question':q['question'],'query':q['query'],'result':result})
            print(q['id'],flush=True)
    finally:engine.close()
    install('theory324-source-probes.json',json_data({'schema':'Theory324SourceProbes-v1','configuration':config,
      'question_pin':file_sha(ROOT/'theory324-search-questions.json'),'questions':rows,'per_arm_cap':3,
      'wall_seconds':perf_counter()-start,'chronology':'frozen parent atlas and pre-construction questions',
      'automatic_promotions':0}))

if __name__=='__main__':main()



