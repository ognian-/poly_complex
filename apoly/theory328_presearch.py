"""Frozen parent-atlas questions, before Theory328 native construction."""
import json
from time import perf_counter
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory323_source import DirectQuestionSearch

if __name__ == '__main__':
    deck = json.loads((ROOT / 'theory328-search-questions.json').read_text())
    cfg = json.loads((ROOT / 'theory328-baseline.json').read_text())['data']
    start = perf_counter()
    engine = DirectQuestionSearch(cfg)
    rows = []
    try:
        for question in deck['questions']:
            rows.append({**question, 'result': engine.query(question['query'], limit=3)})
            print(question['id'], flush=True)
    finally:
        engine.close()
    install('theory328-source-probes.json', json_data({
        'schema': 'Theory328SourceProbes-v1', 'configuration': cfg,
        'question_pin': file_sha(ROOT / 'theory328-search-questions.json'),
        'questions': rows, 'per_arm_cap': 3,
        'wall_seconds': perf_counter() - start,
        'chronology': 'frozen parent data and questions before native implementation',
        'automatic_promotions': 0}))
