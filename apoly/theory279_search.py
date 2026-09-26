"""Bounded parent-data reading campaign; no automatic binding or promotion."""
import argparse
import json
import time
from theory257_adjudication import ROOT, install, json_data, file_sha

QUESTIONS=[
 ('cycle','actual affine cycle symmetry two Hodge coordinates proper correspondence period evaluation'),
 ('arithmetic','repeated mixed polynomial Pruefer lattice arithmetic place nilpotent shift'),
 ('spectral','finite torus fold character kernel pseudodeterminant spectral distribution'),
 ('AC','Andrews Curtis unique occurrence relator substitution native move compiler'),
 ('hostile','equal Betti dimensions prove native Chow equivalence')]

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def freeze():
    from theory278_live_search_current import AtlasObjectBoundSearch,CURRENT
    conf=json.loads((ROOT/'search-current.json').read_text())
    assert conf['backend']=='theory278_live_search_current' and conf['data']==CURRENT
    live=AtlasObjectBoundSearch(given=[],use_catalogue=False,config=CURRENT)
    try:
        assert not live.source_materialized
        paths=set(live._pins)|{'theory279-search-design.md','apoly/theory279_search.py',
          'theory279-blind-halo.json'}|set(CURRENT.values())
        install('theory279-search-config.json',json_data(conf))
        paths.add('theory279-search-config.json')
        install('theory279-search-freeze.json',json_data({'schema':'Theory279ReadingFreeze-v1',
          'time':time.time(),'questions':QUESTIONS,'limit_per_channel':3,
          'review_reservation':'first3 metadata plus first reviewed-role card, without replacement',
          'question_origin':'main frontier-conditioned; no blind novelty claim',
          'files':[pin(p) for p in sorted(paths)],'automatic_promotions':0}))
    finally:live.close()

def run():
    from theory278_live_search_current import AtlasObjectBoundSearch
    frozen=json.loads((ROOT/'theory279-search-freeze.json').read_text())
    for r in frozen['files']:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
    conf=json.loads((ROOT/'theory279-search-config.json').read_text())
    live=AtlasObjectBoundSearch(given=[],use_catalogue=False,config=conf['data'])
    try:
        for key,q in QUESTIONS:
            path=f'theory279-search-query-{key}.json'
            assert not (ROOT/path).exists(),'do not overwrite or replay a completed query'
            start=time.perf_counter();result=live.source.query(q,limit=3)
            install(path,json_data({'id':key,'question':q,'result':result,
              'elapsed_seconds':time.perf_counter()-start,'freeze':pin('theory279-search-freeze.json'),
              'source_to_object_bindings':0,'automatic_promotions':0}))
            print('Completed',key,flush=True)
    finally:live.close()

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--freeze',action='store_true');a=p.parse_args()
    freeze() if a.freeze else run()
