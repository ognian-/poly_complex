"""Source-check each frozen portfolio address and retain triage provenance."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    data=json.loads((ROOT/'theory298-source-probes.json').read_text());cache={};cards=[]
    used={'P44792','P44807','P44827'}
    guards={'P11551','P11885','T165-RES-RESULT-003','T164-RES-RESULT-007','T165-NEGATIVE-027','T160-NEGATIVE-015'}
    for q in data['queries']:
        for arm in ('metadata','reviewed_roles'):
            for card in q['result'][arm]['portfolio']:
                src=card['source'];p=src['path'];assert file_sha(ROOT/p)==src['sha256']
                if p not in cache:
                    if p.endswith('.jsonl'):
                        rows=[json.loads(l) for l in (ROOT/p).read_text().splitlines()]
                        cache[p]=[r.get('payload',r) for r in rows]
                    else:
                        raw=json.loads((ROOT/p).read_text())
                        cache[p]=[r for c in ('nodes','edges','higher_cells','proof_routes','residual_signatures','productions') for r in raw.get(c,[])]
                matches=[r for r in cache[p] if r.get('id')==card['id']];assert len(matches)==1,card['id']
                label=('known inherited mechanism, not a new producer' if card['id'] in used else
                       'useful named guard or conditional target; not a producer' if card['id'] in guards else
                       'metadata/receiver contact only; no new matching construction established')
                cards.append({'question':q['question']['id'],'arm':arm,'id':card['id'],'source':src,
                              'exact_record':matches[0],'adjudication':label,'native_binding':False})
    assert len(cards)==48
    install('theory298-search-reviewed.json',json_data({'schema':'Theory298SearchAdjudication-v2',
       'argument':pin('theory298-search.md'),'source_probes':pin('theory298-source-probes.json'),
       'question_pin':pin('theory298-search-questions.json'),'source_occurrences':cards,
       'source_occurrence_count':48,'mathematical_reading':['theory177-dual-frame-generalization.md',
          'theory218-semantic-fixed-point-218.md','theory225-stabilizer-transfer-fixed-point.md'],
       'mechanism_reads':[pin(p) for p in ['theory177-dual-frame-generalization.md',
          'theory218-semantic-fixed-point-218.md','theory225-stabilizer-transfer-fixed-point.md']],
       'manual_mathematics_origin':'frontier attacks and read-only corpus, not autonomous source retrieval',
       'sketch':pin('theory298-sketch.json'),'native_probes':pin('theory298-native-probes-reviewed.json'),
       'autonomous_new_constructions':0,'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS48 source-anchored review occurrences')
if __name__=='__main__':build()
