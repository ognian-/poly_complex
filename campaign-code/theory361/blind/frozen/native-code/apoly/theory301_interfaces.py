"""Reviewed literal active-observation and octic block-producer interfaces."""
import theory300_interfaces as old
from theory299_interfaces import fields,rational
from theory299_transport import serial
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory301_metric import inverse,finite_probe
from theory257_adjudication import ROOT,file_sha

def codes(v):
    if type(v)!=list or not 1<=len(v)<=8:raise ValueError('one to eight literal codes required')
    return [rational(x) for x in v]

def matrix(v):
    if type(v)!=list or len(v)!=2 or any(type(r)!=list or len(r)!=2 for r in v):
        raise ValueError('literal two by two matrix required')
    return [[rational(x) for x in r] for r in v]

def active_inverse_service(v):
    fields(v,('epsilon','codes','constant_block','poles'),'addressed-active-mass-triangle-response')
    c=codes(v['codes'])
    if type(v['poles'])!=list or len(v['poles'])!=len(c):raise ValueError('complete distinct-pole list required')
    ps=[]
    for r in v['poles']:
        if type(r)!=dict or set(r)!= {'pole','residue'}:raise ValueError('literal pole/residue pair required')
        ps.append((rational(r['pole']),matrix(r['residue'])))
    result=inverse(rational(v['epsilon']),c,matrix(v['constant_block']),ps)
    return {'schema':'Theory301ActiveInverseCertificate-v1','input':v,'result':serial(result),'automatic_promotions':0}

def active_probe_service(v):
    fields(v,('apices','codes'),'addressed-active-mass-triangle-family')
    c=codes(v['codes'])
    if type(v['apices'])!=list or len(v['apices'])!=len(c) or any(type(r)!=list or len(r)!=2 for r in v['apices']):
        raise ValueError('one literal apex per code required')
    result=finite_probe([(rational(p),rational(h)) for p,h in v['apices']],c)
    return {'schema':'Theory301FiniteProbeCertificate-v1','input':v,'result':serial(result),
            'simulation_given_geometry':True,'automatic_promotions':0}

def octic_blocks_service(v):
    fields(v,('character',),'standard-fermat-octic-even-dimensional')
    a=v['character']
    if type(a)!=list or not 2<=len(a)<=16 or len(a)%2 or any(type(x)!=int for x in a):
        raise ValueError('even length2..16 literal integer character required')
    from theory301_hodge import compile_character
    result=compile_character(tuple(a))
    return {'schema':'Theory301OcticBlocksCertificate-v1','input':v,'result':serial(result),
            'numerical_period_basis_constructed':False,'general_Hodge_claimed':False,'automatic_promotions':0}

RULES=(Rule('active-triangle-response-inverse',('ActiveTriangleResponseInput',),'ActiveTriangleInverseCertificate',wrap(active_inverse_service),'T301-active-inverse-v1'),
 Rule('finite-active-triangle-probes',('ActiveTriangleFamilyInput',),'FiniteActiveProbeCertificate',wrap(active_probe_service),'T301-active-probes-v1'),
 Rule('fermat-octic-block-producer',('EvenOcticCharacterInput',),'EvenOcticBlockProducer',wrap(octic_blocks_service),'T301-octic-blocks-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def pins():
    paths=['apoly/theory301_interfaces.py','apoly/theory301_live_search_current.py',
           'apoly/theory301_metric.py','apoly/theory301_hodge.py']
    return {**old.pins(),**dependency_pins(paths),
            **{p:file_sha(ROOT/p) for p in ('theory301-metric.md','theory301-hodge.md')}}

def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(r for k,r in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(r for k,r in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,
                        extra_interfaces=interfaces,pins=pins())
