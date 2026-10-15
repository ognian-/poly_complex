#!/usr/bin/env python3
"""Strict JSON stdin or --input FILE service; errors exit2 with typed JSON."""
import argparse,json,sys
from witt_fvr_v1 import evaluate

def no_duplicates(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError('duplicate JSON key: '+k)
        d[k]=v
    return d

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input');a=parser.parse_args()
    try:
        text=open(a.input).read()if a.input else sys.stdin.read(1048577)
        if len(text)>1048576:raise ValueError('input exceeds1MiB')
        req=json.loads(text,object_pairs_hook=no_duplicates,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite JSON number')))
        ans=evaluate(req);print(json.dumps(ans,sort_keys=True));return 0
    except (ValueError,TypeError,KeyError,OSError)as ex:
        print(json.dumps(dict(schema='Theory416WittFVRResponse-v1',status='REJECT',reason=str(ex),automatic_promotions=0)));return 2
if __name__=='__main__':sys.exit(main())
