"""Append-only publication for bounded continuation campaigns.

This is a record serializer, not a theorem checker or automatic promoter.
The main-written specification and adjudication must precede publication.
"""
import argparse
import json
from copy import deepcopy
from hashlib import sha256
from atlas_delta_adapter import canonical, digest_value
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from theory257_adjudication import ROOT, install, json_data, file_sha

COLS = ('nodes','edges','higher_cells','proof_routes','residual_signatures')

def read(p): return json.loads((ROOT/p).read_text())
def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}

def publish(n):
    assert n == 367
    tag=f'theory{n}'; spec=read(tag+'-publication-spec.json')
    baseline=read(tag+'-baseline.json')
    parent={k:baseline[k]['path'] for k in ('atlas','grammar','coordinates')}
    parent['registry']=read(baseline['current_configuration']['path'])['data']['registry']
    current={**parent,'atlas':f'atlas-deltas/{tag}/atlas/manifest.json',
       'grammar':f'atlas-deltas/{tag}/grammar-manifest.json',
       'coordinates':tag+'-coordinate-delta.json'}
    review=tag+'-main-integration.md'
    assert spec['main_review']==pin(review) and spec['automatic_promotions']==0
    old=fast_materialize(parent['atlas']); og=reconstruct_grammar(parent['grammar'])
    out={}; new={c:[] for c in COLS}; guards=spec['guards']
    def node(s,p,title,metadata=None):
        rid=f't{n}-'+s
        new['nodes'].append({'id':rid,'name':title,'rank':1,'lineage':tag,
          'carrier':p,'evidence':pin(p),'status':'main-adjudicated bounded argument',
          'semantic_executable':False,'automatic_promotions':0,**(metadata or {})})
        return rid
    center=node('theory',review,spec['title'])
    for c in spec['components']:
        assert c.get('adjudicated_by') == 'root' and c.get('automatic_promotions') == 0
        rid=node(c['slug'],c['proof'],c['title'],c.get('metadata'))
        new['edges'].append({'id':f't{n}-e-'+c['slug'],'source':rid,'target':center,
          'kind':c.get('relation_kind','reviewed-receiver-construction'),'evidence':pin(c['proof']),
          'guards':guards+c.get('guards',[]),'automatic_promotions':0})
        predecessor=f't{n-1}-'+c['parent_slug']
        if predecessor in {r['id'] for r in old['nodes']}:
            new['edges'].append({'id':f't{n}-e-parent-'+c['slug'],'source':predecessor,
              'target':rid,'kind':'scoped-frontier-continuation','evidence':pin(review),
              'guards':guards,'automatic_promotions':0})
        new['proof_routes'].append({'id':f'T{n}-ROUTE-'+c['slug'],'carrier':c['proof'],
          'evidence':pin(c['proof']),'alternate_routes_retained':True,
          'main_review':pin(review),'automatic_promotions':0})
        new['residual_signatures'].append({'id':f'T{n}-RESIDUAL-'+c['slug'],
          'carrier':rid,'observer':'native receiver remaining obligation',
          'kernel':c['debt'],'status':'open','guards':guards+c.get('guards',[]),'automatic_promotions':0})
    for link in spec.get('links',[]):
        a,b,meaning=link['source'],link['target'],link['meaning']
        eid=f't{n}-e-cross-{a}-{b}'
        new['edges'].append({'id':eid,'source':f't{n}-'+a,'target':f't{n}-'+b,
          'kind':link['authority_kind'],
          'description':meaning,'evidence':pin(review),'guards':guards,'automatic_promotions':0})
    for i,h in enumerate(spec.get('coherences',[])):
        new['higher_cells'].append({'id':f't{n}-cell-{i}','rank':2,
          'incidence':h['incidence'],'status':h['meaning'],'evidence':pin(review),
          'guards':guards,'automatic_promotions':0})
    grammar=[]
    for s in spec['schemas']:
        grammar.append({'id':'P'+str(len(og)+len(grammar)+1),'name':f'Theory{n}['+s['name']+']',
          'arity':len(s['inputs']),'input_sorts':s['inputs'],'output_sort':s['output'],
          'guards':guards+s['guards'],'semantic_executable':s.get('executor') is not None,
          'executor':s.get('executor'),'evidence':s['proof'],'receipt':pin(s['proof']),
          'native_binding':'explicit supplied literal only' if s.get('executor') else 'none; written proof schema',
          'status':'reviewed scoped instance','automatic_promotions':0})
    coords=[]
    for c in spec['coordinates']:
        typed={'carrier':c['carrier'],'coefficient':c['coefficient'],
          'coordinate_type':c['kind'],'values':c['values'],'axes':c['axes'],
          'receiver_scope':c['scope']}
        shape=[len(c['values'])]
        if c['values'] and isinstance(c['values'][0],list):
            shape.append(len(c['values'][0]));assert all(len(r)==shape[1] for r in c['values'])
        assert [len(a['labels']) for a in c['axes']]==shape
        row={'schema':f'Theory{n}Coordinate-v1','id':f'coord-t{n}-'+c['slug'],
          **typed,'shape':shape,'exact':True,'observer':c['kind'],'guards':guards,
          'authority':'main-adjudicated exact bounded coordinate', 'receiver_scope':c['scope'], 'additional_evidence':c.get('evidence',[]),
          'provenance':{**pin(c['proof']),'adjudication':pin(review)},'automatic_promotions':0,
          'raw_value_hash':digest_value(c['values']),'shape_hash':digest_value(shape),
          'typed_value_hash':digest_value(typed)}
        row['semantic_hash']=digest_value(row);coords.append(row)
        node('coord-'+c['slug'],c['proof'],c['kind'])
    pc=read(parent['coordinates']);cp=tag+'-coordinate-delta.jsonl'
    raw=''.join(canonical(r)+'\n' for r in coords).encode();out[cp]=raw
    cm={'schema':f'Theory{n}CoordinateDelta-v1','parent_manifest':pin(parent['coordinates']),
       'parent_delta':pc['jsonl'],'parent_delta_sha256':file_sha(ROOT/pc['jsonl']),
       'parent_count':pc['target_count'],'new_count':len(coords),
       'target_count':pc['target_count']+len(coords),'jsonl':cp,
       'jsonl_sha256':sha256(raw).hexdigest(),'records':coords,'main_adjudicated':True,'automatic_promotions':0}
    cm['digest']=digest_value(cm);out[current['coordinates']]=json_data(cm)
    gp=f'atlas-deltas/{tag}/grammar.jsonl'
    raw=''.join(canonical({'ordinal':len(og)+i,'payload':r})+'\n' for i,r in enumerate(grammar)).encode();out[gp]=raw
    out[current['grammar']]=json_data({'format_version':2,'kind':'grammar-delta',
      'parent_manifest':parent['grammar'],'parent_manifest_sha256':file_sha(ROOT/parent['grammar']),
      'parent_length':len(og),'parent_target_digest':digest_value(og),'delta_path':gp,
      'delta_sha256':sha256(raw).hexdigest(),'delta_length':len(grammar),
      'target_length':len(og)+len(grammar),'target_digest':digest_value(og+grammar)})
    works=[]
    for i,w in enumerate(spec['works'],spec['first_work']):
        ep=f'evidence/Theory{n}-work-{i}-v1.json';wp=f'work-{i}.md'
        out[ep]=json_data({'schema':f'Theory{n}WorkEvidence-v1','work':i,
           'title':w['title'],'source':pin(w['proof']),'main_review':pin(review),
           'authority':'recovery address; not an additional independent theorem','automatic_promotions':0})
        out[wp]=(f'# Work {i} — {w["title"]}\n\nSource: [{w["proof"]}]({w["proof"]}). [Evidence]({ep}).\n\n'
          'Retain receiver hypotheses, exact residuals, full derivations and authority.\n').encode()
        works.append({'work':i,'path':wp,'sha256':sha256(out[wp]).hexdigest(),
          'evidence':{'path':ep,'sha256':sha256(out[ep]).hexdigest()}})
    ids={r['id'] for r in old['nodes']+new['nodes']}
    assert all(e['source'] in ids and e['target'] in ids for e in new['edges'])
    for col in COLS: assert len({r['id'] for r in old[col]+new[col]})==len(old[col])+len(new[col])
    overlay=deepcopy(read(parent['atlas'])['top_level_overlay'])
    overlay.update(identifier=f'Coh_poly/Theory{n}-native-frontier/v1',parent=parent['atlas'],
       work=works[-1]['work'],grammar=current['grammar'],halo=f'halo-deltas/{tag}/manifest.json',
       main_mathematics=pin(review),active_search=spec['active_search'],
       coordinate_registry={'metadata':current['coordinates'],'delta':cp,'count':cm['target_count']},
       phase_grouped_work_records={'first':spec['first_work'],'last':works[-1]['work'],'count':len(works),'records':works,'not_additional_theorems':True},
       global_frontiers=list(old.get('global_frontiers',[]))+[r['id'] for r in new['residual_signatures']],
       new_counts={c:len(new[c]) for c in COLS},global_counts={c:len(old[c])+len(new[c]) for c in COLS},
       final_validation={'path':tag+'-validation.json','pin_deferred_to_closure':True})
    target={**overlay,**{c:old[c]+new[c] for c in COLS}};ds={};cs={}
    for col in COLS:
        raw=''.join(canonical({'collection':col,'ordinal':len(old[col])+i,'payload':r})+'\n' for i,r in enumerate(new[col])).encode()
        p=f'atlas-deltas/{tag}/atlas/{col}.jsonl';out[p]=raw
        ds[col]={'path':p,'file_sha256':sha256(raw).hexdigest(),'record_count':len(new[col])}
        cs[col]={'parent_length':len(old[col]),'delta_length':len(new[col]),
          'target_length':len(target[col]),'target_collection_digest':digest_value(target[col])}
    out[current['atlas']]=json_data({'format_version':2,'parent_manifest':parent['atlas'],
      'parent_manifest_sha256':file_sha(ROOT/parent['atlas']),'parent_semantic_digest':digest_value(old),
      'top_level_overlay':overlay,'deltas':ds,'collections':cs,'target_semantic_digest':digest_value(target)})
    out[tag+'-publication.json']=json_data({'schema':f'Theory{n}Publication-v1','specification':pin(tag+'-publication-spec.json'),
      'publisher':pin('campaign-code/theory367/root/publish.py'),'parent':parent,'current':current,
      'new_counts':overlay['new_counts'],'global_counts':overlay['global_counts'],
      'grammar_added':len(grammar),'grammar_total':len(og)+len(grammar),
      'coordinates_added':len(coords),'coordinate_total':cm['target_count'],
      'work_addresses':len(works),'automatic_promotions':0})
    for p,b in out.items(): install(p,b)
    assert digest_value(fast_materialize(current['atlas']))==digest_value(target)
    print('PASS append-only publication',n,overlay['new_counts'],len(works),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);publish(p.parse_args().theory)
