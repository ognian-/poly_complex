"""Complete targeted qualification checks and inspect root official receipts.

The v2 Counter(mapping) call accidentally counted mapping values instead of
record IDs. Preserve that failed receipt and correct only that assertion.
"""
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
prior=OUT/'check_corrections_v2.py'
source=prior.read_text().split("\nrun('full-successor-and-ledger-conservation'",1)[0]
source=source.replace('Counter(allwork)==Counter(byid)','Counter(allwork)==Counter(byid.keys())')
ns={'__file__':str(prior),'__name__':'publication_final_targeted_checks'}
exec(compile(source,str(prior),'exec'),ns)
pin=ns['pin'];read=ns['read'];checks=[]


def run(ident,fn):
    try:checks.append(dict(id=ident,status='PASS',facts=fn()))
    except Exception as e:checks.append(dict(id=ident,status='FAIL',error=type(e).__name__+': '+str(e)))
    print(ident,checks[-1]['status'],flush=True)


def official_receipts():
    scope=read('campaign-code/theory371/execution-scope-v1.json');parents={q['commitment_id'] for q in scope['questions']}
    closurepath='campaign-code/theory371/root/official-closure-check-v1.json'
    validationpath='campaign-code/theory371/root/official-successor-validation-v1.json'
    closure=read(closurepath);validation=read(validationpath)
    assert closure['status']==validation['status']=='PASS'
    assert closure['automatic_promotions']==validation['automatic_promotions']==0
    assert closure['attempted']==63 and set(closure['pending'])==parents and len(closure['pending'])==63
    assert closure['authority']=='coverage only; root mathematics decides conclusions'
    assert validation['pending']==63 and validation['commitments']==78
    assert validation['all_pending_in_scope'] is True and validation['campaign_executed'] is False
    successor='planning/after-theory371/scope-v1.json';s=read(successor)
    assert pin(successor)['sha256']=='77e60be183aff84cc2e514142170cee0f996c4d24df62a19285f8344456d0338'
    assert s['actual_theory371_successor_freeze']['operative_facets']==402
    assert s['actual_theory371_successor_freeze']['operative_bindings']==1609
    ledger=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    assert len(ledger.splitlines())==1155 and s['opening_prefix']==dict(bytes=len(ledger),sha256=sha256(ledger).hexdigest())
    return dict(official_commands=[
        'python3 apoly/research_commitments.py closure --scope campaign-code/theory371/executed-scope-v1.json',
        'python3 apoly/research_commitments.py validate --scope planning/after-theory371/scope-v1.json'],
        root_reported_actual_exit_codes=[0,0],official_stdout_pins=[pin(closurepath),pin(validationpath)],
        stdout_status=['PASS','PASS'],independently_matched_current_parent_set=True,
        successor=pin(successor),ledger=pin('discovery-frontier/commitments-v1.jsonl'),
        qualification='Root executed both registered commands to completion. Reviewer verifies and pins the frozen actual stdout, parent set, bounds and unchanged scope/ledger; no duplicate heavy rerun after the reviewer timeout.')


run('qualified-source-characteristic-work-and-trajectory-publication',ns['qualification_and_assembly'])
run('registered-commitment-checker-completed-root-receipts',official_receipts)
x=dict(schema='Theory371PublicationCompletionChecks-v3',status='PASS' if all(c['status']=='PASS' for c in checks) else 'FAIL',
       checks=checks,checker=pin(str(Path(__file__).relative_to(ROOT))),
       original_v2_receipt=pin(str((OUT/'targeted-followup-v2.json').relative_to(ROOT))),
       reviewer_counter_qualification='v2 used Counter(byid), which counts dictionary values; this continuation counts byid.keys(). The exact-once work ID assertion is unchanged in purpose.',
       automatic_promotions=0,Source_instances=0,authoritative_mutations=0,mirror_mutations=0)
p=OUT/'completion-checks-v3.json';p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=x['status'],receipt=pin(str(p.relative_to(ROOT)))),sort_keys=True),flush=True)
raise SystemExit(0 if x['status']=='PASS' else 1)
