"""Exact source reconstruction and honest current-label supplements.

No receiver discovery, mathematical promotion or historical evidence rewrite.
"""
import json
from collections import Counter
from theory257_adjudication import ROOT,file_sha,install,json_data
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return dict(path=p,sha256=file_sha(ROOT/p))

def source_reconstruction():
    cache={};rows=[]
    def records(path):
        if path not in cache:
            index={}
            def walk(v):
                if type(v)==dict:
                    if 'id' in v:index.setdefault(v['id'],[]).append(v)
                    for z in v.values():walk(z)
                elif type(v)==list:
                    for z in v:walk(z)
            if path.endswith('.jsonl'):
                for line in (ROOT/path).read_text().splitlines():walk(json.loads(line))
            else:walk(read(path))
            cache[path]=index
        return cache[path]
    for card in read('theory344-exploration-portfolio.json')['cards']:
        for r in card['exact_records']:
            p=r['source_pointer'];path=p['source']
            assert file_sha(ROOT/path)==p.get('source_digest',p.get('source_sha256'))
            assert r['exact_payload'] in records(path).get(r['id'],[])
            rows.append(dict(card=card['id'],id=r['id'],source=pin(path),exact_payload_reconstructed=True))
    central=[]
    for q in read('theory344-source-probes.json')['questions']:
        for arm in ('metadata','reviewed_roles'):
            for r in q['result'][arm]['portfolio']:
                s=r['source'];assert file_sha(ROOT/s['path'])==s['sha256']
                assert records(s['path']).get(r['id'])
                central.append(dict(question=q['id'],arm=arm,id=r['id'],source=s,record_occurrence_resolved=True))
    assert len(rows)==32 and len(central)==24
    install('theory344-source-reconstruction.json',json_data(dict(schema='Theory344ExactSourceReconstruction-v1',
        selected_exact_records=rows,central_returned_records=central,
        root_source_files=[pin(p) for p in sorted(cache)],mathematical_replays=0,
        no_native_record_bindings=True,automatic_promotions=0)))
    print('PASS root exact source reconstruction',len(rows),len(central),len(cache),flush=True)

def clarifications():
    n=read('theory344-native-probes.json');s=Counter(e['probe']['status'] for e in n['hostiles'])
    assert len(n['events'])==13 and s=={'no-certificate':4,'budget-stop':4}
    install('theory344-policy-clarification.json',json_data(dict(schema='Theory344PolicyClarification-v1',
        original=pin('theory344-policy.json'),raw_episodes=21,origin_group_count=4,
        guard_rejected_executions=4,zero_checker_budget_stops=4,hostile_or_budget_controls=8,
        effective_sample_size=None,training_enabled=False,RL_enabled=False,automatic_promotions=0,
        explanation='The generic aggregate hostile field includes budget stops;only four are guard rejections.No learned holdout or gain claim.')))
    h=read('theory344-conditioned-halo.json')
    install('theory344-conditioned-trigger-clarification.json',json_data(dict(schema='Theory344ActualConditionedTriggers-v1',
        original=pin('theory344-conditioned-halo.json'),actual_triggers={
        'classical-hodge':'Actual signed finite square fillers and cochains;no named projective Chow/cycle-class producer.',
        'categorical-kahler':'Actual4D same-domain metric/current shiftedwall;no conjecture-specific categorical map.',
        'condensed-perfectoid':'Finite noninvertible all-arrow choice obstruction;no continuous/solid compatible limit.',
        'discrete-lie':'Finite equivariant square completion and integral3/9 quotient residual;no building/ambient extension.'},
        old_typed_trigger_fields_retained_but_not_retroactive=True,
        all_fifteen_hard_gates_remain_open=h['all_fifteen_hard_gates_remain_open'],automatic_promotions=0)))
    install('theory344-activation-clarification.json',json_data(dict(schema='Theory344ActivationClarification-v1',
        unactivated_v1=pin('theory344-runtime-dependencies.json'),active_v2=pin('theory344-runtime-dependencies-v2.json'),
        explanation='v1 was generated before final preactivation source/passage inventory refinement;never activated. Its stale preactivation pins remain historical,not current runtime authority.',
        current_guard=pin('apoly/theory344_inherited_guard.py'),proof=pin('theory344-pole.md'),
        old_chart_isometry_admission=False,old_force_cutoff_algebra_retained=True,automatic_promotions=0)))
    print('PASS current delivery clarifications',dict(s),flush=True)

if __name__=='__main__':
    import sys
    source_reconstruction() if len(sys.argv)>1 and sys.argv[1]=='sources' else clarifications()
