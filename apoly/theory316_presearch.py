"""Run the frozen equal-display-budget source arms before new publication."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory296_source import DirectQuestionSearch

def build():
    deck=json.loads((ROOT/'theory316-search-questions.json').read_text())
    engine=DirectQuestionSearch(deck['configuration']); rows=[]
    try:
        for q in deck['questions']:
            r=engine.query(q['text'],limit=deck['per_arm_limit'])
            rows.append({'id':q['id'],'result':r})
            print(q['id'],[(a,[x['id'] for x in r[a]['portfolio']])
                for a in deck['arms']],flush=True)
    finally:engine.close()
    install('theory316-source-probes.json',json_data({'schema':'Theory316SourceProbes-v1',
      'deck_sha256':file_sha(ROOT/'theory316-search-questions.json'),
      'questions':rows,'chronology':'frozen predecessor data; no Theory316 mathematical publication visible',
      'source_only':True,'automatic_promotions':0}))

if __name__=='__main__':build()
