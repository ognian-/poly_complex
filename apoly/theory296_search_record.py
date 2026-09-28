"""Freeze manual portfolio adjudication and actual operational evidence."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    old=json.loads((ROOT/'theory296-source-probes.json').read_text())
    parity=json.loads((ROOT/'theory296-source-parity.json').read_text())
    assert len(parity['queries'])==5 and all(r['exact_result_parity_except_additive_pins'] for r in parity['queries'])
    reviewed=[];cache={}
    for row in old['queries']:
        for arm in ('metadata','reviewed_roles'):
            for card in row['result'][arm]['portfolio']:
                source=card['source'];assert file_sha(ROOT/source['path'])==source['sha256']
                path=source['path']
                if path not in cache:
                    raw=(ROOT/path).read_text()
                    if path.endswith('.jsonl'):
                        rows=[json.loads(line) for line in raw.splitlines()]
                        cache[path]=[r.get('payload',r) for r in rows]
                    else:
                        data=json.loads(raw)
                        cache[path]=[r for key in ('nodes','edges','higher_cells','proof_routes','residual_signatures') for r in data.get(key,[])]
                found=[r for r in cache[path] if r.get('id')==card['id']]
                assert len(found)==1,card['id']
                reviewed.append({'question':row['question']['id'],'arm':arm,'id':card['id'],
                    'source':source,'exact_source_row':found[0],
                    'classification':'advisory contact; use written per-question receiver adjudication',
                    'native_binding':False})
    assert len(reviewed)==40
    install('theory296-search.json',json_data({'schema':'Theory296SearchAdjudication-v1',
      'origin':'frontier-authored after mathematical development; not blind discovery',
      'argument':pin('theory296-search.md'),'questions':pin('theory296-search-questions.json'),
      'source_profile':pin('theory296-source-probes.json'),'parity':pin('theory296-source-parity.json'),
      'card_review':pin('theory296-source-card-review.json'),
      'construction_review':pin('theory296-search-review.json'),
      'independent_search_review':pin('theory296-review-search.json'),
      'source_occurrences_checked':reviewed,'occurrence_count':40,
      'native_probes':pin('theory296-native-probes-v2.json'),'sketch':pin('theory296-sketch.json'),
      'ranker_changed':False,'blind_new_constructions_claimed':0,'source_record_bindings':0,
      'current_data_endpoint_checks':'theory296-validation.json','automatic_promotions':0}))
    print('PASS forty exact source anchors and search synthesis')
if __name__=='__main__':build()
