"""Actual original K tensor W inputs to the existing signed ideal constructor."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import argparse
import importlib.util
import json
import re

D=Path(__file__).resolve().parent
ROOT=D.parents[3]
PINS_FILE=D/'tensor-service-dependencies-v2.json'
PINS_DIGEST='259dcaaa876d697266999e0f2996ac43d52ad1cfe45f8523e7d7ca9183636423'
SOURCE_MARK='Theory396-ordered-integral-complement-K-positive-Pham'
TARGET_MARK='Theory405-Legendre-Eplus-negative-Eomega-beta-minus-alpha-v1'

def need(ok,message):
    if not ok:raise ValueError(message)
def pairs(items):
    out={}
    for k,v in items:
        need(k not in out,'duplicate JSON key');out[k]=v
    return out
def rat(v):
    need(type(v) in (str,int),'exact rational required')
    s=str(v)
    need(len(s)<=48 and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',s),'bounded exact rational required')
    q=F(s);need(abs(q.numerator)<=10**12 and q.denominator<=10**12,'rational bound exceeded')
    return q
def transpose(M):return list(map(list,zip(*M)))
def multiply(A,B):
    Bt=transpose(B)
    return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in Bt] for row in A]
def verify():
    raw=PINS_FILE.read_bytes();need(sha256(raw).hexdigest()==PINS_DIGEST,'dependency manifest changed')
    pins=json.loads(raw)
    for row in pins['dependencies']:
        b=(ROOT/row['path']).read_bytes()
        need(len(b)==row['bytes'] and sha256(b).hexdigest()==row['sha256'],'constructor dependency changed: '+row['path'])
    return pins
def run(q):
    need(type(q)is dict and set(q)=={'schema','source_marking','target_marking','tensor'},'exact request keys required')
    need(q['schema']=='Theory405OriginalTensorIdealRequest-v1','wrong schema')
    need(q['source_marking']==SOURCE_MARK and q['target_marking']==TARGET_MARK,'wrong original or target marking')
    raw=q['tensor'];need(type(raw)is list and len(raw)==16 and all(type(r)is list and len(r)==4 for r in raw),'16-by4 exact tensor required')
    B=[[rat(v) for v in row] for row in raw]
    pins=verify();data=json.loads((D/'decomposition-data-v2.json').read_bytes())
    Pi=[[F(v) for v in row] for row in data['transcendental_projector']]
    C=[[F(v) for v in row] for row in data['C']]
    PB=multiply(Pi,B)
    residual=[[b-p for b,p in zip(row,prow)] for row,prow in zip(B,PB)]
    if any(v for row in residual for v in row):
        return dict(status='rejected',reason='Nonzero algebraic-source tensor has no rational Hodge target in this W.',
                    algebraic_source_residual=[[str(v) for v in row] for row in residual],automatic_promotions=0)
    S=[[F(v) for v in row] for row in [[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]]]
    E=[[v/12 for v in row] for row in multiply(transpose(multiply(C,B)),S)]
    geometric=dict(schema='Theory404MarkedHodgeInput-v1',marking='rho18-S-times-Eplus-Eomega-Ctransport-diagonal-positive-v1',
                   coordinates=['0']*118+[str(v) for row in E for v in row])
    path=ROOT/'campaign-code/theory404/review-geometry/reconstruction_service_v3.py'
    spec=importlib.util.spec_from_file_location('theory405_frozen_full40',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    out=module.run(geometric)
    if out['status']!='checked':
        return dict(status='rejected',reason='Original transverse tensor is outside the two-dimensional rational Hodge map space.',
                    geometric_endomorphism=[[str(v) for v in row] for row in E],constructor_residual=out,automatic_promotions=0)
    a,b=map(F,out['complete40_basis_coefficients'][-2:])
    Sigma=[[F(v) for v in row] for row in [[0,-1,0,0],[1,-1,0,0],[0,0,0,-1],[0,0,1,-1]]]
    accepted=[[a*int(i==j)+b*Sigma[i][j] for j in range(4)] for i in range(4)]
    Ct=[[F(v) for v in row] for row in data['C_transpose']]
    rebuilt=multiply(multiply(Ct,S),transpose(accepted))
    original_residual=[[x-y for x,y in zip(row,r2)] for row,r2 in zip(B,rebuilt)]
    need(not any(v for row in original_residual for v in row),'original tensor class residual is nonzero')
    return dict(schema='Theory405OriginalTensorIdealResponse-v2',status='checked',automatic_promotions=0,
                source_marking=SOURCE_MARK,target_marking=TARGET_MARK,
                adapter_scope='Actual original K_Q tensor W_Q,64 coordinates; its rational Hodge subspace has dimension2.',
                original_Betti_input_adapter=True,full_original_H4_adapter=False,
                geometric_endomorphism=[[str(v) for v in row] for row in E],
                full_original_tensor_residual_zero=True,
                original_tensor_class_residual=[[str(v) for v in row] for row in original_residual],
                signed_ideal_cycles=out['signed_ideal_cycles'],projective_ideal_output_complete=True,
                geometric_constructor_response=out,dependency_manifest_digest=PINS_DIGEST,
                ordered_named_divisor_coordinates=False,native_composable=False,
                authority='Exact original coordinate comparison composed with the pinned reviewed signed projective ideal constructor; written/checked authority, no new general Hodge theorem.')

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    try:
        raw=Path(args.input).read_bytes();need(len(raw)<=32768,'request too large')
        q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON number')))
        out=run(q);print(json.dumps(out,sort_keys=True));raise SystemExit(0 if out['status']=='checked' else 2)
    except (ValueError,TypeError,KeyError,OverflowError,ZeroDivisionError) as error:
        print(json.dumps(dict(status='rejected',reason=str(error),automatic_promotions=0)));raise SystemExit(2)
