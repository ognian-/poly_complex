"""Integrator-only activation receipt for the single reviewed placeholder."""
from hashlib import sha256
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory326_services import DEPENDENCY_SHA,verify
verify()
p='apoly/theory326_services.py';body=(ROOT/p).read_text()
draft=body.replace("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'","DEPENDENCY_SHA='PENDING'")
assert sha256(draft.encode()).hexdigest()=='39fd5b02f6815f98deba911e7656c6596ffb7dc38499cb08958ae01800cd2d58'
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
install('theory326-activation.json',json_data({'schema':'Theory326Activation-v1',
 'reviewed_pending_draft_sha256':sha256(draft.encode()).hexdigest(),
 'services':pin(p),'review':pin('theory326-runtime-review.md'),'dependencies':pin('theory326-runtime-dependencies.json'),
 'change':'only replace PENDING by reviewed immutable closure digest','automatic_promotions':0}))
