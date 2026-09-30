"""Frozen questions on inherited data, before new supplied constructors."""
import json
from time import perf_counter
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory323_source import DirectQuestionSearch

def build():
    deck=json.loads((ROOT/'theory330-search-questions.json').read_text())
    cfg=json.loads((ROOT/'theory330-baseline.json').read_text())['data']
    started=perf_counter(); source=DirectQuestionSearch(cfg); rows=[]
    try:
        for q in deck['questions']:
            rows.append({**q,'result':source.query(q['query'],limit=3)})
            print(q['id'],flush=True)
    finally: source.close()
    install('theory330-source-probes.json',json_data({
        'schema':'Theory330SourceProbes-v1','configuration':cfg,
        'question_pin':file_sha(ROOT/'theory330-search-questions.json'),
        'questions':rows,'per_question_cap':3,'wall_seconds':perf_counter()-started,
        'chronology':'frozen parent atlas; new constructor ASTs not yet emitted',
        'no_source_record_bindings':True,'automatic_promotions':0}))

if __name__=='__main__': build()
