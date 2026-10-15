from sage.all import QQ,PolynomialRing
from pathlib import Path
import json
D=Path(__file__).parent;p=json.loads((D/'work2-next-dual-v1.json').read_text());R=PolynomialRing(QQ,'s');s=R.gen();u=[R(z)for z in p['scaled324']];radius=R(p['radius']);assert radius-u[111]==0
z={'schema':'Theory414Work2WallQualification-v1','status':'PASS','automatic_promotions':0,'identically_saturated_free_coordinate':[111,1],'identity':'radius-u111=0 identically on saved branch; endpoint primal_events111 is not a new transverse hit','actual_next_dual_release':[8,1],'beyond_endpoint_primal_violations':p['beyond_wall_old_branch_failure']['violations'],'remaining':'Release8 and certify new all-sector KKT branch; no primal loss is claimed from this endpoint.'}
assert z['beyond_endpoint_primal_violations']==[]
(D/'work2-wall-qualification-v1.json').write_text(json.dumps(z,indent=2)+'\n');print('PASS persistent111 saturation, newdual8')
