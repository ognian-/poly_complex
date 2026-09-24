"""Common question driver: global metadata, reviewed roles, interpretations.

No retrieved record becomes executable. Exact constructors are a separate,
explicitly adjudicated action exposed by QuestionLowerer.instantiate/feedback.
"""
from collections import Counter,defaultdict
import argparse,gzip,json,math
from time import perf_counter
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory253_global_index import GlobalMechanismIndex
from theory258_lowering import QuestionLowerer,tokens

PARENT_ATLAS='atlas-deltas/theory257/atlas/manifest.json'
PARENT_GRAMMAR='atlas-deltas/theory257/grammar-manifest.json'
PARENT_COORDS='theory257-coordinate-delta.json'
NEW_REGISTRY='adjudication/theory258/operational-records-v1.jsonl.gz'
OLD_REGISTRY='adjudication/theory257/operational-records-v1.jsonl.gz'


class TextIndex:
    def __init__(self,rows,*,concepts=False):
        self.rows={};self.features={};self.postings=defaultdict(set)
        self.concepts=concepts
        for row in rows:
            if row['id'] in self.rows: raise ValueError('duplicate text index ID')
            self.rows[row['id']]=row
            fs=tokens(row['text'],concepts=concepts)
            self.features[row['id']]=fs
            for t in fs:self.postings[t].add(row['id'])

    def search(self,question,limit=4):
        qt=tokens(question,concepts=self.concepts);counts=Counter();scores=Counter()
        for t in qt:
            ids=self.postings.get(t,())
            weight=math.log(1+len(self.rows)/(1+len(ids)))
            for rid in ids:counts[rid]+=1;scores[rid]+=weight
        ranked=sorted((rid for rid in counts if counts[rid]>=2),
                      key=lambda rid:(-scores[rid]/math.sqrt(max(1,len(self.features[rid]))),rid))
        return {'portfolio':[{**self.rows[rid],'shared_terms':sorted(qt&self.features[rid]),
                              'executable':False,'automatic_promotions':0} for rid in ranked[:limit]],
                'abstained':not ranked,'indexed_records':len(self.rows),'before_cap':len(ranked),
                'lost_to_cap':max(0,len(ranked)-limit),'authority':'retrieval only; no mathematical entailment'}


class QuestionSearch:
    def __init__(self,*,published=False,require_new_registry=False):
        start=perf_counter()
        atlas='atlas-deltas/theory258/atlas/manifest.json' if published else PARENT_ATLAS
        grammar='atlas-deltas/theory258/grammar-manifest.json' if published else PARENT_GRAMMAR
        self.global_index=GlobalMechanismIndex(ROOT,atlas_manifest=atlas,grammar_manifest=grammar,
            coordinate_meta=PARENT_COORDS,reviewed_library='theory257-techniques-v2.json')
        self.lowerer=QuestionLowerer()
        rows=[]
        for rid,col,name,carrier,receiver,source,sha in self.global_index.atlas.connection.execute(
            'select id,collection,name,carrier,receiver,source,source_digest from records'):
            rows.append({'id':rid,'collection':col,'text':' '.join(str(s) for s in (name,carrier,receiver) if s and s!='unspecified'),
                         'source':{'path':source,'sha256':sha}})
        for row in self.global_index.grammar:
            h=self.global_index.handle(row['id'])
            rows.append({'id':row['id'],'collection':'grammar',
                'text':' '.join([row.get('name',''),*row.get('input_sorts',[]),row.get('output_sort','')]),
                'source':{'path':h.source,'sha256':h.source_sha256}})
        for row in self.global_index.coordinates:
            h=self.global_index.handle(row['id'])
            rows.append({'id':row['id'],'collection':'coordinates','text':' '.join(
                str(row.get(k,'')) for k in ('carrier','coordinate_type','observer','axes')),
                'source':{'path':h.source,'sha256':h.source_sha256}})
        self.metadata=TextIndex(rows)
        self.registry_path=NEW_REGISTRY if (ROOT/NEW_REGISTRY).exists() else OLD_REGISTRY
        if require_new_registry and self.registry_path!=NEW_REGISTRY:raise ValueError('new reviewed registry required')
        self.registry_sha=file_sha(ROOT/self.registry_path)
        reviewed=[json.loads(x) for x in gzip.decompress((ROOT/self.registry_path).read_bytes()).splitlines()]
        self.reviewed=TextIndex([{'id':r['id'],'collection':r['collection'],
            'text':r['operative_claim'],'source':r['source_ref'],'relation_role':r['relation_role'],
            'retained_debt':r['retained_debt'],'authority':r['authority']}
            for r in reviewed],concepts=True)
        self.pins={atlas:file_sha(ROOT/atlas),grammar:file_sha(ROOT/grammar),PARENT_COORDS:file_sha(ROOT/PARENT_COORDS),
                   self.registry_path:self.registry_sha,**self.lowerer.pins}
        self.initialization_seconds=perf_counter()-start

    def query(self,question,limit=4):
        if type(limit)!=int or not 1<=limit<=16:raise ValueError('bounded review cap required')
        for path,sha in self.pins.items():
            if file_sha(ROOT/path)!=sha:raise ValueError('frozen search input changed: '+path)
        start=perf_counter()
        return {'question':question,'review_cap_per_arm':limit,
                'metadata':self.metadata.search(question,limit),
                'reviewed_roles':self.reviewed.search(question,limit),
                'interpretations':self.lowerer.propose(question,limit),
                'global_coverage':self.global_index.coverage(),
                'review_registry':{'path':self.registry_path,'sha256':self.registry_sha,'count':len(self.reviewed.rows)},
                'source_versions':self.pins,'elapsed_seconds':perf_counter()-start,'automatic_promotions':0}

    def close(self):self.global_index.atlas.connection.close()


def main():
    p=argparse.ArgumentParser();p.add_argument('--question');p.add_argument('--questions-file');p.add_argument('--out')
    p.add_argument('--published',action='store_true');p.add_argument('--require-new-registry',action='store_true')
    a=p.parse_args()
    if not a.question and not a.questions_file:p.error('question or questions-file required')
    e=QuestionSearch(published=a.published,require_new_registry=a.require_new_registry)
    try:
        if a.question:result=e.query(a.question)
        else:
            deck=json.loads((ROOT/a.questions_file).read_text())
            result={'schema':'Theory258QuestionRun-v1','question_file':a.questions_file,
                    'question_sha256':file_sha(ROOT/a.questions_file),'initialization_seconds':e.initialization_seconds,
                    'questions':[{'id':r['id'],'result':e.query(r['question'])} for r in deck['questions']],
                    'code_pins':{p:file_sha(ROOT/p) for p in ('apoly/theory258_search.py','apoly/theory258_lowering.py')},
                    'automatic_promotions':0}
        if a.out:install(a.out,json_data(result));print(a.out)
        else:print(json.dumps(result,indent=2))
    finally:e.close()

if __name__=='__main__':main()
