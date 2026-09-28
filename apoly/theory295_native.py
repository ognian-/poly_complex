"""Current guarded lattice and uniform-collision services; no source casts."""
import sympy as s
from theory294_native import inherited_declarations, RULES as OLD_RULES, INTERFACES as OLD_INTERFACES, pins as old_pins, dependency_pins, bounded_rational, wrap
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot
from theory295_circulation import integral_fill
from theory295_mellin import contour_guard
from theory257_adjudication import ROOT,file_sha

def matrix(value):
    if type(value)is not list or not 1<=len(value)<=8 or any(type(r)is not list for r in value):raise ValueError('matrix rows1..8')
    if not 1<=len(value[0])<=8 or any(len(r)!=len(value[0]) for r in value):raise ValueError('rectangular columns1..8')
    return s.Matrix([[bounded_rational(x) for x in row] for row in value])

def lattice_service(value):
    if type(value)is not dict or set(value)!={'boundary_matrix','target','coefficient','receiver'}:raise ValueError('exact integral-image fields')
    if value['coefficient']!='Z' or value['receiver']!='finite-integral-chain-image':raise ValueError('named integral chain receiver')
    D,b=matrix(value['boundary_matrix']),matrix(value['target'])
    answer=integral_fill(D,b)
    return {'schema':'Theory295IntegralImageCertificate-v1','input':value,
      'integral_chain_exists':answer,'rational_chain_exists':D.rank()==D.row_join(b).rank(),
      'native_directed_pasting_inferred':False,'automatic_promotions':0}

def collision_service(value):
    names=('r0','r1','v0','v1','eta','shift')
    if type(value)is not dict or set(value)!=set(names)|{'receiver'}:raise ValueError('exact uniform-contour fields')
    if value['receiver']!='independent-gamma-product-positive-trace':raise ValueError('named Gamma receiver')
    vals=[bounded_rational(value[k]) for k in names]
    r0,r1,v0,v1,eta,d=vals
    if r1<r0 or not contour_guard(r0,v0,v1,eta,d):raise ValueError('compact box or separating contour guard fails')
    return {'schema':'Theory295UniformContourCertificate-v1','input':value,
      'uniform_two_pole_remainder':'C t^(-r-shift), t>=1, |epsilon|<=eta',
      'C_numerically_computed':False,'group_or_tube_cast':False,'automatic_promotions':0}

RULES=(Rule('integral-fold-image-exact',('IntegralFoldImageInput',),'IntegralFoldImageCertificate',wrap(lattice_service),'T295-integral-image-v1'),
 Rule('uniform-gamma-collision-exact',('UniformGammaCollisionInput',),'UniformGammaCollisionCertificate',wrap(collision_service),'T295-uniform-contour-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)
def pins():
    p={**old_pins(),**dependency_pins(['apoly/theory295_native.py','apoly/theory295_live_search_current.py'])}
    for f in ('theory295-circulation.md','theory295-mellin.md'):p[f]=file_sha(ROOT/f)
    return p
def engine(given,*,include_new=True):
    r,i,raw=inherited_declarations();r+=OLD_RULES;i+=OLD_INTERFACES;raw|={x.inputs[0] for x in OLD_RULES}
    if include_new:r+=RULES;i+=INTERFACES;raw|={x.inputs[0] for x in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=r,extra_interfaces=i,pins=pins())
