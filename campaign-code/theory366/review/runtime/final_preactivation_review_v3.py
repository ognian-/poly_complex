"""Seal the independently reviewed v5/current-v2 preparation; root activation only."""
from hashlib import sha256
import ast
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
checks=[]
def check(name,condition):
    if not condition:raise AssertionError(name)
    checks.append(dict(name=name,passed=True))
def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(path):return json.loads((ROOT/path).read_text())

P='campaign-code/theory366/runtime-prep/'
changes={
 'theory366-source-context-manifest-v1.json':'theory366-source-context-manifest-v2.json',
 'theory366-external-sourcecards-v1.json':'theory366-external-sourcecards-v2.json',
 'theory366-publication.json':'theory366-publication-v2.json',
 'atlas-deltas/theory366/atlas/manifest.json':'atlas-deltas/theory366/atlas/manifest-v2.json',
}
v4=(ROOT/(P+'backend-draft-v4.py')).read_text();v5=(ROOT/(P+'backend-draft-v5.py')).read_text()
for old,new in changes.items():v4=v4.replace(old,new)
check('v5 differs from isolated v4 only by four reviewed current path replacements',v4==v5)
ast.parse(v5)
helper=(ROOT/(P+'freeze_dependencies_v3.py')).read_text();ast.parse(helper)
check('helper v3 uses actual explicit31 count and final source/current records',
      "parser.add_argument('--expected-facets', type=int, required=True)"in helper
      and all(v in helper for v in changes.values()))
check('helper v3 pins live qualifications and qualified publisher without traversing historical references',
      all(s in helper for s in ('current_metadata_qualification','metadata_qualification','qualified_publisher','root_address_qualification'))
      and 'historical_same_campaign'in helper is False)
oldsource=read('theory366-source-context-manifest-v1.json');source=read('theory366-source-context-manifest-v2.json')
expected=json.loads(json.dumps(oldsource['new_sources']));expected[26]['end_line']=660
check('exact source qualification changes only erroneous EOF endpoint',source['new_sources']==expected)
qualification=read('theory366-current-metadata-qualification-v1.json')
check('qualification preserves mathematical/source/native evidence',qualification['adjudicated_by']=='root'
      and qualification['mathematical_proofs_changed']is False and qualification['native_services_changed']is False
      and qualification['source_bytes_changed']is False and qualification['old_records_retained']is True)
check('qualified source manifest points to exact root qualification',
      source['root_address_qualification']['sha256']==pin('theory366-current-metadata-qualification-v1.json')['sha256'])
oldcards=read('theory366-external-sourcecards-v1.json');cards=read('theory366-external-sourcecards-v2.json')
check('all13 external card bodies remain exactly unchanged',cards['cards']==oldcards['cards']and len(cards['cards'])==13)
check('external current source address and digest refer to qualified v2',
      cards['selected_source_manifest']['path']=='theory366-source-context-manifest-v2.json'
      and cards['selected_source_manifest']['sha256']==pin('theory366-source-context-manifest-v2.json')['sha256'])
oldatlas=read('atlas-deltas/theory366/atlas/manifest.json');atlas=read('atlas-deltas/theory366/atlas/manifest-v2.json')
for key in oldatlas:
    if key not in ('top_level_overlay','target_semantic_digest'):check('atlas mathematical field unchanged '+key,atlas[key]==oldatlas[key])
overlay=atlas['top_level_overlay']
check('actual atlas current overlay has exactly the reviewed identities',all(
      overlay[k]==v for k,v in qualification['current_overlay_corrections'].items()))
check('prior current361 metadata remains explicitly historical',
      overlay['historical_inherited_current_metadata']=={k:oldatlas['top_level_overlay'][k]for k in qualification['current_overlay_corrections']})
check('atlas qualification digest pinned',overlay['current_metadata_qualification']['sha256']==pin('theory366-current-metadata-qualification-v1.json')['sha256'])
oldpub=read('theory366-publication.json');pub=read('theory366-publication-v2.json')
for key in ('new_counts','global_counts','grammar_added','grammar_total','coordinates_added','coordinate_total','work_addresses'):
    check('publication mathematical counts/addresses unchanged '+key,pub[key]==oldpub[key])
check('current publication selects qualified actual atlas',pub['current']['atlas']=='atlas-deltas/theory366/atlas/manifest-v2.json')
readback=read('campaign-code/theory366/review/runtime/current-data-readback-receipt-v2.json')
check('independent final current-data readback passed required counts',readback['status'].startswith('PASS')
      and [readback[k]for k in ('full_original_questions','current_facets','written_mechanism_contracts','external_cards','source_rows')]==[63,31,27,13,47])
for ref in readback['pins']:check('readback live pin still exact '+ref['path'],pin(ref['path'])['sha256']==ref['sha256'])
paths=(P+'backend-draft-v5.py',P+'cli-draft-v1.py',P+'freeze_dependencies_v3.py',
    'theory366-source-context-manifest-v2.json','theory366-external-sourcecards-v2.json',
    'theory366-publication-v2.json','atlas-deltas/theory366/atlas/manifest-v2.json',
    'theory366-current-metadata-qualification-v1.json','campaign-code/theory366/root/qualify_current_v1.py',
    'campaign-code/theory366/review/runtime/static-review-receipt-v1.json',
    'campaign-code/theory366/review/runtime/static-review-addendum-v2.json',
    'campaign-code/theory366/review/runtime/current-data-readback-failed-v1.json',
    'campaign-code/theory366/review/runtime/current-data-readback-receipt-v2.json',
    'campaign-code/theory366/review/runtime/final_preactivation_review_v3.py')
receipt=dict(schema='Theory366IndependentFinalPreactivationRuntimeReview-v3',
    status='PASS REVIEWED PREPARATION; root freeze/installation/activation pending',
    checks=checks,pins=[pin(p)for p in paths],current=pub['current'],
    full_original_questions=63,current_facets=31,written_mechanism_contracts=27,external_cards=13,source_rows=47,
    independent_current_record_checks=len(readback['checks']),independent_exact_source_spans=len(readback['exact_source_spans']),
    inherited_native_rules=423,inherited_native_interfaces=435,new_native_rules=0,new_native_interfaces=0,
    recommended_backend=P+'backend-draft-v5.py',recommended_freeze_helper=P+'freeze_dependencies_v3.py',
    Source_backend_instances=0,native_engine_instances=0,global_mutations=0,automatic_promotions=0,
    root_activation_pending=True,
    limits=['Independent structural/schema/source evidence review only; no new mathematical adjudication or automatic promotion.',
        'Root must explicitly accept review, freeze actual31 facets, install exact reviewed bytes and change the sole activation digest.',
        'Actual current public Source portfolio and bounded CLI/native/fail-stop controls remain required after activation.'])
with (HERE/'final-preactivation-review-v3.json').open('x')as h:json.dump(receipt,h,sort_keys=True,indent=2);h.write('\n')
print(json.dumps(dict(status=receipt['status'],checks=len(checks),Source_backend_instances=0),sort_keys=True))
