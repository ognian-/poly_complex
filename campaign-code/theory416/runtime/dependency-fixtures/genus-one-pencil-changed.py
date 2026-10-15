"""Preserve explicit unconstructed relation status under a fixed response schema."""
from common_v1 import read,module,D

def construct(request):
    spec=read(D/'genus-one-pencil-dependencies-v1.json')
    path='campaign-code/theory416/root/marking/genus_one_pencil_v1.py'
    producer=module(next(p for p in spec['dependencies']if p['path']==path),'theory416_genus_one_pencil')
    out=producer.construct(request)
    if out.get('status')=='UNCONSTRUCTED-RELATION':
        out=dict(out,schema='Theory416GenusOnePencilResponse-v1',native_composable=False)
    return out

# adversarial changed verified source
