"""Two supplied bounded receivers; source records never cast to inputs."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory286_native import engine as parent_engine,pins as parent_pins
from theory257_adjudication import ROOT,file_sha
from theory287_mellin import paired_contour
from theory287_search import check_path_defect

def contour(values):
    try:v=paired_contour(values[0])
    except ValueError as error:require(False,str(error))
    return out(v)

def path(values):
    try:v=check_path_defect(values[0])
    except ValueError as error:require(False,str(error))
    require(v['orientation_valid'],'opposite right-action order required')
    return out(v)

RULES=(Rule('paired-gamma-contour-exact',('PairedGammaContourInput',),'PairedGammaContourCertificate',contour,'T287-contour-v1'),
       Rule('path-algebra-defect-exact',('PathDefectInput',),'PathDefectCertificate',path,'T287-path-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in
      ('apoly/theory287_native.py','apoly/theory287_mellin.py','apoly/theory287_search.py')}}
def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{'PairedGammaContourInput','PathDefectInput'}),
       extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
       extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())
