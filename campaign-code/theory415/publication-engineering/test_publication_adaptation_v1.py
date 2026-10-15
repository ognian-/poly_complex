"""Bounded mechanical adaptation tests; actual publication remains unperformed."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import ast
import json
import sys
R=Path(__file__).resolve().parents[3]
E='campaign-code/theory415/publication-engineering/'
sys.path.insert(0,str(R/'campaign-code/theory415/publication-prep'))
import campaign_context_v1 as context
import campaign_authorization_v1 as auth
import ledger_encoding_admission_v1 as encoding
import finish_campaign_v5 as closure

def read(path):return json.loads((R/path).read_bytes())
def pin(path):
    b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def main():
    checked=[]
    for directory in ('publication-prep','publication-engineering'):
        for p in (R/'campaign-code/theory415'/directory).glob('*.py'):
            ast.parse(p.read_bytes(),str(p));checked.append(str(p.relative_to(R)))
    initial=read(E+'opening-seal-v1.json')
    for ref in initial['artifacts']:assert pin(ref['path'])==ref
    b=read('theory415-baseline.json');scope=read('campaign-code/theory415/root/execution-scope-v1.json')
    capture=read(E+'opening-capture-advisory-v1.json')
    assert context.validate_baseline(b,capture)
    assert auth.validate_batch_authorization(scope,capture,b)['campaign_index']==2
    # A pure fixture maps an explicitly adopted support into existing capture
    # validators. It does not write or assert actual root adoption.
    support=read(E+'publication-support-proposal-v1.json')
    support.update(root_adjudicated=True,adjudicated_by='root')
    original_loader=context.load_support
    context.load_support=lambda root=R:deepcopy(support)
    try: loaded=context.load_capture()
    finally:context.load_support=original_loader
    assert loaded['counts']==capture['counts'] and loaded['first_work_number']==42474
    admission=read(E+'ledger-encoding-admission-proposal-v1.json')
    admission.update(status='ADMITTED-FUTURE-ATTEMPT-ENCODING',root_adjudicated=True,adjudicated_by='root')
    prefix=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes()[:scope['opening_prefix']['bytes']]
    fixture={encoding.ADMISSION:admission}
    def fixture_read(path):return fixture[path] if path in fixture else read(path)
    def fixture_pin(path):
        if path in fixture:
            raw=json.dumps(fixture[path],sort_keys=True).encode()
            return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
        return pin(path)
    assert encoding.validate_ledger_encoding_admission(fixture_read,fixture_pin,prefix)==fixture_pin(encoding.ADMISSION)
    controls=[]
    def reject(label,fn):
        try:fn()
        except (ValueError,KeyError,FileNotFoundError):controls.append(label);return
        raise AssertionError('Unexpected acceptance: '+label)
    for key,value in [('root_adjudicated',False),('adjudicated_by','subagent'),('automatic_promotions',False),('status','PROPOSED-FUTURE-ATTEMPT-ENCODING'),('old_prefix_rewritten',True),('official_checker_changed',True),('mathematical_authority_expansion',True),('actual_append_validation_required',False),('full_proposal_preserved',False)]:
        changed=deepcopy(admission);changed[key]=value;fixture[encoding.ADMISSION]=changed
        reject('ledger-admission-'+key,lambda:encoding.validate_ledger_encoding_admission(fixture_read,fixture_pin,prefix))
    for key in ('implementation','reviewed_implementation'):
        changed=deepcopy(admission);changed[key]['sha256']='0'*64;fixture[encoding.ADMISSION]=changed
        reject('ledger-review-identity-'+key,lambda:encoding.validate_ledger_encoding_admission(fixture_read,fixture_pin,prefix))
    fixture[encoding.ADMISSION]=admission
    reject('ledger-opening-prefix-changed',lambda:encoding.validate_ledger_encoding_admission(fixture_read,fixture_pin,prefix+b'\n'))
    for key,value in [('authorized_campaigns',[410,411,412,413]),('campaign_index',4),('requested_campaign_count',True)]:
        changed=deepcopy(scope);changed[key]=value
        reject('batch-'+key,lambda:auth.validate_batch_authorization(changed,capture,b))
    # Final readiness is independently gated on actual clean, committed,
    # ancestral and live remote equality; this fixture never queries Git.
    clean=dict(campaign=415,successor_campaign=416,clean_tree=True,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0)
    result=closure.final_state_assertions(clean)
    assert result['goal_complete'] is False and result['enclosing_goal_still_active'] is True
    for key,value in [('campaign',414),('successor_campaign',415),('clean_tree',False),('actual_clean_receipt_verified',False),('complete_successor_verified',False),('documentary_receipt_committed',False),('baseline_is_ancestor',False),('synthesis_is_ancestor',False),('remote_head','b'*40),('automatic_promotions',False)]:
        changed=deepcopy(clean);changed[key]=value
        reject('final-'+key,lambda:closure.final_state_assertions(changed))
    return dict(schema='Theory415PublicationAdaptationValidation-v1',status='PASS-ADVISORY',python_files_parsed=len(checked),initial_sealed_artifacts_unchanged=len(initial['artifacts']),opening_capture=pin(E+'opening-capture-advisory-v1.json'),actual_counts=loaded['counts'],first_work=loaded['first_work_number'],capture_and_admission_checks_use_explicit_nonpersisted_fixtures=True,hostile_controls=controls,actual_publication_performed=False,actual_Theory415_append_validated=False,root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0)

if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
