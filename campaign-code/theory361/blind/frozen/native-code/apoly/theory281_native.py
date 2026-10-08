"""Literal finite dihedral receiver, never an inferred group/source binding."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory265_search import exact
from theory280_native import engine as parent_engine,pins as parent_pins
from theory281_spectral import receiver
from theory257_adjudication import ROOT,file_sha

def dihedral(values):
    p=values[0];exact(p,('n','a','moment_order','coefficient'))
    require(p['coefficient']=='Z','literal integral group-ring boundary')
    try:r=receiver(p['n'],p['a'],p['moment_order'])
    except (ValueError,TypeError) as e:require(False,str(e))
    return out(r)

RULE=Rule('dihedral-trace-exact',('DihedralTraceInput',),'DihedralTraceCertificate',dihedral,'T281-dihedral-trace-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))
def pins():return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ['apoly/theory281_native.py','apoly/theory281_spectral.py']}}
def engine(given):
    parent=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'DihedralTraceInput'}),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in pr)+(RULE,),
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in pi)+(INTERFACE,),pins=pins())
