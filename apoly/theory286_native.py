"""Two strict literal receivers, never source-record casts."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory285_native import engine as parent_engine,pins as parent_pins
from theory257_adjudication import ROOT,file_sha
from theory286_mellin import collision
from theory286_search import check_regular_defect

def gamma(values):
    try:v=collision(values[0])
    except ValueError as error:require(False,str(error))
    return out(v)

def regular(values):
    try:v=check_regular_defect(values[0])
    except ValueError as error:require(False,str(error))
    require(v['orientation_valid'],'opposite right-action order required')
    # Constructing a diagnostic never silently promotes its inner partial.
    return out(v)

RULES=(Rule('gamma-collision-residue-exact',('GammaCollisionInput',),'GammaCollisionCertificate',gamma,'T286-gamma-jet-v1'),
       Rule('regular-algebra-defect-exact',('RegularDefectInput',),'RegularDefectCertificate',regular,'T286-regular-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in
      ('apoly/theory286_native.py','apoly/theory286_mellin.py','apoly/theory286_search.py')}}

def engine(given):
    p=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=p.registry.raw_types|{'GammaCollisionInput','RegularDefectInput'}),
       extra_rules=tuple(r for n,r in p._rules.items() if n not in pr)+RULES,
       extra_interfaces=tuple(r for n,r in p._interfaces.items() if n not in pi)+INTERFACES,pins=pins())
