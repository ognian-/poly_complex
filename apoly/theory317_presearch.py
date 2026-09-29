"""Equal display budgets over the frozen predecessor source substrate."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory296_source import DirectQuestionSearch
def main():
    deck=json.loads((ROOT/'theory317-search-questions.json').read_text())
    e=DirectQuestionSearch(deck['configuration']);rows=[]
    try:
        for q in deck['questions']:
            r=e.query(q['text'],limit=deck['per_arm_limit'])
            rows.append({'id':q['id'],'result':r});print(q['id'],flush=True)
    finally:e.close()
    install('theory317-source-probes.json',json_data({'schema':'Theory317SourceProbes-v1',
      'deck_sha256':file_sha(ROOT/'theory317-search-questions.json'),'questions':rows,
      'chronology':'predecessor data only; frozen before new receiver publication',
      'automatic_promotions':0}))
if __name__=='__main__':main()
