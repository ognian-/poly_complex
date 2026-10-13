"""Seal completed independent review artifacts; no repository authority writes."""
from pathlib import Path
from hashlib import sha256
import json

R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent


def pin(path):
    path=Path(path)
    raw=path.read_bytes()
    assert len(raw)<100_000_000
    return dict(path=str(path.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())


def save(name,value):
    path=D/name
    assert path.parent==D
    raw=(json.dumps(value,sort_keys=True,indent=2)+'\n').encode()
    assert not path.exists() or path.read_bytes()==raw
    path.write_bytes(raw)
    return pin(path)


local=json.loads((D/'local-binding-review-v1.json').read_bytes())
public=json.loads((D/'public-validation/review-v1.json').read_bytes())
assert local['status']==public['status']=='PASS'
assert len(public['retrieval_invocations'])==90
assert len(public['qualification_ids'])==17
assert len(public['checked_invocations'])==6
assert len(public['native_invocations'])==4
assert len(public['manual_commands'])==13
assert public['checked_services_discovered']==190
assert public['reviewed_library']==dict(total=1357,scoped_results=1112,pending_questions=245)
assert public['same_activated_review_continuation']['completed_raw_calls_revalidated']==[]
summary=save('summary-v1.json',dict(
    schema='Theory394IndependentPublicationReviewSummary-v1',status='PASS',
    local_binding_review=pin(D/'local-binding-review-v1.json'),
    actual_public_review=pin(D/'public-validation/review-v1.json'),
    counts=dict(current_records=73,historical_qualification_queries=17,total_exact_queries=90,
                services=190,new_service_invocations=6,native_controls=4,literal_manual_commands=13,
                actual_cli_invocations=119,pending_bindings=2290,completed_inputs=94,
                semantic_pointer_resolutions=local['counts']['semantic_pointers_resolved'],
                donor_comparisons=local['counts']['guarded_donor_comparisons']),
    exact_completed_prefix_preserved=True,all_original_parents_pending=True,
    mathematical_corrections_propagated=[4,22,70,71,73],
    closure_v5_single_documentary_key_correction_verified=True,
    publication_serializer_review='Current explicit runtime counts and terminal outcomes are read through an additive guarded display adapter; raw evaluation is preserved. Public native routing independently confirms427/439 Source and430/440 dispatch counts.',
    synthesis_review='No material mathematical discrepancy found. The compactified two-atom infinite-support stratum means one support location tends to infinity, not infinitely many atoms; this wording clarification was sent to root.',
    new_whole_binding_closures=0,new_mathematical_promotions=0,
    aliases_changed=False,authority_writes=False,commits=False,pushes=False,
    automatic_promotions=0,
    limitations=['This review verifies publication, current CLI behavior, conservation and semantic propagation; root alone admits mathematics.',
                 '73 scoped constructions do not close the2290 original whole predicates.',
                 'The final clean-tree, commit, push and enclosing goal gates remain root obligations.']))
files=[]
for path in sorted(D.rglob('*')):
    if path.is_file() and '__pycache__' not in path.parts and path.name not in {'manifest-v1.json','seal-v1.json'}:
        files.append(pin(path))
manifest=save('manifest-v1.json',dict(schema='Theory394IndependentPublicationReviewManifest-v1',
    files=files,count=len(files),only_owned_directory_written=True,automatic_promotions=0))
seal=save('seal-v1.json',dict(schema='Theory394IndependentPublicationReviewSeal-v1',status='PASS',
    manifest=manifest,summary=summary,actual_public_review=pin(D/'public-validation/review-v1.json'),
    local_binding_review=pin(D/'local-binding-review-v1.json'),automatic_promotions=0))
print(json.dumps(dict(status='PASS',seal=seal,files=len(files),no_more_writes_planned=True)))
