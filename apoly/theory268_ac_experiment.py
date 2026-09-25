"""Bounded native/folded search, exact heat guidance, paid final fibre alignment."""
from __future__ import annotations
from collections import Counter
from dataclasses import asdict
import argparse
import hashlib
import heapq
import itertools
import json
from pathlib import Path
import sys

import theory264_ac_receiver as ac
import theory267_ac_graph as graph
import theory268_ac_transport as transport

ROOT=Path(__file__).resolve().parents[1]


def guide(cap=5,steps=8):
    vertices=graph.states_at_cap(cap);index={s:i for i,s in enumerate(vertices)}
    adjacency=[set() for _ in vertices];calls=0
    for i,s in enumerate(vertices):
        for m in range(14):
            t=ac.apply(s,m);calls+=1
            if t in index and t!=s:adjacency[i].add(index[t])
    assert all(i in adjacency[j] for i,a in enumerate(adjacency) for j in a)
    reps=sorted({transport.representative(s) for s in vertices})
    ri={s:i for i,s in enumerate(reps)};orbit=[ri[transport.representative(s)] for s in vertices]
    counts=[Counter(orbit[j] for j in adjacency[index[s]]) for s in reps]
    assert all(Counter(orbit[j] for j in adjacency[i])==counts[orbit[i]] for i in range(len(vertices)))
    degree=[len(adjacency[index[s]]) for s in reps];maximum=max(degree);denominator=2*maximum
    h=[int(s==transport.representative(ac.TARGET)) for s in reps];terms=0
    for _ in range(steps):
        nxt=[]
        for i,c in enumerate(counts):
            nxt.append((denominator-degree[i])*h[i]+sum(n*h[j] for j,n in c.items()))
            terms+=1+len(c)
        h=nxt
    # Independently compare the literal recurrence, rather than assume the fold identity.
    literal=[int(transport.representative(s)==transport.representative(ac.TARGET)) for s in vertices]
    for _ in range(steps):
        literal=[(denominator-len(adjacency[i]))*literal[i]+sum(literal[j] for j in adjacency[i]) for i in range(len(vertices))]
    assert all(literal[i]==h[orbit[i]] for i in range(len(vertices)))
    return {s:h[i] for i,s in enumerate(reps)}, {'vertices':len(vertices),'simple_edges':sum(map(len,adjacency))//2,
        'row_swap_orbits':len(reps),'maximum_degree':maximum,'heat_steps':steps,'common_denominator':denominator**steps,
        'native_graph_apply_calls':calls,'fold_heat_integer_terms':terms,
        'literal_heat_audit_integer_terms':steps*sum(1+len(a) for a in adjacency),
        'fold_literal_heat_equal':True,'guide_values_digest':ac.digest(list(zip(reps,h))),
        'shared_model_scope':'one exact graph/heat preparation shared by both guided arms; baseline needs no such preparation; these are not online checker calls'}


def search(source,arm,heat,*,budget=384,limits=ac.Limits(40,5,600)):
    if arm not in ('symbolic-length','heat-literal','heat-fold'):raise ac.GuardError('unknown arm')
    ac.replay(source,(),limits=limits)
    key=lambda s:transport.representative(s) if arm=='heat-fold' else s
    def priority(s):
        total=sum(map(len,s))
        return (total,) if arm=='symbolic-length' else (-heat.get(transport.representative(s),0),total)
    serial=itertools.count();initial=sum(map(len,source))
    queue=[(priority(source),next(serial),source,(),initial)]
    best={key(source):{(0,initial)}};calls=expanded=rejected=duplicates=0
    arcs=[];popped=[];found=None;alignment=[];reason='finite capped queue exhausted'
    while queue:
        _,_,state,path,work=heapq.heappop(queue)
        if (len(path),work) not in best[key(state)]:continue
        popped.append({'state':state,'path':path,'work':work,'fibre':transport.fibre(state),
                       'heat_numerator':heat.get(transport.representative(state),0)})
        if transport.representative(state)==transport.representative(ac.TARGET):
            suffix=() if state==ac.TARGET else transport.swap_moves(state)
            if len(path)+len(suffix)>limits.max_path_length:
                rejected+=1;continue
            accepted=[];current=state;cw=work;failed=False
            for m in suffix:
                if calls>=budget:reason='native quota during paid final alignment';failed=True;break
                calls+=1;nxt=ac.apply(current,m);total=sum(map(len,nxt));nw=cw+total
                record={'source':current,'move':m,'target':nxt,'paid':True,'accepted':total<=limits.max_total_relator_length and nw<=limits.max_work}
                alignment.append(record)
                if not record['accepted']:rejected+=1;failed=True;break
                accepted.append(m);current=nxt;cw=nw
            if not failed:
                assert current==ac.TARGET
                found=path+tuple(accepted);break
            if calls>=budget:break
            continue
        if len(path)>=limits.max_path_length:continue
        expanded+=1
        for move in range(14):
            if calls>=budget:reason='online native quota';break
            calls+=1;nxt=ac.apply(state,move);total=sum(map(len,nxt));nw=work+total
            if total>limits.max_total_relator_length or nw>limits.max_work:
                rejected+=1;continue
            newpath=path+(move,);label=(len(newpath),nw)
            arcs.append((state,nxt,move,transport.fibre(nxt)))
            labels=best.get(key(nxt),set())
            if any(a<=label[0] and b<=label[1] for a,b in labels):duplicates+=1;continue
            best[key(nxt)]={c for c in labels if not(label[0]<=c[0] and label[1]<=c[1])}|{label}
            heapq.heappush(queue,(priority(nxt),next(serial),nxt,newpath,nw))
        if calls>=budget:break
    cert=ac.replay(source,found,target=ac.TARGET,limits=limits) if found is not None else None
    result={'arm':arm,'status':'found' if cert else 'bounded_stop','reason':None if cert else reason,
        'certificate':asdict(cert) if cert else None,'online_native_calls':calls,'native_budget':budget,
        'expanded':expanded,'rejected_cost_endpoints':rejected,'dominated_or_duplicate_labels':duplicates,
        'seen_keys':len(best),'queue_remaining':len(queue),'accepted_arcs':arcs,'popped':popped,
        'paid_alignment_attempts':alignment,'fibre_retained':True,'automatic_promotions':0,
        'reopening':[] if cert else ['online quota','native path/length/work caps','proposal order','guide model'],
        'final_replay_atoms_outside_quota':len(found) if found else 0}
    if cert:
        edges=transport.representative_edges(source,cert.moves)
        lifted=transport.lift(source,edges,target=ac.TARGET,limits=limits)
        assert lifted['certificate']==asdict(cert) and not lifted['paid_final_alignment']
        result['quotient_reencoding']={'representative_edges':edges,'fibre_trace':lifted['fibre_trace'],
                                       'exact_native_path_recovered':True}
    return result


