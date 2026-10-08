"""Supplied rational metric/stop/gauge receivers. Historical records are not inputs."""
import sympy as S
import theory298_interfaces as old
from theory295_native import matrix,bounded_rational,wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory299_transport import glue,schur,serial
from theory299_metric import collision_packet
from theory257_adjudication import ROOT,file_sha

def fields(v,keys,receiver):
    if type(v)!=dict or set(v)!=set(keys)|{'coefficient','receiver'}:
        raise ValueError('exact supplied field set required')
    if v['coefficient']!='Q' or v['receiver']!=receiver:raise ValueError('wrong coefficient or native receiver')

def rational(v):
    q=bounded_rational(v)
    if abs(q.numerator)>1000000 or q.denominator>1000000:raise ValueError('rational magnitude bounds')
    return S.Rational(q.numerator,q.denominator)

def stop_service(v):
    keys=('R','rho','a','b','s');fields(v,keys,'oriented-marked-ruler-stop')
    data=collision_packet(*(rational(v[k]) for k in keys))
    return {'schema':'Theory299StopCertificate-v1','input':v,'result':serial(data),
      'global_constructibility_inferred':False,'finite_motion_inferred':False,'automatic_promotions':0}

def triangle_service(v):
    keys=('p','h','q','k');fields(v,keys,'two-euclidean-triangles-unit-interface')
    p,h,q,k=(rational(v[x]) for x in keys);L=glue(p,h,q,k)
    return {'schema':'Theory299TriangleCertificate-v1','input':v,
      'full_energy':serial(L),'interface_energy':serial(schur(L,[0,1])),
      'retained_fibre_data':{'vertical':[str(1/(2*h)),str(1/(2*k))],
        'interpolation':[[str(1-p),str(p)],[str(1-q),str(q)]]},
      'arbitrary_native_complex_inferred':False,'automatic_promotions':0}

def gauge_service(v):
    fields(v,('blocks',),'finite-square-coefficient-frame')
    if type(v['blocks'])!=list or not 1<=len(v['blocks'])<=8:raise ValueError('one to eight blocks required')
    cs=[matrix(c) for c in v['blocks']];n=cs[0].rows
    if any(c.shape!=(n,n) for c in cs):raise ValueError('same square shape required')
    if sum((c.T*c for c in cs),S.zeros(n))!=S.eye(n):raise ValueError('left Parseval mass must be identity')
    scalar=lambda a:a==a[0,0]*S.eye(n)
    pairs=[[scalar(c*d.T) for d in cs] for c in cs]
    return {'schema':'Theory299GaugeCertificate-v1','input':v,
      'pair_products_scalar':pairs,'full_conjugation_image_invariant':all(all(row) for row in pairs),
      'original_conjugation_equivariant':all(scalar(c) for c in cs),
      'full_kahler_conjecture_inferred':False,'automatic_promotions':0}

RULES=(Rule('marked-ruler-stop-exact',('MarkedRulerStopInput',),'MarkedRulerStopCertificate',wrap(stop_service),'T299-stop-v1'),
 Rule('metric-triangle-gluing-exact',('MetricTriangleGluingInput',),'MetricTriangleGluingCertificate',wrap(triangle_service),'T299-triangle-v1'),
 Rule('full-gauge-image-exact',('FullGaugeImageInput',),'FullGaugeImageCertificate',wrap(gauge_service),'T299-gauge-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def pins():
    return {**old.pins(),**dependency_pins(['apoly/theory299_interfaces.py','apoly/theory299_live_search_current.py',
      'apoly/theory299_metric.py','apoly/theory299_transport.py']),
      **{p:file_sha(ROOT/p) for p in ['theory299-metric.md','theory299-transport.md']}}

def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(r for k,r in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(r for k,r in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,
      extra_interfaces=interfaces,pins=pins())
