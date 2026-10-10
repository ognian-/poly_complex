import collections
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
ROOT = Path.cwd()
OUT = ROOT / 'campaign-code/theory371/analytic'
sys.path.insert(0, str(ROOT / 'apoly'))
from reviewed_frontier_search import ReviewedFrontier

def pin(p):
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),
                bytes=len(b), sha256=hashlib.sha256(b).hexdigest())

assignment = json.loads((ROOT / 'campaign-code/theory371/root/assignment-analytic-v1.json').read_text())
facets = {}
for row in assignment['incidences']:
    facets.setdefault(row['facet_id'], []).append(row)
requests = []
for parent in assignment['questions']:
    requests.append(('parent', parent['commitment_id'], parent['question']))
for facet in assignment['facet_ids']:
    debts=[]
    for row in facets[facet]:
        debt=row['remaining_operand']
        if isinstance(debt,str):
            try: debt=json.loads(debt)
            except json.JSONDecodeError: pass
        if isinstance(debt,dict):
            debt=debt.get('exact_primary_remaining_operand',debt.get('inherited_typed_remaining_operand',debt))
        debts.append(str(debt))
    requests.append(('facet',facet,(facet+' '+' '.join(dict.fromkeys(debts)))[:3900]))
requests += [
    ('orthogonal','normal-Schur-diagonal-reset','normal Schur correlation matrix Gershgorin diagonal pinching complete entropy contraction normal ancillary finite tracial conditional expectation'),
    ('orthogonal','presentation-metric-probability','duplicate output graph induced metric normalized volume law weighted Dirichlet heat change measure'),
    ('orthogonal','unbounded-entropy-tail','finite relative entropy truncation mixture conditional expectation quantitative uniform integrability channel entropy'),
    ('orthogonal','original-negative-Mellin-certificate','Laplace exponent negative fractional moment tail rate certified Gamma original clock positive quadrature totalshape normalization'),
    ('orthogonal','collapse-spectral-state','spectral probability Gibbs normalization collapsing nilmanifold Gamma trace central modes')]
files=sorted((ROOT/'literature').glob('*/mechanisms/*.jsonl'))
records=[]
for p in files:
    for line,raw in enumerate(p.read_text().splitlines(),1):
        if not raw.strip(): continue
        d=json.loads(raw)
        body=json.dumps(d,ensure_ascii=False).casefold()
        words=set(re.findall('[a-z0-9]{3,}',body))
        records.append((p,line,d,words))
stop=set('actual original source full current with from into that this question receiver remaining pending complete construct supply scoped theory facet using after before already target mathematical native producer'.split())
owner=ReviewedFrontier(json.loads((ROOT/'search-current.json').read_text()))
rows=[]
try:
    for kind,key,question in requests:
        terms=set(re.findall('[a-z0-9]{3,}',question.casefold()))-stop
        hits=[]
        for path,line,record,words in records:
            score=len(terms&words)
            if score: hits.append((score,str(path.relative_to(ROOT)),line,record))
        hits.sort(key=lambda h:(-h[0],h[1],h[2]))
        rows.append(dict(kind=kind,address=key,question=question,
            reviewed_atlas_proposal=owner.query(question,limit=3),
            fresh_literal_source_proposals=[dict(score=s,path=p,line=l,full_record=d) for s,p,l,d in hits[:3]],
            source_match_rule='literal casefold token intersection; path/line ties; candidate only',
            automatic_promotions=0,constructor_chosen=False))
    owner.verify()
finally: owner.close()
packet=dict(schema='Theory371AnalyticBeforeChoiceQuestionProposalFreeze-v1',
    baseline='1330bae11',
    blind_packet_sha256=hashlib.sha256((ROOT/'campaign-code/theory371/blind/freeze-v1.json').read_bytes()).hexdigest(),
    blind_frozen_before_corpus=True,queries=rows,
    source_mechanism_records=len(records), corpus_counts=dict(collections.Counter(str(p.relative_to(ROOT)).split('/')[1] for p,_,_,_ in records)),
    pins=[pin(ROOT/'campaign-code/theory371/root/assignment-analytic-v1.json'),pin(ROOT/'search-current.json'),pin(ROOT/'apoly/reviewed_frontier_search.py')]+[pin(p) for p in files],
    Source_instances=0,native_checker_calls=0,automatic_promotions=0,
    limits='Fresh written atlas and local literal source intake. Search has no semantic binding and no first-origin authority.')
with gzip.open(OUT/'questions-proposals-frozen-v1.json.gz','wt') as f: json.dump(packet,f,ensure_ascii=False,sort_keys=True,indent=2)
print(json.dumps(dict(queries=len(rows),facets=len(facets),parents=17,source_records=len(records),sha256=hashlib.sha256((OUT/'questions-proposals-frozen-v1.json.gz').read_bytes()).hexdigest())))
