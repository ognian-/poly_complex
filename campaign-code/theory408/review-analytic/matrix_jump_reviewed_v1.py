"""Bounded reviewed CLI for the literal Theory408 M81 generator.

Checks the candidate implementation digest before importing its executable code;
that implementation separately checks the literal original L81 data digest.
"""
from pathlib import Path
import hashlib, importlib.util, json, sys
ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/'campaign-code/theory408/analytic/matrix_jump_v1.py'
SHA='1ef8a69f92907b84e02f616586b2941a1528544b6c3628521f493ec0cb6bded7'
MAX_BYTES=524288

def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise ValueError('duplicate JSON key')
        d[k]=v
    return d

def reject_constant(v): raise ValueError('nonfinite JSON constant')

def parse(raw):
    if len(raw)>MAX_BYTES: raise ValueError('request exceeds 512 KiB')
    return json.loads(raw,object_pairs_hook=unique,parse_constant=reject_constant)

def check(req):
    raw=SOURCE.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SHA: raise ValueError('candidate executable digest mismatch before import')
    spec=importlib.util.spec_from_file_location('theory408_reviewed_candidate',SOURCE)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    out=module.check(req)
    out['reviewed_runtime_guard']='512 KiB; reject duplicate and nonfinite JSON; candidate and original matrix digests pinned before use'
    return out

if __name__=='__main__':
    try:
        if len(sys.argv)!=3 or sys.argv[1]!='--input':raise ValueError('usage: matrix_jump_reviewed_v1.py --input request.json')
        with Path(sys.argv[2]).open('rb') as f: req=parse(f.read(MAX_BYTES+1))
        out=check(req)
    except (ValueError,TypeError,OSError,UnicodeError,RecursionError) as e:
        out={'schema':'Theory408MatrixJumpResponse-v1','status':'rejected','guard':str(e),'automatic_promotions':0}
    print(json.dumps(out,indent=2))
    raise SystemExit(0 if out['status']=='checked-instance' else 2)
