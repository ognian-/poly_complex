"""Source-check each frozen portfolio address and retain triage provenance."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    data=json.loads((ROOT/'theory301-source-probes.json').read_text());cache={};cards=[]
    used={'T299-ROUTE-solid','t299-solid','T260-ROUTE-filtered-associated-graded','t260-filtered-associated-graded'}
    guards={'T274-RESIDUAL-hodge-eight','T114-OPEN-FULL-AG-SINGULAR-SUPPORT','T149-OPEN-07','T232-RESIDUAL-DB-GEOMETRIC'}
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
    assert len(cards)==36
    install('theory301-search-reviewed.json',json_data({'schema':'Theory301SearchAdjudication-v2',
       'argument':pin('theory301-search.md'),'source_probes':pin('theory301-source-probes.json'),
       'question_pin':pin('theory301-search-questions.json'),'source_occurrences':cards,
       'source_occurrence_count':36,'mathematical_reading':['theory300-hodge.md','theory300-metric.md','theory300-native.md'],
       'mechanism_reads':[pin(p) for p in ['theory300-hodge.md','theory300-metric.md','theory300-native.md']],
       'manual_mathematics_origin':'frontier attacks and read-only corpus, not autonomous source retrieval',
       'sketch':pin('theory301-sketch.json'),'native_probes':pin('theory301-native-probes.json'),
       'autonomous_new_constructions':0,'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS36 source-anchored review occurrences')
if __name__=='__main__':build()
