"""Strict file/output adapter; the pinned analytic evaluator supplies the bounds."""
from pathlib import Path
import argparse,json,sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'analytic'))
from trace_service_v1 import checked_instance

def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d:raise ValueError('duplicate JSON key')
        d[k]=v
    return d

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:
        result=checked_instance(json.loads(Path(a.input).read_text(),object_pairs_hook=unique))
    except (ValueError,TypeError,KeyError) as e:
        print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
    print(json.dumps(dict(schema='Theory394TraceWitness-v1',result=result,
                         automatic_promotions=0,native_composable=False),sort_keys=True))
