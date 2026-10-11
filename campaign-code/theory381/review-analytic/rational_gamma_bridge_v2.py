"""Reviewed bounded CLI around the sealed Theory381 conditional Gamma bridge constructor.
The author and upstream arithmetic files are frozen dependencies. This wrapper
adds transport guards, not mathematical or native-construction authority.
"""
from pathlib import Path
import argparse, hashlib, json, runpy
ROOT=Path(__file__).resolve().parents[3]
PINS=[('campaign-code/theory381/analytic/rational_gamma_bridge_v1.py', 'b66550327be8cfc2aecb2e2618d6dfc706124dcb44c4fe9e7a965881d95c2c0e'), ('campaign-code/theory380/review-analytic/gamma_fixed_bits_v2.py', '52ecd7ebea8eeba5dbbc64e3cfd7650a0ce7e9641b0edcc17b4022650b8c1c45')]
SCHEMA='Theory381RationalGammaBridgeOutput-v1'

def strict_object(items):
    out={}
    for k,v in items:
        if k in out: raise ValueError('duplicate JSON key: '+k)
        out[k]=v
    return out

def bounded_int(s):
    if len(s)>156: raise ValueError('JSON integer representation bound')
    return int(s)

def forbidden_number(s):
    raise ValueError('JSON floats and nonfinite constants are not admitted; use rational literals')

def run(d):
    for relative,digest in PINS:
        if hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()!=digest:
            raise RuntimeError('pinned dependency digest mismatch: '+relative)
    result=runpy.run_path(str(ROOT/PINS[0][0]))['run'](d)
    result['reviewed_transport']='bounded strict JSON; duplicate keys rejected; frozen constructor dependencies'
    result['reviewed_authority_boundary']='separately callable checked arithmetic; no native composition or automatic promotion'
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
    try:
        with Path(args.input).open('rb') as f: raw=f.read(100001)
        if len(raw)>100000: raise ValueError('input byte bound')
        d=json.loads(raw.decode('utf-8'),object_pairs_hook=strict_object,parse_int=bounded_int,parse_float=forbidden_number,parse_constant=forbidden_number)
        result=run(d)
    except (ValueError,KeyError,TypeError,ZeroDivisionError,RecursionError) as e:
        print(json.dumps({'schema':SCHEMA,'status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
    except (OSError,RuntimeError) as e:
        print(json.dumps({'schema':SCHEMA,'status':'execution-error','reason':str(e),'automatic_promotions':0}));raise SystemExit(3)
    print(json.dumps(result,indent=2))
