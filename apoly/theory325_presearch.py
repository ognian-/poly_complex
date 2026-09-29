"""Question-frozen, bounded retrieval on the parent atlas; no promotions."""
import json
from time import perf_counter
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory323_source import DirectQuestionSearch

if __name__ == '__main__':
    deck=json.loads((ROOT/'theory325-search-questions.json').read_text())
    config=json.loads((ROOT/'theory325-baseline.json').read_text())['data']
    start=perf_counter(); engine=DirectQuestionSearch(config); rows=[]
    try:
        for q in deck['questions']:
            rows.append({**q, 'result':engine.query(q['query'],limit=3)})
            print(q['id'],flush=True)
    finally:
        engine.close()
    install('theory325-source-probes.json',json_data({'schema':'Theory325SourceProbes-v1',
      'configuration':config, 'question_pin':file_sha(ROOT/'theory325-search-questions.json'),
      'questions':rows, 'per_arm_cap':3, 'wall_seconds':perf_counter()-start,
      'chronology':'frozen parent atlas and pre-construction questions', 'automatic_promotions':0}))
