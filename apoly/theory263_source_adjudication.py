"""Main-fixed interpretation of the frozen source-role retrieval contrast."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha

VERDICTS={
 'T130-OPEN-01':('useful-missing-input','Named perfect object, chain basis and Atiyah cocycle still unsupplied.'),
 'coord-t252-filtered-hensel':('useful-scope-contact','Finite simple-root gain does not supply arbitrary uniform completed transport.'),
 'WCS-REVIEW-1534':('weak-history-only','Saved geodesic question; label-based cyclic proposal, no native metric.'),
 'WCS-REVIEW-1227':('weak-history-only','Same saved geodesic question, not an independent construction.'),
 'WCS-REVIEW-1593':('weak-history-only','Same saved geodesic question; no receiver-level fold bound.'),
 't143-h-reflect-T143-C-06':('useful-historical-reopening','Open three-input specialization horn; no nearby regulator yet.'),
 'coord-t197-small-diagonal-invariant-chow':('useful-guard-separator','Non-CM tautological carrier differs from Gaussian-CM all-powers carrier.'),
 'T221-RESIDUAL-BENCHMARK-6':('useful-missing-input','Finite action lacks measurable boundary, global building and ambient extension.'),
 'T157-SCOPE-04':('useful-guard-separator','Unitary relative dagger alone is not the5.8 nonlinear moment construction.')}
def build():
    path='theory263-source-search-runs.json';d=json.loads((ROOT/path).read_text())
    observed={r for q in d['differences'] for r in q['new_to_review_cap']}
    assert observed==set(VERDICTS)
    rows=[]
    for diff in d['differences']:
        after=next(q for q in d['arms']['after']['questions'] if q['id']==diff['id'])
        cards={r['id']:r for r in after['result']['reviewed_roles']['portfolio']}
        for rid in diff['new_to_review_cap']:
            status,reason=VERDICTS[rid]
            rows.append({'question':diff['id'],'record_id':rid,'verdict':status,'argument':reason,
              'source':cards[rid]['source'],'underlying_card_authority':cards[rid]['authority'],
              'native_binding':False,'new_theorem':False,'main_adjudicated':True})
    install('theory263-source-search-adjudication.json',json_data({'schema':'Theory263SourceReview-v1',
      'input':{'path':path,'sha256':file_sha(ROOT/path)},'argument':{'path':'theory263-source-search-review.md',
        'sha256':file_sha(ROOT/'theory263-source-search-review.md')},
      'changed_questions':7,'new_review_occurrences':9,'useful_scoped_contacts':6,'weak_saved_histories':3,
      'decisions':rows,'same_math_discovery_independent_of_delta':'S05 tree-Fisher contact exists in both arms',
      'new_executable_bindings':0,'automatic_promotions':0,'whole_atlas_recall_claimed':False}))

if __name__=='__main__':build()
