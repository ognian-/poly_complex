"""Reviewed supplied-input constructors, never source-to-port promotion."""
import theory295_native as old
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory296_integral import lattice_test
from theory296_circulation import unit_cancel
from theory257_adjudication import ROOT,file_sha

def marked_lattice_service(value):
    if type(value)is not dict or set(value)!={'coordinates','coefficient','receiver'}:
        raise ValueError('exact marked-coordinate fields required')
    if value['coefficient']!='Q' or value['receiver']!='octic-Fermat-Theory293-ABCD-Betti':
        raise ValueError('actual marked rational Betti four-space required')
    v=value['coordinates']
    if type(v)is not list or len(v)!=4:raise ValueError('four coordinates required')
    result=lattice_test([old.bounded_rational(x) for x in v])
    return {'schema':'Theory296MarkedLatticeCertificate-v1','input':value,
      'integral':result['integral_pairings'],
      'saturated_basis_coordinates':list(map(str,result['basis_8A_8B_8C_8D_coordinates'])),
      'integral_Chow_representative_constructed':False,'automatic_promotions':0}

def cancellation_service(value):
    if type(value)is not dict or set(value)!={'boundary_matrix','coefficient','receiver'}:
        raise ValueError('exact cancellation input fields required')
    if value['coefficient']!='Z' or value['receiver']!='finite-free-chain-unit-pivot':
        raise ValueError('integral chain receiver required; not native directed filling')
    D=old.matrix(value['boundary_matrix']);result=unit_cancel(D)
    return {'schema':'Theory296UnitCancellationCertificate-v1','input':value,
      'maps':{k:[[str(x) for x in row] for row in A.tolist()] for k,A in result.items()},
      'native_directed_filler':False,'metric_pair_discardable':False,'automatic_promotions':0}

RULES=(Rule('marked-octic-lattice-exact',('MarkedOcticLatticeInput',),'MarkedOcticLatticeCertificate',old.wrap(marked_lattice_service),'T296-marked-lattice-v1'),
 Rule('integral-unit-cancellation-exact',('IntegralUnitCancellationInput',),'IntegralUnitCancellationCertificate',old.wrap(cancellation_service),'T296-unit-cancellation-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    return {**old.pins(),**old.dependency_pins(['apoly/theory296_native.py','apoly/theory296_live_search_current.py']),
      **{p:file_sha(ROOT/p) for p in ('theory296-integral.md','theory296-circulation.md')}}
def engine(given,*,include_new=True):
    r,i,raw=old.inherited_declarations()
    for rules,interfaces in ((old.OLD_RULES,old.OLD_INTERFACES),(old.RULES,old.INTERFACES)):
        r+=rules;i+=interfaces;raw|={x.inputs[0] for x in rules}
    if include_new:r+=RULES;i+=INTERFACES;raw|={x.inputs[0] for x in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=r,extra_interfaces=i,pins=pins())
