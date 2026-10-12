"""Local typed composition: integral cancellation -> quotient Gram -> profile.

This composes the two bounded checkers. It is not a global Source evaluator
port, and basis vectors in a chain space are not geometric vertices.
"""
from hashlib import sha256
from pathlib import Path
import argparse
import json
import signal
from chain_metric_service_v1 import cancellation
from metric_profile_service_v1 import profile, need, no_duplicates

def compose(z):
    need(type(z) is dict and set(z)=={'schema','chain','simplices'},'exact composition fields')
    need(z['schema']=='UnitChainMetricProfileInput-v1','UnitChainMetricProfileInput-v1 required')
    result=cancellation(z['chain'])
    d=len(result['remaining_indices'])
    need(1<=d<=31,'quotient dimension1..31 for origin-plus-basis profile')
    points=[[0]*d]+[[int(i==j) for j in range(d)] for i in range(d)]
    next_input=dict(schema='ExactMetricPointsInput-v1',points=points,
        metric=dict(kind='matrix',matrix=result['metric']),simplices=z['simplices'])
    metric=profile(next_input)
    return dict(schema='UnitChainMetricProfileResult-v1',status='checked',automatic_promotions=0,
      local_checked_composition=True,native_composable=False,native_source_port=False,
      transitions=[dict(input='IntegralUnitChainMetricInput-v1',output='IntegralUnitChainMetricResult-v1',guard='integral unit, square-zero boundary, graded positive metric'),
       dict(input='IntegralUnitChainMetricResult-v1',output='ExactMetricPointsInput-v1',guard='declared origin and surviving chain-basis vectors; quotient dimension1..31'),
       dict(input='ExactMetricPointsInput-v1',output='ExactMetricProfile-v1',guard='positive quotient Gram, bounded declared simplices')],
      contraction=result,profile_input=next_input,profile=metric,
      vertex_semantics='Vertex0 is the zero chain; vertexj+1 is surviving chain basis element remaining_indices[j]. They are not asserted cycles, homology classes or geometric vertices.',
      authority='Exact local composition of two independently checkable finite receivers; mathematical input provenance and global Source installation remain separate.',
      receiver_boundary='The chain-map defect remains operative; no metric-to-cycle, Hodge or heat promotion.')

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError('180second execution bound')))
    signal.alarm(180)
    try:
        raw=Path(args.input).read_bytes();need(len(raw)<=4_000_000,'4MB input bound')
        z=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
        result=compose(z);result['input_sha256']=sha256(raw).hexdigest()
        print(json.dumps(result,sort_keys=True))
    except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError,TimeoutError,RecursionError) as error:
        print(json.dumps(dict(status='guard-rejected',reason=str(error),automatic_promotions=0)));raise SystemExit(2)

if __name__=='__main__':main()
