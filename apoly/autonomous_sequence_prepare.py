"""Freeze a root-written next scope against the committed parent closure.

This serializer does not select the frontier, adjudicate claims or close goals.
"""
import argparse, json, subprocess
from theory257_adjudication import ROOT, file_sha, install, json_data

def prepare(n):
    tag=f'theory{n}'; parent=f'theory{n-1}'
    scope=json.loads((ROOT/(tag+'-scope-plan.json')).read_text())
    assert scope['automatic_promotions']==0 and scope['questions']
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    closure=parent+'-closure.json'
    assert subprocess.check_output(['git','show',head+':'+closure],cwd=ROOT)==(ROOT/closure).read_bytes()
    cfg=json.loads((ROOT/'search-current.json').read_text())
    assert cfg['backend']==parent+'_live_search_current'
    paths=list(cfg['data'].values())+[closure,parent+'-successor-seed.md',
      tag+'-scope-plan.json','AGENTS.md','benchmark-halo-protocol.md',
      'corpus-observatory.md','atlas-trajectory-synthesis-protocol.md',
      'mechanism-discovery-protocol.md']
    install(tag+'-baseline.json',json_data(dict(schema=f'Theory{n}Baseline-v1',
      commit=head,data=cfg['data'],pins=[dict(path=p,sha256=file_sha(ROOT/p)) for p in paths],
      automatic_promotions=0)))
    install(tag+'-questions.json',json_data(dict(schema=f'Theory{n}Questions-v1',
      questions=scope['questions'],automatic_promotions=0)))
    print('PASS committed-parent baseline',n,head,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int)
    prepare(p.parse_args().theory)
