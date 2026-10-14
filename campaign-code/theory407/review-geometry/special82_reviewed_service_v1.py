#!/usr/bin/env python3
"""Reviewed file-input adapter retaining the complete normalized geometry.

Request: {"receiver":"special-a1over3-normalized82","coordinates":[82
bounded exact rational strings]}.  This is not the original134 receiver.
"""
from pathlib import Path
import argparse
import hashlib
import importlib.util
import json

D=Path(__file__).resolve().parent
G=D.parent/'geometry'
PINS={'special82_service_v1.py': '1015b88564b4705352c4de47d6ba43f2888c52ed3fc2e0bcb1e0861243066bf1', 'special82-products-output-v1.json': '059de0d384421925700b9c99eef8e9ddeb3ac1bf37be6e6161254996537f01b0'}

def run_file(path):
    raw=Path(path).read_bytes()
    if len(raw)>65536: raise ValueError('Input byte bound exceeded')
    for name,digest in PINS.items():
        if hashlib.sha256((G/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('Changed reviewed dependency: '+name)
    spec=importlib.util.spec_from_file_location('reviewed_special82',G/'special82_service_v1.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    req=json.loads(raw,object_pairs_hook=module.unique,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
    result=module.evaluate(req)
    data=json.loads((G/'special82-products-output-v1.json').read_bytes())
    result.update(schema='Theory407ReviewedSpecial82Response-v1',
        ambient='P(1,1,1,3) x P2 x P2',
        variable_blocks=[['r','s','u','v'],['x1','y1','z1'],['x2','y2','z2']],
        projective_weights=[[1,1,1,3],[1,1,1],[1,1,1]],
        ambient_equations=data['ambient_equations'],
        coefficient_field={'symbols':['zeta12','b','zeta3'],
            'relations':['zeta12^4-zeta12^2+1','b^3-2*zeta12^3','zeta3-zeta12^4'],
            'embedding':'zeta12=exp(pi*i/6); b=positive real cube root(2) times exp(pi*i/6); zeta3=exp(2*pi*i/3)',
            'receiver_guard':'This declares the normalized special82 equations. It supplies no inverse-scaling comparison with the original134 or relative18 marking.'},
        dependency_pins=PINS,
        equation_convention='Each displayed cycle ideal is taken together with all ambient equations and saturated in the product irrelevant ideal.',
        native_composable=False,
        automatic_promotions=0)
    for term in result['signed_cycle_terms']:
        term['cycle']['ideal_in_product_coordinate_ring']=[s.replace('−','-') for s in term['cycle']['ideal_in_product_coordinate_ring']]
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    try:
        result=run_file(args.input)
        print(json.dumps(result,sort_keys=True));raise SystemExit(0)
    except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,RecursionError) as exc:
        print(json.dumps({'status':'rejected','reason':str(exc),'automatic_promotions':0}));raise SystemExit(2)
