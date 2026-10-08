"""Reviewed literal receivers, with no atlas-record casts."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory287_native import engine as parent_engine,pins as parent_pins
from theory257_adjudication import ROOT,file_sha
from theory288_mellin import shifted_contour
from theory288_search import check_dual_path_defect
def contour(values):
    try:v=shifted_contour(values[0])
    except ValueError as error:require(False,str(error))
    return out(v)
def path(values):
    try:v=check_dual_path_defect(values[0])
    except ValueError as error:require(False,str(error))
    require(v['orientation_valid'],'opposite right-action order required')
    return out(v)
RULES=(Rule('shifted-gamma-contour-exact',('ShiftedGammaContourInput',),'ShiftedGammaContourCertificate',contour,'T288-contour-v1'),
 Rule('dual-path-defect-exact',('DualPathDefectInput',),'DualPathDefectCertificate',path,'T288-dual-path-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ('apoly/theory288_native.py','apoly/theory288_mellin.py','apoly/theory288_search.py')}}
def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{'ShiftedGammaContourInput','DualPathDefectInput'}),
      extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
      extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())
