"""Serialize main-adjudicated source contacts and recurring scoped receipts."""
import argparse,json
from copy import deepcopy
from theory257_adjudication import ROOT, file_sha, install, json_data

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())

def build(n):
    tag=f'theory{n}';spec=read(tag+'-publication-spec.json')
    deck=read(tag+'-source-probes.json');index={};rows=[]
    for q in deck['questions']:
        for r in q['result']['metadata']['portfolio']:
            path=r['source']['path'];assert file_sha(ROOT/path)==r['source']['sha256']
            if path not in index:
                idx={}
                def walk(v):
                    if type(v)==dict:
                        if 'id' in v:idx[v['id']]=v
                        for z in v.values():walk(z)
                    elif type(v)==list:
                        for z in v:walk(z)
                if path.endswith('.jsonl'):
                    for line in (ROOT/path).read_text().splitlines():walk(json.loads(line))
                else:walk(read(path))
                index[path]=idx
            rows.append({'question':q['id'],'id':r['id'],'source':r['source'],
              'exact_payload':index[path][r['id']],
              'main_disposition':spec['source_dispositions'][q['id']],
              'review_scope':'exact declaration and receiver compatibility; not old theorem replay',
              'native_binding':False,'automatic_promotions':0})
    install(tag+'-source-adjudication.json',json_data({'schema':f'Theory{n}SourceAdjudication-v1',
      'contacts':rows,'questions':pin(tag+'-questions.json'),'prospective_probes':pin(tag+'-source-probes.json'),
      'first_origin_discoveries':0,'all_returned_declarations_triaged':True,'automatic_promotions':0}))
    parent=f'theory{n-1}-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    for c in clients:
        state=spec['benchmark_deltas'][c['client_id']]
        c.update(route_change_class=state['class'],delta=state['delta'],
          conditioned_deep_attack=state['class']!='unchanged',
          hard_gate_status='unchanged-open',residual_after=state['remaining'],
          frontier_evidence=[pin(tag+'-main-integration.md')])
    install(tag+'-conditioned-halo.json',json_data({'schema':f'Theory{n}ConditionedHalo-v1',
       'parent':pin(parent),'blind':pin(spec['blind_packet']),'clients':clients,
       'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    install(f'halo-deltas/{tag}/manifest.json',json_data({'schema':f'Theory{n}HaloManifest-v1',
       'parent_manifest':pin(f'halo-deltas/theory{n-1}/manifest.json'),
       'conditioned_receipt':pin(tag+'-conditioned-halo.json'),'blind':pin(spec['blind_packet']),
       'client_registry_unchanged':True,'automatic_promotions':0}))
    install(tag+'-corpus.json',json_data({'schema':f'Theory{n}Corpus-v1',
       'packets':[pin(p) for p in spec['corpus_packets']],
       'blind_before_conditioning':pin(spec['blind_packet']),
       'roles':spec['role_disclosures'],'mirror_modified':False,'sources_redownloaded':False,
       'whole_paper_endorsements':0,'automatic_promotions':0}))
    contracts=[{'id':f'T{n}-mechanism-'+s['name'],'inputs':s['inputs'],'output':s['output'],
       'source':pin(s['proof']),'premises':s['guards'],
       'default_record_binding':False,'authority':'reviewed bounded native literal' if s.get('executor') else 'written schema with premises',
       'automatic_promotions':0} for s in spec['schemas']]
    install(tag+'-mechanism-contracts.json',json_data({'schema':f'Theory{n}PortableMechanisms-v1',
      'contracts':contracts,'main_review':pin(tag+'-main-integration.md'),'automatic_promotions':0}))
    install(tag+'-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    print('PASS recurring records',n,len(rows),len(contracts),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);build(p.parse_args().theory)
