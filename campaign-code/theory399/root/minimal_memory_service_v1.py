"""Strict bounded checked instance for the literal Work2 puncture graph."""
import argparse, hashlib, json, sys
from pathlib import Path
from sage.all import QQ, matrix
from minimal_memory_probe_v1 import certificate, ROOT

SCHEMA='Theory399Work2MinimalMemoryRequest-v1'

def fail(reason):
    print(json.dumps(dict(status='guard-rejected',reason=str(reason),automatic_promotions=0)))
    return 2

def pairs_hook(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError('duplicate JSON key')
        out[k]=v
    return out

def run(obj):
    if not isinstance(obj,dict) or set(obj)!={'schema','merged_clusters','resolvent_parameters'}:
        raise ValueError('exact request fields required')
    if obj['schema']!=SCHEMA: raise ValueError('wrong schema')
    clusters=obj['merged_clusters'];zs=obj['resolvent_parameters']
    if not isinstance(clusters,list) or not 1<=len(clusters)<=6:
        raise ValueError('one to six merged clusters required')
    seen=set();hidden=0
    for group in clusters:
        if not isinstance(group,list) or not 2<=len(group)<=7:
            raise ValueError('cluster size outside2..7')
        if any(type(x) is not int or not 0<=x<81 for x in group):
            raise ValueError('literal vertex integers0..80 required')
        if sorted(group)!=group or len(set(group))!=len(group):
            raise ValueError('cluster must be strictly increasing')
        if seen.intersection(group): raise ValueError('clusters overlap')
        seen.update(group);hidden+=len(group)-1
    if hidden>6: raise ValueError('hidden dimension exceeds bounded checker6')
    if not isinstance(zs,list) or not 1<=len(zs)<=3 or any(type(z) is not int or not 1<=z<=9 for z in zs):
        raise ValueError('one to three integer resolvent parameters1..9 required')
    if len(set(zs))!=len(zs):raise ValueError('duplicate resolvent parameter')
    source=ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json'
    pin=json.loads((ROOT/'campaign-code/theory399/root/minimal-memory-output-v1.json').read_text())['inputs'][1]
    raw=source.read_bytes()
    if len(raw)!=pin['bytes'] or hashlib.sha256(raw).hexdigest()!=pin['sha256']:
        raise ValueError('frozen actual graph changed')
    L=matrix(QQ,json.loads(raw)['boundary_capacitance'])
    groups=clusters+[[i] for i in range(81) if i not in seen]
    answer=certificate(L,groups,tuple(QQ(z) for z in zs))
    answer.update(schema='Theory399Work2MinimalMemoryResponse-v1',status='checked-instance',
                  source=pin,automatic_promotions=0,native_composable=False,
                  authority='exact rational finite linear-system certificate',
                  guards=['Literal scalar puncture graph, not original RDIC generator',
                          'Minimal among finite linear time-invariant realizations',
                          'Retained rational Gram and initial detail required',
                          'Integral index applies to this chosen average/detail splitting',
                          'No original chain/cup, physical-clock or Gamma identification'])
    return answer

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input');args=parser.parse_args()
    try:
        if args.input:
            with Path(args.input).open('rb') as stream:
                raw=stream.read(65537)
        else:
            raw=sys.stdin.buffer.read(65537)
        if len(raw)>65536: raise ValueError('request exceeds64KiB')
        obj=json.loads(raw,object_pairs_hook=pairs_hook,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite number')))
        result=run(obj)
    except (ValueError,TypeError,KeyError,UnicodeError,OSError,RecursionError) as error:
        return fail(error)
    print(json.dumps(result,sort_keys=True));return 0

if __name__=='__main__':sys.exit(main())
