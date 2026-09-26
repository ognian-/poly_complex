"""Freeze main's explicit fixed-queue decisions; no retrieval or execution."""
import json
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory278_search_audit import events

def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    queue=json.loads((ROOT/'theory278-search-source-cards.json').read_text())
    decisions={
      'root-finite':('conditional-metric-neighbour','Total covariance does not supply the integral group boundary.'),
      'relation-detector':('useful-partial','Finite difference annihilator needs the actual relation-space identification.'),
      'periodic-roos':('useful-lemma','Nilpotent inverse kernel needs explicit period and finite versus native receiver.'),
      'native-jet-producer':('source-relevant-type-mixed','Native recurrence source survives; Dolbeault gauge is not its producer.'),
      'proper-cycle-response':('unknown-nonresponsive','Forest partition residual supplies no Chow receiver or proper map.'),
      'nonflat-denial':('denial-and-open-debt','Contraction square is not resolution exactness after nonflat base change.')}
    rows=[];ids=set();pointers=[]
    for item in queue['cards']:
      for reservation in item['reservations']:
        card=reservation['card']; ids.update(card['ids'])
        row={'question':item['question']['id'],'arm':item['arm'],'slot':reservation['slot'],
          'ids':card['ids'],'kind':card['kind'],'automatic_promotions':0,'native_binding':False}
        if card['kind']=='reviewed-contract':
          row.update(verdict='source-reviewed-contract',residual=card['mechanism']['missing_producer'])
        else:
          verdict,debt=decisions[item['question']['id']]
          row.update(verdict=verdict,residual=debt)
          for p in card['candidate']['pointers']:
            with (ROOT/p['source']).open('rb') as f: f.seek(p['offset']); raw=f.read(p['length'])
            payload=json.loads(raw); payload=payload.get('payload',payload)
            assert payload['id']==p['record_id']
            pointers.append({'id':payload['id'],'source':pin(p['source']),'payload':payload})
        rows.append(row)
    assert len(rows)==24
    source_paths=['theory278-search-adjudication.md','theory278-search-review.md',
      'theory278-search-source-cards.json','theory278-search-registry.json','theory278-search-audit.json',
      'theory278-search-probe-attempt-001.json','theory278-search-probe-attempt-002.json','theory164-second-difference-detector.md',
      'toric-observer-kan-independent-reconstruction.md','coefficiented-native-lift-independent-reconstruction.md',
      'env-lean/EnvLean/Theory269Core.lean','theory275-solid.md','theory277-solid.md','theory277-hodge.md',
      'theory277-native.md','theory273-search.md','theory269.md']
    retrieval=events(ROOT/'theory278-search-attempt-001.jsonl')
    native=sum([events(ROOT/f'theory278-search-probe-attempt-{i:03d}.jsonl') for i in (1,2)],[])
    assert len(retrieval)==12 and len(native)==15
    assert sum(r.get('checker_calls',0) for r in native)==7
    assert sum(r['status']=='constructed' for r in native)==5
    assert sum(r['status']=='no-certificate' for r in native)==2
    for q in decisions:
      pair=[r for r in retrieval if r['question']['id']==q]
      assert len(pair)==2 and pair[0]['request']==pair[1]['request']
      assert pair[0]['parent_full_result']==pair[1]['parent_full_result']
    checked={'event_hashes':27,'equal_parent_pairs':6,'native_calls':7,'replayed':False}
    receipt={'schema':'Theory278MainSearchAdjudication-v1','reservations':rows,
      'source_record_occurrences':pointers,'distinct_reserved_ids':len(ids),
      'source_pins':[pin(p) for p in source_paths], 'automatic_promotions':0,
      'review_origin':'independent main source/math reading; no source score inference',
      'new_autonomous_mechanisms':0,'new_record_to_port_bindings':0,
      'curated_additional_known_recipe_families':2,'post_run_event_audit':checked}
    install('theory278-search-adjudication.json',json_data(receipt))
    install('theory278-search-review.json',json_data({
      'schema':'Theory278MainSearchReview-v1','verdict':'bounded curated experiment admitted',
      'source':pin('theory278-search-review.md'),'adjudication':pin('theory278-search-adjudication.json'),
      'native_calls':7,'checker_calls':7,'constructed':5,'primitive_rejections':2,
      'detector_products':2,'frozen_review_reservations':24,'retrieval_replayed':False,
      'native_probes_replayed':False,'default_promoted':False,'automatic_promotions':0}))
    print({'reservations':24,'distinct_ids':len(ids),'checked_source_occurrences':len(pointers)})

if __name__=='__main__':build()
