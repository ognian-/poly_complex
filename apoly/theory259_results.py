"""Derive evaluation and policy counts from actual saved rows, without rerunning search."""
from collections import Counter
import json,gzip
from theory257_adjudication import ROOT,file_sha,install,json_data

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    cards=[json.loads(x) for x in (ROOT/'adjudication/theory259/heldout-cards-v2.jsonl').read_text().splitlines()]
    grades=[json.loads(x) for x in (ROOT/'adjudication/theory259/heldout-source-grades-v1.jsonl').read_text().splitlines()]
    key=lambda r:(r['question_id'],r['arm'],r['rank'])
    assert len(cards)==len(grades)==246 and len({key(r) for r in grades})==246
    gc={key(r):r for r in grades}
    assert all(gc[key(r)]['id']==r['card']['id'] for r in cards)
    aggregates={}
    for arm in ('metadata','reviewed_roles','interpretations','fused'):
        rs=[r for r in grades if r['arm']==arm];ct=Counter(r['grade'] for r in rs)
        aggregates[arm]={'cards':len(rs),**{g:ct[g] for g in ('M','P','F')},
          'mechanism_questions':len({r['question_id'] for r in rs if r['grade']=='M'}),
          'useful_questions':len({r['question_id'] for r in rs if r['grade'] in ('M','P')}),
          'unfilled_slots':64-len(rs)}
    probes=load('adjudication/theory259/heldout-probes-v1.json')
    dev=load('adjudication/theory259/development-v2.json')
    events=[]
    for i,row in enumerate(dev['cases']):
        events.append({'id':f'T259.DEV.{i:02d}','partition':'development','question':row['question'],
          'kind':row['kind'],'mathematical_family':row['kind'],'actual_action':row['execution'],
          'source':pin('adjudication/theory259/development-v2.json'),'automatic_promotions':0})
    for row in probes['decisions']:
        if not row['constructor_calls']:continue
        a=row['receipt']['adjudication']
        events.append({'id':row['question_id']+'.'+row['arm'],'partition':'heldout-new-instance',
          'kind':a['kind'],'mathematical_family':a['kind'],'actual_action':row['receipt'],
          'manual_scope':row['translation_scope'],'source':pin('adjudication/theory259/heldout-probes-v1.json'),
          'automatic_promotions':0})
    assert len(events)==18
    install('adjudication/theory259/trajectories-v1.jsonl',(''.join(json.dumps(e,sort_keys=True)+'\n' for e in events)).encode())
    statuses=Counter(r['receipt']['adjudication']['result']['status'] for r in probes['decisions'] if r['constructor_calls'])
    result={'schema':'Theory259SearchEvaluation-v1','aggregates':aggregates,'questions':16,'card_cap':4,
      'checker_cap_per_question_arm':1,'heldout_constructor_calls':8,'constructor_statuses':dict(statuses),
      'probe_counts_by_arm':dict(Counter(r['arm'] for r in probes['decisions'] if r['constructor_calls'])),
      'main_accepts_scoped_source_rubric':True,'main_answer_key_comparison':'all16 bounded outcomes agree; Q5 clarification separate',
      'baseline_registry_count':55974,'published_registry_count':83961,'published_registry_is_not_heldout_tested':True,
      'global_novelty_claim':False,'automatic_promotions':0,
      'pins':[pin(p) for p in ('theory259-hand-answers.md','theory259-hand-answers-review.md','theory259-blind-key.json',
        'theory259-search-findings.md','theory259-heldout-source-review.md','adjudication/theory259/heldout-source-grades-v1.jsonl',
        'adjudication/theory259/heldout-probes-v1.json','adjudication/theory259/heldout-cards-v2.jsonl')]}
    install('adjudication/theory259/search-evaluation-v1.json',json_data(result))
    install('adjudication/theory259/policy-readiness-v1.json',json_data({
      'schema':'Theory259PolicyReadiness-v1','trajectories':18,'api_kind_family_upper_bound':len({e['kind'] for e in events}),
      'temporal_holdout':'implementation frozen before new question inputs','whole_lineage_holdout':False,
      'effective_independent_sample_size':None,'hostile_null_abstention_estimated':False,
      'trained':False,'reinforcement_enabled':False,'weights_written':False,'automatic_promotions':0,
      'trajectories_pin':pin('adjudication/theory259/trajectories-v1.jsonl'),
      'equal_symbolic_budget_comparison':pin('adjudication/theory259/search-evaluation-v1.json'),
      'argument':pin('theory259-policy.md')}))
    print(aggregates);print(dict(statuses))

if __name__=='__main__':build()
