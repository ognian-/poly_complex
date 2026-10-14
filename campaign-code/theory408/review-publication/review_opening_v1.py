"""Independent evidence and cumulative qualification audit; no atlas mutation."""
from audit_support_v1 import *
import copy, importlib.util, subprocess

seals=[]
for sub in ['integral-history','analytic','geometry','root/marking','review-integral','review-analytic','review-geometry','publication-engineering']:
    path=D+sub+'/seal-v1.json';j=read(path);rr=list(refs(j))
    for ref in rr:
        target=ref if (ROOT/ref['path']).exists() else dict(ref,path=str(Path(path).parent/ref['path']))
        check(target)
    nested=[]
    for key in ('manifest','evidence_manifest'):
        if key in j:
            m=read(j[key]);mr=list(refs(m))
            for ref in mr:check(ref)
            nested.append(dict(manifest=j[key],pin_occurrences_checked=len(mr)))
    seals.append(dict(seal=pin(path),pin_occurrences_checked=len(rr),nested=nested))
oldref=read('theory407-search-current-v2.json')['reviewed_frontier']['current_receiver_qualifications']
old=read(oldref);prior={q['record_id']:q for q in old['qualifications']}
assert len(prior)==len(old['qualifications'])==24
extra_path=H+'historical-qualification-admission-v1.json';extra=read(extra_path)
assert extra['automatic_promotions']==0 and extra['root_adjudicated'] is True
items=extra['qualifications'];assert len(items)==8 and len({q['record_id']for q in items})==8
ep=D+'publication-engineering/assemble_authorized_inputs_v3.py'
spec=importlib.util.spec_from_file_location('t408_independent_serializer',ROOT/ep)
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
canonical=lambda v:json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
reviews=[];effective=copy.deepcopy(prior);hostiles=[]
for item in items:
    for ref in refs(item):check(ref)
    history=read(item['historical_record_manifest'])
    original=next(r for r in history['records']if r['id']==item['record_id'])
    assert sha256(canonical(original)).hexdigest()==item['historical_record_sha256']
    assert item['root_adjudicated'] is True and item['automatic_promotions']==0 and item['native_execution'] is False
    existing=item['record_id'] in prior
    if existing:
        previous=prior[item['record_id']]
        assert mod.validate_cumulative_qualification(previous,item)
        assert item['previous_qualification']==previous
        assert item['current_statement'].startswith(previous['current_statement']+' ')
        assert item['current_guards'][:len(previous['current_guards'])]==previous['current_guards']
        assert item['evidence'][:len(previous['evidence'])]==previous['evidence']
        assert 'epsilon' in item['current_statement'] and 'bounded Laplace window' in item['current_statement']
        assert 'Theory365' in item['qualification_revision_reason']
    effective[item['record_id']]=item
    reviews.append(dict(record_id=item['record_id'],cumulative_revision=existing,exact_historical_record_hash=True,prior_complete_object_retained=existing,prior_semantics_retained=existing,current_guard_count=len(item['current_guards'])))
assert len(effective)==26
first=items[0];previous=prior[first['record_id']]
def reject(label,change):
    v=copy.deepcopy(first);change(v)
    try:mod.validate_cumulative_qualification(previous,v)
    except (ValueError,KeyError):hostiles.append(dict(case=label,rejected=True));return
    raise AssertionError('Accepted hostile '+label)
reject('prior-object-loss',lambda v:v['previous_qualification'].pop('current_statement'))
reject('prior-digest-change',lambda v:v.update(previous_qualification_sha256='0'*64))
reject('statement-prefix-loss',lambda v:v.update(current_statement='replacement'))
reject('guard-prefix-loss',lambda v:v['current_guards'].pop(0))
reject('evidence-prefix-loss',lambda v:v['evidence'].pop(0))
reject('native-promotion',lambda v:v.update(native_execution=True))
reject('record-identity-change',lambda v:v.update(record_id='unrelated'))
reject('missing-precedence',lambda v:v.pop('qualification_precedence'))
reject('unrelated-prior-field-change',lambda v:v.update(adjudicated_by='agent'))
assert len(hostiles)==9
# Frozen originals remain byte-for-byte inputs, including all old evidence.
changes=subprocess.check_output(['git','diff','--name-status','54d3e2ab364a830c81d9dcc673ee02500e8f710e','--','campaign-code/theory407/','atlas-deltas/theory407/','theory407-*'],cwd=ROOT,text=True).splitlines()
assert not changes,changes
mandatory=H+'marking/polarization-proof-qualification-v1.md';check(pin(mandatory))
integral=read(D+'review-integral/completion-candidates-v1.json')
assert integral['owned_literal_predicates_checked']==727 and integral['whole_binding_closures']==[]
files=[p for p in (ROOT/D).rglob('*')if p.is_file()]
largest=sorted([dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size)for p in files],key=lambda r:r['bytes'],reverse=True)
assert all(r['bytes']<100_000_000 for r in largest)
qualification=dict(schema='Theory408IndependentQualificationExtensionReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,admission=pin(extra_path),serializer=pin(ep),inherited_qualification_manifest=oldref,inherited_count=24,cumulative_revisions=6,new_unique_ids=2,effective_unique_count=26,rows=reviews,hostile_mutation_tests=hostiles,qualified_authority='Current projection cumulatively preserves immutable prior evidence and every prior guard; restored completed historical results receive no new proof credit.',mathematical_review='Read the actual Theory365 all-order Mellin pole proof and fresh analytic review; the exclusion is restricted to the original k1,r2 law and selected law under the common strip and finite Gamma-quotient assumptions. Read the actual six plane associations: they are three representations of each of two IDs, not six distinct predicates. Full plane exclusion leaves nonplanar surfaces and outside-span producers pending.',pending='Actual published projection and public queries must retain all26 effective IDs after activation.')
freeze('qualification-extension-review-v1.json',qualification)
out=dict(schema='Theory408IndependentOpeningEvidenceReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,seals=seals,unique_pins_checked=len(checked),qualification_extension=pin(OUT+'qualification-extension-review-v1.json'),mandatory_polarization_type_qualification=pin(mandatory),integral_zero_whole_binding_review=pin(D+'review-integral/completion-candidates-v1.json'),old407_evidence_changes=changes,artifact_sizes=dict(largest=largest[:5],all_under_decimal100MB=True),pending=['Exact root89 selection and fresh runtime adoption','All2299 literal binding and131 completed preservation checks against fresh continuity','Actual public postactivation execution'],mathematical_promotion=False)
freeze('initial-evidence-review-v1.json',out)
print(json.dumps(dict(status='PASS-ADVISORY',pins=len(checked),qualifications=26,hostile_tests=len(hostiles))))
