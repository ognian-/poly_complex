"""Supersede two typed metadata errors without overwriting the first evidence."""
from copy import deepcopy
from hashlib import sha256
import json
from atlas_delta_adapter import canonical,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory262_live_search import CURRENT

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    correction=pin('theory262-publication-corrections.md')
    cm=deepcopy(load('theory262-coordinate-delta.json'))
    row=next(r for r in cm['records'] if r['id']=='coord-t262-three-term')
    row['coefficient']='Q[t]/(t^A), A a positive integer'
    row['guards']=row['guards']+['values are free module ranks, not Q dimensions; restriction of scalars gives [A,2A,A]']
    typed={k:row[k] for k in ('carrier','coefficient','coordinate_type','values','axes')}
    row['typed_value_hash']=digest_value(typed)
    row['semantic_hash']=digest_value({'typed':typed,'guards':row['guards'],'authority':row['authority']})
    row['correction']=correction
    cm.update(schema='Theory262CoordinateDelta-v2',jsonl='theory262-coordinate-delta-v2.jsonl',
              supersedes=pin('theory262-coordinate-delta.json'),correction=correction)
    raw=''.join(canonical(r)+'\n' for r in cm['records']).encode()
    install(cm['jsonl'],raw);cm['jsonl_sha256']=sha256(raw).hexdigest()
    cm.pop('digest');cm['digest']=digest_value(cm);install(CURRENT['coordinates'],json_data(cm))

    gm=deepcopy(load('atlas-deltas/theory262/grammar-manifest.json'))
    records=[json.loads(s) for s in (ROOT/gm['delta_path']).read_text().splitlines()]
    row=next(r['payload'] for r in records if r['payload']['name']=='Theory262[historical-semstable]')
    row.update(input_sorts=['T262[HistoricalSemistableModelEvidence]'],
      output_sort='T262[SourceScopedSemistableModelReference]',
      status='historical source identification, not a mathematical constructor',
      source_occurrence='P44275',correction=correction)
    gm.update(delta_path='atlas-deltas/theory262/grammar-v2.jsonl',
              supersedes=pin('atlas-deltas/theory262/grammar-manifest.json'),correction=correction)
    raw=''.join(canonical(r)+'\n' for r in records).encode();install(gm['delta_path'],raw)
    gm['delta_sha256']=sha256(raw).hexdigest()
    parent_grammar=reconstruct_grammar(gm['parent_manifest'])
    gm['target_digest']=digest_value(parent_grammar+[r['payload'] for r in records])
    install(CURRENT['grammar'],json_data(gm))

    am=deepcopy(load('atlas-deltas/theory262/atlas/manifest.json'))
    overlay=am['top_level_overlay'];overlay.update(grammar=CURRENT['grammar'])
    overlay['identifier']='Coh_poly/Theory262-finite-precision-comparison/v2'
    overlay['coordinate_registry'].update(metadata=CURRENT['coordinates'],delta=cm['jsonl'])
    overlay['partially_resolved_parent_frontiers']=overlay.get('partially_resolved_parent_frontiers',[])+[{
      'id':'T261-RESIDUAL-general-roos','scope':'stationary polynomial finite-free uniform-t-adic complete receiver',
      'remaining':'solid/perfectoid realization, general nonstationary bonds and topology-specific product exchange',
      'evidence':'theory262-completed-roos.md'}]
    overlay['publication_correction']=correction
    old=fast_materialize(am['parent_manifest']);target={**overlay}
    for c,d in am['deltas'].items():
        rows=[json.loads(s) for s in (ROOT/d['path']).read_text().splitlines()]
        for r in rows:
            p=r['payload']
            for k in ('carrier','evidence'):
                if p.get(k)=='theory262-coordinate-delta.json':p[k]=CURRENT['coordinates']
            if isinstance(p.get('fiber'),dict) and p['fiber'].get('carrier')=='theory262-coordinate-delta.json':
                p['fiber']['carrier']=CURRENT['coordinates']
        raw=''.join(canonical(r)+'\n' for r in rows).encode()
        path=f'atlas-deltas/theory262/atlas/{c}-v2.jsonl';install(path,raw)
        d.update(path=path,file_sha256=sha256(raw).hexdigest())
        target[c]=old[c]+[r['payload'] for r in rows]
        am['collections'][c]['target_collection_digest']=digest_value(target[c])
    am.update(supersedes=pin('atlas-deltas/theory262/atlas/manifest.json'),correction=correction,
              target_semantic_digest=digest_value(target))
    install(CURRENT['atlas'],json_data(am))
    assert digest_value(fast_materialize(CURRENT['atlas']))==am['target_semantic_digest']
    report=deepcopy(load('theory262-publication.json'))
    report.update(schema='Theory262Publication-v2',supersedes=pin('theory262-publication.json'),correction=correction,
                  pins={k:pin(p) for k,p in CURRENT.items()})
    install('theory262-publication-v2.json',json_data(report))
    print(report['global_counts'])

if __name__=='__main__':build()
