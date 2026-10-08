"""Seven explicit literal receivers. No historical record is silently cast."""
import theory305_interfaces as old
from theory299_interfaces import fields
from theory295_native import wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory257_adjudication import ROOT,file_sha
from theory306_deformation import construct as deformation,serial
from theory306_module import construct as module
from theory306_construction import construct as construction
from theory306_native import construct as rational
from theory306_ordered import construct as ordered
from theory306_metric import certify_witness
from theory306_refinement import minimal_observed
from theory304_native import _rational
from theory304_metric import _literal as noisy_literal
import sympy as s

def service(value,keys,receiver,fn):
    fields(value,keys,receiver)
    return fn({k:value[k] for k in keys})
def deformation_service(v):return service(v,('R','rho','a','b','point','direction'),'native-marked-ruler-deformation',deformation)
def module_service(v):return service(v,('matrix_size','projection_rank'),'finite-matrix-module-deformation',module)
def construction_service(v):return service(v,('R','rho','a','b','midpoint','allowed'),'singular-marked-ruler-permitted-operations',construction)
def rational_service(v):return service(v,('precision','terms'),'native-separate-rational-Ore-jet',rational)
def ordered_service(v):return service(v,('elements','scales'),'ordered-Heisenberg-swap',ordered)
def witness_service(v):
    keys=('epsilon','codes','samples','geometry');fields(v,keys,'shared-noisy-native-triangle-witness')
    codes,source,geometry=v['codes'],v['samples'],v['geometry']
    if type(codes) is not list or not 1<=len(codes)<=2:
        raise ValueError('one or two literal addressed codes required')
    if type(source) is not list or len(source)!=2*len(codes):
        raise ValueError('exactly 2m literal sample records required')
    if (type(geometry) is not list or len(geometry)!=len(codes)
            or any(type(row) is not list or len(row)!=2 for row in geometry)):
        raise ValueError('one literal position/height pair per address required')
    epsilon=noisy_literal(v['epsilon']);codes=[noisy_literal(c) for c in codes]
    geometry=[[noisy_literal(x) for x in row] for row in geometry]
    samples=[]
    for row in source:
        if type(row) is not dict or set(row)!={'z','response','entry_error'}:
            raise ValueError('exact z/response/entry_error sample fields required')
        R=row['response']
        if type(R) is not list or len(R)!=2 or any(type(r) is not list or len(r)!=2 for r in R):
            raise ValueError('literal 2x2 response matrix required')
        samples.append({'z':noisy_literal(row['z']),'entry_error':noisy_literal(row['entry_error']),
                        'response':[[noisy_literal(x) for x in r] for r in R]})
    return certify_witness(epsilon=epsilon,codes=codes,samples=samples,geometry=geometry)
def pencil_service(v):
    fields(v,('K','G','C'),'rational-dual-load-observed-pencil')
    matrices=[]
    for k in ('K','G','C'):
        a=v[k]
        if type(a)!=list or not 1<=len(a)<=24 or any(type(r)!=list or not 1<=len(r)<=24 for r in a):raise ValueError('bounded rectangular literal matrices')
        if len({len(r) for r in a})!=1:raise ValueError('rectangular matrix required')
        matrices.append(s.Matrix([[_rational(x) for x in r] for r in a]))
    data=minimal_observed(*matrices)
    return {'schema':'Theory306ObservedPencilCertificate-v1','data':serial(data),
      'observer':'dual load C','native_cellular_reduction_claimed':False,'automatic_promotions':0}

SPECS=(
 ('marked-ruler-deformation','MarkedRulerDeformationInput','MarkedRulerDeformationCertificate',deformation_service),
 ('finite-module-deformation','FiniteModuleDeformationInput','FiniteModuleDeformationCertificate',module_service),
 ('permitted-singular-construction','PermittedSingularConstructionInput','PermittedSingularConstructionCertificate',construction_service),
 ('separate-rational-Ore-jet','SeparateRationalOreInput','SeparateRationalOreCertificate',rational_service),
 ('ordered-Heisenberg-swap','OrderedHeisenbergSwapInput','OrderedHeisenbergSwapCertificate',ordered_service),
 ('shared-noisy-witness','SharedNoisyWitnessInput','SharedNoisyWitnessCertificate',witness_service),
 ('minimal-observed-pencil','MinimalObservedPencilInput','MinimalObservedPencilCertificate',pencil_service))
RULES=tuple(Rule(name,(ins,),out,wrap(fn),'T306-'+name+'-v1') for name,ins,out,fn in SPECS)
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    code=['apoly/theory306_interfaces.py','apoly/theory306_live_search_current.py']
    code += [f'apoly/theory306_{k}.py' for k in ('native','ordered','metric','refinement','deformation','construction','module')]
    docs=[f'theory306-{k}.md' for k in ('native','ordered','metric','refinement','deformation','construction','module')]
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in docs}}
def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(v for k,v in inherited._rules.items() if k not in base._rules)
    interfaces=tuple(v for k,v in inherited._interfaces.items() if k not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,extra_interfaces=interfaces,pins=pins())