def audit(cert):
    sys.dont_write_bytecode=True
    sys.path.insert(0,str(ROOT.parent/'Andrews-Curtis/competition/tools'))
    from verifier import core,stable_core
    state=cert.source;trace=[state]
    for move in cert.moves:
        if cert.spec==ac.STABLE:
            nxt,reason=stable_core.apply_move(state,move)
            assert reason is None
        else:nxt=core.apply_move(state,move)
        fox=ac.fox_transport(state,move,cert.spec)
        assert fox['exact'] and fox['target']==nxt
        state=nxt;trace.append(state)
    lengths=list(map(lambda s:sum(map(len,s)),trace))
    assert (state,max(lengths),sum(lengths),ac.digest(trace))==(cert.target,cert.peak_total_length,cert.work,cert.states_digest)
    return {'independent_sibling_atoms':len(cert.moves),'exact_Fox_transport_checks':len(cert.moves),
            'whole_trace_endpoint_cost_digest_match':True,'state_trace':trace}


def build():
    f=json.loads((ROOT/'theory268-ac-freeze.json').read_text())
    for p,h in {**f['pins'],**f['read_only_sibling_pins']}.items():
        path=Path(p) if p.startswith('/') else ROOT/p
        assert hashlib.sha256(path.read_bytes()).hexdigest()==h, 'frozen dependency changed '+p
    heat,model=guide(f['graph']['total_length_cap'],f['graph']['heat_steps'])
    assert model['native_graph_apply_calls']<=f['preprocessing_budget']['native_graph_calls']
    assert model['fold_heat_integer_terms']<=f['preprocessing_budget']['heat_integer_terms']
    limits=ac.Limits(**f['limits']);cases=[]
    for item in f['cases']+f['controls']:
        source=tuple(tuple(w) for w in item['source']);arms=[]
        for arm in f['arms']:
            result=search(source,arm,heat,budget=f['native_probe_budget'],limits=limits)
            if result['certificate']:
                raw=result['certificate'];cert=ac.Certificate(**raw)
                result['independent_audit']=audit(cert)
            arms.append(result)
        cases.append({'id':item['id'],'source':source,'arms':arms})
    swaps=[]
    for source in [((1,),(2,)),((1,2),(2,)),((),(1,2)),((1,2,-1),(2,1)),((1,),(2,),(3,1))]:
        spec=ac.ORDINARY if len(source)==2 else ac.STABLE
        cert=transport.swap(source,spec=spec)
        swaps.append({'certificate':asdict(cert),'bounds':{'m':min(map(len,source[:2])),'n':max(map(len,source[:2]))},
                      'independent_audit':audit(cert)})
    return {'schema':'Theory268PaidFoldNativeEvidence-v1','baseline_commit':f['baseline_commit'],
        'freeze_sha256':hashlib.sha256((ROOT/'theory268-ac-freeze.json').read_bytes()).hexdigest(),
        'model':model,'cases':cases,'paid_swap_examples':swaps,'automatic_promotions':0,
        'historical_proof_replays':0,'new_proof_checks':'new permutation/fibre theorem inputs only; no old historical search campaigns rerun',
        'training':False,'effective_independent_new_families_at_most':1,
        'fresh_success_counts':{a:sum(r['status']=='found' for c in cases[:12] for r in c['arms'] if r['arm']==a) for a in f['arms']},
        'whole_lineage_holdout':False,'temporal_holdout':False,'main_adjudication_status':'pending'}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--freeze',action='store_true');args=parser.parse_args()
    if args.freeze:
        from theory268_ac_inputs import build as freeze
        from theory257_adjudication import install,json_data
        install('theory268-ac-freeze.json',json_data(freeze()))
        print('Frozen prospective inputs; no actual comparison run.')
    else:
        print(json.dumps(build(),sort_keys=True,indent=2))
