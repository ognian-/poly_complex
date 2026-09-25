"""Three supplied-input constructors; infinite/geometric proofs stay separate."""
import theory269_search as prev
from theory258_constructors import require
from theory260_planner import out,RULES as PRIMITIVES
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory265_search import exact,call
from theory264_search import clean
from theory267_search import state_words
from theory270_mellin import collision
from theory270_hodge import boundary,odd
from theory270_ac import search as ac_search
import theory264_ac_receiver as ac

def mellin(values):
    p=values[0];exact(p,('a','z','left','right','order','branch'))
    return out(call(collision,**p))

def folded(values):
    p=values[0];exact(p,('source','target','atoms','peak','work','budget'))
    for key,maximum in [('atoms',8),('peak',16),('work',256),('budget',4096)]:
        require(type(p[key]) is int and 0<=p[key]<=maximum,'bounded literal integer '+key)
    r=call(ac_search,state_words(p['source']),target=state_words(p['target']),
        arm='target-stabilizer-fold',budget=p['budget'],
        limits=ac.Limits(p['atoms'],p['peak'],p['work']))
    return out(clean(r),{'found':'constructed','capped_infeasible':'obstructed','budget_stop':'budget-stop'}[r['status']])

def coarse(values):
    p=values[0];exact(p,('weights',))
    require(type(p['weights']) is list and len(p['weights'])==4,'four addressed weights')
    require(all(type(w)in(int,str)for w in p['weights']),'exact rational strings or integers')
    from fractions import Fraction
    try:weights=[Fraction(w)for w in p['weights']]
    except (ValueError,ZeroDivisionError)as exc:
        require(False,'valid nonzero rational denominators required: '+str(exc))
    c=boundary(weights);r=odd(c)
    return out({'nonzero_terms':[{'kind':k[0],'main':k[1],'point':k[2],'coefficient':str(v)}for k,v in sorted(r.items())],
      'odd_cycle_zero':not r,'authority':'formal addressed finite-cycle observer only',
      'not_a_Chow_solver':True,'automatic_promotions':0})

RULES=(Rule('supplied-triple-Mellin',('TripleMellinInput',),'TripleMellinCertificate',mellin,'T270-Mellin-v1'),
 Rule('target-stabilizer-AC',('TargetStabilizerACInput',),'TargetStabilizerACResult',folded,'T270-AC-v1'),
 Rule('coarse-odd-cycle',('CoarseOddCycleInput',),'CoarseOddCycleCertificate',coarse,'T270-cycle-v1'))
RAW={r.inputs[0]for r in RULES}
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),))for r in RULES)
def engine(given):
    from theory270_live_search import local_pins
    parent=prev.engine([]);base_rules={r.name for r in PRIMITIVES};base_interfaces={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|RAW),
      extra_rules=tuple(r for n,r in parent._rules.items()if n not in base_rules)+RULES,
      extra_interfaces=tuple(r for n,r in parent._interfaces.items()if n not in base_interfaces)+INTERFACES,
      pins=local_pins())
