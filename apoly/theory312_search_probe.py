"""Run frozen predecessor questions; results remain source contacts only."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory296_source import DirectQuestionSearch

def build():
    deck = json.loads((ROOT/'theory312-search-questions.json').read_text())
    engine = DirectQuestionSearch(deck['configuration'])
    try:
        records = []
        for q in deck['questions']:
            result = engine.query(q['text'], limit=deck['per_arm_limit'])
            records.append({'id': q['id'], 'result': result})
            print(q['id'], [(a, [p['id'] for p in result[a]['portfolio']])
                           for a in ('metadata', 'reviewed_roles')], flush=True)
        install('theory312-source-probes.json', json_data({
            'schema': 'Theory312SourceProbes-v1', 'questions': records,
            'deck_sha256': file_sha(ROOT/'theory312-search-questions.json'),
            'source_only': True, 'automatic_promotions': 0}))
    finally:
        engine.close()

if __name__ == '__main__':
    build()
