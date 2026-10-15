"""Propose root re-use of the byte-identical previously reviewed lossless encoder."""
from hashlib import sha256
from pathlib import Path
import json
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D=Path(__file__).resolve().parent
ROOT='campaign-code/theory419/root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(name,v):
 raw=(json.dumps(v,sort_keys=True,indent=2)+'\n').encode();p=D/name
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)
 return pin(str(p.relative_to(R)))
scope=json.loads((R/(ROOT+'execution-scope-v1.json')).read_bytes())
prior=pin('campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py')
current=pin('campaign-code/theory419/publication-engineering/compact_ledger_events_v1.py')
assert all(prior[k]==current[k] for k in ('bytes','sha256'))
review=pin('campaign-code/theory414/publication-engineering/independent-compact-ledger-review-v1.json')
reviewed=json.loads((R/review['path']).read_bytes());assert reviewed['implementation']==prior and reviewed['status']=='PASS-ADVISORY'
proposal=dict(schema='Theory419LedgerEncodingAdmission-v1',status='ADMITTED-FUTURE-ATTEMPT-ENCODING',root_adjudicated=False,adjudicated_by=None,root_adoption_required=True,automatic_promotions=0,implementation=current,reviewed_implementation=prior,independent_review=review,previous_root_admission=pin('campaign-code/theory418/root/ledger-encoding-admission-v1.json'),official_checker=pin('apoly/research_commitments.py'),execution_scope=pin(ROOT+'execution-scope-v1.json'),opening_prefix=dict(path='discovery-frontier/commitments-v1.jsonl',**scope['opening_prefix']),old_prefix_rewritten=False,official_checker_changed=False,mathematical_authority_expansion=False,actual_append_validation_required=True,full_proposal_preserved=True,intended_root_destination=ROOT+'ledger-encoding-admission-v1.json',inherited_review_reason='The current encoder is byte-identical to the independently reviewed414 implementation; its exact input semantics and ordinary checker are unchanged. Only this campaign opening prefix and proposed suffix change, requiring fresh actual-suffix reconstruction validation. No unchanged mathematical replay credited.')
ref=put('ledger-encoding-admission-proposal-v1.json',proposal)
print(json.dumps(dict(status='PASS-ADVISORY',proposal=ref,byte_identical_encoder=True,root_adoption_required=True,automatic_promotions=0)))
