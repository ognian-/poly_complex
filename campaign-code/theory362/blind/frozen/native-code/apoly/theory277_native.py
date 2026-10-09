"""Supplied-input exact root operator; not an analytic theorem prover."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory265_search import exact
from theory270_search import engine as parent_engine
from theory270_live_search import local_pins as parent_pins
from theory277_spectral import finite,laurent,moments
from theory257_adjudication import ROOT,file_sha


def weighted_root(values):
    p=values[0];exact(p,('weights','N','coefficient'))
    require(p['coefficient']=='Z','actual integral group-ring coefficients required')
    require(type(p['weights']) is list and len(p['weights'])==3,'three addressed positive weights')
    require(all(type(x) is int and 1<=x<=6 for x in p['weights']),'literal integer weights1..6')
    require(type(p['N']) is int and 2<=p['N']<=5,'literal cyclic quotient size2..5')
    w=tuple(p['weights']);n=p['N'];row=finite(w,n);poly=laurent(w)
    require(row['rank']==(n-1)*(n-2),'actual integer-matrix rank check')
    require(int(row['pdet'])==n**(2*sum(w)*(n-2)),'actual characteristic-polynomial pdet check')
    moment=poly[(0,0)];require(moment==moments(w,1),'Laurent trace versus factorial identity')
    finite_trace=sum(v for (x,y),v in poly.items() if x%n==y%n==0)
    return out({**row,'group_trace_first_moment':moment,
      'finite_normalized_first_moment':finite_trace,
      'alias_free_sufficient_bound':n>max(w[0]+w[2],w[1]+w[2]),
      'authority':'exact finite integer Gram and Laurent coefficient calculation',
      'analytic_law_proved_by_this_execution':False,'native_building_or_Chow_binding':False,
      'automatic_promotions':0})


RULE=Rule('weighted-root-exact',('WeightedRootInput',),'WeightedRootExactCertificate',
          weighted_root,'T277-weighted-root-exact-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))


def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in
      ['apoly/theory277_native.py','apoly/theory277_spectral.py']}}


def engine(given):
    parent=parent_engine([]);base_rules={r.name for r in PRIMITIVES}
    base_interfaces={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'WeightedRootInput'}),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in base_rules)+(RULE,),
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in base_interfaces)+(INTERFACE,),
      pins=pins())
