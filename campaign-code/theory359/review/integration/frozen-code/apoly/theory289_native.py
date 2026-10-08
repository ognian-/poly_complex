"""Literal finite extension and unequal-Gamma services; no source casts."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory288_native import engine as parent_engine,pins as parent_pins
from theory257_adjudication import ROOT,file_sha
from theory289_mellin import unequal_contour
from theory289_search import check_square_zero_extension
def contour(values):
    try:v=unequal_contour(values[0])
    except ValueError as error:require(False,str(error))
    return out(v)
def extension(values):
    try:v=check_square_zero_extension(values[0])
    except ValueError as error:require(False,str(error))
    return out(v)
RULES=(Rule('unequal-gamma-contour-exact',('UnequalGammaContourInput',),'UnequalGammaContourCertificate',contour,'T289-contour-v1'),
 Rule('square-zero-extension-exact',('SquareZeroExtensionInput',),'SquareZeroExtensionCertificate',extension,'T289-extension-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ('apoly/theory289_native.py','apoly/theory289_mellin.py','apoly/theory289_search.py')}}
def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{'UnequalGammaContourInput','SquareZeroExtensionInput'}),
      extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
      extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())
