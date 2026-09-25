"""Deterministic source-memory retrieval with explicit query-side anchor slots.

Anchors are manually supplied lexical receiver cues, not inferred mathematical
types. No record becomes executable; abstention is bounded to the candidate pool.
"""
from collections import Counter
import argparse
import gzip
import json
import math
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory258_search import TextIndex
from theory258_lowering import tokens
from theory266_retrieval import role_rows, digest

REGISTRY='adjudication/theory266/operational-records-v1.jsonl.gz'
FREEZE='theory267-retrieval-freeze.json'
POLICY={'pool_cap':64,'review_cap':4,'baseline_prefix':1,
        'intervention':'keep top1; fill at most3 slots in baseline order with all explicit anchor tokens; no fallback',
        'anchors_are_types':False,'sorted_query_tokens':True,
        'automatic_promotions':0}
QUESTIONS=[
 ('R01','Does a nearby regulator cycle survive proper contraction to the central fibre after exceptional support is forgotten?',['nearby','cycle']),
 ('R02','Which compact coefficient hypothesis allows solid tensor products to commute with a right-bounded product tower?',['compact','product']),
 ('R03','Can an ordered product of conjugated relators be expanded into native legal presentation moves?',['relator','conjugator']),
 ('R04','Which positive trace and Lefschetz supertrace comparison retains its actual spectral receiver?',['trace','supertrace']),
 ('R05','Can a finite-free condensed comparison be extended to an unbounded completion receiver?',['condensed','finite']),
 ('R06','Which complete factorization producer is missing between a prime-index observer and a Lucas certificate?',['factorization','prime']),
 ('R07','How does relative rank retain object-per-dimension semantics at different attachment interfaces?',['relative','rank']),
 ('R08','Can prime digit curiosities alone manufacture an arbitrary Hodge cycle?',['primality','hodge']),
]


class DeterministicTextIndex(TextIndex):
    def search(self,question,limit=4):
        qt=tokens(question,concepts=self.concepts);counts=Counter();scores=Counter()
        # Accumulate each row in the same token order across PYTHONHASHSEEDs.
        for t in sorted(qt):
            ids=self.postings.get(t,())
            weight=math.log(1+len(self.rows)/(1+len(ids)))
            for rid in ids:
                counts[rid]+=1;scores[rid]+=weight
        ranked=sorted((rid for rid in counts if counts[rid]>=2),
                      key=lambda rid:(-scores[rid]/math.sqrt(max(1,len(self.features[rid]))),rid))
        return {'portfolio':[{**self.rows[rid],'shared_terms':sorted(qt&self.features[rid]),
                              'executable':False,'automatic_promotions':0} for rid in ranked[:limit]],
                'abstained':not ranked,'indexed_records':len(self.rows),'before_cap':len(ranked),
                'lost_to_cap':max(0,len(ranked)-limit),'authority':'retrieval only, not a typed binding'}


def choose(pool,anchors):
    if not pool:return [],[]
    selected=pool[:1];trace=[{'id':pool[0]['id'],'role':'preserved baseline top1'}]
    for row in pool[1:]:
        if len(selected)==4:break
        terms=tokens(row['text'],concepts=True)
        missing=sorted(set(anchors)-terms)
        trace.append({'id':row['id'],'missing_lexical_anchors':missing,'selected':not missing})
        if not missing:selected.append(row)
    return selected,trace


def freeze():
    paths=[REGISTRY,'apoly/theory267_retrieval.py','apoly/theory258_search.py',
           'apoly/theory258_lowering.py','apoly/theory266_retrieval.py']
    packet={'schema':'Theory267ProspectiveReceiverCueFreeze-v1','policy':POLICY,
            'questions':[{'id':i,'question':q,'anchors':a,'hostile':i=='R08'} for i,q,a in QUESTIONS],
            'pins':{p:file_sha(ROOT/p) for p in paths},'registry':REGISTRY,
            'exposure':'Root knows prior campaigns and current frontier; no actual queries run before this freeze. Not blind.',
            'authority':'prospective equal review-cap retrieval experiment, source meanings need adjudication'}
    install(FREEZE,json_data(packet))


def run():
    cfg=json.loads((ROOT/FREEZE).read_text())
    for p,h in cfg['pins'].items():
        if file_sha(ROOT/p)!=h:raise ValueError('changed freeze input '+p)
    if cfg['policy']!=POLICY:raise ValueError('policy changed')
    index=DeterministicTextIndex(role_rows(REGISTRY),concepts=True)
    rows=[]
    for q in cfg['questions']:
        result=index.search(q['question'],64);pool=result['portfolio']
        intervention,trace=choose(pool,q['anchors'])
        rows.append({**q,'pool':pool,'baseline_ids':[r['id'] for r in pool[:4]],
                     'intervention_ids':[r['id'] for r in intervention],'trace':trace,
                     'before_cap':result['before_cap'],'pool_digest':digest(pool)})
    packet={'schema':'Theory267ReceiverCueRetrieval-v1','freeze_sha256':file_sha(ROOT/FREEZE),
            'indexed_records':len(index.rows),'questions':rows,'automatic_promotions':0,
            'source_adjudication_pending':True,'new_native_bindings':0}
    install('theory267-retrieval-run.json.gz',gzip.compress(json_data(packet),mtime=0))
    print(json.dumps({'records':len(index.rows),'queries':len(rows),
          'baseline_cards':sum(len(r['baseline_ids']) for r in rows),
          'intervention_cards':sum(len(r['intervention_ids']) for r in rows)},indent=2))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['freeze','run']);args=p.parse_args()
    freeze() if args.mode=='freeze' else run()
