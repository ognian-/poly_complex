"""Read-only publication preparation audit; no publication or Git operations."""
from pathlib import Path
import json,hashlib,ast,re
P=Path(__file__).resolve().parent;ROOT=P.parents[2];C=P.parent
def pin(p):
    p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(name,d):
    p=P/name;assert not p.exists();p.write_text(json.dumps(d,indent=2)+'\n')
draft=json.loads((C/'root/selected-records-draft-v1.json').read_text())
assert len(draft['records'])==len({r['id']for r in draft['records']})==37
prior=json.loads((ROOT/'atlas-deltas/theory384/checked-source-services-v1.json').read_text())
assert len(prior['services'])==70
runtime_scope=json.loads((C/'review-runtime/prospective-scope-v1.json').read_text())
assert runtime_scope['planned_services']==18 and runtime_scope['inherited_contracts_not_to_replay']==70
modules=['publish_scoped_math_v1.py','assemble_records_v1.py','finalize_continuity_v1.py','preflight_v1.py','input_versions_v1.py','campaign_context_v1.py','publication_io_v1.py','run_publication_v1.py']
for name in modules:ast.parse((C/'publication-prep-v2'/name).read_text())
same_modules={name:(C/'publication-prep-v2'/name).read_bytes()==(C/'publication-prep'/name).read_bytes()for name in ['campaign_context_v1.py','input_versions_v1.py']}
findings=[dict(id='README-v1-path',severity='operational-documentation',path='campaign-code/theory385/publication-prep-v2/README.md',finding='All fenced commands still point to publication-prep, not root-adopted publication-prep-v2.',recommendation='Use the adopted v2 runner for dry run/apply/activation and update the v2 README command paths before relying on it.'),dict(id='closure-import-prep-v1',severity='version-provenance',path='campaign-code/theory385/closure-prep/finish_campaign_v1.py',finding='Closure imports context/version helpers from publication-prep. The two relevant modules are currently byte-identical to adopted v2, so present behavior matches.',recommendation='Prefer adopted v2 import path in a deliberate root-reviewed closure preparation update.'),dict(id='manual-receipt-destination',severity='handoff',path='campaign-code/theory385/closure-prep/finish_campaign_v1.py',finding='Closure consumes review-runtime/manual-validation/review-v1.json; fresh manual execution assigned to review-publication.',recommendation='Root should point closure to the review-publication receipt, or create an exact documented copy at the expected location. Avoid independent duplicate replay.'),dict(id='dynamic-counts',severity='pass',finding='Publication and closure derive selected record and checked-service counts from the explicit root contract, receipts and actual predecessor prefix; no hardcoded historical32record or15service execution count found.',expected=dict(scoped_records=37,new_services=18,inherited_services=70,total_services=88)),dict(id='no-math-replay',severity='boundary',finding='This audit parses preparation and will execute literal current manual commands after publication. It does not replay inherited mathematical services or assert source theorems.')]
put('preparation-audit-v1.json',dict(schema='Theory385PublicationPreparationAudit-v1',status='PASS-WITH-HANDOFF-FINDINGS',inputs=[pin(C/'root/selected-records-draft-v1.json'),pin(C/'review-runtime/prospective-scope-v1.json'),pin(C/'root/engineering-adoption-v1.json')],preparation=[pin(C/'publication-prep-v2'/name)for name in modules],closure=pin(C/'closure-prep/finish_campaign_v1.py'),context_and_version_helpers_identical=same_modules,findings=findings,counts=dict(records=37,new_services=18,inherited_services=70,total_services=88,native_rules=427,native_interfaces=439),root_mutations=False,automatic_promotions=0))
# The final ambient coefficient check was already underway when the geometry
# seal closed. Freeze those append-only additions here without rewriting it.
supp=[C/'review-geometry'/name for name in ['independent_ambient_v1.py','independent-ambient-v1.json','independent-ambient-run-v1.log']]
assert 'PASS' in supp[-1].read_text()
put('geometry-ambient-supplement-seal-v1.json',dict(schema='Theory385GeometryReviewSupplementSeal-v1',primary_review_seal=pin(C/'review-geometry/seal-v1.json'),files=[pin(p)for p in supp],statement='Fourteen actual exterior-product columns independently checked at selected zero and nonzero ambient entries, including repeated Poincare products and each block family.',existing_geometry_seal_unchanged=True,automatic_promotions=0))
print('PASS preparation audit;37clauses,18newservices; three handoff findings')
