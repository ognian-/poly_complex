"""Append-only Theory257 publication checks and campaign receipts.

This validates publication, authority boundaries and named local checks. It
does not convert source-role judgments into mathematical theorem proofs.
"""
import gzip,json,subprocess,time
from pathlib import Path
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value

def load(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def seal(d):return {**d,'digest':digest_value(d)}

def close():
    began=time.time()
    registry='adjudication/theory257/operational-records-v1.jsonl.gz'
    rows=[json.loads(s) for s in gzip.decompress((ROOT/registry).read_bytes()).decode().splitlines()]
    sample=[json.loads(s) for s in gzip.decompress((ROOT/'adjudication/theory257/selected-records-v1.jsonl.gz').read_bytes()).decode().splitlines()]
    expected={r['record_id']:r['payload_sha256'] for r in sample}
    checks={
        'selected_exactly_27987':len(rows)==len(expected)==27987,
        'sample_unchanged':{r['id']:r['payload_sha256'] for r in rows}==expected,
        'all_semantic_dispositions_complete':all(r['semantic_review_complete'] is True for r in rows),
        'reviewed_records_nonexecuting':all(r['executable'] is False and r['automatic_promotions']==0 for r in rows),
    }
    paths={}
    coherent=True
    for r in rows:
        for ref in r['alternative_adjudications']:
            if ref['path'] in paths and paths[ref['path']]!=ref['sha256']:coherent=False
            paths[ref['path']]=ref['sha256']
    checks['adjudication_packet_pins_match']=coherent and all(file_sha(ROOT/p)==h for p,h in paths.items())
    atlas_path='atlas-deltas/theory257/atlas/manifest.json';atlas=fast_materialize(atlas_path)
    am=load(atlas_path);gm=load('atlas-deltas/theory257/grammar-manifest.json')
    checks['atlas_materialization_exact']=digest_value(atlas)==am['target_semantic_digest']
    grammar=reconstruct_grammar('atlas-deltas/theory257/grammar-manifest.json')
    checks['grammar_materialization_exact']=digest_value(grammar)==gm['target_digest']
    checks['runtime_registry_is_atlas_default']=atlas['review_registry']['sha256']==file_sha(ROOT/registry)
    checks['source_data_bindings_three']=len(load('theory257-seed-bindings-v1.json'))==3
    bindings=load('adjudication/theory257/native-bindings-v2.json')
    checks['source_data_bindings_full_registry']=bindings['verified_source_data_bindings']==3 and bindings['reviewed_registry_count']==27987 and bindings['state']['source_versions'].get(registry)==file_sha(ROOT/registry)
    comparison=load('adjudication/theory257/operational-comparison-v4.json')
    rounds=[arm[stage] for q in comparison['questions'] for arm in q['arms'].values() for stage in ('first','feedback') if stage in arm]
    checks['full_registry_evaluated']=(comparison.get('review_registry_count')==27987
        and comparison.get('review_registry_file_sha256')==file_sha(ROOT/registry)
        and bool(rounds) and all(r['campaign_source_versions'].get(registry)==file_sha(ROOT/registry)
            and r['campaign_registry_digest']==comparison.get('review_registry_digest') for r in rounds))
    checks['sixteen_guarded_acceptance_cases']=comparison['summary']['reviewed']['intended_in_portfolio']==16
    checks['sixteen_actual_feedback_events']=comparison['summary']['reviewed']['exact_or_missing_input_probes']==16
    checks['provenance_consumer_exercised']=comparison['provenance_results']['reviewed']>0
    checks['benchmark_manifest_unchanged']=load('benchmark-clients/manifest-v31.json')['digest']==load('theory256-closure-panel.json')['benchmark_manifest_digest']
    tests=subprocess.run(['python','-m','unittest','discover','-s','apoly','-p','test_theory257*.py'],cwd=ROOT,text=True,capture_output=True)
    checks['campaign_tests_pass']=tests.returncode==0
    lean=subprocess.run(['./lean-env.sh','lake','env','lean','EnvLean/Theory257RelationalQuotient.lean'],cwd=ROOT,text=True,capture_output=True)
    checks['selective_Lean_kernel_compiles']=lean.returncode==0
    import re
    printed=re.findall(r'depends on axioms:\s*\[([^\]]*)\]',lean.stdout)
    allowed={'propext','Quot.sound','Classical.choice'}
    axiom_free=re.findall(r"'EnvLean\.Theory257RelationalQuotient\.[^']+' does not depend on any axioms",lean.stdout)
    checks['Lean_printed_axiom_dependencies_allowed']=len(printed)+len(axiom_free)==5 and all({x.strip() for x in group.split(',') if x.strip()}<=allowed for group in printed)
    works=[{'work':w,**pin(f'work-{w}.md')} for w in range(38385,38401)]
    work=seal({'schema':'Theory257-work-manifest-v1','parent_last_work':38384,'work_range':[38385,38400],'records':works,'automatic_promotions':0})
    install('theory257-work-manifest.json',json_data(work))
    packet_paths=['theory257-plan.md','theory257-blind-halo.md','theory257-blind-predictions.md',
        'theory257-conditioned-halo.md','theory257-corpus-packet.md','theory257-policy-packet.md',
        'theory257-effort.md','theory257-search-findings.md','theory257.md','global-relation-complex-roadmap.md']
    halo=seal({'schema':'Theory257-halo-delta-manifest-v1','campaign':'Theory257',
        'parent_manifest':'halo-deltas/theory256/manifest.json','parent_manifest_sha256':file_sha(ROOT/'halo-deltas/theory256/manifest.json'),
        'blind_input_manifest':'benchmark-clients/manifest-v31.json','published_registry_manifest':'benchmark-clients/manifest-v31.json',
        'blind_isolation':'pre-conclusion packet; prior agent threads reused after fresh-thread limit; limitation disclosed',
        'packet_count':len(packet_paths),'packets':[pin(p) for p in packet_paths],
        'hard_obligations_discharged':0,'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0})
    install('halo-deltas/theory257/manifest.json',json_data(halo))
    panel=seal({'schema':'Theory257-publication-closure-v1','checks':checks,'passed':sum(checks.values()),
        'failures':sum(not v for v in checks.values()),'atlas_target_digest':am['target_semantic_digest'],
        'grammar_target_digest':gm['target_digest'],'registry':pin(registry),
        'work_manifest_digest':work['digest'],'halo_manifest_digest':halo['digest'],
        'test_execution':{'returncode':tests.returncode,'stdout':tests.stdout,'stderr':tests.stderr},
        'Lean_execution':{'returncode':lean.returncode,'stdout':lean.stdout,'stderr':lean.stderr,
                         'file':pin('env-lean/EnvLean/Theory257RelationalQuotient.lean')},
        'native_instance_verified_records':sum(r['mathematical_claim_verified'] for r in rows),
        'semantic_dispositions':len(rows),'automatic_promotions':0,
        'claim_boundary':'source roles, native finite checks, scoped arguments and formal kernel are distinct; not27987provedtheorems',
        'started_epoch':began,'ended_epoch':time.time()})
    if not all(checks.values()):
        print(json.dumps(panel,indent=2));raise ValueError('closure checks failed; no closure published')
    install('theory257-closure-panel.json',json_data(panel))
    artifacts=sorted(p for p in ROOT.glob('theory257*') if p.is_file() and p.name!='theory257-artifact-manifest.json')
    artifacts+=sorted(p for p in (ROOT/'adjudication/theory257').rglob('*') if p.is_file())
    artifacts+=sorted(p for p in (ROOT/'apoly').glob('*theory257*.py') if p.is_file())
    artifacts+=sorted(p for p in (ROOT/'atlas-deltas/theory257').rglob('*') if p.is_file())
    artifacts+=[ROOT/'halo-deltas/theory257/manifest.json',ROOT/'env-lean/EnvLean/Theory257RelationalQuotient.lean']
    manifest=seal({'schema':'Theory257-artifact-manifest-v1','artifacts':[pin(str(p.relative_to(ROOT))) for p in artifacts],
                  'automatic_promotions':0,'scope':'includes superseded intermediate receipts explicitly interpreted in synthesis'})
    install('theory257-artifact-manifest.json',json_data(manifest))
    print(json.dumps({'checks':checks,'files':len(manifest['artifacts']),'coverage':len(rows)}))

if __name__=='__main__':close()
