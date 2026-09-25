"""Prospective role-portfolio experiment; never a semantic binding mechanism."""
import gzip,json,re
from collections import Counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory266_retrieval import role_rows
from theory267_retrieval import DeterministicTextIndex

REGISTRY='adjudication/theory267/operational-records-v1.jsonl.gz'
FREEZE='theory268-search-freeze.json'
POLICY={'pool':64,'review':4,'preserved_prefix':1,
 'role_interpretation':'lexical proposal-role hints from declared role/debt/claim; not mathematical types',
 'novelty':'distinct source path for added slots; no claim of lineage independence',
 'selection':'top1 then first in rank order per requested role with new source path; no fallback',
 'automatic_promotions':0}

def hints(row):
    role=str(row.get('relation_role','')).lower();text=str(row.get('text','')).lower()
    debt=str(row.get('retained_debt','')).lower();r=set()
    if any(x in role+' '+text for x in ('obstruction','counterexample','separator','impossible','missing','unfilled')):r.add('obstruction')
    if any(x in role+' '+text+' '+debt for x in ('hypothes','requires','conditional','guarded','assum')):r.add('hypothesis')
    if any(x in text for x in ('construct','witness','explicit','certificate')):r.add('witness')
    return r

def choose(pool,roles):
    selected=pool[:1];trace=[]
    for role in roles:
        if len(selected)>=4:break
        used={r['id'] for r in selected};paths={r['source']['path'] for r in selected}
        found=next((r for r in pool if r['id']not in used and r['source']['path']not in paths and role in hints(r)),None)
        trace.append({'slot_role':role,'selected':found['id']if found else None,'interpretation':'proposal hint only'})
        if found:selected.append(found)
    return selected,trace

def freeze():
    paths=[FREEZE,REGISTRY,'apoly/theory268_retrieval.py','apoly/theory267_retrieval.py','apoly/theory266_retrieval.py','apoly/theory258_lowering.py']
    install('theory268-retrieval-freeze.json',json_data({'policy':POLICY,'pins':{p:file_sha(ROOT/p) for p in paths}}))

def run():
    pin=json.loads((ROOT/'theory268-retrieval-freeze.json').read_text())
    assert pin['policy']==POLICY and all(file_sha(ROOT/p)==h for p,h in pin['pins'].items())
    index=DeterministicTextIndex(role_rows(REGISTRY),concepts=True);rows=[]
    for q in json.loads((ROOT/FREEZE).read_text())['questions']:
        r=index.search(q['question'],64);pool=r['portfolio'];new,trace=choose(pool,q['roles'])
        rows.append({**q,'pool':pool,'baseline_ids':[r['id'] for r in pool[:4]],'role_ids':[r['id'] for r in new],
          'trace':trace,'before_cap':r['before_cap']})
    result={'schema':'Theory268RolePortfolio-v1','policy':POLICY,'frozen':file_sha(ROOT/'theory268-retrieval-freeze.json'),
      'indexed_records':len(index.rows),'questions':rows,'automatic_promotions':0,'source_review_pending':True}
    install('theory268-retrieval.json.gz',gzip.compress(json_data(result),mtime=0))
    print({'questions':len(rows),'baseline':sum(len(r['baseline_ids']) for r in rows),'role':sum(len(r['role_ids']) for r in rows)})
if __name__=='__main__':
    import sys
    freeze() if sys.argv[1:]==['freeze'] else run()
