"""Record the literal-only transition from reviewed draft to active closure."""
from hashlib import sha256
from theory257_adjudication import ROOT,install,json_data,file_sha
import theory324_services as s
s.verify()
p='apoly/theory324_services.py';raw=(ROOT/p).read_bytes()
draft=raw.replace(s.DEPENDENCY_SHA.encode(),b'PENDING')
assert sha256(draft).hexdigest()=='7c81b085d2b566872edf4e0025024f97ba23848091fd963be63ea956544c22df'
install('theory324-activation.json',json_data({'schema':'Theory324Activation-v1',
 'active_service':{'path':p,'sha256':file_sha(ROOT/p)},'reviewed_draft_sha256':sha256(draft).hexdigest(),
 'change':'only PENDING expected dependency digest replaced',
 'closure':{'path':s.DEPENDENCY_PATH,'sha256':s.DEPENDENCY_SHA},
 'review':{'path':'theory324-runtime-review.md','sha256':file_sha(ROOT/'theory324-runtime-review.md')},
 'automatic_promotions':0}))
