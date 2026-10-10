"""Read-only consistency/runtime audit of campaign lanes and closure."""
from pathlib import Path
import json, subprocess, sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit_opening_v1 import ROOT, OUT, read, pin, check_pin, digest

def main():
    cfg=read('search-current.json'); gates=read('campaign-code/theory373/blind/client-gates-v1.json')
    registry=read('benchmark-clients/manifest.json')
    assert len(registry['clients'])==4 and registry['hard_discharge_count']==0
    count=0
    for r in registry['clients']:
        raw=(ROOT/r['path']).read_bytes()
        old=subprocess.check_output(['git','show','9744d499119b551c02d90bdc1f50bb6d0bbc6ce8:'+r['path']],cwd=ROOT)
        assert raw==old,r['client_id']
        c=json.loads(raw); assert c['automatic_promotions']==0
        count+=len(c['hard_obligations'])
        blind=next(x for x in gates['clients'] if x['client_id']==c['client_id'])
        assert blind['hard_obligations']==c['hard_obligations']
    assert count==gates['hard_obligation_count']==15
    halo=read('halo-deltas/theory373/manifest.json')
    assert halo['hard_gates']==15 and halo['hard_gates_closed']==0 and halo['original_ASTs_unchanged'] is True
    for p in [halo['blind'],halo['blind_adjudication'],*halo['conditioned'],*halo['reviews']]:check_pin(p)
    traj=read('campaign-code/theory373/trajectory/manifest-v1.json')
    assert traj['ESS']==0 and traj['prototype_ESS']==1 and traj['readiness_gate'] is False
    model=read(check_pin(traj['model_card'])['path'])
    check_pin(traj['dataset']);check_pin(model['current_evaluation'])
    assert model['admissible_training_ESS']==0 and model['prototype_family_ESS']==1
    for k in ['readiness_gate','training','learned_inference','RL','return_conditioning']:assert model[k] is False,k
    traj_current=read('campaign-code/theory373/trajectory/manifest-v2.json')
    assert traj_current['parent']==pin('campaign-code/theory373/trajectory/manifest-v1.json')
    check_pin(traj_current['late_reference_only'])
    assert traj_current['ESS']==0 and traj_current['prototype_ESS']==1 and traj_current['not_independent_training_episodes'] is True
    for k in ['readiness_gate','training','learned_inference','RL']:assert traj_current[k] is False
    sys.path.insert(0,str(ROOT/'apoly'))
    import theory368_live_search_current as backend
    owner=backend.AtlasObjectBoundSearch(given=(),use_catalogue=False,config=cfg['data'])
    try:
        owner.verify()
        rules=len(owner.native._rules);interfaces=len(owner.native._interfaces)
        assert rules==427 and interfaces==439
        owner.verify()
    finally:owner.close()
    official=[]
    for args in [['python3','apoly/research_commitments.py','validate'],['python3','apoly/research_commitments.py','closure','--scope','campaign-code/theory373/executed-scope-v1.json']]:
        r=subprocess.run(args,cwd=ROOT,text=True,capture_output=True)
        stem='official-validate-v1' if args[2]=='validate' else 'official-closure-v1'
        (OUT/(stem+'.log')).write_text(r.stdout+r.stderr)
        assert r.returncode==0,(args,r.stderr,r.stdout[-4000:])
        official.append(dict(command=' '.join(args),exit_code=r.returncode,output=pin(str((OUT/(stem+'.log')).relative_to(ROOT)))))
    result=dict(schema='Theory373IndependentRuntimeClosureAudit-v1',status='PASS',native_rules=rules,native_interfaces=interfaces,new_native_rules=0,new_native_interfaces=0,all15hard_gates_open=True,clients_unchanged=4,training_ESS=0,prototype_ESS=1,readiness_gate=False,training=False,learned_inference=False,RL=False,official_checks=official,halo_pin=pin('halo-deltas/theory373/manifest.json'),trajectory_pin=pin('campaign-code/theory373/trajectory/manifest-v2.json'),automatic_promotions=0,scope='Publication/campaign consistency and actual instantiated native declaration counts; no mathematical constructor replay')
    (OUT/'runtime-closure-audit-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()
