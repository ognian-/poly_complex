"""Main summary of an immutable prospective pilot, not a new search run."""
from theory257_adjudication import ROOT, install, json_data, file_sha
import json
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
if __name__=='__main__':
    a=read('theory276-search-audit.json')
    assert a['event_hash_checks']==21 and len(a['outcomes'])==7
    assert all(not q['arms']['t275-matched']['mixed_new_vs_all_baseline_sections'] for q in a['outcomes'])
    install('theory276-search.json',json_data({
      'schema':'Theory276MainSearchSummary-v1','actual_runs':21,'fresh_questions':6,
      'known_calibrations':1,'indexed_records':237089,'native_checker_calls':0,
      'first_card_reservations':21,'new_ingredients_over_matched':0,
      'source_supported_new_constructions_admitted':0,'default_policy_promoted':False,
      'aggregate_cost_guard':True,'duplicate_unary_failure_retained':True,
      'lost_contact':'T217-CANDIDATE-05','automatic_promotions':0,
      'authority':'bounded symbolic comparison plus main receiver adjudication',
      'pins':[pin(p) for p in ['theory276-search.md','theory276-search-audit.json',
          'theory276-search-adjudication.md','theory276-search-review.json',
          'theory276-search-freeze-001.json','theory276-search-freeze-002.json']]}))
    install('theory276-search-adjudication.json',json_data({
      'schema':'Theory276MainSearchAdjudication-v1',
      'argument':pin('theory276-search-adjudication.md'),
      'independent_review':pin('theory276-search-review.json'),
      'fixed_queue':pin('theory276-search-source-cards.json'),
      'reservations':21,'unique_source_records':20,
      'new_native_constructions_admitted':0,'default_policy_promoted':False,
      'decision':'retain existing mechanisms, negative controls and receiver mismatches; no automatic joins',
      'automatic_promotions':0}))
