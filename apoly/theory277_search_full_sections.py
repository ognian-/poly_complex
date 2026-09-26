"""Post-run accounting only: compare every returned section without reranking."""
import json
from theory277_search import ROOT
from theory274_search import sha, write_new


def ids_by_section(result):
    out={}
    for name in ('strict','adapter_relaxed','multi_input','mixed_candidates','rejected','portfolio'):
        out[name]=sorted({rid for row in result.get(name,[]) for rid in row['ids']})
    for name in ('horns','residual_followups'):
        # Distinguish the returned record from its referenced incidence objects.
        out[name]=sorted({row['id'] for row in result.get(name,[])})
        out[name+'_referenced_incidence']=sorted({rid for row in result.get(name,[])
                                                for rid in row.get('incidence',[])})
    return out


def main():
    path=ROOT/'theory277-search-attempt-001.jsonl'
    events=[json.loads(line) for line in path.read_text().splitlines()]
    rows=[]
    for qid in dict.fromkeys(e['question']['id'] for e in events):
        block={e['arm']:e for e in events if e['question']['id']==qid}
        candidate=set(ids_by_section(block['canonical-unary']['result'])['portfolio'])
        comparisons={}
        for arm,e in block.items():
            sections=ids_by_section(e['result'])
            returned=set().union(*(set(ids) for name,ids in sections.items()
                                   if not name.endswith('_referenced_incidence')))
            comparisons[arm]={'section_ids':sections,
                'canonical_new_vs_every_returned_record':sorted(candidate-returned),
                'all_returned_record_ids_not_in_canonical_portfolio':sorted(returned-candidate),
                'not_a_precision_label':'rejected and incidence records are not admitted ingredients'}
        rows.append({'question':qid,'arms':comparisons})
    write_new(ROOT/'theory277-search-full-sections.json',{
        'schema':'Theory277EverySectionAudit-v1','events':{'path':path.name,'sha256':sha(path)},
        'origin':'post-run read-only accounting supplement; not a changed ranking or question',
        'authority':'ID accounting only, not source usefulness or mathematical compatibility',
        'questions':rows,'automatic_promotions':0})


if __name__=='__main__':
    main()
