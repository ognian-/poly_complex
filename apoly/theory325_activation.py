"""Record the reviewed PENDING-to-frozen closure activation only."""
import hashlib
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory325_services import DEPENDENCY_SHA,verify
verify()
p='apoly/theory325_services.py';body=(ROOT/p).read_text()
draft=body.replace("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'","DEPENDENCY_SHA='PENDING'")
assert hashlib.sha256(draft.encode()).hexdigest()=='179d0270e2efa0c3bb09638bb60211bb0c843e74a0e90ba848f0445d09391b31'
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
install('theory325-activation.json',json_data({'schema':'Theory325Activation-v1',
 'reviewed_pending_draft_sha256':hashlib.sha256(draft.encode()).hexdigest(),
 'services':pin(p),'review':pin('theory325-runtime-review.md'),'dependencies':pin('theory325-runtime-dependencies.json'),
 'change':'only replace PENDING with reviewed immutable closure digest; strict hodge analysis retained',
 'automatic_promotions':0}))
