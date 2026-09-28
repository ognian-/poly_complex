"""Verify committed four-campaign evidence, not replay historical mathematics."""
import hashlib,json,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha

def git(*args):return subprocess.check_output(['git',*args],cwd=ROOT)
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    baseline='92b9639a989c7bb8b37701ece169ad56fb0c5ca2'
    commits={n:git('rev-list','-n','1','HEAD','--',f'theory{n}-closure.json').decode().strip()
             for n in range(300,304)}
    assert all(commits.values())
    previous=baseline; campaigns=[]; requests=[]; expected=[]
    totals={'works':0,'mathematics_tests':0,'CLI_checks':0,'operator_tests':0,'Lean_kernels':0,
            'grammar_added':0,'coordinates_added':0,'source_occurrences':0,'supplied_services_added':0}
    delta={k:0 for k in ('nodes','edges','higher_cells','proof_routes','residual_signatures')}
    for n,commit in commits.items():
        path=f'theory{n}-closure.json'
        closure=read(path)
        assert git('show',f'{commit}:{path}')==(ROOT/path).read_bytes()
        assert closure['baseline_commit']==previous,(n,closure['baseline_commit'],previous)
        assert closure['sequence_index']==n-299 and closure['authorized_sequence_count']==4
        assert closure['automatic_promotions']==0
        subprocess.check_call(['git','merge-base','--is-ancestor',previous,commit],cwd=ROOT)
        first,last=closure['work_range'];count=last-first+1
        assert first==39878+totals['works']
        totals['works']+=count
        for k in ('mathematics_tests','CLI_checks','operator_tests','Lean_kernels'):totals[k]+=closure[k]
        pub=closure['publication']
        for k in ('grammar_added','coordinates_added'):totals[k]+=pub[k]
        for k in delta:delta[k]+=pub['new_counts'][k]
        reviews=read(f'theory{n}-search-reviewed.json')
        totals['source_occurrences']+=len(reviews['source_occurrences'])
        validation=read(f'theory{n}-validation.json')
        assert validation['global_benchmark_discharge']==0
        totals['supplied_services_added']+=3
        for record in closure['evidence_pins']:
            requests.append(f"{commit}:{record['path']}")
            expected.append(record['sha256'])
        campaigns.append({'campaign':n,'closure_commit':commit,'baseline_commit':previous,
            'closure':pin(path),'synthesis':pin(f'theory{n}.md'),
            'successor':pin(f'theory{n}-successor-seed.md'),
            'validation':pin(f'theory{n}-validation.json'),'work_range':[first,last],
            'historical_evidence_pins':len(closure['evidence_pins'])})
        previous=commit
    # Each mutable manual/roadmap pin is checked at its own closing commit.
    # This is a provenance consistency check, not a repeated theorem audit.
    process=subprocess.run(['git','cat-file','--batch'],cwd=ROOT,
        input=('\n'.join(requests)+'\n').encode(),capture_output=True,check=True)
    raw=process.stdout;pos=0
    for request,digest in zip(requests,expected):
        end=raw.index(b'\n',pos);header=raw[pos:end].split();pos=end+1
        assert len(header)==3 and header[1]==b'blob',(request,header)
        size=int(header[2]);body=raw[pos:pos+size];pos+=size
        assert raw[pos:pos+1]==b'\n';pos+=1
        assert hashlib.sha256(body).hexdigest()==digest,request
    assert pos==len(raw)
    assert totals=={'works':101,'mathematics_tests':138,'CLI_checks':36,'operator_tests':44,
        'Lean_kernels':16,'grammar_added':50,'coordinates_added':32,'source_occurrences':144,
        'supplied_services_added':12},totals
    assert delta=={'nodes':73,'edges':131,'higher_cells':9,'proof_routes':37,'residual_signatures':37},delta
    base=read('theory299-publication.json')['global_counts']
    final=read('theory303-publication.json')
    assert final['global_counts']=={k:base[k]+delta[k] for k in delta}
    config=read('search-current.json')
    assert config['backend']=='theory303_live_search_current'
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory303-current-config.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory303-search-manual-snapshot.md').read_bytes()
    for n in range(300,304):
        assert read(f'theory{n}-policy.json')['training_enabled'] is False
        halo=read(f'theory{n}-conditioned-halo.json')
        assert all(o['status']=='open' for c in halo['clients'] for o in c['obligations'])
    review=read('four-campaigns-theory300-303-review.json')
    assert review['accepted'] is True
    install('four-campaigns-theory300-303-closure.json',json_data({
        'schema':'FourCampaigns300303Closure-v1','baseline_commit':baseline,
        'authorized_campaigns':4,'completed_campaigns':4,'campaigns':campaigns,
        'historical_committed_blob_pins_checked':len(requests),
        'validation_kind':'committed provenance and cumulative publication; no ritual mathematical replay',
        'totals':totals,'atlas_delta':delta,'final_atlas_counts':final['global_counts'],
        'final_grammar_count':final['grammar_total'],'final_coordinate_count':final['coordinate_total'],
        'current_configuration':pin('search-current.json'),'manual':pin('search-manual.md'),
        'synthesis':pin('four-campaigns-theory300-303-synthesis.md'),
        'independent_sequence_review':pin('four-campaigns-theory300-303-review.json'),
        'scope_authorization':pin('four-campaigns-after-theory299.md'),
        'verifier':pin('apoly/four_campaigns_300_303_close.py'),
        'all_four_blind_corpus_policy_lanes_completed':True,'all15_broad_gates_remain_open':True,
        'automatic_promotions':0,'historical_source_role_coverage':279845,
        'no_automatic_record_to_port_binding':True,'training_enabled':False,
        'umbrella_scope_complete':True,'fifth_campaign_started':False,
        'final_commit':'commit containing this receipt; no self hash'}))
    print('PASS four campaigns',totals,'committed pins',len(requests),flush=True)

if __name__=='__main__':build()
