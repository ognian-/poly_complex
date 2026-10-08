"""Supplied finite character-kernel receiver; no source-record casting."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES,out
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot,_interfaces
from theory265_search import exact
from theory278_native import engine as parent_engine,pins as parent_pins
from theory279_spectral import kernel_packet
from theory257_adjudication import ROOT,file_sha

def character_kernel(values):
    p=values[0];exact(p,('weights','N','matrix','coefficient'))
    require(p['coefficient']=='Z','literal integral coefficients')
    require(type(p['N']) is int and 2<=p['N']<=32,'literal quotient size2..32')
    require(type(p['weights']) is list and len(p['weights'])==3,'three ordered weights')
    require(all(type(x) is int and 1<=x<=6 for x in p['weights']),'literal integer weights1..6')
    a=p['matrix']
    require(type(a) is list and len(a)==2 and all(type(r) is list and len(r)==2 for r in a),'matrix2x2')
    require(all(type(x) is int and -32<=x<=32 for r in a for x in r),'literal entries-32..32')
    require(a[0][0]*a[1][1]-a[0][1]*a[1][0]!=0,'nonsingular torus matrix')
    result=kernel_packet(a,p['N'],p['weights'])
    result.update(analytic_limit_executed=False,source_record_binding=False)
    return out(result)

RULE=Rule('character-kernel-exact',('CharacterKernelInput',),'CharacterKernelCertificate',
          character_kernel,'T279-character-kernel-v1')
INTERFACE=InterfaceSpec(RULE.name,RULE.inputs,RULE.output,(step(RULE.name,slot(0)),))

def pins():
    return {**parent_pins(),**{p:file_sha(ROOT/p) for p in ['apoly/theory279_native.py','apoly/theory279_spectral.py']}}

def engine(given):
    parent=parent_engine([]);pr={r.name for r in PRIMITIVES};pi={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|{'CharacterKernelInput'}),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in pr)+(RULE,),
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in pi)+(INTERFACE,),pins=pins())
