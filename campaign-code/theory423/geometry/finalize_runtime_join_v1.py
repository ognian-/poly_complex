"""Root-authorized append-only completion after the fresh runtime87 packet freezes."""
from pathlib import Path
import json,hashlib
D=Path(__file__).parent
p=Path('campaign-code/theory423/runtime/proposed-records-v1.json')
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
d=json.load(open(p));rs=[(i,r)for i,r in enumerate(d['records'])if r['ordinal']==87];assert len(rs)==1;i,r=rs[0]
o=dict(schema='Theory423GeometryRuntimePeerCompletion-v1',status='PASS-APPEND-ONLY-CURRENT-JOIN',ordinal=87,current_peer_record=dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True),actual_receiver=r['actual_receiver'],statement=r['statement'],remaining=r.get('remaining_operand',r.get('next_exact_test')),earlier_explicit_pending=pin(D/'peer-current-consumer-passes-v1.json'),mathematical_implication='The runtime record supplies exactly its declared checked services and authority guards; no native realization, geometry result, paper adaptation or original marking is inferred from service availability.',owned_literal_consumers=0,geometry_execution_credit=0,source_execution_credit=0,automatic_promotions=0)
out=D/'runtime-peer-consumption-v1.json';assert not out.exists();out.write_text(json.dumps(o,indent=2)+'\n');print(out)
