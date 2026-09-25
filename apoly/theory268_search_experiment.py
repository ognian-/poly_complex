"""Declared exact-control deck, then typed native construction and feedback."""
from collections import Counter
from copy import deepcopy
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory268_search import engine,implementation_pins,fan,central
from theory258_constructors import GuardError

def request(name,interface,objects,budget=4):
    return {'id':name,'given':objects,'question':{'interface':interface,'inputs':[r['id'] for r in objects]},'checker_budget':budget}
def obj(i,t,v):return {'id':i,'type':t,'value':v}
def deck():
    f=lambda m:obj('fan','ToricResolutionInput',{'m':m})
    c=lambda a:obj('character','ToricCharacterInput',{'character':a})
    rows=[request('fan-four','toric-interior-fan',[f(4)]),
      request('fan-three','toric-interior-fan',[f(3)]),
      request('fan-boolean-hostile','toric-interior-fan',[f(True)]),
      request('central-reduced','toric-central-multiplicity',[f(4),c([1,0,0,1])]),
      request('central-double','toric-central-multiplicity',[f(4),c([2,0,0,2])]),
      request('central-nondescending','toric-central-multiplicity',[f(4),c([1,0,0,0])]),
      request('central-budget','toric-central-multiplicity',[f(4),c([1,0,0,1])],1),
      request('denominator-global','outer-denominator-witness',[obj('den','OuterDenominatorInput',{'kind':'global_to_rowwise','proposed_bound':8,'p':3})]),
      request('denominator-row','outer-denominator-witness',[obj('den','OuterDenominatorInput',{'kind':'rowwise_to_coefficientwise','proposed_bound':13,'p':5})]),
      request('denominator-composite-hostile','outer-denominator-witness',[obj('den','OuterDenominatorInput',{'kind':'global_to_rowwise','proposed_bound':5,'p':4})]),
      request('paid-swap','paid-AC-row-swap',[obj('swap','ACSwapInput',{'state':[[1],[2]],'i':0,'j':1})]),
      request('fixed-swap','paid-AC-row-swap',[obj('swap','ACSwapInput',{'state':[[1],[1]],'i':0,'j':1})])]
    rows.append({'id':'missing-native','given':[],'question':{'interface':'toric-interior-fan','inputs':['unprovided']},'checker_budget':4})
    return rows
def execute(r):
    e=engine(deepcopy(r['given']));t=e.translate(r['question']);a=None
    if t['status']=='bound':a=e.search(t['goal'],reviewer='Theory268 main native evaluation',
       evidence='declared literal control '+r['id'],checker_budget=r['checker_budget'],max_steps=4,max_nodes=100,max_candidates=4)
    return {**r,'translation':t,'execution':a,'status':a['status'] if a else t['status'],
            'checker_calls':a['checker_calls'] if a else 0,
            'family':('toric' if r['id'].startswith(('fan','central','missing')) else 'coefficient' if r['id'].startswith('denominator') else 'AC')}
def freeze():
    install('theory268-native-freeze.json',json_data({'schema':'Theory268NativeFreeze-v1','requests':deck(),
      'implementation_pins':implementation_pins(),'authorship':'constructor-informed exact controls, no blind discovery claim','automatic_promotions':0}))
def run():
    frozen=json.loads((ROOT/'theory268-native-freeze.json').read_text())
    assert all(file_sha(ROOT/p)==h for p,h in frozen['implementation_pins'].items())
    rows=[execute(r) for r in frozen['requests']]
    feedback=deepcopy(next(r for r in frozen['requests'] if r['id']=='central-budget'))
    feedback['id']='central-feedback';feedback['checker_budget']=2
    forged=fan([{'m':4}])['value'];forged['certificate']['maximal_cones']=9
    try:central([forged,{'character':[1,0,0,1]}]);rejected=False
    except GuardError:rejected=True
    assert rejected
    p={'schema':'Theory268NativeSearch-v1','rows':rows,'feedback':execute(feedback),
       'forged_certificate_rejected':rejected,'freeze_sha256':file_sha(ROOT/'theory268-native-freeze.json'),
       'implementation_pins':implementation_pins(),'status_counts':dict(Counter(r['status'] for r in rows)),
       'checker_calls':sum(r['checker_calls'] for r in rows),'automatic_promotions':0}
    install('theory268-search.json',json_data(p));print(p['status_counts'])
if __name__=='__main__':
    import sys
    freeze() if sys.argv[1:] == ['freeze'] else run()
