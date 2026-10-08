"""Bounded supplied pole-side geometry; no source-to-input casting."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory282_native import engine as parent_engine,pins as parent_pins
from theory283_poles import receiver
from theory257_adjudication import ROOT,file_sha

def unit_poles(values):
    try:r=receiver(values[0])
    except (ValueError,TypeError) as e:require(False,str(e))
    return out(r)
RULE=Rule('unit-pole-separation-exact',('UnitPoleSeparationInput',),'UnitPoleSeparationCertificate',unit_poles,'T283-unit-poles-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))
def pins():return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ['apoly/theory283_native.py','apoly/theory283_poles.py','apoly/theory213_mellin.py']}}
def engine(given):
    parent=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'UnitPoleSeparationInput'}),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in pr)+(RULE,),
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in pi)+(INTERFACE,),pins=pins())
