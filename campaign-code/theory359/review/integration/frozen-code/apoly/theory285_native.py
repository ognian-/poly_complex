"""Explicit supplied Gamma normalization, not an automatic source binding."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES, out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory284_native import engine as parent_engine,pins as parent_pins
from theory257_adjudication import ROOT,file_sha
from theory285_mellin import normalize

def gamma(values):
    try:value=normalize(values[0])
    except ValueError as error:
        require(False,str(error))
    return out(value)

RULE=Rule('gamma-ratio-normalize-exact',('GammaRatioInput',),'GammaRatioCertificate',gamma,'T285-gamma-normal-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))

def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in
        ('apoly/theory285_native.py','apoly/theory285_mellin.py')}}

def engine(given):
    parent=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'GammaRatioInput'}),
        extra_rules=tuple(r for n,r in parent._rules.items() if n not in pr)+(RULE,),
        extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in pi)+(INTERFACE,),pins=pins())
