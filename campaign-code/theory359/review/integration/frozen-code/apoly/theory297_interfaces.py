"""Supplied rational incidence constructors; no inferred native bindings."""
import theory296_native as old
from theory295_native import matrix,wrap,dependency_pins
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory297_rdic import incidence,chain_residual,serialize
from theory257_adjudication import ROOT,file_sha

def cycle_service(value):
    if type(value)is not dict or set(value)!={'basis_coefficients','coefficient','receiver'}:
        raise ValueError('exact integral-cycle fields required')
    if value['coefficient']!='Z' or value['receiver']!='Fermat-octic-saturated-8ABCD':
        raise ValueError('named Fermat integral four-lattice only')
    v=value['basis_coefficients']
    if type(v)is not list or len(v)!=4 or any(type(x)is not int or abs(x)>32 for x in v):
        raise ValueError('four literal integers of absolute value at most32')
    terms=[]
    for weight,(q,c) in zip(v,[(0,0),(1,0),(0,1),(1,1)]):
        if not weight:continue
        for tau,indices,sign in [(0,(0,1,4,5),1),(1,(2,3,6,7),-1)]:
            for r in indices:
                terms.append({'integer_multiplicity':sign*weight,'orbit_index':r,
                  'inverse_image_substitution':{'x0':f'zeta8^{c}*x0','x2':f'zeta8^{2*tau+q}*x2'},
                  'base_scheme_equations':[f'x2^2-a*zeta8^{r}*x0*x3',
                     f'x5^2-a*zeta8^{(-r)%8}*x1*x4',
                     f'x0^4+({(-1)**r})*x3^4+zeta8^2*(({(-1)**r})*x4^4+x1^4)']})
    return {'schema':'Theory297IntegralCycleAssembly-v1','input':value,'signed_scheme_terms':terms,
      'parameters':'zeta8=exp(pi*i/4); a^2=zeta8+zeta8^3; inherited marked choice of a',
      'actual_ABCD_Betti_coordinates':[8*x for x in v],
      'cycle_class_not_Chow_equality':True,'receiver_equations':'x0^8+x1^8+x3^8+x4^8-x2^8-x5^8=0 in P5(C)',
      'scheme_admissibility_authority':'theory297-geometry.md and inherited CI regular-sequence proof; not recomputed per request',
      'arbitrary_hodge_membership_inferred':False,'automatic_promotions':0}

def projection_service(value):
    if type(value)is not dict or set(value)!={'projection','blocks','coefficient','receiver'}:
        raise ValueError('exact projection,blocks,coefficient,receiver fields')
    if value['coefficient']!='Q' or value['receiver']!='finite-rational-projection-incidence':
        raise ValueError('finite rational incidence receiver; no trace-rank cast')
    if type(value['blocks'])is not list or not 1<=len(value['blocks'])<=8:
        raise ValueError('one to eight blocks')
    result=incidence(matrix(value['projection']),[matrix(t) for t in value['blocks']])
    return {'schema':'Theory297ProjectionCertificate-v1','input':value,'result':serialize(result),
      'module_trace_rank_inferred':False,'native_multiplication_inferred':False,'automatic_promotions':0}

def chain_service(value):
    names=('d1','d2','w0','w1','w2')
    if type(value)is not dict or set(value)!=set(names)|{'coefficient','receiver'}:
        raise ValueError('exact chain and coisometry fields')
    if value['coefficient']!='Q' or value['receiver']!='finite-rational-chain-coisometry':
        raise ValueError('finite rational chain receiver required')
    r=chain_residual(*(matrix(value[k]) for k in names))
    return {'schema':'Theory297ChainLeakageCertificate-v1','input':value,
      'boundary_square_residual':serialize(r),'compressed_boundary_squares_to_zero':r.is_zero_matrix,
      'native_filler_inferred':False,'automatic_promotions':0}

RULES=(Rule('projection-incidence-exact',('ProjectionIncidenceInput',),'ProjectionIncidenceCertificate',wrap(projection_service),'T297-projection-v1'),
       Rule('chain-coisometry-leakage-exact',('ChainCoisometryInput',),'ChainCoisometryCertificate',wrap(chain_service),'T297-leakage-v1'),
       Rule('octic-integral-scheme-assembly-exact',('OcticIntegralSchemeInput',),'OcticIntegralSchemeCertificate',wrap(cycle_service),'T297-integral-scheme-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**old.pins(),**dependency_pins(['apoly/theory297_interfaces.py','apoly/theory297_live_search_current.py']),
            **{p:file_sha(ROOT/p) for p in ('theory297-rdic.md','theory297-geometry.md')}}
def engine(given,*,include_new=True):
    r,i,raw=old.old.inherited_declarations()
    for rs,ins in ((old.old.OLD_RULES,old.old.OLD_INTERFACES),(old.old.RULES,old.old.INTERFACES),(old.RULES,old.INTERFACES)):
        r+=rs;i+=ins;raw|={x.inputs[0] for x in rs}
    if include_new:r+=RULES;i+=INTERFACES;raw|={x.inputs[0] for x in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=r,extra_interfaces=i,pins=pins())
