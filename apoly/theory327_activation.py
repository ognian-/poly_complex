"""Main activation: the sole change to the reviewed service draft is its digest."""
from hashlib import sha256
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory327_services import DEPENDENCY_SHA,verify
verify()
p='apoly/theory327_services.py';body=(ROOT/p).read_text()
draft=body.replace("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'","DEPENDENCY_SHA='PENDING'")
assert sha256(draft.encode()).hexdigest()=='68c47e6b6f9196268b52e1cd5f10ec09d7e661574824a2ba92c383f38bcc3883'
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
install('theory327-activation.json',json_data({'schema':'Theory327Activation-v1',
 'reviewed_pending_draft_sha256':sha256(draft.encode()).hexdigest(),
 'services':pin(p),'review':pin('theory327-runtime-review.md'),'dependencies':pin('theory327-runtime-dependencies.json'),
 'change':'only replace PENDING by reviewed immutable closure digest','automatic_promotions':0}))
