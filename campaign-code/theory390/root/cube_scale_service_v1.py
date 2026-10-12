"""Bounded literal original addressed cube scale constructor."""
import argparse,json
from pathlib import Path
from cube_scale_attachment_v1 import run
from metric_profile_service_v1 import need,no_duplicates


def execute(z):
    need(type(z) is dict and set(z)=={'schema','axes','origin'},'exact addressed cube fields')
    need(z['schema']=='ActualCubeScaleInput-v1','ActualCubeScaleInput-v1 required')
    axes=z['axes'];origin=z['origin']
    need(type(axes) is list and 1<=len(axes)<=3,'one to three axes')
    need(all(type(a) is int and 0<=a<4 for a in axes),'literal axes0..3')
    need(axes==sorted(set(axes)),'distinct increasing oriented axes')
    need(type(origin) is list and len(origin)==4 and all(type(a) is int and 0<=a<3 for a in origin),
         'literal four-coordinate origin0..2')
    r=run(axes,tuple(origin));r.update(status='checked',native_composable=False)
    return r


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:r=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=no_duplicates))
    except (ValueError,KeyError,TypeError) as e:r=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
    print(json.dumps(r,sort_keys=True));raise SystemExit(0 if r['status']=='checked' else 2)
