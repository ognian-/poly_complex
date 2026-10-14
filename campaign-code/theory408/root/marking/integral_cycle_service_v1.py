"""Exact integral divisor-product construction on a declared index-four lattice."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import argparse,json
D=Path(__file__).resolve().parent;ROOT=D.parents[3]
SCHEMA='Theory408IntegralDivisorProductRequest-v1'
MARK='Theory408-primitive-NS18-in-actual-compact22-v1'
DEPENDENCIES_SHA='646c7a4a5326a4c1f97aab19c2f712d39071cfcc50c9673e76a9ce3078c066b8'
def need(ok,why):
    if not ok:raise ValueError(why)
def pairs(values):
    d={}
    for k,v in values:
        need(k not in d,'Duplicate JSON field');d[k]=v
    return d
def rowmul(v,m):return[sum((a*Q(m[i][j])for i,a in enumerate(v)),Q(0))for j in range(len(m[0]))]
def run(req):
    need(type(req)is dict and set(req)=={'schema','source_marking','elliptic_factor','NS_coordinates'},'Exact fields required')
    need(req['schema']==SCHEMA and req['source_marking']==MARK,'Wrong schema or marking')
    factor=req['elliptic_factor'];need(type(factor)is int and factor in[1,2],'Original elliptic factor1 or2 required')
    v=req['NS_coordinates'];need(type(v)is list and len(v)==18,'Eighteen primitive integral NS coordinates required')
    need(all(type(x)is int and abs(x)<=100000 for x in v),'Bounded genuine integers required')
    raw=(D/'integral-service-dependencies-v1.json').read_bytes();need(sha256(raw).hexdigest()==DEPENDENCIES_SHA,'Changed dependency manifest')
    for p in json.loads(raw)['dependencies']:
        b=(ROOT/p['path']).read_bytes();need(len(b)==p['bytes']and sha256(b).hexdigest()==p['sha256'],'Changed dependency '+p['path'])
    c=json.loads((D/'integral-cycle-catalog-v1.json').read_bytes());z=rowmul(v,c['input_to_lattice_basis'])
    if any(x.denominator!=1 for x in z):return dict(schema='Theory408IntegralDivisorProductResponse-v1',status='rejected',reason='Integral Hodge divisor lies outside the currently constructed index4 cycle lattice; remaining C2 x C2 geometric gluing is unresolved.',source_marking=MARK,primitive_NS_coordinates=v,known_cycle_index=4,remaining_lattice_coefficients=list(map(str,z)),automatic_promotions=0)
    coef=rowmul(z,c['basis_to_actual_generators']);need(all(x.denominator==1 for x in coef),'Nonintegral output bug')
    restored=rowmul(coef,[g['NS_coordinates']for g in c['generators']]);need(restored==v,'Exact original class reconstruction failed')
    port=json.loads((ROOT/'campaign-code/theory403/geometry/equation-portfolio-v1.json').read_bytes());cycles=[]
    for a,g in zip(coef,c['generators']):
        if a:cycles.append(dict(cycle_id=g['id']+'-F'+str(factor),coefficient=int(a),coefficient_field=g['coefficient_field'],ambient=port['ambient'],variables=port['variables'],ideal_generators=port['ambient_ideal']+g['ideal_generators']+port['F%d_ideal'%factor],dimension=2,multiplicity=1,saturated=True,prime_components=True))
    cup=sum(a*b for a,b in zip(rowmul(v,c['primitive_NS_Gram']),v));norm=sum(a*b for a,b in zip(rowmul(v,c['positive_metric']),v))
    return dict(schema='Theory408IntegralDivisorProductResponse-v1',status='checked',automatic_promotions=0,source_marking=MARK,elliptic_factor=factor,primitive_NS_coordinates=v,original22=list(map(str,rowmul(v,c['primitive_NS_original22']))),divisor_self_intersection=str(cup),polarized_divisor_norm_squared=str(norm),signed_ideal_cycles=cycles,all_signed_coefficients_integral=True,exact_constructed_class_identity=True,known_cycle_index=4,full_primitive_NS_generated=False,full_integral_Hodge40_generation=False,compatible_family_marking=False,native_composable=False,scope='Fixed a2 K3 times the pinned elliptic product; integral divisor products in the declared index4 NS sublattice. No general or integral Hodge conjecture claim.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:
        raw=Path(a.input).read_bytes();need(len(raw)<=16384,'Input byte bound exceeded')
        req=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('Nonfinite JSON')))
        out=run(req);print(json.dumps(out,sort_keys=True));raise SystemExit(0 if out['status']=='checked'else 2)
    except(ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError,RecursionError)as exc:
        print(json.dumps(dict(status='rejected',reason=str(exc),automatic_promotions=0)));raise SystemExit(2)
