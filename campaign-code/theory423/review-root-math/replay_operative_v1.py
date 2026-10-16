"""Audit replay of operative root algebra, with all writes redirected here.

This is explicitly a replay, not an independent reconstruction. Independent
mathematics and changed operands are in independent_checks_v1.py and the review.
"""
from pathlib import Path
import hashlib
import json
ROOT=Path('campaign-code/theory423/root')
OUT=Path('campaign-code/theory423/review-root-math')
rows=[]
for script, output in [
    ('octic_tail_maps_v3.py','octic-tail-maps-output-v3.json'),
    ('octic_boundary_ideals_v3.py','octic-expanded-boundary-ideals-v3.json')]:
    src=ROOT/script
    code=src.read_text()
    old="Path('"+str(ROOT/output)+"')"
    new="Path('"+str(OUT/('replay-'+output))+"')"
    assert code.count(old)==1
    scope={'__name__':'__review_replay__','__file__':str(src)}
    exec(compile(code.replace(old,new),str(src),'exec'),scope)
    replay=json.loads((OUT/('replay-'+output)).read_text())
    original=json.loads((ROOT/output).read_text())
    assert replay==original
    raw=src.read_bytes()
    rows.append(dict(path=str(src),sha256=hashlib.sha256(raw).hexdigest(),
        output_equal=True,only_output_path_redirected=True))
dest=OUT/'operative-replay-v1.json'; assert not dest.exists()
dest.write_text(json.dumps(dict(schema='Theory423RootGeometryOperativeReplay-v1',
    status='PASS',automatic_promotions=0,rows=rows),indent=2,sort_keys=True)+'\n')
