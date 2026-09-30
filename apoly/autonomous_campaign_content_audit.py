"""Post-execution content checks, distinct from CLI envelope verification."""
import argparse,json
from theory257_adjudication import ROOT,file_sha,install,json_data

def read(p):return json.loads((ROOT/p).read_text())
def audit(n):
    tag=f'theory{n}';v=read(tag+'-validation.json');s=read(tag+'-publication-spec.json')
    cfg=read(tag+'-current-config.json');responses={r['name']:r['response']['result'] for r in v['CLI']}
    info=responses['info'];assert info['backend_declared_current']==cfg['data'] and info['default_execution'] is False
    grammar=responses['grammar']['matches']
    assert any(r['declaration']['output_sort']==s['components'][0]['output_sort'] for r in grammar)
    assert all(r['execution_binding_admitted_by_this_command'] is False for r in grammar)
    coords=responses['coordinates']['matches'];cid=f'coord-t{n}-'+s['coordinates'][0]['slug']
    assert any(r['declaration']['id']==cid and r['declaration']['values']==s['coordinates'][0]['values'] for r in coords)
    assert responses['query']['global_coverage']['pins']['atlas_manifest_sha256']==file_sha(ROOT/cfg['data']['atlas'])
    chart=responses['chart'];assert chart['driver']=='common-atlas-search/v3' and chart['atlas_root']==file_sha(ROOT/cfg['data']['atlas'])
    deps=read(tag+'-runtime-dependencies.json');raw=(ROOT/f'apoly/{tag}_services.py').read_bytes()
    h=file_sha(ROOT/(tag+'-runtime-dependencies.json'))
    from hashlib import sha256
    assert sha256(raw.replace(h.encode(),b'PENDING')).hexdigest()==deps['reviewed_unactivated_service']['sha256']
    sourcepins=[]
    def walk(value):
        if type(value)==dict:
            if type(value.get('path')) is str and type(value.get('sha256')) is str:
                p=value['path'];assert file_sha(ROOT/p)==value['sha256'],p
                sourcepins.append({'path':p,'sha256':value['sha256']})
            for z in value.values():walk(z)
        elif type(value)==list:
            for z in value:walk(z)
    for p in s['corpus_packets']:walk(read(p))
    for r in v['source_pins']:assert file_sha(ROOT/r['path'])==r['sha256'],r['path']
    out={'schema':f'Theory{n}ContentAudit-v1','status':'passed',
      'executed_validation':{'path':tag+'-validation.json','sha256':file_sha(ROOT/(tag+'-validation.json'))},
      'checks':['info current data/no execution','new grammar match/no admitted binding',
       'new exact coordinate match','query pinned atlas coverage','chart pinned atlas root',
       'sole-digest service activation','actual corpus pin revalidation','unchanged executed inputs'],
      'corpus_pins_rechecked':sourcepins,'automatic_promotions':0}
    install(tag+'-content-audit.json',json_data(out));print('PASS executed content audit',n,len(sourcepins))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);audit(p.parse_args().theory)
