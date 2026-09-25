"""Freeze the evaluated engine before revealing independently authored questions."""
from datetime import datetime,timezone
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory259_routing import FusedSearch

def build():
    engine=FusedSearch()
    try:
        paths=['apoly/theory259_freeze.py','apoly/theory259_development.py',
          'apoly/theory258_search.py','apoly/theory258_live_search.py',
          'apoly/theory253_global_index.py','apoly/theory259_routing.py',
          'apoly/theory259_incidence.py','apoly/theory259_receivers.py',
          'theory259-evaluation-protocol.md','theory259-main-receiver-review.md',
          'theory259-incidence.md','theory259-receivers.md',
          'adjudication/theory259/development-v2.json',
          'adjudication/theory259/receivers-native-v1.json',
          'apoly/test_theory259_independent.py','theory259-independent-review.md']
        packet={'schema':'Theory259ImplementationFreeze-v1',
          'created_utc':datetime.now(timezone.utc).isoformat(),
          'baseline':'c908a55c36be8fbb3a0c946af17f99a9159f9ae9',
          'files':{**engine.pins,**{p:file_sha(ROOT/p) for p in paths}},
          'question_deck':{'path':'theory259-blind-questions.json','sha256':file_sha(ROOT/'theory259-blind-questions.json')},
          'key':{'path':'theory259-blind-key.json','sha256':file_sha(ROOT/'theory259-blind-key.json')},
          'descriptors':engine.router.rows,'descriptor_count':len(engine.router.rows),
          'atlas_scope':'same Theory258 v2 atlas/grammar/coordinates for all four arms',
          'reviewed_registry':engine.registry,'reviewed_records':55974,
          'new_bulk_registry_evaluated':False,
          'registry_guard':'new 83961-record union is a later live publication; no heldout score inferred for it',
          'review_card_cap_per_arm':4,'constructor_probe_cap_per_question_per_arm':1,
          'implementer_has_read_new_questions':False,'implementer_has_read_new_key':False,
          'implementer_has_read_new_corpus':False,'automatic_promotions':0}
        install('adjudication/theory259/implementation-freeze-v1.json',json_data(packet))
        print({'frozen_files':len(packet['files']),'descriptors':packet['descriptor_count'],
          'heldout_still_sealed':True})
    finally:engine.close()

if __name__=='__main__':build()
