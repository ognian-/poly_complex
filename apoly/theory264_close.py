"""Final append-only manifest and closure, after complete validated publication."""
import json,subprocess
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory264_validate import snapshot

def run():
    v=json.loads((ROOT/'theory264-validation.json').read_text())
    assert v['passed'] and snapshot()==v['tested_snapshot']
    pins=snapshot();pins['theory264-validation.json']=file_sha(ROOT/'theory264-validation.json')
    p='evidence/Theory264-campaign-manifest-v1.json'
    install(p,json_data({'schema':'Theory264EvidenceManifest-v1','baseline':'fd165178f92bef25e3849008eeae6318cf1cdd87',
        'first_work':38579,'last_work':38634,'pins':pins,'automatic_promotions':0,
        'authority':'retained evidence with source-scoped and native/formal distinctions'}))
    install('theory264-closure.json',json_data({'schema':'Theory264Closure-v1','completed':True,
        'head_before_closure_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
        'manifest':{'path':p,'sha256':file_sha(ROOT/p)},'validation':{'path':'theory264-validation.json','sha256':file_sha(ROOT/'theory264-validation.json')},
        'work_count':56,'source_role_reviewed':195933,'historical_population':279845,'grammar_added':4,'coordinates_added':8,
        'all_fifteen_hard_gates_open':True,'automatic_promotions':0,
        'lanes':{'blind':'fresh worker, four clients before conditioning',
            'corpus':'same fresh worker afterward; four mirrored sources and three primary AC sources selectively read',
            'orthogonal':'positive Pluecker/Fisher adapter, AC geometry and actual solid model',
            'bulk':'seventh disjoint shared-contract source-role tranche; two rejected bindings',
            'policy':'adjudicated trajectories and equal-probe negative macro comparison; no training readiness',
            'formal':'ordinary normal-closure and typed-path kernels only'},
        'unchanged_clients':['categorical-Kahler hard gates','discrete-Lie hard gates'],
        'no_ops':['model training; inadequate independent families','scored AC challenge submission; not in scope'],
        'successor':'semistable plane-product/regulator and octic join; completed integral-solid comparison; realization-preserving proof macros and diverse native coinput search'}))

if __name__=='__main__':run()
