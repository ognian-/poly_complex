"""Literal relation-lattice receiver; convergence is never inferred from metadata."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory265_search import exact
from theory279_native import engine as parent_engine,pins as parent_pins
from theory280_spectral import relation_moment
from theory257_adjudication import ROOT,file_sha

def lattice_moment(values):
    p=values[0];exact(p,('relation_basis','weights','moment_order','coefficient'))
    require(p['coefficient']=='Z','literal integer relation lattice and Laurent coefficients')
    try:r=relation_moment(p['relation_basis'],p['weights'],p['moment_order'])
    except (ValueError,TypeError) as e:require(False,str(e))
    r.update(source_record_binding=False,analytic_limit_executed=False)
    return out(r)

RULE=Rule('relation-lattice-moment-exact',('RelationLatticeMomentInput',),'RelationLatticeMomentCertificate',
          lattice_moment,'T280-relation-lattice-moment-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))

def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in
      ['apoly/theory280_native.py','apoly/theory280_spectral.py']}}

def engine(given):
    parent=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'RelationLatticeMomentInput'}),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in pr)+(RULE,),
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in pi)+(INTERFACE,),pins=pins())
