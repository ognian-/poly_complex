"""Byte-exact standard filename adapter; no new execution or authority."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
src=R/'theory355-entropy.json';dst=R/'theory355-entropy-evidence.json'
raw=src.read_bytes();assert sha256(raw).hexdigest()=='c31488698534a8224ed5e334982b9eeec50c7a2673b558dae9b8a8a24a8564d7'
assert json.loads(raw)['automatic_promotions']==0 and not dst.exists()
dst.write_bytes(raw)
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
r=dict(schema='Theory355EntropyEvidenceByteAlias-v1',automatic_promotions=0,source=pin(src.name),standard_evidence=pin(dst.name),byte_equal=True,additional_execution=False,authority_change=False,producer=pin(str(Path(__file__).relative_to(R))))
p=R/'theory355-entropy-evidence-alias.json';assert not p.exists();p.write_text(json.dumps(r,sort_keys=True,indent=2)+'\n')
print('same frozen entropy evidence bound under standard filename; no replay')
