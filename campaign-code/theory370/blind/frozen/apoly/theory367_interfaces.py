"""Four reviewed bounded additions composed with every inherited declaration."""
from theory261_search import Rule, InterfaceSpec, step, slot, require
from theory367_ports import FiniteBudgetStop
from theory367_services import moment_poly, nygaard, clock, reachability, pins

SPECS=(
    ('marked-moment-poly-cellular-construction', 'MarkedMomentPolyInput367', 'MarkedMomentPolyConstruction367', moment_poly),
    ('finite-projective-nygaard-cones', 'FiniteProjectiveNygaardInput367', 'FiniteProjectiveNygaardCones367', nygaard),
    ('original-weighted-angular-exact-arithmetic', 'OriginalWeightedAngularExactInput367', 'OriginalWeightedAngularExact367', clock),
    ('initialized-ready-history-reachability', 'InitializedReadyHistoryInput367', 'InitializedReadyHistoryReachability367', reachability),
)
def wrap(receiver):
    def execute(values):
        try:
            result=receiver(values[0])
        except FiniteBudgetStop as error:
            return dict(status='budget-stop',value=dict(reason=str(error),automatic_promotions=0,
                mathematical_obstruction_claimed=False))
        except ValueError as error:
            require(False,str(error))
        # TypeError, KeyError, AssertionError and code failures remain failures.
        return dict(status='constructed',value=result)
    return execute


RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T367-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(rule.name,rule.inputs,rule.output,(step(rule.name,slot(0)),)) for rule in RULES)
RAW_TYPES=frozenset(row[1] for row in SPECS)


def engine(given, *, include_new=True):
    import importlib
    from theory357_policy import engine as inherited
    modules=[importlib.import_module('theory'+str(n)+'_interfaces') for n in (357,358,359,360,361,365)]
    rules=sum((m.RULES for m in modules), ())+(RULES if include_new else ())
    interfaces=sum((m.INTERFACES for m in modules), ())+(INTERFACES if include_new else ())
    raw=frozenset().union(*(m.RAW_TYPES for m in modules))|(RAW_TYPES if include_new else frozenset())
    source_pins={}
    pin_functions=[getattr(importlib.import_module('theory'+str(n)+'_services'), 'pins') for n in (358,359,360,361,365)]
    for supplied in [fn() for fn in pin_functions]+([pins()] if include_new else []):
        for path, expected in supplied.items():
            if path in source_pins and source_pins[path] != expected:
                raise ValueError('conflicting inherited source pin: '+path)
            source_pins[path]=expected
    return inherited(given, extra_rules=rules, extra_interfaces=interfaces,
                     extra_raw_types=raw, extra_pins=source_pins)
