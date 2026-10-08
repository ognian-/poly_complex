"""Three literal exact interfaces; no geometric source-to-port casts."""
import theory306_interfaces as old
from theory299_interfaces import fields
from theory295_native import wrap, dependency_pins
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory307_characters import certificate as characters, rat
from theory307_projectors import certificate as projectors
from theory307_metric import compose_ports, summary

def metric(v):
    fields(v, ('components','coupling','probes'), 'rational-port-complete-gluing')
    # Only bounded literal data crosses the public receiver boundary.
    def literal(x):
        if type(x) is list:
            if len(x)>24: raise ValueError('list dimension bound')
            return [literal(a) for a in x]
        if type(x) is dict:
            return {k:literal(a) for k,a in x.items()}
        return rat(x)
    parts=literal(v['components']); coupling=literal(v['coupling']); probes=literal(v['probes'])
    answer=summary(compose_ports(parts,coupling,probes))
    return {**answer,'status':'constructed','native_cellular_gluing_claimed':False,
            'scope':'fixed-metric symmetric energy coupling, not equality constraints'}

SPECS=(
 ('rational-sign-projectors','RationalSignProjectorsInput','RationalSignProjectorsCertificate',characters),
 ('one-sided-projector-repair','OneSidedProjectorRepairInput','OneSidedProjectorRepairCertificate',projectors),
 ('port-complete-gluing','PortCompleteGluingInput','PortCompleteGluingCertificate',metric))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T307-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    code=['apoly/theory307_'+k+'.py' for k in ('interfaces','live_search_current','characters','projectors','metric')]
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in ('theory307-prym.md','theory307-metric.md')}}
def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())
