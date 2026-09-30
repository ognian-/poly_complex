"""Freeze reviewed runtime inputs before a sole digest activation."""
import argparse,json
from theory257_adjudication import ROOT,file_sha,install,json_data

def build(n):
    tag=f'theory{n}';service=f'apoly/{tag}_services.py'
    assert (ROOT/service).read_text().count("DEPENDENCY_SHA='PENDING'")==1
    paths=['apoly/autonomous_runtime.py',f'apoly/{tag}_interfaces.py',
       f'apoly/{tag}_live_search_current.py',tag+'-main-integration.md']
    spec=json.loads((ROOT/(tag+'-publication-spec.json')).read_text())
    for c in spec['components']:
        if 'module' in c:paths.extend((f'apoly/{c["module"]}.py',c['proof']))
    def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
    install(tag+'-runtime-dependencies.json',json_data({'schema':f'Theory{n}RuntimeDependencies-v1',
       'pins':[pin(p) for p in sorted(set(paths))],'inherited_pins':'parent interface pin closure verified independently',
       'main_review':pin(tag+'-main-integration.md'),'reviewed_unactivated_service':pin(service),
       'allowed_activation':'sole literal PENDING digest replacement; no other source change',
       'not_a_malicious_code_sandbox':True,'automatic_promotions':0}))
    print(file_sha(ROOT/(tag+'-runtime-dependencies.json')))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('theory',type=int);build(p.parse_args().theory)
