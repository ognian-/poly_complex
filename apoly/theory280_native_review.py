"""Bounded native-interface audit with an independent binomial moment checker."""
from copy import deepcopy
from itertools import product
from math import comb
from pathlib import Path
import hashlib
import json
from theory258_constructors import GuardError
from theory279_native import engine as parent_engine
from theory280_native import lattice_moment,engine

ROOT=Path(__file__).resolve().parents[1]

def independent_contains(rows,x,y):
    if not rows:return x==y==0
    if len(rows)==1:
        a,b=rows[0]
        if a*y!=b*x:return False
        return (x%a==0) if a else (y%b==0)
    (a,b),(c,d)=rows;det=a*d-b*c
    return (d*x-c*y)%det==0 and (a*y-b*x)%det==0

def binomial_moment(rows,weights,p):
    # Expand the three |1-z|^(2*w*p) factors directly. This does not use
    # the author's boundary Gram product or repeated polynomial powers.
    orders=[w*p for w in weights]
    result=0
    for j,k,l in product(*(range(-n,n+1) for n in orders)):
        if independent_contains(rows,j+l,k+l):
            sign=-1 if (j+k+l)%2 else 1
            result+=sign*comb(2*orders[0],orders[0]+j)*comb(2*orders[1],orders[1]+k)*comb(2*orders[2],orders[2]+l)
    return result

def main():
    base={'relation_basis':[[0,2]],'weights':[1,2,1],'moment_order':2,'coefficient':'Z'}
    positives=[]
    for rows in ([],[[0,1]],[[0,2]],[[2,3]],[[-2,1]],[[3,0],[0,2]],[[2,0],[1,3]]):
        for p in (0,1,2):
            value={**base,'relation_basis':rows,'moment_order':p}
            result=lattice_moment([value])['value']
            assert result['moment']==binomial_moment(rows,[1,2,1],p)
            assert result['automatic_promotions']==0
            assert not result['convergence_of_unspecified_sequence_certified']
            assert not result['analytic_limit_executed'] and not result['source_record_binding']
            positives.append({'basis':rows,'order':p,'moment':result['moment'],'zero_mass':result['zero_mass']})
    hostiles=[{'relation_basis':v} for v in (None,(),[[0,0]],[[1]],[[1,0],[2,0]],[[1,0],[0,1],[1,1]],[[False,2]],[[1.0,2]],[[0,33]],[[0,'2']])]
    hostiles += [{'weights':v} for v in (None,(1,2,1),[1,2],[0,2,1],[5,2,1],[True,2,1],[1,2.5,1])]
    hostiles += [{'moment_order':v} for v in (-1,5,True,1.0,'2')]
    hostiles += [{'coefficient':'R'},{'extra':1}]
    rejected=0
    for patch in hostiles:
        try:lattice_moment([{**base,**patch}])
        except GuardError:rejected+=1
        else:raise AssertionError(('guard accepted',patch))
    old=parent_engine([]);new=engine([])
    assert set(new._rules)-set(old._rules)=={'relation-lattice-moment-exact'}
    assert set(new._interfaces)-set(old._interfaces)=={'relation-lattice-moment-exact'}
    assert set(new.registry.raw_types)-set(old.registry.raw_types)=={'RelationLatticeMomentInput'}
    for name,rule in old._rules.items():
        fresh=new._rules[name]
        assert (rule.inputs,rule.output,rule.fn,rule.contract_id)==(fresh.inputs,fresh.output,fresh.fn,fresh.contract_id)
    try:engine([{'id':'fake','type':'RelationLatticeMomentCertificate','value':base}])
    except GuardError:rejected+=1
    else:raise AssertionError('raw certificate accepted')
    given=[{'id':'literal-lattice','type':'RelationLatticeMomentInput','value':deepcopy(base)}]
    actual=engine(given);given[0]['value']['weights'][0]=4
    goal=actual.bind('relation-lattice-moment-exact',['literal-lattice'])
    plan=actual.plan(goal)
    receipt=actual.execute(plan,goal=goal,reviewer='Theory280 independent native review',
                           evidence='supplied literal disconnected lattice',checker_budget=1)
    assert receipt['status']=='constructed'
    assert receipt['certificate']['result']['value']['moment']==768
    stopped=actual.execute(plan,goal=goal,reviewer='Theory280 independent native review',
                           evidence='zero-checker-budget hostile',checker_budget=0)
    assert stopped['status']=='budget-stop' and stopped['certificate'] is None
    pins={p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in
      ('apoly/theory280_native.py','apoly/theory280_spectral.py','apoly/test_theory280_native.py',
       'apoly/theory280_live_search_current.py','apoly/theory280_native_review.py')}
    packet={'schema':'Theory280NativeIndependentReview-v1','verdict':'accept bounded supplied-input constructor',
      'automatic_promotions':0,'independent_binomial_checks':positives,'hostile_rejections':rejected,
      'rule_count':len(new._rules),'interface_count':len(new._interfaces),
      'one_supplied_constructor_executed':True,'zero_budget_rejected':True,
      'input_registry_detached':True,'inherited_rules_unchanged':True,
      'default_current_facade_executed':False,
      'deferred':'T280 manifests and coordinate publication were not present at review; root actual current probes remain required',
      'pins':pins,'authority':'exact supplied lattice only; no unspecified persistent lattice/convergence inference'}
    with (ROOT/'theory280-native-review.json').open('x') as stream:
        json.dump(packet,stream,sort_keys=True,indent=2);stream.write('\n')
    print(json.dumps({k:packet[k] for k in ('verdict','hostile_rejections','rule_count','interface_count')},indent=2))

if __name__=='__main__':main()
