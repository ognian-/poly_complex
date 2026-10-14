"""Preserve the exact inherited closure schema while versioning review evidence."""
from review_publication_v1 import ROOT,D,H,OUT,SEL,read,pin,check,refs,freeze
from copy import deepcopy
import json,sys

v2path=OUT+'local-binding-review-v2.json'
v3path=OUT+'local-binding-review-v3.json'
review=deepcopy(read(v2path))
review.update(schema='Theory406IndependentExactBindingReview-v1',previous_review=pin(v2path),previous_review_qualification='The v2 receipt correctly reviewed the two discovery corrections, but named a v2 schema unsupported by the exact inherited closure helper. This append-only revision preserves its mathematical content and uses the established v1 schema; positive artifact revisions and schema revisions are distinct.',schema_compatibility_qualification='Only the schema tag and version provenance change. The exact pinned effective review_count_view requires Theory406IndependentExactBindingReview-v1; no mathematical or binding decision changes.')
freeze('local-binding-review-v3.json',review)
sys.path.insert(0,str(ROOT/D/'publication-engineering'))
from review_count_view_v1 import review_count_view
counted,projection=review_count_view(review,pin(v3path),review['opening_operative_view'],pin(SEL),read,pin)
assert counted['old_completed_inputs']==counted['total_completed_inputs']==128
assert counted['pending_bindings']==2302 and counted['new_whole_binding_closures']==0
freeze('closure-schema-review-v1.json',dict(schema='Theory406IndependentReviewClosureCompatibility-v1',status='PASS-ADVISORY',automatic_promotions=0,review=pin(v3path),implementation=pin(D+'publication-engineering/review_count_view_v1.py'),derived_counts=projection,mathematics_changed=False,actual_effective_helper_executed=True))
names=['evidence-review-v1.json','current-selection-review-v1.json','historical-qualification-review-v1.json','integration-routing-review-v1.json','local-binding-review-v3.json','closure-schema-review-v1.json']
freeze('advisory-packet-v1.json',dict(schema='Theory406IndependentPublicationAdvisory-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,selected_records=pin(SEL),continuity_advisory=review['continuity_advisory'],operative_reviews=[pin(OUT+n)for n in names],local_binding_independent_review=pin(v3path),public_activation_performed=False,mathematical_promotion=False,remaining_required_work=['Actual public406 search/service/manual execution.','Official closure checks and clean committed/pushed equality.'],bounded_conclusion='The exact89 selected records retain all independent qualifications and scoped authority. Historical Eomega erratum appends to the mandatory current qualification list with exact historical provenance. Complete2302 pending/128 completed/5353 context partitions persist; two new discovery summaries are corrected without dropping consumers. The actual closure helper accepts the final binding receipt.'))
files=[pin(str(p.relative_to(ROOT)))for p in sorted((ROOT/OUT).iterdir())if p.is_file()and p.name!='seal-v1.json']
freeze('seal-v1.json',dict(schema='Theory406IndependentPublicationSeal-v1',status='SEALED',automatic_promotions=0,files=files,operative_advisory=pin(OUT+'advisory-packet-v1.json'),historical_reviews_retained=['local-binding-review-v1.json','local-binding-review-v2.json'],root_adoption_required=True))
print(json.dumps(dict(status='PASS-ADVISORY',advisory=pin(OUT+'advisory-packet-v1.json'),local_binding_review=pin(v3path),seal=pin(OUT+'seal-v1.json'))))
