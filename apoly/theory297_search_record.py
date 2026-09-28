"""Source-check each frozen portfolio address and retain triage provenance."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    data=json.loads((ROOT/'theory297-source-probes.json').read_text());cache={};cards=[]
    used={'kcn-Parseval-rank-skip','t147-result-11','t147-work-6146','t146-work-6088','T147-WORK-6144'}
    guards={'T149-OPEN-03','T150-OPEN-06','P44801','T230-RESIDUAL-CONTINUOUS-TOWER'}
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
                label=('reopened mechanism; actual written source read for main RDIC/Kahler comparison' if card['id'] in used else
                       'useful named guard or conditional target; not a producer' if card['id'] in guards else
                       'metadata/receiver contact only; no new matching construction established')
                cards.append({'question':q['question']['id'],'arm':arm,'id':card['id'],'source':src,
                              'exact_record':matches[0],'adjudication':label,'native_binding':False})
    assert len(cards)==36
    install('theory297-search-reviewed.json',json_data({'schema':'Theory297SearchAdjudication-v2',
       'argument':pin('theory297-search.md'),'source_probes':pin('theory297-source-probes.json'),
       'question_pin':pin('theory297-search-questions.json'),'source_occurrences':cards,
       'source_occurrence_count':36,'mathematical_reading':['kahler-presentation-independence-sector.md',
          'kahler-conjecture-5-8-verdict.md','theory147-Stinespring-defect-factor.md',
          'theory147-compression-leakage-factor.md','theory146-compression-leakage-corollary.md'],
       'mechanism_reads':[pin(p) for p in ['kahler-presentation-independence-sector.md',
          'kahler-conjecture-5-8-verdict.md','theory147-Stinespring-defect-factor.md',
          'theory147-compression-leakage-factor.md','theory146-compression-leakage-corollary.md']],
       'new_manual_source_assisted_result':pin('theory297-kahler.md'),
       'sketch':pin('theory297-sketch.json'),'native_probes':pin('theory297-native-probes-reviewed.json'),
       'autonomous_new_constructions':0,'source_record_bindings':0,'automatic_promotions':0}))
    print('PASS36 source-anchored review occurrences')
if __name__=='__main__':build()
