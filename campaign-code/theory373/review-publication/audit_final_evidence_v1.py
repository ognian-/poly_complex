"""Final immutable phase/evidence/work snapshot checks, no mathematical replay."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit_opening_v1 import ROOT,OUT,read,pin,check_pin,digest

def main():
    phase='campaign-code/theory373/review-publication/math-phase-seal-v1.json'
    assert pin(phase)['sha256']=='70e58e9e7dd91af9113842582340193432304af3e2d88e2bb809e42d91663551'
    s=read(phase)
    for p in s['artifacts']:check_pin(p)
    assert s['closure_authorized'] is False
    for p in [s['publication'],s['root_math_freeze']]:check_pin(p)
    helper='campaign-code/theory373/review-publication/source-role-helper/'
    add=read(helper+'advisory-addendum-seal-v2.json')
    for k,v in add.items():
        if isinstance(v,dict) and {'path','bytes','sha256'}<=v.keys():check_pin(v)
    late=read('campaign-code/theory373/root/late-mathematical-freeze-v1.json')
    assert late['root_adjudicated'] is True and late['automatic_promotions']==0
    cusp=read(check_pin(late['independent_review'])['path'])
    for p in cusp['files']+cusp['external_pinned_inputs']:check_pin(p)
    assert cusp['first_origin_claimed'] is cusp['native_receiver_completion_claimed'] is False
    work=read('theory373-work-evidence-manifest-v2.json')
    assert work['parent']==pin('theory373-work-evidence-manifest-v1.json')
    old=read(check_pin(work['parent'])['path'])
    for w in [old,work]:
        for p in w['works']+w.get('evidence',[])+[w['publication']]:check_pin(p)
    assert len(old['works'])+len(work['works'])==5
    executed=read('campaign-code/theory373/executed-scope-v1.json')
    context=pin('theory373-source-context-manifest-v2.json')
    assert executed['closure_evidence']['source_mechanisms']==[context]
    for rows in executed['closure_evidence'].values():
        for p in rows:check_pin(p)
    correction=read('campaign-code/theory373/root/prepublication-pin-correction-v1.json')
    check_pin(correction['correct_current_note_pin'])
    result=dict(schema='Theory373IndependentFinalEvidenceAudit-v1',status='PASS',
        original_math_phase_seal_and_all_pins_immutable=True,phase_artifact_pins=len(s['artifacts']),
        helper_advisory_addendum_verified=True,fresh_cusp_review_seal_and_pins_verified=True,
        source_context_current_pin_verified=True,work_records=5,append_only_work_manifest=True,
        prepublication_context_pin_correction_preserved=pin('campaign-code/theory373/root/prepublication-pin-correction-v1.json'),
        executed_scope=pin('campaign-code/theory373/executed-scope-v1.json'),automatic_promotions=0,
        authority='Independent evidence/work publication consistency only; immutable reviewed mathematics retains its scoped authority')
    (OUT/'final-evidence-audit-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()
