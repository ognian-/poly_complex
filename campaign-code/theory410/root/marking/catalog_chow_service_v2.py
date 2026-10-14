"""Bounded equality in the fixed catalog subgroup of CH²; candidate service."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
import json, argparse, sys

ROOT=Path(__file__).resolve().parents[4]
DATA='campaign-code/theory410/root/marking/catalog-Chow-data-v2.json'
DATA_SHA='525629a6f886b81de68d310b6788c62afb01c7ffd69603162840b58b67c5dc4d'
DATA_BYTES=449012
SCHEMA='Theory410CatalogChowEqualityRequest-v1'
RECEIVER='Theory409-fixed-K3-abelian-catalog352-v1'

def need(condition,message):
    if not condition:raise ValueError(message)

def pairs(items):
    out={}
    for k,v in items:
        need(k not in out,'duplicate JSON key: '+k);out[k]=v
    return out

def decode(raw):
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda value:(_ for _ in ()).throw(ValueError('nonfinite JSON')))

def verified_bytes(ref):
    p=Path(ref['path']);need(not p.is_absolute() and '..'not in p.parts,'invalid dependency path')
    f=ROOT/p;need(f.resolve()==f and not f.is_symlink(),'symlinked dependency')
    raw=f.read_bytes();need(len(raw)==ref['bytes']and sha256(raw).hexdigest()==ref['sha256'],'changed dependency: '+str(p))
    return raw

def execute(request):
    need(type(request)is dict and set(request)=={'schema','receiver','left','right'},'exact schema keys required')
    need(request['schema']==SCHEMA and request['receiver']==RECEIVER,'wrong schema or fixed catalog receiver')
    for name in ['left','right']:
        x=request[name];need(type(x)is list and len(x)==352,'exact352 coefficient vector required')
        need(all(type(v)is int and abs(v)<=100000 for v in x),'genuine bounded integer coefficients required')
    # Parse the same immutable data bytes which passed the digest check.
    data_ref=dict(path=DATA,bytes=DATA_BYTES,sha256=DATA_SHA)
    data=decode(verified_bytes(data_ref))
    need(data['receiver']==RECEIVER,'data receiver mismatch')
    for ref in data['input_pins']+[data['proof']]:verified_bytes(ref)
    delta=[a-b for a,b in zip(request['left'],request['right'])]
    residual40=[sum(a*row[k]for a,row in zip(delta,data['generator_Hodge40']))for k in range(40)]
    residual134=[sum(Fraction(residual40[i])*Fraction(data['Hodge40_basis_integral134'][i][k])for i in range(40))for k in range(134)]
    equal=not any(residual40)
    need(equal==(not any(residual134)),'basis injectivity check failed')
    graph_delta=delta[-2:];axis_delta=delta[-4:-2]
    if equal:need(not any(graph_delta+axis_delta),'Chow proof transverse/axis guard failed')
    return dict(schema='Theory410CatalogChowEqualityResponse-v1',status='CHECKED'if equal else'CHECKED-UNEQUAL',automatic_promotions=0,receiver=RECEIVER,equal_in_catalog_Chow=equal,cohomology_residual40=residual40,cohomology_residual134=list(map(str,residual134)),graph_coefficient_difference=graph_delta,fixed_axis_coefficient_difference=axis_delta,generator_order=data['generator_ids'],data=data_ref,proof=data['proof'],authority='Exact bounded coordinate decision plus the separately reviewed fixed-catalog Picard/Kunneth argument; no automatic promotion.',principal_functions_emitted=False,limitations=['Fixed catalog and fixed points only.','Arbitrary homologically trivial CH2, changed varieties/markings and correspondence composition are outside this domain.','General principal functions are proved to exist but not emitted by this checker.'])

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
    try:
        f=Path(args.input);need(not f.is_symlink(),'symlinked request');raw=f.read_bytes();need(len(raw)<=100000,'oversized request')
        result=execute(decode(raw));print(json.dumps(result,sort_keys=True));return 0
    except (ValueError,OSError,KeyError,TypeError)as e:
        print(json.dumps(dict(schema='Theory410CatalogChowEqualityResponse-v1',status='GUARD-REJECTED',automatic_promotions=0,reason=str(e)),sort_keys=True));return 2

if __name__=='__main__':sys.exit(main())
