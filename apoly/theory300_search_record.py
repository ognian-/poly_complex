"""Source-check each frozen portfolio address and retain triage provenance."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    data=json.loads((ROOT/'theory300-source-probes.json').read_text());cache={};cards=[]
    used=set()
    guards=set()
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
    install('theory300-search-reviewed.json',json_data({'schema':'Theory300SearchAdjudication-v2',
       'argument':pin('theory300-search.md'),'source_probes':pin('theory300-source-probes.json'),
       'question_pin':pin('theory300-search-questions.json'),'source_occurrences':cards,
       'source_occurrence_count':36,'mathematical_reading':['theory297-geometry.md','theory299-metric.md','theory299-native.md'],
       'mechanism_reads':[pin(p) for p in ['theory297-geometry.md','theory299-metric.md','theory299-native.md']],
       'manual_mathematics_origin':'frontier attacks and read-only corpus, not autonomous source retrieval',
       'sketch':pin('theory300-sketch.json'),'native_probes':pin('theory300-native-probes-v2.json'),
       'autonomous_new_constructions':0,'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS36 source-anchored review occurrences')
if __name__=='__main__':build()
