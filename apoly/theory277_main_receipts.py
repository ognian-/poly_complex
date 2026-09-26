"""Main's fixed source-card adjudication; no retrieval rerun or automatic admission."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    cards=json.loads((ROOT/'theory277-search-source-cards.json').read_text())['cards']
    ids=set();pointers=[]
    for card in cards:
        for selected in card['selected']:
            for p in selected['candidate']['pointers']:
                path=ROOT/p['source']
                assert file_sha(path)==p['source_digest']
                with path.open('rb') as stream:
                    stream.seek(p['offset']);raw=stream.read(p['length'])
                wrapped=json.loads(raw)
                record=wrapped.get('payload',wrapped)
                assert record['id']==p['record_id']
                ids.add(record['id']);pointers.append(p)
    assert len(cards)==18 and len(ids)==13
    sources=['evidence/Residual-local-system-naturality-v1.json',
      'evidence/Coefficiented-native-lift-independent-reconstruction-v1.json',
      'evidence/Retrospective-wave-two-promoted-grammar-v1.json',
      'theory121-root-wonderful.md','evidence/Theory121-weighted-boundary-fold-v1.json',
      'work-3266.md','work-3267.md','work-3268.md','theory274-mellin.md',
      'theory222-benchmarks.json','theory218-discovery.json',
      'theory177-weighted-boundary-conjugation.md','theory130-order21-weighted-normalization.md',
      'theory167-affine-Hecke-relations.md','theory186-exponentwise-criterion.md',
      'theory273-search.md','theory273-probe-feedback.json']
    receipt={'schema':'Theory277MainSearchReview-v1','review':pin('theory277-search-review.md'),
      'queue':pin('theory277-search-source-cards.json'),'reservations':18,'distinct_pointed_records':13,
      'record_ids':sorted(ids),'checked_pointers':pointers,'source_deep_reading':[pin(p) for p in sources],
      'implementation':[pin(p) for p in ['apoly/theory277_search.py','apoly/theory277_search_probe_v2.py']],
      'audit':pin('theory277-search-audit.json'),'all_sections':pin('theory277-search-full-sections.json'),
      'probes':pin('theory277-search-probes.json'),'source_usefulness':'per-record judgments in reviewed prose; not inferred from scores',
      'conditional_reopening':'Theory121 nested carrier plus actual divisor orders/measure discrepancy',
      'reopening_origin':'manual idea already considered, then source-deep historical attachment; not arm-specific gain',
      'policy_promoted':False,'automatic_promotions':0}
    receipt['harness_development']='Initial pointer check expected a bare ID and stopped on a collection/ordinal/payload wrapper before writing receipts; final reader unwraps literal payload. No record or mathematical judgment changed.'
    install('theory277-search-review.json',json_data(receipt))
    install('theory277-search-adjudication.json',json_data({
      'schema':'Theory277MainSearchAdjudication-v1','source':pin('theory277-search-adjudication.md'),
      'review':pin('theory277-search-review.json'),'native_addition':pin('theory277-native.json'),
      'mathematical_admission':pin('theory277-main-integration.md'),
      'default_ranking_changed':False,'new_native_rule':'weighted-root-exact',
      'native_origin':'later main mathematics, excluded from frozen search gains','automatic_promotions':0}))
    print('PASS 18 fixed reservations /13 exact IDs, source pins and main review')

if __name__=='__main__':build()
