"""Pure exact root adoption guard for the future-attempt representation."""
from pathlib import Path
from hashlib import sha256

ADMISSION='campaign-code/theory424/root/ledger-encoding-admission-v1.json'
IMPLEMENTATION='campaign-code/theory424/publication-engineering/compact_ledger_events_v1.py'
REVIEW='campaign-code/theory414/publication-engineering/independent-compact-ledger-review-v1.json'
REVIEWED_IMPLEMENTATION='campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py'
SCOPE='campaign-code/theory424/root/execution-scope-v1.json'
CHECKER='apoly/research_commitments.py'

def need(ok,why):
    if not ok: raise ValueError(why)

def validate_ledger_encoding_admission(read,pin,actual_prefix):
    """Called by planning and closure. No encoder or artifact is auto-admitted."""
    a=read(ADMISSION)
    need(a.get('schema')=='Theory424LedgerEncodingAdmission-v1' and
         a.get('status')=='ADMITTED-FUTURE-ATTEMPT-ENCODING','Exact ledger encoding admission required')
    need(a.get('root_adjudicated') is True and a.get('adjudicated_by')=='root' and
         type(a.get('automatic_promotions')) is int and a['automatic_promotions']==0,
         'Root must admit the reviewed encoding')
    for role,path in [('implementation',IMPLEMENTATION),('independent_review',REVIEW),
                      ('official_checker',CHECKER),('execution_scope',SCOPE)]:
        need(a.get(role)==pin(path),'Encoding admission input changed: '+role)
    for key in ('old_prefix_rewritten','official_checker_changed','mathematical_authority_expansion'):
        need(a.get(key) is False,'Encoding admission exceeds representation boundary: '+key)
    need(a.get('actual_append_validation_required') is True and
         a.get('full_proposal_preserved') is True,'Required actual append/full proposal guards missing')
    scope=read(SCOPE)
    prefix=dict(path='discovery-frontier/commitments-v1.jsonl',bytes=len(actual_prefix),sha256=sha256(actual_prefix).hexdigest())
    need(a.get('opening_prefix')==prefix and
         {k:prefix[k] for k in ('bytes','sha256')}==scope['opening_prefix'],
         'Encoding admission does not name the exact opening prefix')
    review=read(REVIEW)
    need(review.get('status')=='PASS-ADVISORY' and review.get('root_adjudicated') is False and
         type(review.get('automatic_promotions')) is int and review['automatic_promotions']==0,
         'Independent encoding review authority differs')
    need(a.get('reviewed_implementation')==pin(REVIEWED_IMPLEMENTATION),
         'Exact inherited reviewed implementation required')
    need(all(a['implementation'][k]==a['reviewed_implementation'][k] for k in ('bytes','sha256')),
         'Inherited encoder review requires byte-identical current implementation')
    need(review.get('implementation')==a['reviewed_implementation'] and
         review.get('original_checker')==a['official_checker'],
         'Independent encoding review implementation differs')
    return pin(ADMISSION)
