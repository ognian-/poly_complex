"""Bind the single frozen advisory runtime audit under the standard receipt name.

Byte-exact naming adapter only. No second audit, promotion or proof is run.
"""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
src=R/'theory354-runtime-audit.json'; dst=R/'theory354-runtime-review.json'
raw=src.read_bytes(); expected='d92012f2991daf3b53643f20b2f7a7df33c581c44aac72d9c2340e374d366a86'
assert sha256(raw).hexdigest()==expected
v=json.loads(raw); assert v['status']=='PASS' and v['automatic_promotions']==0 and v['mathematical_replay'] is False
assert not dst.exists(); dst.write_bytes(raw)
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
out=R/'theory354-runtime-review-alias.json'; assert not out.exists()
receipt=dict(schema='Theory354RuntimeReviewByteAlias-v1',automatic_promotions=0,source=pin(src.name),standard_receipt=pin(dst.name),byte_equal=src.read_bytes()==dst.read_bytes(),additional_execution=False,authority_change=False,reason='same single fresh advisory runtime audit; standard filename consumed by immutable root binding and validation',producer=pin(str(Path(__file__).relative_to(R))))
out.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print('same frozen runtime audit bound under standard filename; no replay')
