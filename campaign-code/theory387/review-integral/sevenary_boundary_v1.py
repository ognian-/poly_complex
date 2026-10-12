from pathlib import Path
from collections import defaultdict
import gzip,json
O=Path(__file__).resolve().parent;p=O.parent/'integral-history/higher-signed-sevenary-v1.json.gz';j=json.load(gzip.open(p,'rt'));chars=j['target_characters']
def decode(items):return {tuple((tuple(c[0]),tuple(c[1]))for c in r['cells']):r['coefficient']for r in items}
checks=[]
for r in j['faces']:
 filler=decode(r['filler']);want=decode(r['defect']);out=defaultdict(int)
 for cells,v in filler.items():
  before=0
  for factor,(point,axes)in enumerate(cells):
   for k,a in enumerate(axes):
    face=axes[:k]+axes[k+1:];new=list(point);new[a]=(new[a]+1)%3
    sgn=(-1)**(before+k);twist=chars[factor][a]if point[a]==2 else 1
    out[cells[:factor]+((tuple(new),face),)+cells[factor+1:]]+=v*sgn*twist
    out[cells[:factor]+((point,face),)+cells[factor+1:]]-=v*sgn
   before+=len(axes)
 assert {k:v for k,v in out.items()if v}==want
 checks.append(dict(cell=r['cell'],filler_terms=len(filler),defect_terms=len(want)))
assert all(x['filler_terms']==0 for x in checks[1:])
(O/'sevenary-boundary-v1.json').write_text(json.dumps(dict(schema='Theory387IndependentSevenaryBoundary-v1',checks=checks,method='Independent Koszul tensor boundary with every local coefficient seam; all six source-face fillers are explicitly zero.',coefficient_guard='Source character is product of all seven target characters raised to odd power3.',automatic_promotions=0),indent=2)+'\n');print('PASS',len(checks))
