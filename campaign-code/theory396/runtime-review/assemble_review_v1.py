from pathlib import Path
from hashlib import sha256
import json,subprocess
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
 p=D/name;p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');return pin(p)
cfg=json.loads((R/'search-current.json').read_text());old=json.loads((R/cfg['checked_source_services']['manifest']['path']).read_text())
contracts=json.loads((R/'campaign-code/theory396/root/candidate-service-contracts-v3.json').read_text());assert len(old['services'])==192
proposal=dict(old);proposal['services']=[*old['services'],*contracts['services']];proposal['root_admission_pending']=True;proposal['runtime_review_only']=True;proposal['automatic_promotions']=0
assert proposal['services'][:192]==old['services'] and len(proposal['services'])==195
registry=save('proposed-service-registry-v1.json',proposal)
review=json.loads((D/'runtime-results-v1.json').read_text());assert review['status']=='PASS'
counts={k:sum(x['status']==k for x in review['outcomes'])for k in sorted(set(x['status']for x in review['outcomes']))}
packet=dict(schema='Theory396CandidateRuntimeAdmissionReview-v1',status='PASS',role='Fresh independent prospective checked-instance runtime reviewer',root_adoption_required=True,automatic_promotions=0,registry_mutated=False,public_admission_performed=False,admitted_native_ports=0,
 reviewed_contracts=pin(R/'campaign-code/theory396/root/candidate-service-contracts-v3.json'),proposed_service_registry=registry,
 runtime_results=pin(D/'runtime-results-v1.json'),independent_zeta=pin(D/'independent-zeta-v1.json'),input_pins=pin(D/'input-pins-v1.json'),mathematical_review=pin(R/'campaign-code/theory396/review-integral-root/advisory-packet-v1.json'),
 actual_engine=[pin(R/'apoly/checked_source_service.py'),pin(R/'apoly/checked_source_service_qualified.py')],baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),
 inherited_service_count=192,proposed_service_count=195,prospective_case_count=49,case_status_counts=counts,raw_controls=6,public_unadmitted_rejections=3,
 defects_resolved=[dict(id='guard-status-dispatch',before=pin(D/'pre-fix-hostile-v1.json'),finding='Uppercase REJECTED yielded outer execution-failed; v3 file adapter uses lowercase rejected and catches RecursionError.',status='verified-fixed'),dict(id='bar-differential-field',finding='v1 differential_F_n denoted suspended Hom differential rather than literal dF_n. v2 bar output names both separately and changes schema to Witness-v2.',witness=pin(D/'outputs/bar-independent-nonzero.json'),hand_value='F2=(4/49,0,4/49,0,4/49,0); dF2=(-4/49,-4/49,-4/49,0,0,0,0); suspended Hom differential zero.',status='verified-fixed')],
 mathematics_depth=['Three independently implemented dense six-by-six expectation calculations, each 108 rational matrix entry comparisons; actual offdiagonal PF value zero.', 'Independent hand calculation of nonzero F2 and its two differentials on actual two-face basis with weights (1/7,2/7,4/7). All finite arity theorem relies on separately reviewed written induction; not independently reimplemented at every arity.', 'Fresh original-spectrum direct sum of 84 levels at s=4-3i with a proved positive tail majorant and 512-bit balls, compared to service zeta and Gamma-product 80-bit enclosures.', 'Read the AF order and zeta derivations and the independent integral/root mathematical review; no claim of separate reproving of geometric realization.'],
 guards=['Services remain separately callable checked instances, not native atlas composition.', 'AF input is the actual labelled receiver with fixed retained PF state and base correction 4; noncommuting orders are valid computed results.', 'Bar declared faithful weights and suspended signs remain choices; no physical state, analytic completion or primitive original single-recorder 2-cell follows.', 'Zeta uses fixed Hilbert-space spectrum, excludes unresolved and removable real denominator points; heat integral only Re(s)>2; other values are meromorphic continuation.', 'Final public activation and admitted-registry replay remain root responsibilities; this review deliberately bypasses only not-yet-created admission and uses the actual strict parser and execution core.'],
 source_effort=dict(substantive_review_units=12,protected_paper_to_execution_units=0,reason='Runtime validation consumes already read source mathematics; no duplicated fresh source credit.'))
save('advisory-packet-v1.json',packet)
paths=[p for p in D.rglob('*')if p.is_file()and p.name!='seal-v1.json'and '__pycache__'not in p.parts]
save('seal-v1.json',dict(schema='Theory396RuntimeReviewSeal-v1',files=[pin(p)for p in sorted(paths)],automatic_promotions=0))
print(json.dumps(dict(status='PASS',counts=counts,registry=registry,packet=pin(D/'advisory-packet-v1.json'))))
