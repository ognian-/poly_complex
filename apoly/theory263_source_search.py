"""Frozen contrast: identical atlas/grammar/ranking, disjoint role-index delta."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory260_search import ConfiguredQuestionSearch
from theory262_live_search import CURRENT as PARENT

def run():
    qpath='theory263-source-questions.json';deck=json.loads((ROOT/qpath).read_text())
    cap=deck['review_cap_per_arm'];arms={}
    for label,registry in [('before',PARENT['registry']),('after','adjudication/theory263/operational-records-v1.jsonl.gz')]:
        e=ConfiguredQuestionSearch({**PARENT,'registry':registry})
        try:
            rows=[]
            for q in deck['questions']:
                rows.append({'id':q['id'],'result':e.query(q['question'],limit=cap)})
                print(label,q['id'],flush=True)
            arms[label]={'config':{**PARENT,'registry':registry},'pins':e.pins,
              'initialization_seconds':e.initialization_seconds,'questions':rows}
        finally:e.close()
    differences=[]
    for a,b in zip(arms['before']['questions'],arms['after']['questions']):
        assert a['id']==b['id'] and a['result']['metadata']==b['result']['metadata']
        left=[r['id'] for r in a['result']['reviewed_roles']['portfolio']]
        right=[r['id'] for r in b['result']['reviewed_roles']['portfolio']]
        differences.append({'id':a['id'],'before':left,'after':right,
          'new_to_review_cap':[x for x in right if x not in left],'changed':left!=right})
    install('theory263-source-search-runs.json',json_data({'schema':'Theory263SourceContrast-v1',
      'question_pin':{'path':qpath,'sha256':file_sha(ROOT/qpath)},'arms':arms,'differences':differences,
      'changed_questions':sum(d['changed'] for d in differences),'review_cap':cap,
      'automatic_promotions':0,'authority':'advisory contacts only; main review separate',
      'scope':'known-family main-authored questions; not blind discovery rate or whole-atlas recall'}))

if __name__=='__main__':run()
