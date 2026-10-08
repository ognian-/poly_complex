"""Literal bounded free-group matrix moment receiver, never an inferred group/source binding."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory265_search import exact
from theory281_native import engine as parent_engine,pins as parent_pins
from theory282_spectral import receiver
from theory257_adjudication import ROOT,file_sha

def free_matrix(values):
    p=values[0];exact(p,('c','moment_order','coefficient'))
    require(p['coefficient']=='Z','literal integral matrix group-ring boundary')
    try:r=receiver(p['c'],p['moment_order'])
    except (ValueError,TypeError) as e:require(False,str(e))
    return out(r)

RULE=Rule('free-matrix-trace-exact',('FreeMatrixTraceInput',),'FreeMatrixTraceCertificate',free_matrix,'T282-free_matrix-trace-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))
def pins():return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ['apoly/theory282_native.py','apoly/theory282_spectral.py']}}
def engine(given):
    parent=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'FreeMatrixTraceInput'}),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in pr)+(RULE,),
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in pi)+(INTERFACE,),pins=pins())

