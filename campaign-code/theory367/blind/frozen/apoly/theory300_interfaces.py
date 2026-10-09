"""Literal native metric constructors and Fermat-only producer routing."""
import theory299_interfaces as old
from theory299_interfaces import fields, rational
from theory299_transport import serial
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory300_metric import singular_stop,response,residue_moments
from theory300_hodge import character,rational_hodge,opposite_pairs,pair_route,exceptional_route,signed_automorphism,unit_orbit
from theory257_adjudication import ROOT,file_sha


def singular_service(v):
    keys=('R','rho','a','b','s');fields(v,keys,'singular-oriented-marked-ruler-stop')
    data=singular_stop(*(rational(v[k]) for k in keys))
    return {'schema':'Theory300SingularCertificate-v1','input':v,'result':serial(data),
      'native_unit_circle_checked':True,'global_constructibility_inferred':False,'automatic_promotions':0}


def response_service(v):
    fields(v,('apices',),'unit-base-independent-triangle-family')
    if type(v['apices'])!=list or not 1<=len(v['apices'])<=8:
        raise ValueError('one to eight apices required')
    if any(type(row)!=list or len(row)!=2 for row in v['apices']):
        raise ValueError('each apex is an exact [p,h] pair')
    data=response([(rational(p),rational(h)) for p,h in v['apices']])
    moments=[residue_moments(a,r) for a,r in data['unsigned_pole_residues'].items()]
    return {'schema':'Theory300ResponseCertificate-v1','input':v,'response':serial(data['response']),
      'pole_moments':serial(moments),'all_individual_geometry_recovered':all(r['individual_geometry_recovered'] for r in moments),
      'unknown_incidence_inverse_claimed':False,'automatic_promotions':0}


def fermat_route_service(v):
    fields(v,('character',),'signed-fermat-octic-fourfold-at-zero')
    if type(v['character'])!=list:raise ValueError('literal character list required')
    alpha=character(tuple(v['character']))
    if not rational_hodge(alpha):raise ValueError('whole rational unit orbit is not Hodge')
    if opposite_pairs(alpha):
        sigma=pair_route(alpha);route='inverse signed permutation after inherited exceptional-centre divisor producer'
    else:
        _,sigma=exceptional_route(alpha);route='signed permutation of actual ABCD complete-intersection cycles'
    return {'schema':'Theory300FermatRouteCertificate-v1','input':v,'permutation':list(sigma),
      'eta_powers':list(signed_automorphism(sigma)),'orbit_rank':len(unit_orbit(alpha)),
      'producer_recipe':route,'numerical_cycle_basis_constructed':False,
      'all_fibre_Hodge_claimed':False,'automatic_promotions':0}


RULES=(Rule('singular-marked-ruler-exact',('SingularMarkedRulerInput',),'SingularMarkedRulerCertificate',wrap(singular_service),'T300-singular-v1'),
 Rule('multi-apex-response-exact',('MultiApexResponseInput',),'MultiApexResponseCertificate',wrap(response_service),'T300-response-v1'),
 Rule('fermat-octic-producer-route',('FermatOcticCharacterInput',),'FermatOcticProducerRoute',wrap(fermat_route_service),'T300-fermat-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)


def pins():
    return {**old.pins(),**dependency_pins(['apoly/theory300_interfaces.py','apoly/theory300_live_search_current.py',
      'apoly/theory300_metric.py','apoly/theory300_hodge.py']),
      **{p:file_sha(ROOT/p) for p in ['theory300-metric.md','theory300-hodge.md']}}


def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(r for k,r in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(r for k,r in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,
      extra_interfaces=interfaces,pins=pins())
